import React from 'react';
import { CheckCircle2, XCircle, BookOpen, History, Sparkles } from 'lucide-react';
import { AnswerRecord, LanguageMode, OptionId, Question } from '../types';
import { MathText } from '../utils/mathText';

interface QuestionCardProps {
  question: Question;
  indexNumber: number;
  languageMode: LanguageMode;
  answerRecord?: AnswerRecord;
  onSelectOption: (optionId: OptionId) => void;
}

export const QuestionCard: React.FC<QuestionCardProps> = ({
  question,
  indexNumber,
  languageMode,
  answerRecord,
  onSelectOption,
}) => {
  const isAnswered = Boolean(answerRecord);
  const showEn = languageMode === 'bilingual' || languageMode === 'en';
  const showTa = languageMode === 'bilingual' || languageMode === 'ta';

  return (
    <article
      data-testid={`question-card-${question.id}`}
      className="bg-white rounded-xl border border-slate-200/90 shadow-sm hover:shadow-md transition-shadow overflow-hidden"
    >
      {/* Top Meta Bar */}
      <div className="px-5 pt-4 pb-3 border-b border-slate-100 flex flex-wrap items-center justify-between gap-2 bg-slate-50/60">
        <div className="flex flex-wrap items-center gap-2">
          <span className="inline-flex items-center px-2.5 py-0.5 rounded-md text-xs font-semibold bg-indigo-100 text-indigo-800">
            #{indexNumber} · {question.id}
          </span>
          <span
            className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-medium ${
              question.source_type === 'Past Paper'
                ? 'bg-purple-100 text-purple-800'
                : 'bg-teal-100 text-teal-800'
            }`}
          >
            {question.source_type === 'Past Paper' ? (
              <History className="w-3 h-3" />
            ) : (
              <Sparkles className="w-3 h-3" />
            )}
            {question.source_type}
          </span>
          <span className="text-xs text-slate-600 font-medium bg-white border border-slate-200 px-2.5 py-0.5 rounded-full">
            {question.source_tag}
          </span>
        </div>

        <span className="text-xs font-medium text-slate-500">
          {question.chapter}
        </span>
      </div>

      {/* Question Prompt */}
      <div className="p-5 sm:p-6">
        <div className="space-y-2 mb-5">
          {showEn && (
            <h3 className="text-base sm:text-[17px] font-medium text-slate-900 leading-relaxed">
              <MathText text={question.question.en} />
            </h3>
          )}
          {showTa && (
            <p
              className={`tamil-text ${
                showEn
                  ? 'text-[15px] text-slate-700'
                  : 'text-base sm:text-[17px] font-medium text-slate-900'
              }`}
            >
              <MathText text={question.question.ta} />
            </p>
          )}
        </div>

        {/* Options List (Google Forms Radio Style) */}
        <div className="space-y-2.5" role="radiogroup" aria-label={`Options for ${question.id}`}>
          {question.options.map((opt) => {
            const isSelected = answerRecord?.selectedOption === opt.id;
            const isCorrectOpt = question.correct_option === opt.id;

            let cardStyle =
              'border-slate-200 bg-white hover:border-indigo-300 hover:bg-indigo-50/40 cursor-pointer';
            let radioStyle = 'border-slate-400 text-slate-600';
            let statusIcon: React.ReactNode = null;

            if (isAnswered) {
              if (isCorrectOpt) {
                cardStyle =
                  'border-2 border-[#16a34a] bg-green-50/90 cursor-default shadow-xs';
                radioStyle = 'border-[#16a34a] bg-[#16a34a] text-white';
                statusIcon = <CheckCircle2 className="w-5 h-5 text-[#16a34a] shrink-0" />;
              } else if (isSelected && !isCorrectOpt) {
                cardStyle =
                  'border-2 border-[#dc2626] bg-red-50/90 cursor-default shadow-xs';
                radioStyle = 'border-[#dc2626] bg-[#dc2626] text-white';
                statusIcon = <XCircle className="w-5 h-5 text-[#dc2626] shrink-0" />;
              } else {
                cardStyle = 'border-slate-200 bg-slate-50/50 opacity-65 cursor-default';
                radioStyle = 'border-slate-300 text-slate-400';
              }
            }

            return (
              <button
                key={opt.id}
                type="button"
                disabled={isAnswered}
                data-testid={`option-${question.id}-${opt.id}`}
                data-correct={isCorrectOpt ? 'true' : 'false'}
                onClick={() => onSelectOption(opt.id)}
                className={`w-full text-left flex items-start gap-3.5 px-4 py-3 rounded-lg border transition-all duration-150 ${cardStyle}`}
              >
                <span
                  className={`mt-0.5 w-6 h-6 rounded-full border-2 flex items-center justify-center text-xs font-bold shrink-0 ${radioStyle}`}
                >
                  {opt.id}
                </span>

                <div className="flex-1 min-w-0 space-y-0.5">
                  {showEn && (
                    <div className="text-sm sm:text-[15px] font-medium text-slate-800">
                      <MathText text={opt.en} />
                    </div>
                  )}
                  {showTa && (
                    <div
                      className={`tamil-text ${
                        showEn
                          ? 'text-[13.5px] text-slate-600'
                          : 'text-sm sm:text-[15px] font-medium text-slate-800'
                      }`}
                    >
                      <MathText text={opt.ta} />
                    </div>
                  )}
                </div>

                {statusIcon}
              </button>
            );
          })}
        </div>

        {/* Instant Definition / Explanation Box */}
        {isAnswered && (
          <div
            data-testid={`explanation-${question.id}`}
            className={`mt-5 rounded-xl p-4 border transition-all ${
              answerRecord?.isCorrect
                ? 'bg-emerald-50/70 border-emerald-200'
                : 'bg-amber-50/70 border-amber-200'
            }`}
          >
            <div className="flex items-center justify-between gap-2 mb-2">
              <div className="flex items-center gap-2">
                <BookOpen
                  className={`w-4 h-4 ${
                    answerRecord?.isCorrect ? 'text-emerald-700' : 'text-amber-700'
                  }`}
                />
                <span
                  className={`text-xs font-bold uppercase tracking-wider ${
                    answerRecord?.isCorrect ? 'text-emerald-800' : 'text-amber-800'
                  }`}
                >
                  {answerRecord?.isCorrect
                    ? 'Correct · Concept & Explanation'
                    : `Incorrect · Correct Answer: Option ${question.correct_option}`}
                </span>
              </div>
              <span className="text-[11px] font-medium text-slate-500 hidden sm:inline">
                Ref: {question.source_tag}
              </span>
            </div>

            <div className="space-y-1.5 text-sm text-slate-800 leading-relaxed">
              {showEn && (
                <p>
                  <MathText text={question.explanation.en} />
                </p>
              )}
              {showTa && (
                <p className="tamil-text text-slate-700">
                  <MathText text={question.explanation.ta} />
                </p>
              )}
            </div>
          </div>
        )}
      </div>
    </article>
  );
};
