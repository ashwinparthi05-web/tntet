import React, { useMemo, useState, useEffect } from 'react';
import {
  RotateCcw,
  Filter,
  ChevronLeft,
  ChevronRight,
  Search,
  AlertTriangle,
  CheckCircle2,
  XCircle,
  Loader2,
  RefreshCw,
} from 'lucide-react';
import {
  AnswerRecord,
  LanguageMode,
  OptionId,
  Question,
  SourceFilter,
  StatusFilter,
  SUBJECTS,
  SubjectSlug,
} from '../types';
import { QuestionCard } from './QuestionCard';

const PAGE_SIZE = 20;

interface PracticeViewProps {
  activeSubject: SubjectSlug;
  onSelectSubject: (slug: SubjectSlug) => void;
  questions: Question[];
  loading: boolean;
  error: string | null;
  languageMode: LanguageMode;
  answers: Record<string, AnswerRecord>;
  onSelectOption: (question: Question, optionId: OptionId) => void;
  onResetModule: (slug: SubjectSlug) => void;
  sourceFilter: SourceFilter;
  onSourceFilterChange: (f: SourceFilter) => void;
  chapterFilter: string;
  onChapterFilterChange: (c: string) => void;
  statusFilter: StatusFilter;
  onStatusFilterChange: (s: StatusFilter) => void;
  retryAllMode: boolean;
  onExitRetryAll: () => void;
  retryAllQuestions: Question[];
  onClearIncorrectForRetry: (questionIds: string[]) => void;
}

