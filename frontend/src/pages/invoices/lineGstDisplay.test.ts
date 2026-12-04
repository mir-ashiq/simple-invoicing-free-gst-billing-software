import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';

/* The composer is not rendered in tests (no DOM), so the wiring of #1372 is
   checked in its source and its stylesheet, as composerLineDiscount.test.ts
   does for the flat line discount. */
const view = readFileSync(new URL('./InvoicesPageView.tsx', import.meta.url), 'utf8');
const styles = readFileSync(new URL('../../styles.css', import.meta.url), 'utf8');

describe('the line GST text (#1372)', () => {
  it('is said only once an item is picked, whatever is typed', () => {
    expect(view).toMatch(/\{selectedProduct \? \(\s*\n\s*<span className="line-item__gst">\{lineGstLabel\(gstRate\)\}<\/span>\s*\n\s*\) : null\}/);
    expect(view).toContain('const gstRate = selectedProduct?.gst_rate || 0;');
  });

  it('states the whole rate, label and figure from lineGstLabel', () => {
    expect(view).not.toMatch(/<span className="line-item__label">GST<\/span>/);
  });

  it('is plain text, not a control', () => {
    const span = view.match(/<span className="line-item__gst">\{lineGstLabel\(gstRate\)\}<\/span>/);
    expect(span).not.toBeNull();
    expect(view).not.toMatch(/line-item__gst[\s\S]{0,80}tabIndex/);
    expect(view).not.toMatch(/line-item__gst[\s\S]{0,80}onClick/);
  });

  it('is one muted line at both sizes, with no bold column label above it', () => {
    expect(styles).toMatch(/\.composer-line \.line-item__gst \{[^}]*color: var\(--muted\);[^}]*font-size: 0\.875rem;[^}]*font-weight: 400;[^}]*\}/);
    expect(styles).toMatch(/\.composer-line \.line-item__gst \{[^}]*display: flex;[^}]*min-height: 38px;[^}]*\}/);
    expect(styles).not.toMatch(/\.composer-line \.line-item__gst > \.line-item__label \{[^}]*font-weight: 700/);
  });
});
