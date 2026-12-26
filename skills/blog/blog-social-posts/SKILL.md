---
name: blog-social-posts
description: How Mazlum promotes a published article - LinkedIn post, X thread, Show HN submission, short messages for community chats (Google Developer Experts and others) and the Advocu summary, with links in comments, timing and tone rules. Trigger when writing a LinkedIn post, an X/Twitter thread, a Hacker News submission, a community chat message or an Advocu activity for an article or an open-source tool.
---

# Promoting an article

Every post must sound like Mazlum, not like a press release: first person, concrete
results, no hype words (*excited to share*, *game-changer*, *revolutionize*), no em
dash. Write the posts in English unless the community is French-speaking.

Keep the posts next to the article, in `<slug>/social/linkedin.md` of `tosun-si/tech-articles`
(see `blog-article-writing`): the post, where its image comes from, the planned time and
the comments.

## Shared rules

- **Open with the result or the tension**, never with "New article!": "Same prompt.
  Same model. Two very different codebases."
- **Concrete numbers** from the article (tests, durations, skill counts).
- **External links are penalised** in the first post on LinkedIn and X: put them in a
  comment or a reply, and say where they are (`👇`).
- **Disclose** when the post promotes a tool the author maintains ("I co-author pollen").
- **One ask per comment**: the article link in the first one, the ⭐ request for the
  open-source tool in a second one.
- **Timing**: Tuesday to Thursday, around 8:30 Paris time for LinkedIn, 15:00 to 17:00
  for X and Hacker News. Avoid the end-of-year holidays: wait for early January.

## LinkedIn

- 150 to 250 words, short paragraphs, about 5 emojis used as section markers (🧪 🎯 📦 🚀).
- The architecture diagram as the image.
- Structure: hook → what was done → the contrast or the finding → why it matters → a
  call to action → "Full article in the first comment 👇" → 3 to 5 hashtags.
- Comparing with another tool or vendor: respectful and factual, say what it does well.
- Add the tool's co-author as a collaborator on the post rather than asking for a repost.

## X thread

- Each post under 280 characters. The first one ends with `🧵👇` and carries the image.
- The **link comes in the second post**, right under the first, so readers who open the
  post see it. Then the setup, the surprising finding, and a last post with the
  disclosure, the ⭐ link and 2 hashtags.
- Name the main tool in the first post.
- Mention official accounts (`@GoogleDevExpert`, `@GoogleCloudTech`) only in the last
  post, and only when the topic is theirs. Never tag well-known people who have no
  link with the topic: reply with substance under their own posts instead.

## Show HN (Hacker News)

- Form: **title** `Show HN: <Tool> – <what it does, factual>` (≤ 80 characters, no
  emoji, no adjective), **url** the GitHub repo (not the article), **text** the first
  comment.
- Text, plain (no Markdown; code indented by 2 spaces): who you are and why it exists,
  the problem, a minimal config example, 4 or 5 design choices with their reason, how to
  install, the licence, and an open question to the readers.
- Check every factual claim (licence, supported agents) in the repo before submitting.
- Never ask for votes, even from colleagues. Answer every comment, calmly and
  technically, for the first 3 hours.

## Community chats (Google Chat, Slack, Discord)

- 4 to 6 lines: a greeting, what was built in one sentence, the real topic in one or two,
  the link, an open question that invites replies ("especially if you already share
  skills in a team").
- **A community that already knows the tool**: refer to the earlier share ("Some time ago
  I shared pollen here. Here is a concrete use case") and skip the introduction.
- **A community that doesn't**: one sentence on what the tool does and why it is
  different, plus the disclosure.

## Advocu (GDE activity)

- **Title**: the article title. **Summary**: 4 or 5 sentences in plain English: the
  problem, what the article builds, which Google products it uses, what the reader
  learns, and the disclosure. **Tags**: the Google product areas (Google Cloud, AI).
