export type SubjectSlug = 'psychology' | 'science' | 'maths' | 'tamil' | 'english';

export type OptionId = 'A' | 'B' | 'C' | 'D';

export type SourceType = 'Past Paper' | 'Anticipated';

export type LanguageMode = 'bilingual' | 'en' | 'ta';

export type SourceFilter = 'All' | 'Past Paper' | 'Anticipated';

export type StatusFilter = 'All' | 'Unanswered' | 'Incorrect Only';

export interface BilingualText {
  en: string;
  ta: string;
}

export interface QuestionOption {
  id: OptionId;
  en: string;
  ta: string;
}

export interface Question {
  id: string;
  subject: string;
  source_type: SourceType;
  source_tag: string;
  chapter: string;
  question: BilingualText;
  options: QuestionOption[];
  correct_option: OptionId;
  explanation: BilingualText;
}

export interface AnswerRecord {
  questionId: string;
  subjectSlug: SubjectSlug;
  selectedOption: OptionId;
  correctOption: OptionId;
  isCorrect: boolean;
  sourceType: SourceType;
  sourceTag: string;
  chapter: string;
  answeredAt: string; // ISO timestamp
}

export interface ProgressStore {
  version: 1;
  answers: Record<string, AnswerRecord>;
  studyDates: string[]; // YYYY-MM-DD unique sorted
}

export interface SubjectMeta {
  slug: SubjectSlug;
  label: string;
  tamilLabel: string;
  shortLabel: string;
  accentColor: string;
  badgeBg: string;
  badgeText: string;
  file: string;
}

export const SUBJECTS: SubjectMeta[] = [
  {
    slug: 'psychology',
    label: 'Psychology (CDP)',
    tamilLabel: 'குழந்தை மேம்பாடு & கற்பித்தல்',
    shortLabel: 'Psychology',
    accentColor: '#7c3aed',
    badgeBg: 'bg-violet-100',
    badgeText: 'text-violet-800',
    file: './data/psychology.json',
  },
  {
    slug: 'science',
    label: 'Science',
    tamilLabel: 'அறிவியல்',
    shortLabel: 'Science',
    accentColor: '#0284c7',
    badgeBg: 'bg-sky-100',
    badgeText: 'text-sky-800',
    file: './data/science.json',
  },
  {
    slug: 'maths',
    label: 'Mathematics',
    tamilLabel: 'கணிதம்',
    shortLabel: 'Maths',
    accentColor: '#4f46e5',
    badgeBg: 'bg-indigo-100',
    badgeText: 'text-indigo-800',
    file: './data/maths.json',
  },
  {
    slug: 'tamil',
    label: 'Tamil',
    tamilLabel: 'தமிழ்',
    shortLabel: 'Tamil',
    accentColor: '#d97706',
    badgeBg: 'bg-amber-100',
    badgeText: 'text-amber-800',
    file: './data/tamil.json',
  },
  {
    slug: 'english',
    label: 'English',
    tamilLabel: 'ஆங்கிலம்',
    shortLabel: 'English',
    accentColor: '#059669',
    badgeBg: 'bg-emerald-100',
    badgeText: 'text-emerald-800',
    file: './data/english.json',
  },
];
