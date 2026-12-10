# Decisions

## 2026-12-08: profile and brand refresh

- New palette "signal and ink" (#FFC21A yellow, #0E1B3D navy) replaces the lime #C8FF3D. The two colours come from the flagships: AbueloOS's navy and the gold of freevibe's watch.
- New mark: the letters "ht" in Atkinson Hyperlegible Next ExtraBold on yellow. The old four-point star read as a generic "AI sparkle" and the mark had to survive GitHub's 20 px circle crop.
- Typeface: Atkinson Hyperlegible Next everywhere, the same as AbueloOS (accessibility is the common thread).
- The hero is language-neutral apart from the tagline and is rendered in English and Spanish; all other copy is real text so it stays readable on phones.
- Flagship cards reuse each product's own social card (AbueloOS gained an English version in abueloos-video).
- The CLI tools (header-replay, llm-web-guard, ipp-doctor, cups-support-bundle) got new house icons in the palette; apps with their own icon keep it.
- Old lime assets moved to `assets/legacy/`; no other repo links to them.
- No star counts or third-party stat widgets: they go stale or time out through GitHub's image proxy.

## 2026-12-08: X account

- The profile links the new X account @htsecuritydev with a third button after YouTube, in both languages ("Follow on X" / "Seguir en X"). It uses the secondary ink style, like YouTube, so the portfolio stays the one yellow call to action.
- The X glyph is the official logo shape in white, added to `design/button.html` as `i=x`.
- 2026-12-10: AbueloOS v0.2.0 and freevibe 0.3.3 (owner: README and GitHub up to date with the new freevibe and AbueloOS). AbueloOS cards now show the new UI: the Spanish card is movil-abuelos' docs/banner.png (same layout as the old card, only the phones differ); the English card is that banner with the old English card's text block pasted in (the old cards differed only in x 71-707, y 279-511). AbueloOS links: the ad (1:11, README), the YouTube install tutorial 6awlkdtrnnU, the v0.2.0 release and the AI install guide. freevibe: `npx freevibe` (on npm since 0.3.2; latest 0.3.3), `npm install -g freevibe` to keep it, v0.3 promo links (jHlmtw5v3hw / 1zPMbdu6cRk), release link v0.3.3. The card images still show `npx github:htsecurity/freevibe`, which still works.
- 2026-12-10: freevibe cards re-rendered from freevibe-launch/social/card-{en,es}.html (mascot v2, verified pixel-identical to the published card first) with `npx freevibe` instead of `npx github:htsecurity/freevibe`, which fails without git on PATH (reported by the freevibe session); alt texts match.
