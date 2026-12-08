# Portfolio redesign review — 3 December 2026

## Design and scope

An original research notebook identity: warm paper, deep green ink, restrained copper, a compact letter mark, humanist system sans typography and monospaced experiment annotations. No external fonts, decorative raster hero, particle effects or runtime libraries on the research pages.

Bhumi's portfolio was inspected only for storytelling: problem, process, evidence and reflection. Its layout, typefaces, palette, navigation shape, imagery and animation system have not been reproduced.

The default homepage answers who the student is, what questions they investigate and where the evidence is. HUPP-LID and Quantum Decoder lead. UPI and PersonaLearn are applied work, with an explicit verification boundary for the internship direction. SecondGuess is an ongoing plan. DocChat and Seamless Minds have case studies. StackSpace, client websites and Midnight Castle remain under additional work. The original Fun view keeps its simpler information and flower interactions. Header switches connect it to the default Professional view. The Professional homepage is a plain typographic introduction, with no single-project feature beside it.

Implemented case studies include the question, methodology/rationale, data assumptions, a mathematical explanation, technical diagrams, evaluation, findings, limitations, attribution, next steps and available source links. Research plans use a shorter structure and omit result sections; they do not impersonate completed experiments. No dead manuscript links or fictional paper titles are introduced. Unknown personal roles go in the completion checklist.

The parity study, now inside the Quantum case study, calculates adjacent XOR checks. It exposes the important ambiguity between an error pattern and its complement rather than implying that a zero syndrome proves no error.

## Evidence used

Public records reviewed on 3 December 2026:

