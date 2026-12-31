# Ethan Soh — Portfolio

Personal portfolio website in Apple's product-page design language: pure black canvas, San Francisco type, flat rounded panels, one blue accent, alternating black/white bands. No gradients, no gimmicks.

**Live:** https://quantamshade0337.github.io

## Features

- **Apple design system** — `#f5f5f7`/`#86868b` grays, `#1d1d1f` panels, `#0071e3` blue, system San Francisco fonts (zero font downloads)
- **Restrained motion** — fade-up scroll reveals on Apple's easing curve, count-up stats, a typing macOS terminal, copy-email toast, Konami code easter egg
- **Live open-source section** — every original public repo pulled from the GitHub API at load, with an embedded snapshot fallback and language filters
- **All 10 certifications** — Apple, Google, Microsoft, and IMDA, with credential IDs
- **Accessible & responsive** — `prefers-reduced-motion` respected, semantic markup, mobile-first breakpoints

## Stack

HTML + CSS + vanilla JavaScript. No build step, no dependencies, no web fonts.

## Files

```
index.html      # markup
style.css       # design system + components
main.js         # interactions, repo/cert rendering
blog.html       # blog index
blog/           # one HTML file per post, images in blog/assets
blog.css        # blog index + post styles, and the print layout for PDFs
blog/pdf/       # a PDF of every post, made by tools/make_pdfs.py
DESIGN.md       # Apple design spec the site follows
index.old.html  # previous version (kept as reference)
```

## Develop

```bash
python3 dev_server.py
# open http://localhost:8000
```

The development server disables caching and serves `404.html` for missing routes.

Test helper: `?snap` disables entrance animations (for screenshots).

## Add a blog post

1. Copy a file in `blog/`, then change its title, description, topic, cover and text.
2. In `blog.html`, make it the `lead-post`, and move the old lead post below it into the list:

   ```html
   <ul class="post-list">
     <li>
       <a class="post-row" href="blog/my-post.html">
         <div><p class="post-meta">Topic</p><h2>Title</h2><p>One line about it.</p></div>
         <div class="cover"><img src="blog/assets/my-cover.webp" alt="" /></div>
       </a>
     </li>
   </ul>
   ```

   A post by a friend goes at the top of the "Research with friends" section instead. Copy one of the cards there, and leave the lead post alone.

3. Give its cover the same `view-transition-name` in both files, so the image carries over when you open it.
4. Point the post's Download PDF link at `pdf/my-post.pdf`, then run `python3 tools/make_pdfs.py`. Run it again whenever you edit a post, or its PDF will be out of date. It needs Google Chrome.

## Contact

- GitHub: [@quantamShade0337](https://github.com/quantamShade0337)
- LinkedIn: [Ethan Soh](https://www.linkedin.com/in/ethan-soh-9548863a9/)

---

© 2026 Ethan Soh. Built with focus and spite.
