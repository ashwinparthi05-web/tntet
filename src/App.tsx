import React, { useState, useEffect, useCallback, useMemo } from 'react';
import { BookOpenCheck, BarChart3, Languages } from 'lucide-react';
import {
  LanguageMode,
  OptionId,
  Question,
  SourceFilter,
  StatusFilter,
  SUBJECTS,
  SubjectSlug,
} from './types';
import { useProgress } from './hooks/useProgress';
import { PracticeView } from './components/PracticeView';
import { AnalyticsDashboard } from './components/AnalyticsDashboard';

type ActiveTab = 'practice' | 'analytics';

export const App: React.FC = () => {
  const [activeTab, setActiveTab] = useState<ActiveTab>('practice');
  const [activeSubject, setActiveSubject] = useState<SubjectSlug>('psychology');
  const [languageMode, setLanguageMode] = useState<LanguageMode>('bilingual');

  // Filter state lifted so Analytics "Practice Weak Area" can jump straight into Practice
  const [sourceFilter, setSourceFilter] = useState<SourceFilter>('All');
  const [chapterFilter, setChapterFilter] = useState<string>('All');
  const [statusFilter, setStatusFilter] = useState<StatusFilter>('All');
  const [retryAllMode, setRetryAllMode] = useState<boolean>(false);

  // Lazy-loaded question cache per subject
  const [bankCache, setBankCache] = useState<Partial<Record<SubjectSlug, Question[]>>>({});
  const [loadingSubject, setLoadingSubject] = useState<boolean>(false);
  const [loadingAll, setLoadingAll] = useState<boolean>(false);
  const [loadError, setLoadError] = useState<string | null>(null);

  const {
    answers,
    studyStreak,
    recordAnswer,
    resetModule,
    clearIncorrectAnswers,
    exportProgress,
    importProgress,
  } = useProgress();

  const fetchSubject = useCallback(
    async (slug: SubjectSlug): Promise<Question[]> => {
      if (bankCache[slug]) return bankCache[slug]!;
      const meta = SUBJECTS.find((s) => s.slug === slug)!;
      const res = await fetch(meta.file);
      if (!res.ok) {
        throw new Error(`HTTP ${res.status} loading ${meta.file}`);
      }
      const data: Question[] = await res.json();
      setBankCache((prev) => ({ ...prev, [slug]: data }));
      return data;
    },
    [bankCache]
  );

  // Lazy-load the currently selected subject on demand
  useEffect(() => {
    if (bankCache[activeSubject]) {
      setLoadError(null);
      return;
    }
    let cancelled = false;
    setLoadingSubject(true);
    setLoadError(null);
    fetchSubject(activeSubject)
      .catch((err) => {
        if (!cancelled) setLoadError(err instanceof Error ? err.message : String(err));
      })
      .finally(() => {
        if (!cancelled) setLoadingSubject(false);
      });
    return () => {
      cancelled = true;
    };
  }, [activeSubject, bankCache, fetchSubject]);

  // When opening Analytics or Retry All Incorrect, load any remaining subjects lazily
  const ensureAllBanksLoaded = useCallback(async () => {
    const missing = SUBJECTS.filter((s) => !bankCache[s.slug]);
    if (missing.length === 0) return;
    setLoadingAll(true);
    try {
      const results = await Promise.all(
        missing.map(async (s) => {
          const res = await fetch(s.file);
          if (!res.ok) throw new Error(`HTTP ${res.status} loading ${s.file}`);
          const data: Question[] = await res.json();
          return [s.slug, data] as const;
        })
      );
      setBankCache((prev) => {
        const next = { ...prev };
        for (const [slug, data] of results) {
          next[slug] = data;
        }
        return next;
      });
    } catch {
      // Partial failures handled gracefully
    } finally {
      setLoadingAll(false);
    }
  }, [bankCache]);

  useEffect(() => {
    if (activeTab === 'analytics' || retryAllMode) {
      ensureAllBanksLoaded();
    }
  }, [activeTab, retryAllMode, ensureAllBanksLoaded]);

  const handleSelectSubject = (slug: SubjectSlug) => {
    setActiveSubject(slug);
    setChapterFilter('All');
    setRetryAllMode(false);
  };

  const handleSelectOption = (question: Question, optionId: OptionId) => {
    // Determine actual subject slug from question.subject
    const matched = SUBJECTS.find(
      (s) =>
        s.slug === activeSubject && !retryAllMode
          ? true
          : question.subject.toLowerCase().startsWith(s.shortLabel.toLowerCase().slice(0, 4))
    );
    const slug: SubjectSlug = matched ? matched.slug : activeSubject;
    recordAnswer(question, slug, optionId);
  };

  const handlePracticeWeakArea = (subject: SubjectSlug, chapter: string) => {
    setRetryAllMode(false);
    setActiveSubject(subject);
    setSourceFilter('All');
    setChapterFilter(chapter);
    setStatusFilter('Incorrect Only');
    setActiveTab('practice');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleRetryAllIncorrect = () => {
    setRetryAllMode(true);
    setSourceFilter('All');
    setChapterFilter('All');
    setStatusFilter('All');
    setActiveTab('practice');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const retryAllQuestions = useMemo(() => {
    if (!retryAllMode) return [];
    const wrongIds = new Set(
      Object.values(answers)
        .filter((a) => !a.isCorrect)
        .map((a) => a.questionId)
    );
    const collected: Question[] = [];
    for (const s of SUBJECTS) {
      const list = bankCache[s.slug] || [];
      for (const q of list) {
        if (wrongIds.has(q.id)) collected.push(q);
      }
    }
    return collected;
  }, [retryAllMode, answers, bankCache]);

  const totalAnswered = Object.keys(answers).length;

  return (
    <div className="min-h-screen bg-[#f0ebf8] flex flex-col">
      {/* Top Sticky Navigation */}
      <header className="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-slate-200 shadow-xs">
        <div className="max-w-6xl mx-auto px-3 sm:px-6 h-16 flex items-center justify-between gap-3">
          {/* Brand */}
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="w-9 h-9 rounded-xl bg-[#673ab7] text-white flex items-center justify-center font-bold text-sm shadow-xs shrink-0">
              T2
            </div>
            <div className="truncate">
              <div className="text-sm sm:text-base font-bold text-slate-900 leading-tight truncate">
                TNTET Paper 2 Prep
              </div>
              <div className="text-[11px] text-slate-500 hidden sm:block">
                Maths & Science · Bilingual EN + தமிழ்
              </div>
            </div>
          </div>

          {/* Center Nav Switch: Practice vs Analytics */}
          <nav className="flex items-center bg-slate-100 p-1 rounded-xl">
            <button
              type="button"
              data-testid="nav-practice"
              onClick={() => setActiveTab('practice')}
              className={`inline-flex items-center gap-1.5 px-3 sm:px-4 py-1.5 rounded-lg text-xs sm:text-sm font-semibold transition-all cursor-pointer ${
                activeTab === 'practice'
                  ? 'bg-white text-[#673ab7] shadow-xs'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              <BookOpenCheck className="w-4 h-4" />
              <span>Practice</span>
            </button>
            <button
              type="button"
              data-testid="nav-analytics"
              onClick={() => setActiveTab('analytics')}
              className={`inline-flex items-center gap-1.5 px-3 sm:px-4 py-1.5 rounded-lg text-xs sm:text-sm font-semibold transition-all cursor-pointer ${
                activeTab === 'analytics'
                  ? 'bg-white text-[#673ab7] shadow-xs'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              <BarChart3 className="w-4 h-4" />
              <span>Analytics</span>
              {totalAnswered > 0 && (
                <span className="ml-0.5 px-1.5 py-0.5 text-[10px] rounded-full bg-purple-100 text-purple-800 font-bold">
                  {totalAnswered}
                </span>
              )}
            </button>
          </nav>

          {/* Bilingual Display Toggle */}
          <div className="flex items-center gap-1.5">
            <Languages className="w-4 h-4 text-slate-400 hidden md:block" />
            <select
              aria-label="Language Display Mode"
              data-testid="language-toggle"
              value={languageMode}
              onChange={(e) => setLanguageMode(e.target.value as LanguageMode)}
              className="rounded-lg border border-slate-300 bg-white px-2.5 py-1.5 text-xs sm:text-sm font-semibold text-slate-700 focus:outline-none focus:ring-2 focus:ring-purple-500 cursor-pointer"
            >
              <option value="bilingual">EN + தமிழ்</option>
              <option value="en">English Only</option>
              <option value="ta">தமிழ் மட்டும்</option>
            </select>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 pt-5">
        {activeTab === 'practice' ? (
          <PracticeView
            activeSubject={activeSubject}
            onSelectSubject={handleSelectSubject}
            questions={bankCache[activeSubject] || []}
            loading={retryAllMode ? loadingAll : loadingSubject}
            error={loadError}
            languageMode={languageMode}
            answers={answers}
            onSelectOption={handleSelectOption}
            onResetModule={resetModule}
            sourceFilter={sourceFilter}
            onSourceFilterChange={setSourceFilter}
            chapterFilter={chapterFilter}
            onChapterFilterChange={setChapterFilter}
            statusFilter={statusFilter}
            onStatusFilterChange={setStatusFilter}
            retryAllMode={retryAllMode}
            onExitRetryAll={() => setRetryAllMode(false)}
            retryAllQuestions={retryAllQuestions}
            onClearIncorrectForRetry={clearIncorrectAnswers}
          />
        ) : (
          <AnalyticsDashboard
            allBanks={bankCache}
            loadingAll={loadingAll}
            answers={answers}
            studyStreak={studyStreak}
            onExportProgress={exportProgress}
            onImportProgress={importProgress}
            onPracticeWeakArea={handlePracticeWeakArea}
            onRetryAllIncorrect={handleRetryAllIncorrect}
          />
        )}
      </main>
    </div>
  );
};

export default App;