- [Existing portfolio source](https://github.com/LakshmiChaitra/lakshmichaitra.github.io), especially `content.js` for profile, contact, project links, training and prior descriptions.
- [Public profile README](https://github.com/LakshmiChaitra/LakshmiChaitra) for third-year status, current project scope and public links.
- [Quantum README](https://github.com/LakshmiChaitra/quantum-error-correction) and [d3 model artifact](https://github.com/LakshmiChaitra/quantum-error-correction/blob/main/models/d3.json): scope, architecture, noise model, training settings and documented exhaustive checks. The serialized decisions were independently cross-checked against minimum weight for all 84 syndromes (4 + 16 + 64). This portfolio has not retrained the decoder.
- [PersonaLearn methodology](https://github.com/LakshmiChaitra/persona-learn) and [model artifact](https://github.com/LakshmiChaitra/persona-learn/blob/main/models/model.json): exact counts, held-out metrics, baseline, split and team credit. Accuracy, balanced accuracy, majority baseline and test count were independently reconciled with the published confusion matrix. This portfolio has not repeated training.
- [DoChat README](https://github.com/LakshmiChaitra/dochat) and [separate RAG API](https://github.com/LakshmiChaitra/rag-api): live retrieval versus separate generative prototype. The API was not executed during the audit.
- [Seamless Minds README](https://github.com/LakshmiChaitra/transcription-): local upload capabilities and disabled service-dependent tools. No benchmark score from its synthetic smoke test is promoted as general accuracy.
- Latest supplied AI/ML intern resume (30 November 2026): identity, academic details, internship dates and contact. PDF rendered and inspected; stable download contents match the supplied file.
- Owner's current brief: UPI project direction and SecondGuess research plan, clearly distinguished from verified public implementation.

The PersonaLearn accuracy chart is rounded from the recorded artifact: 68.0920% versus 59.2142% on the same 9,214 test records. Other recorded values are AUC 0.727884, balanced accuracy 0.658772 and Brier 0.204556.

Quantum table values are explicitly calculated from the binomial tail at p=0.10: 0.028000 (d=3), 0.008560 (d=5), 0.002728 (d=7). BiLSTM syndrome agreement is attributed to the repository; no superiority or fresh experiment is claimed.

## Claims removed or narrowed in the new research pages

- No surface-code implementation, general quantum advantage or neural advantage over an optimal baseline.
- No HUPP-LID benchmark score, annotation ceiling or winning-model assertion without artifacts.
- No real-time UPI integration, live financial transaction access, measured fraud-prevention benefit or confidential internship detail.
- No completed SecondGuess experiments, novelty claim, publication or invented results.
- No PersonaLearn learning-outcome improvement, real-time student monitoring or implemented collaborative filtering.
- No claim that the live DoChat browser app generates answers, computes embeddings or runs FAISS.
- No functioning video-link analysis, arbitrary-language translation, generated MP3 or visual explanations in the static speech app.
- No AWS professional certification inferred from an AI Practitioner learning challenge.
- No sole-author attribution for a documented team project.

Legacy content is retained in the playful archive; that archive is not a new evidence-reviewed research case-study collection. The resume discrepancies are documented separately instead of silently rewriting the supplied PDF.

## Validation

- Static generator runs successfully and produces one homepage plus seven independent project routes.
- Six automated contract checks pass: files/routes/fragments, unique IDs and semantic metadata, deterministic generation, resume checksum, no remote runtime dependencies, and expected case routes/Pages marker.
- JavaScript syntax check passes with `node --check research.js`.
- Browser checks: desktop (1280px) and phone (390px); home/menu/section/case navigation; menu Escape dismissal; single-bit syndrome; all-five-bit zero syndrome; reset; visible model metrics; no horizontal overflow at the checked phone width. Browser console errors/warnings were empty on the homepage.
- Existing `.nojekyll` preserved. New routes use directory `index.html` files, so GitHub Pages does not need SPA rewrites.
- External link checks found an unconfigured academy Pages URL; that link was replaced with the confirmed source repository. LinkedIn rejects automated HEAD requests (405); the existing supplied profile URL is preserved. Canonical URLs for the new portfolio routes are expected to return 404 on production until approved publication.
- No framework lint/build command existed. The lightweight generator, static checks and JS syntax check are the applicable validation commands.

- Direct HTTP checks passed for 13 routes/assets, including all seven project URLs, the archive, CSS/JS, social image and PDF. The served PDF SHA-256 matches the supplied source.
- Browser download-event automation stalled and reset its session; a completed browser save could not be confirmed. HTTP delivery and file integrity were verified independently.
- The last mobile-navigation change adds a no-JavaScript fallback; it was statically checked after browser checks. The archive was checked for HTTP availability, not re-audited as a redesigned application.

## Publishing

The owner authorised publication after requesting a plain Professional homepage and restoration of the original Fun switch. Publish the reviewed branch to the existing `main` Pages source; no Pages settings need to change. Deployment status is verified after push.

## Final mode refinement

- Professional is always the root/default; its homepage is a plain typographic introduction. The parity interaction lives in the Quantum case study.
- Header switches open the original Fun view and return to the new Professional view. Fun keeps the prior basic project summaries, flowers and sparkles; detailed case-study content is not copied into it.
- Removed the archive base URL so Fun anchors remain within Fun. Prefixes keep its shared scripts, styles, images and resume accessible.
- Verified both switches, Fun section navigation and five-petal project opening on desktop and phone. Professional has no horizontal overflow at 390px and 320px; Fun flower view has no horizontal overflow at 390px. Professional console had no errors or warnings.
- Owner explicitly authorised push and deployment after this refinement.

## Selected Ink homepage — 4 December 2026

The owner selected demo 3 and requested a slightly larger name. The root now uses the navy, centred Ink introduction. Name size is 32px on desktop and 26px on phone (previous demo: 21px/19px). All eight broader skills groups are included from the existing portfolio inventory, with Docker basics and AWS/Azure exposure retained as qualifiers. The abbreviated toolkit was removed from About to avoid duplication. Case studies and the original Fun view remain available.

Static checks pass. Browser DOM checks confirmed eight groups and no horizontal overflow at 1280px or 390px. Browser automation became unstable during an additional menu interaction, so that interaction was not counted as a new passing check; the menu script and Fun interactions are unchanged from the previously tested version.

## Background, videos and Fun updates — 8 December 2026

Professional now has dedicated Experience, Training and Certifications sections reached through a native Background disclosure. Existing records are retained in `content/credentials.json`: 3 experience entries, 3 training programmes and 8 certifications/learning activities. Education remains in About. The credential types are kept explicit, including AWS challenge and simulation qualifiers.

Eight project-overview videos were authored from reviewed storyboards with a neutral synthetic English narrator, existing project preview assets and labelled schematic diagrams. Each MP4 includes burned-in captions, a WebVTT sidecar, poster and text transcript. They are approximately 57–68 seconds each, 1280×720 H.264/AAC; all MP4s together are about 6.1 MB. No fake screen recording, face, personal voice clone, benchmark or publication is introduced. Research plans remain plans; team contributions remain credited.

Validation: all eight videos decode in ffmpeg and have audio/video streams, captions, posters and transcripts. RetainCart browser playback loaded with no media error, a duration of 62.53 seconds and readyState 4; it was then paused. Professional background navigation and certification counts were checked on desktop, and the Training navigation was checked at 390px with no horizontal overflow. Fun renders StackSpace last and the Client Websites flower exposes Anusha Art Academy’s confirmed public source link. No production academy URL was provided, so no unverified hosted URL was invented.

## Experience correction — 8 December 2026

Added the owner-supplied WebRocket.biz AI internship (December 2026–present, on-site), Seaweedz Energy application developer internship (July–October 2026, hybrid), and freelance web development internship. No missing freelance dates or unspecified duties were invented. Retained IBM SkillsBuild/CSRBOX/AICTE AI Strategy & Business Intelligence and VaultofCodes. Clarified that the AI internship at Infosys is the Infosys Springboard virtual internship, October–December 2026, remote. The same six entries are represented in Professional and Fun.


## Approved narration and section order — 8 December 2026

Replaced all project narration with the owner-approved synthetic Indian-English Neerja Expressive voice at -4% rate. All twelve projects now have MP4s, posters, captions and transcripts, including StackSpace, Midnight Castle, Fashion Queen and Anusha Art Academy. A Videos library and individual overview pages make them accessible from Professional and Fun. Client work remains accurately scoped and no unverified academy hosting URL is introduced.

Professional now presents all work first, followed by Experience, Training, Skills, Certifications, Education/About and Contact. Experience has a direct navigation link; Professional stays default and Fun remains available.

Validation: six static-site checks passed across fourteen routes, JavaScript syntax and diff whitespace checks passed, and ffmpeg decoded all twelve complete video packages. Manifest hashes match all twelve approved-voice MP4 files. Browser preview was attempted but could not start because automatic browser approval timed out; no visual browser check is claimed for this release.
