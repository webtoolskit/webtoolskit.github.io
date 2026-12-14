## Accessibility Audit: WebToolsKit Black & Gold redesign
**Standard:** WCAG 2.1 AA | **Date:** 14 December 2026 | **Skill:** design:accessibility-review

### Summary
Automated scan: axe-core (wcag2a, wcag2aa, wcag21aa, best-practice) on all 66 pages at 1440 px and 390 px, plus a custom contrast and overflow sweep and Lighthouse.
**Issues found:** 14 | **Critical:** 5 | **Serious:** 6 | **Moderate/minor:** 3 — **all fixed; re-scan shows 0 violations.**

### Findings (all fixed)
| # | Issue | WCAG | Severity | Fix |
|---|---|---|---|---|
| 1 | Contact form labels not tied to inputs; subject select unnamed | 1.3.1, 3.3.2, 4.1.2 | 🔴 Critical | `for`/`id` on every field, autocomplete hints |
| 2 | Wedding budget sliders unnamed | 4.1.2 | 🔴 Critical | `aria-label` per category |
| 3 | CGPA semester inputs unnamed | 3.3.2 | 🔴 Critical | `aria-label="Semester name"` |
| 4 | Study planner priority select unnamed | 4.1.2 | 🔴 Critical | `aria-label` |
| 5 | Unit converter from/to selects unnamed | 4.1.2 | 🔴 Critical | `aria-label` |
| 6 | Wide tables and charts on phones not reachable by keyboard | 2.1.1 | 🟡 Serious | Scrollable regions get `tabindex="0"` and a unique label |
| 7 | Guides nested a second `<main>` | 1.3.1 | 🟡 Moderate | Inner `<main>` became `<article>` |
| 8 | Hubs, 404, contact skipped from h1 to h3 | 1.3.1 | 🟢 Moderate | Visually hidden h2 section headings |
| 9 | Empty table header cell | 1.3.1 | 🟢 Minor | Replaced with `<td>` |

### Color Contrast Check
| Element | Foreground | Background | Ratio | Required | Pass? |
|---|---|---|---|---|---|
| Body text | #FFFFFF | #14213D | 15.97:1 | 4.5:1 | ✅ |
| Secondary text | #E5E5E5 | #14213D | 12.68:1 | 4.5:1 | ✅ |
| Muted text | #9AA4B8 | #0C1527 | 7.27:1 | 4.5:1 | ✅ |
| Gold accents/links | #FCA311 | #060A14 | 9.79:1 | 4.5:1 | ✅ |
| Primary button text | #000000 | #FCA311 | 10.39:1 | 4.5:1 | ✅ |
| Chart series (4) | palette | #0C1527 | ≥ 3:1 | 3:1 | ✅ (dataviz validator) |

### Keyboard
Skip link, header nav, search (Ctrl K / ⌘K, Esc closes), menu button with `aria-expanded`, all cards and buttons reachable; gold 2 px focus ring on nav, search, footer links.

### Motion
Hero animation uses transform/opacity only, pauses off screen and stops under `prefers-reduced-motion`.

### Still worth doing by hand
Screen reader pass with NVDA or VoiceOver on two or three calculators; 200% zoom check on the widest tool pages.
