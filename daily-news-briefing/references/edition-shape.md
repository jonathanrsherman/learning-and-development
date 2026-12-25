# Shape of one edition

Each month has one data file on the page, `data/YYYY-MM.json`. It starts like this, newest edition first, and always ends with the closing entry `{"date": "end"}`:

```
{"month": "2027-01",
"editions": [
{ ...newest edition... },
{ ...older edition... },
{"date": "end"}
]}
```

One edition:

```json
{
 "date": "2026-12-25",
 "number": 2,
 "checked": "the morning of December 25, 2026",
 "quiet": "optional line, such as: Quiet today: Music Industry.",
 "cover": {
  "section": "world",
  "headline": "4 to 7 words",
  "deck": "1 or 2 sentences, 30 words at most",
  "lines": [{"section": "ai", "text": "5 to 9 words"}]
 },
 "sections": [
  {
   "key": "world",
   "lead": {
    "headline": "4 to 8 words",
    "deck": "one sentence of 15 to 28 words",
    "body": ["paragraph", "paragraph", "paragraph"],
    "pull": "one line of 8 to 16 words, our own words",
    "why": "one sentence on what it means for Jonathan",
    "sources": [{"name": "Outlet", "url": "https://..."}]
   },
   "briefs": [{"headline": "5 to 9 words", "text": "25 to 45 words", "sources": [{"name": "Outlet", "url": "https://..."}]}],
   "voices": [{"who": "Name", "where": "Publication, podcast or blog", "text": "20 to 40 words on what they argued", "url": "https://..."}]
  }
 ],
 "linkedin": [{"topic": "a short title", "angle": "1 or 2 sentences he could build on", "source": "https://..."}]
}
```

- `key` is one of: world, politics, economy, ai, marketing, media, music, sports. The page puts them in this order and gives each its name, color, drawing and page number.
- `cover.section` picks the drawing on the cover. `cover.lines` holds 4 lines from other sections.
- `body` is 3 paragraphs, 120 to 160 words in all. `briefs` holds 3 or 4. `voices` holds 0 to 2.
- The sports section also has `leagues`, always these seven in this order: `[{"league": "EPL", "status": "10 to 25 words", "url": "https://..."}]` for EPL, NBA, MLB, MLS, NHL, NFL, WTA.
- Text is plain: no markup, no straight or curly double quotes, no em or en dashes. Apostrophes are fine.
- Addresses start with https:// and carry nothing after a ? or #.
