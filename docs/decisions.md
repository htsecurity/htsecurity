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
