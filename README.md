# P. Lakshmi Chaitra — Applied Mathematics & Machine Learning

A static portfolio for GitHub Pages. The homepage opens on the lunar sunrise. Scroll from the lunar scene into Research, Projects, Education, Skills, Experience, Training, Certifications and Contact. Each project card opens its case study. The header links to About, Videos and the combined résumé.

## Local preview

Run this command from the repository root.

```sh
python3 -m http.server 8770 --bind 127.0.0.1
```

Open [the homepage](http://127.0.0.1:8770/). Fun Vibe opens the original [flower playground](http://127.0.0.1:8770/playground/). Its Professional control returns to the lunar homepage.

## Edit and build

| Source | Role |
| --- | --- |
| `scripts/templates/home.html`, `lunar.css`, `lunar.js` | Homepage scene and layout |
| `assets/research/`, `assets/fonts/` | Lunar artwork, star field, planet mark and homepage typography |
| `research.css`, `ink.css`, `reading-sky.css` | Original project cards, diagrams, video grid and background |
| `scripts/templates/inner.html` | Shared page structure and links to the flower playground |
| `research.js` | Mobile menu and interactive parity checks |
| `scripts/build_profile.py`, `content/credentials.json`, `content/skills.json` | Education, work experience, training, credentials and skills |
| `scripts/build.py`, `content/engineering-projects.json` | Page generator, reviewed project descriptions, diagrams and videos |
| `Lakshmi_Chaitra_Resume.pdf` | Combined résumé with separate Research and Projects sections |
| `playground/index.html`, `app.js`, `content.js` | Original flower portfolio and its links to the current site |
| `scripts/check_site.py` | Route, metadata, asset, résumé, navigation and rebuild checks |

The build generates the scrolling homepage, the four indexes, twelve case studies and the sitemap. Edit the landing scene in `scripts/templates/home.html`. Both the homepage and indexes use the same content renderers.

```sh
python3 -B scripts/build.py
python3 -B scripts/check_site.py
node --check lunar.js
node --check research.js
```

The build and site tests use the Python standard library. The site runs directly from HTML, CSS, JavaScript and local assets. Navigation, study text and résumé access also work with JavaScript disabled. The homepage supports native scrolling and reduced motion. No WebGL context is required.

## Existing videos

Each case study has a self-hosted video overview, captions, a WebVTT track and a transcript. Visitors choose when to start playback. The existing library uses the previously approved Indian English Neerja Expressive narration. All media packages are in `assets/videos/`. Run `python3 -B scripts/video/check.py` with ffmpeg and ffprobe installed to validate them.

The original authoring workflow is in `scripts/video/`. The renderer uses Pillow, ffmpeg, ffprobe and a separate edge-tts environment selected by `PORTFOLIO_NEURAL_PYTHON`. Rendering sends narration from `scripts/video/storyboards.json` to an online speech service. Site builds and playback do not use that service.

## Deployment

The root directory and `.nojekyll` support static GitHub Pages hosting. Preview and validation commands stay local. Review changes on `portfolio-redesign` before publishing. The pre-redesign snapshot is available locally on `checkpoint/before-cinematic-portfolio` at `1a783cd`.