export const PracticeView: React.FC<PracticeViewProps> = ({
  activeSubject,
  onSelectSubject,
  questions,
  loading,
  error,
  languageMode,
  answers,
  onSelectOption,
  onResetModule,
  sourceFilter,
  onSourceFilterChange,
  chapterFilter,
  onChapterFilterChange,
  statusFilter,
  onStatusFilterChange,
  retryAllMode,
  onExitRetryAll,
  retryAllQuestions,
  onClearIncorrectForRetry,
}) => {
  const [searchQuery, setSearchQuery] = useState('');
  const [page, setPage] = useState(1);
  const [showResetModal, setShowResetModal] = useState(false);

  const activeMeta = SUBJECTS.find((s) => s.slug === activeSubject) || SUBJECTS[0];
  const baseQuestions = retryAllMode ? retryAllQuestions : questions;

  // Reset pagination when filters/subject change
  useEffect(() => {
    setPage(1);
  }, [activeSubject, sourceFilter, chapterFilter, statusFilter, searchQuery, retryAllMode]);

  const chapters = useMemo(() => {
    const set = new Set<string>();
    for (const q of baseQuestions) {
      if (q.chapter) set.add(q.chapter);
    }
    return Array.from(set).sort((a, b) => a.localeCompare(b));
  }, [baseQuestions]);

  const filteredQuestions = useMemo(() => {
    const qLower = searchQuery.trim().toLowerCase();
    return baseQuestions.filter((q) => {
      if (sourceFilter !== 'All' && q.source_type !== sourceFilter) return false;
      if (chapterFilter !== 'All' && q.chapter !== chapterFilter) return false;

      const rec = answers[q.id];
      if (statusFilter === 'Unanswered' && rec) return false;
      if (statusFilter === 'Incorrect Only' && (!rec || rec.isCorrect)) return false;

      if (qLower) {
        const hay = `${q.id} ${q.question.en} ${q.question.ta} ${q.chapter} ${q.source_tag}`.toLowerCase();
        if (!hay.includes(qLower)) return false;
      }
      return true;
    });
  }, [baseQuestions, sourceFilter, chapterFilter, statusFilter, searchQuery, answers]);

  const totalPages = Math.max(1, Math.ceil(filteredQuestions.length / PAGE_SIZE));
  const safePage = Math.min(page, totalPages);
  const paginatedQuestions = useMemo(() => {
    const start = (safePage - 1) * PAGE_SIZE;
    return filteredQuestions.slice(start, start + PAGE_SIZE);
  }, [filteredQuestions, safePage]);

  // Subject progress stats
  const moduleStats = useMemo(() => {
    let attempted = 0;
    let correct = 0;
    let incorrect = 0;
    for (const q of baseQuestions) {
      const rec = answers[q.id];
      if (rec) {
        attempted++;
        if (rec.isCorrect) correct++;
        else incorrect++;
      }
    }
    return {
      total: baseQuestions.length,
      attempted,
      correct,
      incorrect,
      accuracy: attempted > 0 ? Math.round((correct / attempted) * 100) : 0,
    };
  }, [baseQuestions, answers]);

  const handlePageChange = (nextPage: number) => {
    setPage(nextPage);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <div className="max-w-4xl mx-auto px-3 sm:px-6 pb-16">
      {/* Subject Selector Tabs */}
      {!retryAllMode ? (
        <div className="mb-4 overflow-x-auto pb-1 -mx-1 px-1">
          <div className="flex gap-2 min-w-max">
            {SUBJECTS.map((subj) => {
              const isActive = subj.slug === activeSubject;
              return (
                <button
                  key={subj.slug}
                  type="button"
                  data-testid={`subject-tab-${subj.slug}`}
                  onClick={() => onSelectSubject(subj.slug)}
                  className={`px-4 py-2.5 rounded-xl text-sm font-semibold transition-all border ${
                    isActive
                      ? 'bg-[#673ab7] text-white border-[#673ab7] shadow-sm'
                      : 'bg-white text-slate-700 border-slate-200 hover:border-purple-300 hover:bg-purple-50/50'
                  }`}
                >
                  <span>{subj.shortLabel}</span>
                  {languageMode !== 'en' && (
                    <span
                      className={`ml-1.5 text-xs tamil-text ${
                        isActive ? 'text-purple-100' : 'text-slate-500'
                      }`}
                    >
                      ({subj.tamilLabel.split(' ')[0]})
                    </span>
                  )}
                </button>
              );
            })}
          </div>
        </div>
      ) : (
        <div className="mb-4 bg-rose-50 border border-rose-200 rounded-xl p-4 flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="text-base font-bold text-rose-900">
              Retry Incorrect Questions Mode (All Subjects)
            </h2>
            <p className="text-xs text-rose-700 mt-0.5">
              Showing {retryAllQuestions.length} missed question(s). Click "Unlock & Retry All" to re-attempt them fresh.
            </p>
          </div>
          <div className="flex items-center gap-2">
            {retryAllQuestions.length > 0 && (
              <button
                type="button"
                onClick={() =>
                  onClearIncorrectForRetry(retryAllQuestions.map((q) => q.id))
                }
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-600 text-white hover:bg-rose-700 transition-colors cursor-pointer"
              >
                <RefreshCw className="w-3.5 h-3.5" />
                Unlock & Retry Fresh
              </button>
            )}
            <button
              type="button"
              onClick={onExitRetryAll}
              className="px-3 py-1.5 rounded-lg text-xs font-semibold bg-white border border-rose-300 text-rose-800 hover:bg-rose-100 transition-colors cursor-pointer"
            >
              Back to Modules
            </button>
          </div>
        </div>
      )}

      {/* Google Forms-Style Header Card */}
      <div className="bg-white rounded-xl border border-slate-200 shadow-sm border-t-[10px] border-t-[#673ab7] p-5 sm:p-6 mb-4">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <h1 className="text-xl sm:text-2xl font-bold text-slate-900">
              {retryAllMode ? 'Missed Questions Review' : activeMeta.label}
            </h1>
            {!retryAllMode && (
              <p className="text-sm text-slate-600 tamil-text mt-0.5">
                {activeMeta.tamilLabel} · TNTET Paper 2 (Maths & Science)
              </p>
            )}
          </div>

          {!retryAllMode && (
            <button
              type="button"
              onClick={() => setShowResetModal(true)}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold text-rose-700 bg-rose-50 border border-rose-200 hover:bg-rose-100 transition-colors cursor-pointer"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              Reset Current Module
            </button>
          )}
        </div>

        {/* Live Module Progress Bar */}
        <div className="mt-4 pt-4 border-t border-slate-100">
          <div className="flex flex-wrap items-center justify-between gap-2 text-xs font-medium text-slate-600 mb-2">
            <span>
              Progress:{' '}
              <strong className="text-slate-900">
                {moduleStats.attempted} / {moduleStats.total}
              </strong>{' '}
              answered
            </span>
            <div className="flex items-center gap-3">
              <span className="inline-flex items-center gap-1 text-emerald-700">
                <CheckCircle2 className="w-3.5 h-3.5" /> {moduleStats.correct} Correct
              </span>
              <span className="inline-flex items-center gap-1 text-rose-700">
                <XCircle className="w-3.5 h-3.5" /> {moduleStats.incorrect} Wrong
              </span>
              <span className="font-semibold text-indigo-700">
                {moduleStats.accuracy}% Accuracy
              </span>
            </div>
          </div>
          <div className="w-full h-2 bg-slate-100 rounded-full overflow-hidden">
            <div
              className="h-full bg-[#673ab7] transition-all duration-300"
              style={{
                width: `${
                  moduleStats.total > 0
                    ? Math.round((moduleStats.attempted / moduleStats.total) * 100)
                    : 0
                }%`,
              }}
            />
          </div>
        </div>
      </div>

      {/* Filters Card */}
      <div className="bg-white rounded-xl border border-slate-200 shadow-sm p-4 mb-5">
        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-slate-500 mb-3">
          <Filter className="w-3.5 h-3.5" />
          Filter Questions
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          {/* Source Type */}
          <div>
            <label className="block text-[11px] font-semibold text-slate-500 mb-1">
              Source Type
            </label>
            <select
              value={sourceFilter}
              onChange={(e) => onSourceFilterChange(e.target.value as SourceFilter)}
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 focus:outline-none focus:ring-2 focus:ring-purple-500"
            >
              <option value="All">All Sources</option>
              <option value="Past Paper">Past Papers Only</option>
              <option value="Anticipated">Anticipated Only</option>
            </select>
          </div>

          {/* Chapter / Unit */}
          <div>
            <label className="block text-[11px] font-semibold text-slate-500 mb-1">
              Chapter / Unit
            </label>
            <select
              value={chapterFilter}
              onChange={(e) => onChapterFilterChange(e.target.value)}
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 focus:outline-none focus:ring-2 focus:ring-purple-500"
            >
              <option value="All">All Chapters ({chapters.length})</option>
              {chapters.map((ch) => (
                <option key={ch} value={ch}>
                  {ch}
                </option>
              ))}
            </select>
          </div>

          {/* Status */}
          <div>
            <label className="block text-[11px] font-semibold text-slate-500 mb-1">
              Status
            </label>
            <select
              value={statusFilter}
              onChange={(e) => onStatusFilterChange(e.target.value as StatusFilter)}
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 focus:outline-none focus:ring-2 focus:ring-purple-500"
            >
              <option value="All">All Questions</option>
              <option value="Unanswered">Unanswered Only</option>
              <option value="Incorrect Only">Incorrect Only</option>
            </select>
          </div>

          {/* Search */}
          <div>
            <label className="block text-[11px] font-semibold text-slate-500 mb-1">
              Keyword Search
            </label>
            <div className="relative">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search EN / தமிழ்..."
                className="w-full rounded-lg border border-slate-300 bg-white pl-9 pr-3 py-2 text-sm text-slate-800 focus:outline-none focus:ring-2 focus:ring-purple-500"
              />
            </div>
          </div>
        </div>

        <div className="mt-3 flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500">
          <span>
            Showing <strong className="text-slate-800">{filteredQuestions.length}</strong> matching question(s)
            {filteredQuestions.length > 0 && (
              <>
                {' '}
                · Page <strong className="text-slate-800">{safePage}</strong> of{' '}
                <strong className="text-slate-800">{totalPages}</strong>
              </>
            )}
          </span>
          {(sourceFilter !== 'All' ||
            chapterFilter !== 'All' ||
            statusFilter !== 'All' ||
            searchQuery.trim() !== '') && (
            <button
              type="button"
              onClick={() => {
                onSourceFilterChange('All');
                onChapterFilterChange('All');
                onStatusFilterChange('All');
                setSearchQuery('');
              }}
              className="text-purple-700 hover:underline font-semibold cursor-pointer"
            >
              Clear all filters
            </button>
          )}
        </div>
      </div>

      {/* Questions List */}
      {loading ? (
        <div className="bg-white rounded-xl border border-slate-200 p-12 text-center">
          <Loader2 className="w-8 h-8 text-purple-600 animate-spin mx-auto mb-3" />
          <p className="text-sm font-medium text-slate-600">
            Loading {activeMeta.label} question bank...
          </p>
        </div>
      ) : error ? (
        <div className="bg-rose-50 border border-rose-200 rounded-xl p-6 text-center text-rose-800">
          <p className="font-semibold">Failed to load questions</p>
          <p className="text-sm mt-1">{error}</p>
        </div>
      ) : paginatedQuestions.length === 0 ? (
        <div className="bg-white rounded-xl border border-slate-200 p-10 text-center">
          <p className="text-base font-semibold text-slate-800">No questions match your current filters</p>
          <p className="text-sm text-slate-500 mt-1">
            Try switching filters back to "All" or selecting another chapter.
          </p>
        </div>
      ) : (
        <div className="space-y-4">
          {paginatedQuestions.map((q, idx) => (
            <QuestionCard
              key={q.id}
              question={q}
              indexNumber={(safePage - 1) * PAGE_SIZE + idx + 1}
              languageMode={languageMode}
              answerRecord={answers[q.id]}
              onSelectOption={(optId) => onSelectOption(q, optId)}
            />
          ))}
        </div>
      )}

      {/* Pagination Bar */}
      {!loading && filteredQuestions.length > PAGE_SIZE && (
        <div className="mt-6 bg-white rounded-xl border border-slate-200 shadow-sm px-4 py-3 flex items-center justify-between">
          <button
            type="button"
            disabled={safePage <= 1}
            onClick={() => handlePageChange(safePage - 1)}
            className="inline-flex items-center gap-1 px-3.5 py-2 rounded-lg text-sm font-semibold border border-slate-300 text-slate-700 hover:bg-slate-50 disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
          >
            <ChevronLeft className="w-4 h-4" /> Previous
          </button>

          <div className="flex items-center gap-1.5 text-sm font-medium text-slate-700">
            <span>Page</span>
            <select
              value={safePage}
              onChange={(e) => handlePageChange(Number(e.target.value))}
              className="rounded-md border border-slate-300 px-2 py-1 text-sm font-semibold text-slate-900"
            >
              {Array.from({ length: totalPages }, (_, i) => i + 1).map((p) => (
                <option key={p} value={p}>
                  {p}
                </option>
              ))}
            </select>
            <span>of {totalPages}</span>
          </div>

          <button
            type="button"
            disabled={safePage >= totalPages}
            onClick={() => handlePageChange(safePage + 1)}
            className="inline-flex items-center gap-1 px-3.5 py-2 rounded-lg text-sm font-semibold bg-[#673ab7] text-white hover:bg-[#5e35b1] disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
          >
            Next <ChevronRight className="w-4 h-4" />
          </button>
        </div>
      )}

      {/* Confirmation Modal for Reset Current Module */}
      {showResetModal && (
        <div className="fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4">
          <div className="bg-white rounded-2xl max-w-md w-full p-6 shadow-xl border border-slate-200">
            <div className="flex items-center gap-3 text-rose-700 mb-3">
              <div className="w-10 h-10 rounded-full bg-rose-100 flex items-center justify-center shrink-0">
                <AlertTriangle className="w-5 h-5" />
              </div>
              <h3 className="text-lg font-bold text-slate-900">
                Reset {activeMeta.shortLabel} Progress?
              </h3>
            </div>
            <p className="text-sm text-slate-600 leading-relaxed mb-5">
              This will clear all <strong>{moduleStats.attempted}</strong> recorded answers for{' '}
              <strong>{activeMeta.label}</strong> so you can practice this module from scratch. Your
              progress in other subjects will remain untouched.
            </p>
            <div className="flex items-center justify-end gap-2.5">
              <button
                type="button"
                onClick={() => setShowResetModal(false)}
                className="px-4 py-2 rounded-lg text-sm font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 cursor-pointer"
              >
                Cancel
              </button>
              <button
                type="button"
                onClick={() => {
                  onResetModule(activeSubject);
                  setShowResetModal(false);
                }}
                className="px-4 py-2 rounded-lg text-sm font-semibold text-white bg-rose-600 hover:bg-rose-700 cursor-pointer"
              >
                Yes, Reset Module
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
