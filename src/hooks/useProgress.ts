import { useState, useEffect, useCallback } from 'react';
import { AnswerRecord, OptionId, ProgressStore, Question, SubjectSlug } from '../types';

const STORAGE_KEY = 'tntet_paper2_progress_v1';

function getTodayDateString(): string {
  const now = new Date();
  const y = now.getFullYear();
  const m = String(now.getMonth() + 1).padStart(2, '0');
  const d = String(now.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}

function loadStore(): ProgressStore {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return { version: 1, answers: {}, studyDates: [] };
    const parsed = JSON.parse(raw);
    if (parsed && typeof parsed === 'object' && parsed.answers) {
      return {
        version: 1,
        answers: parsed.answers,
        studyDates: Array.isArray(parsed.studyDates) ? parsed.studyDates : [],
      };
    }
  } catch {
    // Ignore corrupted storage
  }
  return { version: 1, answers: {}, studyDates: [] };
}

export function computeStudyStreak(studyDates: string[]): number {
  if (!studyDates.length) return 0;
  const uniqueSorted = Array.from(new Set(studyDates)).sort().reverse();
  const today = getTodayDateString();
  const yesterdayDate = new Date();
  yesterdayDate.setDate(yesterdayDate.getDate() - 1);
  const yesterday = `${yesterdayDate.getFullYear()}-${String(
    yesterdayDate.getMonth() + 1
  ).padStart(2, '0')}-${String(yesterdayDate.getDate()).padStart(2, '0')}`;

  if (uniqueSorted[0] !== today && uniqueSorted[0] !== yesterday) {
    return 0;
  }

  let streak = 1;
  let current = new Date(uniqueSorted[0] + 'T00:00:00');
  for (let i = 1; i < uniqueSorted.length; i++) {
    const prev = new Date(current);
    prev.setDate(prev.getDate() - 1);
    const expected = `${prev.getFullYear()}-${String(prev.getMonth() + 1).padStart(
      2,
      '0'
    )}-${String(prev.getDate()).padStart(2, '0')}`;
    if (uniqueSorted[i] === expected) {
      streak++;
      current = prev;
    } else {
      break;
    }
  }
  return streak;
}

export function useProgress() {
  const [store, setStore] = useState<ProgressStore>(() => loadStore());

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(store));
    } catch {
      // Ignore storage quota errors
    }
  }, [store]);

  const recordAnswer = useCallback(
    (question: Question, subjectSlug: SubjectSlug, selectedOption: OptionId) => {
      setStore((prev) => {
        // Lock once answered
        if (prev.answers[question.id]) return prev;
        const today = getTodayDateString();
        const studyDates = prev.studyDates.includes(today)
          ? prev.studyDates
          : [...prev.studyDates, today];
        const record: AnswerRecord = {
          questionId: question.id,
          subjectSlug,
          selectedOption,
          correctOption: question.correct_option,
          isCorrect: selectedOption === question.correct_option,
          sourceType: question.source_type,
          sourceTag: question.source_tag,
          chapter: question.chapter,
          answeredAt: new Date().toISOString(),
        };
        return {
          ...prev,
          studyDates,
          answers: {
            ...prev.answers,
            [question.id]: record,
          },
        };
      });
    },
    []
  );

  const resetModule = useCallback((subjectSlug: SubjectSlug) => {
    setStore((prev) => {
      const nextAnswers: Record<string, AnswerRecord> = {};
      for (const [qid, rec] of Object.entries(prev.answers)) {
        if (rec.subjectSlug !== subjectSlug) {
          nextAnswers[qid] = rec;
        }
      }
      return { ...prev, answers: nextAnswers };
    });
  }, []);

  const clearIncorrectAnswers = useCallback((questionIds?: string[]) => {
    setStore((prev) => {
      const idSet = questionIds ? new Set(questionIds) : null;
      const nextAnswers: Record<string, AnswerRecord> = {};
      for (const [qid, rec] of Object.entries(prev.answers)) {
        if (!rec.isCorrect && (!idSet || idSet.has(qid))) {
          continue;
        }
        nextAnswers[qid] = rec;
      }
      return { ...prev, answers: nextAnswers };
    });
  }, []);

  const exportProgress = useCallback(() => {
    const blob = new Blob([JSON.stringify(store, null, 2)], {
      type: 'application/json',
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `tntet-paper2-progress-${getTodayDateString()}.json`;
    a.click();
    URL.revokeObjectURL(url);
  }, [store]);

  const importProgress = useCallback(async (file: File): Promise<{ ok: boolean; message: string }> => {
    try {
      const text = await file.text();
      const parsed = JSON.parse(text);
      if (!parsed || typeof parsed !== 'object' || !parsed.answers) {
        return { ok: false, message: 'Invalid backup file format.' };
      }
      setStore({
        version: 1,
        answers: parsed.answers,
        studyDates: Array.isArray(parsed.studyDates) ? parsed.studyDates : [],
      });
      return {
        ok: true,
        message: `Imported ${Object.keys(parsed.answers).length} answered questions.`,
      };
    } catch {
      return { ok: false, message: 'Failed to read JSON backup file.' };
    }
  }, []);

  return {
    store,
    answers: store.answers,
    studyStreak: computeStudyStreak(store.studyDates),
    recordAnswer,
    resetModule,
    clearIncorrectAnswers,
    exportProgress,
    importProgress,
  };
}
