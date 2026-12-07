# Rules for maintaining this site

Carmo Meireles' writer website (separate from her UX portfolio at mariameireles11.github.io). Claude builds and maintains it; Carmo decides and reviews. Talk to her in European Portuguese.

## Never
- **Never publish an unpublished poem.** A poem on this public site (or anywhere in this public repo) counts as published and can no longer go to contests that require unpublished work. Only add poems to `_source/data/poems.yml` once they have appeared on Substack, Instagram, in a journal or in contest results. Her full archive, with each poem's status, lives privately in Notion.
- Never add a personal email, phone or address. `links.email` stays empty until she gives a writing email.
- Never mix in UX/product design work. Link to the portfolio only if she asks.

## Keep
- **Three languages in step.** Any change to a page in `content/pt/` is made in `content/en/` and `content/ja/` in the same commit.
- **Japanese:** drafted by Claude, not yet reviewed by a native speaker. Until it is, `templates/page.html` keeps `noindex` on Japanese pages and `site.yml` shows `review_note`. Remove both only when Carmo says the review is done.
- **English haiku versions** marked `en_draft: true` in `poems.yml` are Claude's drafts; ask Carmo to approve them and then remove the flag.
- **Signature:** "Carmo Meireles" everywhere; the book cover says "Carmo".
- **Season colours** follow her calendar: winter until 3 Feb, then spring, summer, autumn (values in `site.yml`).
- **Publications page:** the list lives on the About page. When `publications.yml` has 3 or more entries, propose a separate page.

## How to update
1. Edit `_source/` (data, content, templates) or `assets/css/site.css`.
2. Run `python3 _source/build.py` from the repository root (needs markdown, jinja2, pyyaml).
3. Check the pages that changed (screenshot pt, en, ja), then commit `_source/` and the built pages together and push to `main`.

Typical requests: "fiquei em 2.º no Irish" → add to `publications.yml`; "saiu a prova 04" → add the tasting to the three `tea.md` and its haiku to `poems.yml`; "muda a estação" → `site.yml` → `season`.
