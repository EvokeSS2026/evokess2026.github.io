# Evoke Strategic Solutions: house style for publications

## Voice
- Independent, evidence-first, written for executives and governance leads who must act.
- US English spelling and punctuation throughout (organization, program, prioritize, defense, center, analyze, judgment, artifact, modeling). Dates as "December 9, 2026". Run `python3 _src/us_english.py <file>` on every new article file as a final check.
- Even-handed on contested political questions: describe what each side argues, state facts plainly, and draw out what the development means for organizations. Do not take partisan positions.
- Byline is "Evoke Strategic Solutions Research". Never invent named authors, quotes, statistics, clients, testimonials or credentials.

## Structure of every article
- `title`: a clear claim or question; a colon subtitle is fine.
- `dek`: two sentences on what happened and why it matters.
- `takeaways`: four or five full-sentence bullets.
- `body`: HTML. Open with the stakes, then `<h2>` sections that state their point, then practical steps (an ordered list) for leaders. 650 to 850 words. Keep it tight: short sections, no repetition, and a practical steps list of 4 to 6 items.
- Use `<table class="stack">` for comparisons and `<div class="tiers">` (or `tiers three` / `tiers four`) for short labeled blocks.
- Link to earlier Evoke articles where relevant, using relative links like `<a href="governing-ai-agents.html">`. Never link to an article dated after the new one.
- `refs`: four to seven sources, primary sources first (statutes, regulators, standards bodies, government research), then reputable law firm or expert analysis. Every factual claim must be supported by a source you actually opened in this run.
- `topic`: one of: NIST & standards, Agentic AI, Security, Regulation, Evaluation, Engineering, Strategy, Privacy.

## Accuracy rules
- Verify every date, number, name and legal requirement against a primary or reputable source opened during the run. If something cannot be verified, leave it out.
- No content that post-dates the article's date.
- Paraphrase; never copy sentences from sources. Quotes only when wording matters, under 15 words, at most one per source.

## Files
- Add each new article as its own file: `_src/articles_YYYYMMDD.py` containing `ARTICLES_YYYYMMDD = [ {...} ]`, with keys slug, title, dek, date (YYYY-MM-DD), topic, takeaways, body, refs.
- Build into the repository root with `python3 _src/build.py "$PWD"` from the repository root. The build updates the home page, publications page, footers and the RSS feed automatically.

## Punctuation
- Never use em dashes (—) or en dashes (–). Use commas, parentheses, colons or separate sentences instead, and write number ranges with "to" (for example, "Days 1 to 30").
