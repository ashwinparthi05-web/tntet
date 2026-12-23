import React from 'react';
import katex from 'katex';

interface MathTextProps {
  text: string;
  className?: string;
}

/**
 * Renders text containing inline $...$ or display $$...$$ LaTeX math using KaTeX.
 * Falls back cleanly to raw text if a segment cannot be parsed.
 */
export const MathText: React.FC<MathTextProps> = ({ text, className }) => {
  if (!text || !text.includes('$')) {
    return <span className={className}>{text}</span>;
  }

  const parts: React.ReactNode[] = [];
  // Match $$...$$ first, then single $...$
  const regex = /(\$\$[\s\S]+?\$\$|\$[^$\n]+?\$)/g;
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  let keyIdx = 0;

  while ((match = regex.exec(text)) !== null) {
    if (match.index > lastIndex) {
      parts.push(
        <React.Fragment key={`t-${keyIdx++}`}>
          {text.slice(lastIndex, match.index)}
        </React.Fragment>
      );
    }

    const token = match[0];
    const isDisplay = token.startsWith('$$') && token.endsWith('$$');
    const expr = isDisplay ? token.slice(2, -2).trim() : token.slice(1, -1).trim();

    try {
      const html = katex.renderToString(expr, {
        displayMode: isDisplay,
        throwOnError: false,
        strict: false,
      });
      parts.push(
        <span
          key={`m-${keyIdx++}`}
          className={isDisplay ? 'block my-2 overflow-x-auto' : 'inline-block align-baseline'}
          dangerouslySetInnerHTML={{ __html: html }}
        />
      );
    } catch {
      parts.push(<React.Fragment key={`f-${keyIdx++}`}>{token}</React.Fragment>);
    }

    lastIndex = regex.lastIndex;
  }

  if (lastIndex < text.length) {
    parts.push(
      <React.Fragment key={`e-${keyIdx++}`}>{text.slice(lastIndex)}</React.Fragment>
    );
  }

  return <span className={className}>{parts}</span>;
};
