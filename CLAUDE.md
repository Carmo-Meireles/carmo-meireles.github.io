# Rules for maintaining this site

Carmo Meireles' writer website (separate from her UX portfolio at mariameireles11.github.io). Claude builds and maintains it; Carmo decides and reviews. Talk to her in European Portuguese.

## Never
- **Never publish an unpublished poem.** Only the haiku from her tea tastings are public (Dec 2026); the Instagram ones were never posted. A poem on this public site (or anywhere in this public repo) counts as published and can no longer go to contests that require unpublished work. Only add poems to `_source/data/poems.yml` once they have appeared on Substack, Instagram, in a journal or in contest results. Her full archive, with each poem's status, lives privately in Notion.
- Never add a personal email, phone or address. `links.email` stays empty until she gives a writing email.
- Never mix in UX/product design work. Link to the portfolio only if she asks.

## Keep
- **Two languages in step.** Any change to a page in `content/pt/` is made in `content/en/` in the same commit.
- **Japanese:** Carmo removed it for now and will add it herself later. Don't add it back unless she asks. Claude's earlier draft (pages, menus, bios) is in commit 99b1358 if she wants a starting point; any Japanese text needs a native speaker's review before it goes live.
- **English haiku versions** marked `en_draft: true` in `poems.yml` are Claude's drafts; ask Carmo to approve them and then remove the flag.
- **Signature:** "Carmo Meireles" everywhere; the book cover says "Carmo".
- **Season colours** follow her calendar: winter until 3 Feb, then spring, summer, autumn (values in `site.yml`).
- **Publications page:** the list lives on the About page. When `publications.yml` has 3 or more entries, propose a separate page.

## How to update
The GitHub Action (`.github/workflows/pages.yml`) builds and deploys on every push to `main`, every morning (to pick up new Substack letters from the RSS feed) and by hand. Pages source must be set to GitHub Actions.

1. Edit `_source/` (data, content, templates) or `assets/css/site.css`.
2. Run `python3 _source/build.py` from the repository root (needs markdown, jinja2, pyyaml).
3. Check the pages that changed (screenshot pt and en), then commit `_source/` and the built pages together and push to `main`.

Typical requests: "fiquei em 2.º no Irish" → add to `publications.yml`; "saiu a prova 05" → import the letter (it appears under Cartas › Chá) and add its haiku to `poems.yml`; "muda a estação" → `site.yml` → `season`. Images Carmo sends: portrait → `images/portrait.jpg`; tea haiga or drawings → `images/haiga/<poem id>.jpg`.

**Letters:** every Substack letter becomes a site page in PT (`/pt/cartas/<slug>/`) and EN (`/en/letters/<slug>/`, the part after an "In English" heading, if there is one), grouped like the Substack sections (Escrita, Leitura, Chá, O livro; see `sections.yml`), shown as filters on the Cartas/Letters page. Menu (option A, 7 Dec 2026): Livros · Cartas · Haiku · Sobre; old addresses (escrita, leitura, cha, livro) redirect. Substack answers 403 to GitHub's servers, so the letters live in `_source/data/letters.json`, imported from Carmo's Substack through her built-in browser (`/api/v1/archive` + `/api/v1/posts/<slug>`, cleaned of sign-up boxes, images kept as Substack CDN links). When she says a new letter is out, refresh that file the same way and add its English translation to `_source/data/letters_en.json` (title, subtitle, html; English pages say it was translated with AI help). The build still tries the feed and adds anything newer. Instagram posts are shown only from `_source/data/instagram.yml` (image + link, added by hand).

The Substack feed can't be reached from Claude's workspace; local builds use the saved copy in `_source/data/substack.json` (created by the Action's build) or show no letters. Don't write that file by hand.

Later, when Carmo asks (not before): add a link from the UX portfolio's Writing page (mariameireles11/mariameireles11.github.io) to this site.
