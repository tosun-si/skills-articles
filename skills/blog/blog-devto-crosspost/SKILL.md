---
name: blog-devto-crosspost
description: How to cross-post a Medium article to dev.to - article-devto.md generated from article.md, front matter (published, description, 4 tags, cover_image, canonical_url to Medium), the "originally published" line, and images served from raw.githubusercontent.com. Trigger when creating or updating article-devto.md, cross-posting to dev.to, or choosing dev.to tags.
---

# dev.to cross-post

The Medium article (`<slug>/article.md` in `tosun-si/tech-articles`, see
`blog-article-writing`) is the source. `<slug>/article-devto.md` is
**generated from it**, never edited on its own: the two bodies stay identical except for
the front matter, the first line and the image URLs.

## Front matter

```markdown
---
title: "<same title as on Medium>"
published: false
description: "<one or two sentences, ≤ 160 characters, no em dash>"
tags: ai, googlecloud, python, antigravity
cover_image: https://raw.githubusercontent.com/tosun-si/tech-articles/main/<slug>/images/architecture.png
canonical_url: https://medium.com/@mazlum.tosun/<medium-slug>
---

> *This article was originally published on [Medium](https://medium.com/@mazlum.tosun/<medium-slug>).*
```

- **`published: false`**: the article is published from the dev.to editor, after a preview.
- **`tags`**: 4 at most, lowercase, letters and digits only (no hyphen). Pick the ones
  people follow: `ai`, `googlecloud`, `python`, `devops`, `security`, plus the product the
  article is about (`antigravity`).
- **`canonical_url`** and the "originally published" line point to the Medium story.
  Until it is published, keep `<medium-slug>` and fill it right after.
- **`cover_image`**: the architecture diagram, so the card shows it.

## Images

dev.to does not read relative paths. Every `](images/x.png)` becomes
`](https://raw.githubusercontent.com/tosun-si/tech-articles/main/<slug>/images/x.png)`. The
repo must be public and the image pushed on `main`; check each URL answers 200:

```bash
curl -s -o /dev/null -w "%{http_code}\n" <raw-url>
```

## Generate the file

```python
raw = "https://raw.githubusercontent.com/tosun-si/tech-articles/main/<slug>/images/"
body = open("<slug>/article.md").read()
_, rest = body.split("\n", 1)                        # drop the "# Title" line
rest = rest.replace("](images/", f"]({raw}")
# also drop internal HTML comments such as <!-- Audience: ... -->
open("<slug>/article-devto.md", "w").write(front_matter + rest)
```

Regenerate after every change to `article.md`, then diff the bodies: only the image
URLs may differ.

## Footer

Same footer as on Medium, dev.to link included (`blog-article-footer`).
