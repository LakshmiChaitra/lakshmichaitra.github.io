# P. Lakshmi Chaitra — research portfolio

Original, research-first static portfolio for AI/ML internship applications. Selected Ink homepage with a navy, centred introduction and a larger name, warm paper case studies, humanist sans typography, project-specific technical diagrams and an interactive parity-check study inside the Quantum case study. No framework, package install, analytics, hosted backend or runtime build dependency.

## Preview

From this repository:

```sh
python3 -m http.server 8770 --bind 127.0.0.1
```

Open [the homepage](http://127.0.0.1:8770/). The research portfolio is the default. The original Fun vibe is at `/playground/`, with its basic information, flowers, original styles, scripts and assets. Header controls switch between the two presentations. Opening the root always shows Professional; stale legacy preferences cannot open the retired professional design.

## Edit and validate

Project content and page templates live in `scripts/build.py`. It generates the homepage and eight independent case-study pages. Edit that source, then regenerate:

```sh
python3 scripts/build.py
python3 scripts/check_site.py
node --check research.js
```

The output is checked in: hosting needs no Python or Node. The site checker validates route/file/fragment resolution, unique IDs, semantic landmarks, metadata, resume integrity, local runtime dependencies and deterministic generation. JavaScript only enhances mobile navigation and the parity experiment; case studies and core navigation are static HTML.

## Files changed by the redesign

| File | Purpose |
| --- | --- |
| `index.html` | Research homepage; generated |
| `ink.css` | Selected option 3 homepage and expanded skills styling |
| `content/skills.json` | Eight groups of skills, with basics/exposure labelled |
| `research.css` | Original responsive design and print/reduced-motion rules |
| `research.js` | Accessible menu and real XOR parity-check experiment |
| `projects/*/index.html` | Eight static case studies; generated |
| `assets/research/favicon.svg` | New letter mark |
| `assets/research/social.png` | Original 1200 × 630 social card |
| `playground/index.html` | Original Fun presentation, with a Professional switch and shared legacy assets |
| `Lakshmi_Chaitra_Resume.pdf` | Latest supplied AI/ML intern resume, 30 November 2026; unchanged contents |
| `scripts/build.py` | Content, diagrams and static page generator |
| `scripts/check_site.py` | Hosting/content contract checks |
| `CONTENT_CHECKLIST.md` | Missing research evidence and resume discrepancies |
| `REDESIGN_REVIEW.md` | Design, evidence sources and validation record |
| `sitemap.xml` | Research pages for crawlers |

Legacy styles/scripts/assets and `.nojekyll` remain available. Their settings affect only the playful page. The research homepage does not load the legacy animations or external fonts.

## Publish after approval

Development is on `portfolio-redesign`. Local build and preview commands never publish; pushing the approved result to `main` triggers the existing GitHub Pages deployment.

1. Review the preview and `CONTENT_CHECKLIST.md`, especially the resume discrepancies.
2. Commit the reviewed changes on `portfolio-redesign` and push that branch.
3. Open a pull request against the repository's production branch and review its full diff.
4. Merge only after approval. Keep the existing GitHub Pages source set to the repository root; `.nojekyll` and directory-based `index.html` routes preserve static hosting.
5. Verify the root, a directly opened project URL, `/playground/` and the resume download on the published domain.

Do not switch Pages to the preview branch as a substitute for review. No DNS, Pages, production-branch or deployment settings have been changed.

## Professional background and project videos

The Background navigation opens About & education, Experience, Training and Certifications. `content/credentials.json` retains six experience entries, three training programmes and eight certifications/learning activities. The supplied challenge and job-simulation names are not promoted to professional certifications.

Every project has access to a self-hosted narrated overview, burned-in English captions, an optional WebVTT caption track and an expandable text transcript. The synthetic narration is a neutral system voice, not a clone of the portfolio owner. Screens from existing project assets and labelled schematic diagrams explain the work; plans and limitations remain explicit. Videos do not autoplay and use `preload="none"`.

Review narration in `scripts/video/storyboards.json`. To rebuild locally, install Pillow and ffmpeg/ffprobe, install edge-tts in an isolated Python environment, set `PORTFOLIO_NEURAL_PYTHON` to that environment’s Python executable, then run `python3 scripts/video/render.py`. The website itself needs none of these authoring tools. Run `python3 scripts/video/check.py` to verify all twelve media packages. Generated MP4s, posters, captions and transcripts live under `assets/videos/`.

Fun-mode project ordering keeps StackSpace last. Client Websites includes Fashion Queen Collections and Anusha Art Academy; the academy currently links its confirmed GitHub source because no production URL was supplied.

The `/videos/` library lists all twelve project explainers. Engineering and client projects use concise overview pages; research projects retain their case studies. Fun project flowers also link to the relevant video, with separate explainers for Fashion Queen Collections and Anusha Art Academy. All twelve videos use the user-approved Indian-English Neerja Expressive neural voice, at a rate of -4%.

The authoring renderer sends reviewed public narration text to the online speech service. Audio/video files are then self-hosted: visitors do not contact a speech service to watch. The library at `/videos/` contains 12 explainers, with 8 research/applied case-study pages and 4 concise engineering/client overview pages. Fun flowers and the homepage also link to the relevant videos.
