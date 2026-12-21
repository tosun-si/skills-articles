---
name: blog-article-footer
description: Mazlum's standard "follow me" footer for blog articles (Medium, dev.to, cross-posts) with his social/media links. Trigger when writing, finishing, or cross-posting a blog article (article.md, article-devto.md, Medium/dev.to drafts), or when asked for the article footer / social links.
---

# Blog article footer

Every article ends with a short intro sentence followed by the list of media links.

## Template

```markdown
---

If you enjoyed this article, follow me for more content on AI agents, Google Cloud, Software, DevOps, Tech and data engineering:

- [LinkedIn](https://www.linkedin.com/in/mazlum-tosun-900b1812)
- [YouTube](https://bit.ly/gcp-learning-mazlum-gb)
- [Medium](https://medium.com/@mazlum.tosun)
- [dev.to](https://dev.to/mazlum_tosun)
- [X (Twitter)](https://x.com/MazlumTosun3)
```

## Rules

- **Links are fixed** — always use the exact URLs above, in this order. LinkedIn and
  YouTube come first: the reader is already on Medium or dev.to, which have their own
  follow button, so the links that take them elsewhere matter most.
- **Label X as `X (Twitter)`**, never a bare `X`: the one-character link was merged into
  the previous line when the list was pasted into the Medium editor.
- **The intro sentence is adaptable** — tailor the list of topics to the article's nature (e.g. drop "AI agents" for a pure Terraform article, add "Kotlin" for a JVM one). Keep the "If you enjoyed this article, follow me for more content on ...:" shape.
- On a **dev.to cross-post** of a Medium article:
  - Set `canonical_url` in the front matter to the Medium URL.
  - Add at the top: `> *This article was originally published on [Medium (...)](<medium-url>).*`
  - The footer stays the same (keep the dev.to link in the list).
