import React, { useMemo, useRef, useState } from 'react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend,
  Cell,
} from 'recharts';
import {
  Target,
  CheckCircle2,
  XCircle,
  Flame,
  Download,
  Upload,
  AlertCircle,
  Play,
  RotateCcw,
} from 'lucide-react';
import { AnswerRecord, Question, SUBJECTS, SubjectSlug } from '../types';

interface AnalyticsDashboardProps {
  allBanks: Partial<Record<SubjectSlug, Question[]>>;
  loadingAll: boolean;
  answers: Record<string, AnswerRecord>;
  studyStreak: number;
  onExportProgress: () => void;
  onImportProgress: (file: File) => Promise<{ ok: boolean; message: string }>;
  onPracticeWeakArea: (subject: SubjectSlug, chapter: string) => void;
  onRetryAllIncorrect: () => void;
}

export const AnalyticsDashboard: React.FC<AnalyticsDashboardProps> = ({
  allBanks,
  loadingAll,
  answers,
  studyStreak,
  onExportProgress,
  onImportProgress,
  onPracticeWeakArea,
  onRetryAllIncorrect,
}) => {
  const fileInputRef = useRef<HTMLInputElement | null>(null);
  const [importNotice, setImportNotice] = useState<{ ok: boolean; message: string } | null>(null);

  const answerList = useMemo(() => Object.values(answers), [answers]);

  const totalBankQuestions = useMemo(() => {
    return SUBJECTS.reduce((acc, s) => acc + (allBanks[s.slug]?.length || 0), 0);
  }, [allBanks]);

  const kpis = useMemo(() => {
    const attempted = answerList.length;
    const correct = answerList.filter((a) => a.isCorrect).length;
    const incorrect = attempted - correct;
    const accuracy = attempted > 0 ? Math.round((correct / attempted) * 100) : 0;
    return { attempted, correct, incorrect, accuracy };
  }, [answerList]);

  // Module-wise analytics
  const moduleData = useMemo(() => {
    return SUBJECTS.map((subj) => {
      const total = allBanks[subj.slug]?.length || 0;
      const subjAnswers = answerList.filter((a) => a.subjectSlug === subj.slug);
      const attempted = subjAnswers.length;
      const correct = subjAnswers.filter((a) => a.isCorrect).length;
      const accuracy = attempted > 0 ? Math.round((correct / attempted) * 100) : 0;
      const completion = total > 0 ? Math.round((attempted / total) * 100) : 0;
      return {
        slug: subj.slug,
        name: subj.shortLabel,
        total,
        attempted,
        correct,
        incorrect: attempted - correct,
        accuracy,
        completion,
        color: subj.accentColor,
      };
    });
  }, [allBanks, answerList]);

  // Past Paper vs Anticipated Comparison
  const sourceComparison = useMemo(() => {
    const past = answerList.filter((a) => a.sourceType === 'Past Paper');
    const ant = answerList.filter((a) => a.sourceType === 'Anticipated');
    const pastCorrect = past.filter((a) => a.isCorrect).length;
    const antCorrect = ant.filter((a) => a.isCorrect).length;
    return [
      {
        name: 'Past Papers',
        attempted: past.length,
        correct: pastCorrect,
        incorrect: past.length - pastCorrect,
        accuracy: past.length > 0 ? Math.round((pastCorrect / past.length) * 100) : 0,
        color: '#7c3aed',
      },
      {
        name: 'Anticipated',
        attempted: ant.length,
        correct: antCorrect,
        incorrect: ant.length - antCorrect,
        accuracy: ant.length > 0 ? Math.round((antCorrect / ant.length) * 100) : 0,
        color: '#0d9488',
      },
    ];
  }, [answerList]);

  // Weakness Tracker: group by (subjectSlug, chapter) and rank lowest accuracy / most wrong
  const weakAreas = useMemo(() => {
    const map = new Map<
      string,
      {
        subjectSlug: SubjectSlug;
        subjectLabel: string;
        chapter: string;
        sampleTag: string;
        attempted: number;
        correct: number;
        incorrect: number;
      }
    >();

    for (const a of answerList) {
      const key = `${a.subjectSlug}::${a.chapter}`;
      const existing = map.get(key);
      const meta = SUBJECTS.find((s) => s.slug === a.subjectSlug);
      if (existing) {
        existing.attempted++;
        if (a.isCorrect) existing.correct++;
        else existing.incorrect++;
      } else {
        map.set(key, {
          subjectSlug: a.subjectSlug,
          subjectLabel: meta?.shortLabel || a.subjectSlug,
          chapter: a.chapter,
          sampleTag: a.sourceTag,
          attempted: 1,
          correct: a.isCorrect ? 1 : 0,
          incorrect: a.isCorrect ? 0 : 1,
        });
      }
    }

    return Array.from(map.values())
      .filter((item) => item.incorrect > 0)
      .map((item) => ({
        ...item,
        accuracy: Math.round((item.correct / item.attempted) * 100),
      }))
      .sort((a, b) => a.accuracy - b.accuracy || b.incorrect - a.incorrect)
      .slice(0, 10);
  }, [answerList]);

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const res = await onImportProgress(file);
    setImportNotice(res);
    e.target.value = '';
  };

  return (
    <div className="max-w-6xl mx-auto px-3 sm:px-6 pb-16 space-y-6">
      {/* Header Banner */}
      <div className="bg-white rounded-xl border border-slate-200 shadow-sm border-t-[10px] border-t-[#673ab7] p-5 sm:p-6 flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-xl sm:text-2xl font-bold text-slate-900">
            Performance Analytics Dashboard
          </h1>
          <p className="text-sm text-slate-600 mt-0.5">
            Track module mastery, Past Paper vs. Anticipated accuracy, and target weak chapters.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          {kpis.incorrect > 0 && (
            <button
              type="button"
              data-testid="retry-all-incorrect-btn"
              onClick={onRetryAllIncorrect}
              className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-rose-600 text-white hover:bg-rose-700 transition-colors cursor-pointer shadow-xs"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              Retry All Incorrect ({kpis.incorrect})
            </button>
          )}
          <button
            type="button"
            onClick={onExportProgress}
            className="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-colors cursor-pointer"
          >
            <Download className="w-3.5 h-3.5" />
            Export Backup
          </button>
          <button
            type="button"
            onClick={() => fileInputRef.current?.click()}
            className="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition-colors cursor-pointer"
          >
            <Upload className="w-3.5 h-3.5" />
            Import Backup
          </button>
          <input
            ref={fileInputRef}
            type="file"
            accept="application/json"
            onChange={handleFileChange}
            className="hidden"
          />
        </div>
      </div>

      {importNotice && (
        <div
          className={`rounded-xl px-4 py-3 text-sm font-medium border ${
            importNotice.ok
              ? 'bg-emerald-50 border-emerald-200 text-emerald-800'
              : 'bg-rose-50 border-rose-200 text-rose-800'
          }`}
        >
          {importNotice.message}
        </div>
      )}

      {/* Top KPI Cards */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div
          data-testid="kpi-attempted"
          className="bg-white rounded-xl border border-slate-200 shadow-sm p-5"
        >
          <div className="flex items-center justify-between text-slate-500 text-xs font-semibold uppercase">
            <span>Total Attempted</span>
            <Target className="w-4 h-4 text-indigo-600" />
          </div>
          <div className="mt-2 text-2xl sm:text-3xl font-bold text-slate-900">
            {kpis.attempted}
            <span className="text-sm font-medium text-slate-400 ml-1">
              / {loadingAll ? '...' : totalBankQuestions.toLocaleString()}
            </span>
          </div>
          <p className="text-xs text-slate-500 mt-1">
            {totalBankQuestions > 0
              ? `${((kpis.attempted / totalBankQuestions) * 100).toFixed(1)}% of question bank`
              : 'Loading bank totals...'}
          </p>
        </div>

        <div
          data-testid="kpi-accuracy"
          className="bg-white rounded-xl border border-slate-200 shadow-sm p-5"
        >
          <div className="flex items-center justify-between text-slate-500 text-xs font-semibold uppercase">
            <span>Overall Accuracy</span>
            <CheckCircle2 className="w-4 h-4 text-emerald-600" />
          </div>
          <div className="mt-2 text-2xl sm:text-3xl font-bold text-emerald-700">
            {kpis.accuracy}%
          </div>
          <p className="text-xs text-slate-500 mt-1">
            Target: 80%+ for TNTET Paper 2 merit
          </p>
        </div>

        <div
          data-testid="kpi-breakdown"
          className="bg-white rounded-xl border border-slate-200 shadow-sm p-5"
        >
          <div className="flex items-center justify-between text-slate-500 text-xs font-semibold uppercase">
            <span>Correct vs Wrong</span>
            <XCircle className="w-4 h-4 text-rose-500" />
          </div>
          <div className="mt-2 flex items-baseline gap-3">
            <span className="text-2xl sm:text-3xl font-bold text-emerald-600">
              {kpis.correct}
            </span>
            <span className="text-slate-300 font-bold">/</span>
            <span className="text-2xl sm:text-3xl font-bold text-rose-600">
              {kpis.incorrect}
            </span>
          </div>
          <p className="text-xs text-slate-500 mt-1">Green = Correct · Red = Missed</p>
        </div>

        <div
          data-testid="kpi-streak"
          className="bg-white rounded-xl border border-slate-200 shadow-sm p-5"
        >
          <div className="flex items-center justify-between text-slate-500 text-xs font-semibold uppercase">
            <span>Study Streak</span>
            <Flame className="w-4 h-4 text-amber-500" />
          </div>
          <div className="mt-2 text-2xl sm:text-3xl font-bold text-amber-600">
            {studyStreak} {studyStreak === 1 ? 'Day' : 'Days'}
          </div>
          <p className="text-xs text-slate-500 mt-1">
            Answer at least 1 question daily
          </p>
        </div>
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Module-wise Accuracy & Completion Chart */}
        <div className="lg:col-span-2 bg-white rounded-xl border border-slate-200 shadow-sm p-5">
          <h2 className="text-base font-bold text-slate-900 mb-1">
            Module-Wise Mastery & Accuracy (%)
          </h2>
          <p className="text-xs text-slate-500 mb-4">
            Compare your accuracy and completion percentage across all 5 TNTET Paper 2 subjects.
          </p>
          <div className="h-64 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={moduleData} margin={{ top: 10, right: 16, left: -10, bottom: 0 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="name" tick={{ fontSize: 12 }} />
                <YAxis domain={[0, 100]} tick={{ fontSize: 12 }} unit="%" />
                <Tooltip
                  formatter={(value: number, name: string) => [`${value}%`, name]}
                />
                <Legend />
                <Bar dataKey="accuracy" name="Accuracy %" fill="#673ab7" radius={[6, 6, 0, 0]} />
                <Bar dataKey="completion" name="Completion %" fill="#38bdf8" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Past Paper vs Anticipated Comparison */}
        <div className="bg-white rounded-xl border border-slate-200 shadow-sm p-5 flex flex-col justify-between">
          <div>
            <h2 className="text-base font-bold text-slate-900 mb-1">
              Past Papers vs. Anticipated
            </h2>
            <p className="text-xs text-slate-500 mb-4">
              Accuracy comparison between previous TNTET papers and anticipated questions.
            </p>
            <div className="h-44 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={sourceComparison} margin={{ top: 5, right: 10, left: -15, bottom: 0 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                  <XAxis dataKey="name" tick={{ fontSize: 12 }} />
                  <YAxis domain={[0, 100]} tick={{ fontSize: 12 }} unit="%" />
                  <Tooltip formatter={(value: number) => [`${value}%`, 'Accuracy']} />
                  <Bar dataKey="accuracy" radius={[6, 6, 0, 0]}>
                    {sourceComparison.map((entry, idx) => (
                      <Cell key={idx} fill={entry.color} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-3 mt-4 pt-3 border-t border-slate-100">
            {sourceComparison.map((item) => (
              <div key={item.name} className="bg-slate-50 rounded-lg p-3">
                <div className="text-xs font-semibold text-slate-600">{item.name}</div>
                <div className="text-lg font-bold text-slate-900 mt-0.5">
                  {item.accuracy}%
                </div>
                <div className="text-[11px] text-slate-500">
                  {item.correct}/{item.attempted} correct
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Subject Breakdown Table */}
      <div className="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
        <div className="px-5 py-4 border-b border-slate-100">
          <h2 className="text-base font-bold text-slate-900">Subject-Wise Summary</h2>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-50 text-xs font-semibold uppercase text-slate-500 border-b border-slate-200">
              <tr>
                <th className="px-5 py-3">Subject</th>
                <th className="px-5 py-3">Bank Size</th>
                <th className="px-5 py-3">Attempted</th>
                <th className="px-5 py-3">Correct</th>
                <th className="px-5 py-3">Incorrect</th>
                <th className="px-5 py-3">Accuracy</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {moduleData.map((row) => (
                <tr key={row.slug} className="hover:bg-slate-50/70">
                  <td className="px-5 py-3 font-semibold text-slate-900">{row.name}</td>
                  <td className="px-5 py-3 text-slate-600">{row.total}</td>
                  <td className="px-5 py-3 text-slate-700 font-medium">{row.attempted}</td>
                  <td className="px-5 py-3 text-emerald-700 font-semibold">{row.correct}</td>
                  <td className="px-5 py-3 text-rose-600 font-semibold">{row.incorrect}</td>
                  <td className="px-5 py-3">
                    <div className="flex items-center gap-2">
                      <div className="w-20 h-2 bg-slate-100 rounded-full overflow-hidden">
                        <div
                          className="h-full rounded-full"
                          style={{ width: `${row.accuracy}%`, backgroundColor: row.color }}
                        />
                      </div>
                      <span className="text-xs font-bold text-slate-700">{row.accuracy}%</span>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Weakness Tracker */}
      <div className="bg-white rounded-xl border border-slate-200 shadow-sm p-5">
        <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
          <div className="flex items-center gap-2">
            <AlertCircle className="w-5 h-5 text-rose-600" />
            <div>
              <h2 className="text-base font-bold text-slate-900">
                Weakness Tracker (Lowest-Scoring Chapters)
              </h2>
              <p className="text-xs text-slate-500">
                Chapters with missed questions ranked by lowest accuracy.
              </p>
            </div>
          </div>

          {kpis.incorrect > 0 && (
            <button
              type="button"
              onClick={onRetryAllIncorrect}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-purple-100 text-purple-800 hover:bg-purple-200 cursor-pointer"
            >
              <Play className="w-3.5 h-3.5" />
              Practice All Missed Questions
            </button>
          )}
        </div>

        {weakAreas.length === 0 ? (
          <div className="bg-slate-50 rounded-xl p-6 text-center text-sm text-slate-600">
            {kpis.attempted === 0
              ? 'Start answering questions in Practice mode to populate your Weakness Tracker.'
              : 'Zero incorrect answers so far — outstanding accuracy!'}
          </div>
        ) : (
          <div className="space-y-2.5">
            {weakAreas.map((w) => (
              <div
                key={`${w.subjectSlug}-${w.chapter}`}
                className="flex flex-wrap items-center justify-between gap-3 p-3.5 rounded-xl border border-slate-200 bg-slate-50/50 hover:bg-white transition-colors"
              >
                <div className="min-w-0">
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-bold px-2 py-0.5 rounded-md bg-indigo-100 text-indigo-800">
                      {w.subjectLabel}
                    </span>
                    <span className="text-sm font-semibold text-slate-900 truncate">
                      {w.chapter}
                    </span>
                  </div>
                  <p className="text-xs text-slate-500 mt-1">
                    {w.incorrect} wrong out of {w.attempted} attempted · Accuracy:{' '}
                    <strong className="text-rose-600">{w.accuracy}%</strong> · e.g. {w.sampleTag}
                  </p>
                </div>

                <button
                  type="button"
                  onClick={() => onPracticeWeakArea(w.subjectSlug, w.chapter)}
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-[#673ab7] text-white hover:bg-[#5e35b1] cursor-pointer shrink-0"
                >
                  <Play className="w-3.5 h-3.5" />
                  Practice Weak Area
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
