---
name: blog-article-writing
description: Mazlum's voice, structure and honesty rules for technical blog articles (Medium, dev.to) on AI agents, Google Cloud and open source - hook, disclosure, diagram, fair baseline, limits, call to action, title, subtitle and SEO. Trigger when drafting, restructuring, reviewing or polishing an article (article.md), choosing its title, or making it read less like AI-generated text.
---

# Blog article writing

An article has to read like a senior engineer talking to peers: direct, concrete, honest.
The reader must want to try what it shows.

## Voice

- **First person, short sentences, contractions** (`don't`, `it's`, `that's`). Say what you
  did and what you saw: "I ran the same prompt twice", "Honestly, not bad".
- **No em dashes (`—`) in the prose.** They are the first tell of AI-written text. Use a
  period, a colon or parentheses. Code and command output are copied as they are.
- **No filler or AI clichés**: *delve*, *in today's fast-paced world*, *game-changer*,
  *let's dive in*, *unlock*, *seamless*, *robust*, *leverage*, *in conclusion*.
- **Concrete over abstract**: numbers, file names, real command output, durations.
- **English** for the article. Keep in English the terms developers use (supply chain,
  pipeline), never a translated form.
- **No numbered lists for opinions or replies**: prose, or bullets for real lists.

## Structure

1. **Hook**: start from a pain the reader knows (the same review comments on every pull
   request), then the idea or experiment. End the intro with one short sentence that
   makes the reader continue ("The two codebases have very little in common.").
2. **Disclosure** right after the intro when the author maintains a tool the article uses:
   `> Disclosure: I am a co-author of pollen.`
3. **Architecture diagram** right after the disclosure, with an italic caption of one
   sentence per zone (see `blog-architecture-diagram`).
4. **Numbered sections** (`## 1. ...`), each answering one question.
5. **Proof**: real runs, real output, screenshots. Never invent output; replace private
   identifiers with placeholders (`<project-id>`, `<hash>`).
6. **What it does not do**: the limits, said plainly. It makes the rest credible.
7. **Takeaways**: 3 or 4 bullets, then a call to action the reader can try today
   ("take the review comment you write most often, turn it into a skill").
8. **Star request** for the open-source tool, one sentence before *Resources*:
   `If pollen solves a problem you have, a ⭐ on [GitHub](...) helps other teams find it.`
9. **Resources** (companion repo, tools, previous article), then the footer
   (`blog-article-footer`).

## Where the article lives

Every article lives in [tosun-si/tech-articles](https://github.com/tosun-si/tech-articles),
never in its companion repository, which keeps only the code:

```text
<slug>/
  article.md          Medium version, the source of truth
  article-devto.md    generated from it (blog-devto-crosspost)
  social/linkedin.md  the posts (blog-social-posts)
  images/             architecture.excalidraw + architecture.png
```

- **`<slug>`**: a short, descriptive kebab-case name (`knowledge-catalog-shared-glossary`),
  with no date. It is **never renamed**: dev.to reads the images from URLs that contain it.
- **The README index** gets a row per article, from the first draft: title, status
  (`draft`, then the Medium link), companion repository. The dates live there.
- **The companion repository's README** links to the article (`Article: ...`); its
  `AGENTS.md` / `CLAUDE.md` say where the article is.

## Honesty rules

- **Claim only what the runs show.** Turn absolute claims ("no agent guesses that") into
  what was observed ("the baseline run didn't").
- **Keep a fair baseline.** A strong baseline that still misses the point is harder to
  dispute than a weak one.
- **When the published code differs from the demo run**, say how it was produced (a
  second prompt, edits by hand) and why the numbers differ.
- **Attribute each result to its real cause.** Check the runs before crediting a tool
  with what came from the context (an interactive session, data access, a global config).
- **Check product claims** (supported agents, licence, versions) in the source before
  stating them; drop what was not tested.

## Title, subtitle and SEO

- **Title**: about 65 characters at most, with the term readers search for (*Agent
  Skills*, *Cloud Run*) and a hook. A recurring formula of the series can open it.
- **Medium subtitle**: the hook or the remaining keywords (tools, from where to where).
- **SEO title** ≤ 60 characters, **SEO description** ≤ 156 characters, both in Medium's
  story settings.
- **Tags**: 5 on Medium; 4 on dev.to (see `blog-devto-crosspost`).

## Length

Aim for 2,000 to 2,300 words (8 to 9 minutes). Over that, trim what repeats a table
(per-item paragraphs full of backticks) and keep the code that proves the point.

## Before publishing

- [ ] No em dash in the prose: `awk '/^```/{c=!c;next} !c && /—/' article.md` prints nothing.
- [ ] Numbers agree across sections (tests, coverage, durations, skill counts).
- [ ] Every image exists and every link resolves; the disclosure is there.
- [ ] Internal notes are gone (HTML comments, `[TBD]`, "we then wired…" without a subject).
- [ ] The dev.to version is regenerated from this file (`blog-devto-crosspost`).
