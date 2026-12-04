/**
 * A typed list marker off the start of a saved term (#1320).
 *
 * Terms are serial-numbered by the app, and owners type their own marker the
 * way they write it on paper ("1. Goods once sold…"), so a bill used to print
 * "1. 1. Goods once sold…". The marker is one of: 1-3 digits, a Devanagari
 * digit or a roman numeral, with "." or ")" and optional brackets, or a single
 * "-", "•", "*" or "–" — and it counts only when a space or tab follows it, so
 * "1.5 kg free" or "-5% off" stays as typed. The same rule lives in
 * backend/src/services/pdf_templates/builders.py (terms_lines).
 */
const TERMS_MARKER = /^(?:\(?(?:[0-9]{1,3}|[\u0966-\u096f]{1,3}|[ivxlcdm]{1,4})[.)]\)?|[-\u2022*\u2013])[ \t]/;

export function stripTermMarker(content: string): string {
  const match = TERMS_MARKER.exec(content);
  return match ? content.slice(match[0].length).trim() : content;
}
