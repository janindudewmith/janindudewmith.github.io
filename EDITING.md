# Portfolio editing guide

Run `python tools/build.py` from the repository root after editing the sources. Use `python -m http.server 8000` to preview the generated pages. Commit the edited sources and rebuilt routes together. GitHub Pages serves the resulting HTML directly.

| Update | Source |
| --- | --- |
| Biography, interests and news | `content/about.html` |
| Shared profile, contact links and page head | `content/layout.html` |
| Navigation, routes and descriptions | `tools/build.py` |
| Publications | `content/publications.html`, one numbered article per paper |
| Project titles, dates, disciplines and repository URLs | `content/projects.json` |
| Project descriptions and captions | `content/projects/<slug>.html`. The introduction before the first secondary heading also appears in the catalogue. |
| Project visuals | `images/projects/`. Add approved originals with descriptive alt text and captions. |
| Experience, achievements, credentials and activities | Corresponding HTML fragment in `content/` |
| CV page and PDF | `content/cv.html` and `files/Janindu_Dewmith_CV.pdf`. Check personal and referee details before replacing the public PDF. |
| Typography, theme colours and layout | `style.css` |
| Theme selection, mobile menu and filters | `assets/theme.js` and `assets/site.js` |

The root-level legacy HTML routes preserve existing bookmarks. Figures are optimized copies from the public ZT-XGuard, campus-network-automation and wifi-bluetooth-pen-tool project repositories. The campus figure is the Packet Tracer logical design.
