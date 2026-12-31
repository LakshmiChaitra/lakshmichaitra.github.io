"""Build dependency-free, crawlable project pages from reviewed research notes."""
from pathlib import Path
from html import escape as E
from string import Template
import json
import math
ROOT=Path(__file__).resolve().parent.parent
BASE='https://lakshmichaitra.github.io/'
GH='https://github.com/LakshmiChaitra/'
projects=[
 dict(slug='hupp-lid',name='HUPP-LID',kind='NLP research',status='Research exploration',title='When languages share words, where does one end?',short='Token-level language identification across Hindi, Urdu, Punjabi and Pashto, with transliteration and linguistic ambiguity at the centre.',tools='Python · PyTorch · SVM · BiLSTM · Multilingual transformers',question='Can AI distinguish languages that share similar words and scripts?',overview='A language label for a whole sentence can hide the interesting part: people switch languages within it. HUPP-LID explores word-level identification in code-mixed Hindi, Urdu, Punjabi and Pashto, including words written outside their usual script.',problem='A shared script is not a language label. Transliteration adds spelling variation, and shared Hindi–Urdu vocabulary can remain ambiguous even with context. A useful system needs to describe that ambiguity rather than turn every uncertain example into a confident mistake.',method='The project description covers dictionary and character n-gram SVM baselines, BiLSTM sequence models, and multilingual encoders including MuRIL and XLM-R. Character features offer a spelling-sensitive baseline; sequence models add neighbouring context; multilingual encoders offer transfer across languages. These are comparisons to document, not an established ranking.',data='The task spans code-mixed text, shared vocabulary and transliterated spellings. Dataset statistics and an annotation protocol are not yet published; I do not report a corpus size or agreement score without those records.',math='ŷᵢ = arg maxₗ P(l ∣ x₁, …, xₙ)',mathtext='Predict a label for token i using the surrounding sequence. The label set and treatment of ambiguous tokens must be specified before accuracy is interpretable.',evaluation='A defensible next evaluation is token-level macro F1 and per-language precision/recall, with a confusion matrix and separate results for original-script and transliterated text. Splits should prevent repeated sentences or near duplicates from leaking across sets.',finding='The central research question is how to represent shared vocabulary without treating linguistic overlap as annotation noise. Public experimental tables are not yet available; no winning model or performance claim is made.',limits='No public run logs are available to establish successful or failed configurations. The effect of transliteration, the annotation ceiling and the value of each model component still need a reproducible experimental record.',contribution='My focus is token-level language identification and the representation of transliterated, code-mixed text. A detailed component-level contribution record is not yet published; this page does not assign individual model implementations without it.',future='Publish the annotation guide and anonymised examples, freeze leakage-resistant splits, and run ablations for transliteration and ambiguity handling.',links=[('Project description',GH+'LakshmiChaitra#featured-projects')],diagram='language'),
 dict(slug='quantum-decoder',name='Quantum Error Correction',kind='Scientific ML',status='Implemented · reproducible lab',title='Learning a decoder. Checking it against an exact answer.',short='A BiLSTM decoder for repetition codes, evaluated against minimum-weight decoding under an explicitly bounded noise model.',tools='Python · PyTorch · BiLSTM · JavaScript',question='Can deep learning help correct errors in quantum computers?',overview='An interactive repetition-code lab connecting simulated bit errors, parity measurements and learned decoding. The current reconstruction includes trained decoders at distances 3, 5 and 7, and an inspectable browser interface.',problem='A parity measurement tells us whether neighbouring bits disagree, not which bit flipped. More than one error pattern can explain the same observations. Decoding means choosing a correction using both the syndrome and a noise assumption.',method='The model is a bidirectional LSTM with 32 hidden units in each direction and a linear output. It is trained with probability-weighted binary cross entropy over all error patterns at physical error rates 0.05, 0.10, 0.15 and 0.20. Seed 42; 650 epochs. The model estimates the first error bit; the remaining bits follow from the syndrome by XOR recurrence. This uses the code’s structure instead of predicting each bit independently. The browser uses exported syndrome predictions rather than running PyTorch.',data='All error patterns are enumerated for odd-distance repetition codes d ∈ {3, 5, 7}. This is a synthetic, exactly specified experiment: independent X errors and one perfect syndrome round. The current published training pipeline does not require Stim.',math='sᵢ = eᵢ ⊕ eᵢ₊₁',mathtext='Each syndrome bit is 1 when adjacent error bits disagree. Error patterns e and its bitwise complement produce the same syndrome. Below p = 0.5, minimum-weight decoding chooses the more likely pattern.',evaluation='The repository tests exhaust all error patterns at distances 3, 5 and 7, check syndrome consistency and bounded-weight correction, and compare exact logical-error probabilities with the binomial expression. This is enumeration, not an estimate from a held-out sample.',finding='The published decoder predictions agree with minimum-weight decoding on every syndrome at these distances. Under this noise model the baseline is already optimal below a 50% physical error rate: matching it is a consistency result, not evidence of a quantum advantage or a superior decoder.',limits='This reconstruction does not model phase errors, measurement noise, repeated noisy rounds or surface codes. The original model is unavailable; this is newly trained code. A neural model adds complexity without improving the optimal baseline in this setting.',contribution='My project brings training code, exported decoder predictions and an interactive browser lab into one inspectable workflow. The published implementation is a reconstruction with newly trained models, rather than a recovery of the original checkpoint.',future='Test regimes where the baseline assumptions break, such as correlated errors or noisy measurements. A surface-code comparison would require a suitable matching baseline before evaluating neural decoders.',links=[('Repository',GH+'quantum-error-correction'),('Interactive lab',BASE+'quantum-error-correction/'),('Training code',GH+'quantum-error-correction/blob/main/train.py'),('Model artifact',GH+'quantum-error-correction/blob/main/models/d3.json')],diagram='quantum'),
 dict(slug='upi-fraud',name='UPI Fraud Detection',kind='Applied ML · graph analytics',status='Internship proposal',title='A transaction is an event. A fraud network is a pattern.',short='UPI Scam & Mule-Network Intelligence Engine: an internship direction exploring relationships between suspicious transactions.',tools='Proposed: graph features · classification · explainable inference',question='Can graph intelligence uncover hidden financial fraud networks?',overview='UPI Scam & Mule-Network Intelligence Engine is the internship project direction supplied for this portfolio. Only a high-level, non-confidential problem framing is presented. No code, transaction records or internal internship material are disclosed.',problem='A transaction classifier can miss relationships between accounts. A mule-network investigation asks whether sequences and connections provide evidence that is absent from any single payment.',method='A proposed approach combines time-window transaction features with graph structure, compares a tabular baseline with graph-derived features, and returns an explainable risk signal for human review. This is an architecture proposal, not a description of a verified deployed system.',data='No publicly shareable dataset, label definition, split or publication permission has been supplied. The diagram uses anonymous conceptual nodes; it is not a real payment network.',math='Gₜ = (V, E≤ₜ)',mathtext='Accounts form nodes; transactions available by time t form directed edges. Features for a prediction at t must exclude later transactions to avoid temporal leakage.',evaluation='Planned evaluation should use chronological splits, precision–recall metrics for class imbalance, recall at a review budget, and latency measured end to end. A graph-feature ablation would test whether network information actually helps.',finding='Implementation status and results have not been independently verified. No accuracy, latency, prevented-loss or real-world deployment claim is made.',limits='An unusual transfer pattern is not proof of fraud. Labels, data access, privacy and false-positive costs determine whether the approach is useful. Real-time inference is a proposed objective, not a measured capability.',contribution='This direction is associated with my Infosys Springboard internship. This page presents a high-level problem framing only; component-level responsibilities and team results are not reported without a confirmed, shareable contribution record.',future='Confirm the shareable scope and individual role, establish the baseline and temporal split, then report measured results with uncertainty and failure cases.',links=[],diagram='graph'),
 dict(slug='secondguess',name='SecondGuess',kind='Trustworthy AI',status='Research plan',title='What if AI could question its own predictions?',short='An ongoing investigation into calibration, uncertainty and reliability under distribution shift.',tools='Planned: temperature scaling · MC dropout · ensembles · conformal prediction',question='When should a model admit that it does not know?',overview='Uncertainty-Aware Deep Learning Under Distribution Shift: A Study of Model Calibration, Robustness and Reliability. SecondGuess is an ongoing research direction, currently framed as an experimental plan rather than a completed system.',problem='High confidence does not guarantee correctness, especially when test data differs from training data. Accuracy alone cannot tell us whether confidence estimates deserve trust or when a model should abstain.',method='The planned study compares post-hoc temperature scaling, Monte Carlo dropout, deep ensembles and conformal prediction. Each addresses a different question: calibration, stochastic predictive variation, model disagreement or set-valued coverage.',data='The dataset, backbone and shift protocol remain to be selected; they must be frozen before model comparison. Calibration and final test data should remain separate.',math='pₜ(y = k ∣ x) = softmax(z(x) / T)ₖ',mathtext='Temperature scaling fits a positive scalar T on calibration data. It changes confidence without changing the highest-logit class. Better calibration on one distribution does not guarantee reliability after a shift.',evaluation='The dataset, backbone and shift protocol remain to be selected. Planned measurements include negative log likelihood, Brier score, reliability diagrams and ECE with the binning rule disclosed. Under shift, compare accuracy and selective risk at matched coverage. For conformal sets, report coverage and set size alongside the exchangeability assumption.',finding='No experiments or numerical results are claimed. The research question is whether a method remains useful when the calibration distribution no longer matches the evaluation distribution.',limits='Conformal coverage relies on assumptions that arbitrary distribution shift can violate. MC dropout is an approximation and ensemble disagreement is not ground truth uncertainty. Computational cost must be compared alongside predictive quality.',contribution='This is my proposed research investigation. Work currently shown here is the problem formulation and evaluation plan; there is no claim of completed implementation, novelty or publication.',future='Select a small reproducible benchmark, establish the uncalibrated baseline, then add one method at a time with recorded seeds, compute cost and shift-specific failure analysis.',links=[],diagram='uncertainty'),
 dict(slug='personalearn',name='PersonaLearn',kind='Applied ML · education',status='Implemented · historical evaluation',title='Learning patterns, without labelling a learner’s potential.',short='Historical learner analytics with XGBoost risk prediction, K-Means activity profiles and inspectable browser inference.',tools='Python · XGBoost · K-Means · JavaScript',question='Can machine learning personalise education for different learners?',overview='A browser reconstruction of the IBM SkillsBuild × CSRBOX learning-path project. It combines cohort exploration, non-pass prediction, activity clustering and transparent rule-based study suggestions.',problem='An early activity snapshot can help explore which learners might need support. But activity is not ability, and a statistical association is not evidence that prescribing a particular action will improve an outcome.',method='XGBoost uses 140 depth-3 trees with learning rate 0.05 and seed 42. K-Means groups three train-standardised activity features into three descriptive clusters. Gradient boosting suits mixed tabular features; clustering provides an exploratory view rather than an ability ranking. Neither choice establishes superiority to all alternatives.',data='OULAD contains 32,593 enrolments from 2013–2014. Day-28 eligibility leaves 27,535. Earlier presentations supply 16,974 training records; all 2014J presentations supply 9,214 test records. Another 1,347 earlier records from test-period students are excluded. Features use course days 0–27; assessment scores and demographics are excluded.',math='Brier = (1/N) Σᵢ (pᵢ − yᵢ)²',mathtext='The Brier score measures squared error of predicted probabilities, so confidence matters as well as the predicted class. A lower score is better, but it does not by itself establish calibration or usefulness for an intervention.',evaluation='The target is final Fail or Withdrawn. Hyperparameters are fixed without test tuning; the classification threshold is 0.50. The time-based split also removes student-ID overlap. The published model artifact records metrics and a confusion matrix for 9,214 held-out records.',finding='Recorded test results: ROC AUC 0.727884; accuracy 0.680920 versus majority-baseline accuracy 0.592142; balanced accuracy 0.658772; Brier score 0.204556. These are historical reconstruction results, not measurements of learning improvement.',limits='The model has not been validated on current students. Raw probabilities are uncalibrated. Activity-cluster names describe behaviour, not ability. Study suggestions are rules, not learned course-content recommendations; collaborative filtering is not implemented in this version.',contribution='The original project credits P. L. Chaitra, K. Shivani, A. Pranav and J. S. S. Abhiram. The current reconstruction was built with me. Public records do not assign each original component to an individual, so the team results are not presented as my sole work.',future='Compare a simpler logistic-regression baseline, evaluate calibration and subgroup behaviour, and investigate transport to a later cohort before proposing interventions.',links=[('Repository',GH+'persona-learn'),('Live workspace',BASE+'persona-learn/'),('Metrics & model',GH+'persona-learn/blob/main/models/model.json'),('Dataset provenance','https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset')],diagram='learner'),
 dict(slug='docchat',name='DocChat & RAG API',kind='Retrieval engineering',status='Implemented · two distinct systems',title='An answer is more useful when its source is inspectable.',short='A source-first document workspace, with a clear boundary between live browser retrieval and a separate generative RAG prototype.',tools='PDF.js · BM25 · IndexedDB / Python · FAISS · FastAPI',question='How can a document tool make its evidence easy to inspect?',overview='The live DoChat workspace retrieves source passages from PDF, text and Markdown documents. A separate recovered Python RAG API uses OpenAI embeddings, FAISS and a chat model. These are different execution paths, not one deployed generative service.',problem='A fluent answer without traceable evidence is difficult to verify. Document retrieval needs to preserve the page and passage that support a response, while making unsupported queries visible.',method='The browser path extracts PDF text, builds overlapping sentence-aware passages, ranks them with BM25 and links results to source pages. BM25 gives an inspectable lexical baseline without a hosted inference dependency. IndexedDB retains documents locally. The separate Python prototype explores embedding retrieval and generated answers.',data='Documents are user-provided; the live workspace includes three explicitly fictional example documents. Limits are 10 MB per file, 200 pages per PDF and 30 documents in local storage. No benchmark dataset or aggregate answer-quality result is published.',math='score(q, d) = Σₜ∈q IDF(t) · TF-normalised(t, d)',mathtext='BM25 balances term rarity, term frequency and passage length. A high lexical score means a passage matches query terms; it is not a probability that the passage answers the question.',evaluation='Published tests cover retrieval relevance, document filters, unsupported and empty queries, chunk boundaries and excerpts. This verifies specific retrieval behaviour, not general factual accuracy of generated answers.',finding='The live system offers clickable citations, passage inspection, saved conversations and export without sending uploaded documents to a server. It does not compute neural embeddings or generate AI answers.',limits='Scanned PDFs need OCR, which is unsupported. Lexical retrieval may miss paraphrases. Browser storage is not cloud backup. The Python RAG API requires a separately hosted service and protected credentials; Streamlit is listed in the resume but is not claimed as the current live interface.',contribution='My document workspace connects ingestion, retrieval and source inspection. I present the browser reconstruction and recovered Python API separately so that the live features can be inspected without implying that the hosted interface runs the generative backend.',future='Create a small passage-relevance benchmark, compare lexical and embedding retrieval, add OCR with provenance, and evaluate citation support before integrating generated answers.',links=[('Browser repository',GH+'dochat'),('Live workspace',BASE+'dochat/'),('Separate RAG API',GH+'rag-api')],diagram='retrieval'),
 dict(slug='seamless-minds',name='Seamless Minds',kind='Applied AI · speech',status='Implemented · on-device speech',title='From audio to text, with the errors left visible.',short='Local Whisper transcription, English speech translation, subtitles and reference-based wording comparisons.',tools='Whisper Tiny · Transformers.js · WebAssembly · Web Workers',question='How can speech processing stay useful and inspectable on a static website?',overview='A browser speech workspace with local Whisper Tiny q8 inference for uploaded audio and browser-decodable video audio. It supports English speech translation and timed SRT export.',problem='A transcript needs more than fluent-looking text: users need timestamps, an editable result and a way to inspect errors against a reference. Browser deployment also imposes real model-size and compute constraints.',method='Quantised Whisper Tiny runs on-device through a bundled Transformers.js and ONNX WASM runtime. Audio is processed in a worker. The small model trades recognition quality for practical local execution; it is a pretrained model, not a model trained by me.',data='Users provide recordings up to 3 minutes and 30 MB. First use downloads roughly 70 MB of runtime/model assets. The repository records a synthetic 9.2-second smoke test; that is not a representative speech benchmark.',math='WER = (substitutions + deletions + insertions) / reference words',mathtext='Word error rate measures edit distance against a supplied reference. Insertions can make WER exceed 100%. It measures wording agreement, not semantic accuracy.',evaluation='Tests cover word-edit metrics and runtime behaviour. The interface also reports normalised edit similarity and sentence BLEU, with explicit smoothing. Those scores depend on the quality of the reference text.',finding='Local transcription, English speech translation, timestamped output and SRT export are implemented. The repository records a successful upload smoke test but no cross-language benchmark is claimed.',limits='Video-link downloads, arbitrary target-language translation, translated MP3 and visual video explanations require a missing Python service. They are not working features of the static deployment. Live recognition depends on browser support and may use the browser vendor’s service.',contribution='The repository credits my original interface design and documents the later functionality restoration. The speech model is pretrained Whisper; I do not claim model authorship or new training.',future='Evaluate recordings across languages and noise conditions, report latency by device, and restore service-dependent tools only with a tested backend and clear privacy boundaries.',links=[('Repository',GH+'transcription-'),('Live workspace',BASE+'transcription-/')],diagram='speech'),
 {'slug': 'retaincart', 'name': 'RetainCart', 'kind': 'Applied ML · e-commerce', 'status': 'Implemented · team project', 'title': 'Helping shoppers choose one size with more confidence.', 'short': 'Return-risk scoring, fit guidance and margin-aware incentives for apparel checkout, with separate customer and merchant workspaces.', 'tools': 'React · Vite · Python · FastAPI · SQLAlchemy · Scikit-learn · SHAP', 'question': 'Can better fit guidance reduce unnecessary multi-size orders?', 'overview': 'RetainCart is an Infosys Springboard team project exploring apparel return risk and size bracketing: adding different sizes of the same garment because the shopper is unsure which will fit. It combines a customer storefront with a merchant workspace for inspecting cart risk and expected margin.', 'problem': 'Buying two sizes can make a purchase feel safer, but it also creates a likely return. Merchants face reverse-logistics costs while shoppers still need a useful way to compare fit. The objective is to offer a choice at checkout, rather than block a purchase or assume that every multi-size order is misuse.', 'method': 'The React interface connects to a Python FastAPI backend for cart evaluation and saved activity. Return-risk predictions combine shopper history with product-fit and cart features. The system identifies same-product multi-size selections and presents size guidance with eligible, margin-aware incentives. Merchant views expose risk explanations, expected-margin comparisons and customer activity. These are decision-support estimates, not guarantees.', 'data': 'The project uses product-fit profiles, review-derived signals and generated cart scenarios for development and testing. Demonstration scenarios are not a production retailer transaction stream. No customer records, internal training data or private model artifacts are reproduced in this case study.', 'math': 'E[M] = (1 − p) M_keep + p M_return', 'mathtext': 'Expected margin weights the keep and return outcomes by estimated return probability p. A proposed incentive needs to account for its own cost; a predicted margin improvement is not evidence of a realised saving.', 'evaluation': 'The end-to-end flow can be checked by adding two sizes of one product, inspecting the fit prompt, choosing an option and comparing the merchant view with the resulting cart. Useful model evaluation would also report held-out discrimination and calibration. No independently reproduced benchmark or measured reduction in returns is reported here.', 'finding': 'The project implements customer and merchant workflows, cart comparison, fit guidance and return-risk/margin displays. My contribution focuses on making the merchant-side decisions inspectable and delivering the application and documentation. These implemented features should not be confused with a proven commercial effect on returns.', 'limits': 'The project is a demonstration, with simulated scenarios and model-dependent estimates. Fit recommendations can be wrong, and financial incentives depend on eligibility and unit-economics assumptions. It is not presented as a live Myntra integration or a production payment and fulfilment service.', 'contribution': 'I contributed the merchant workspace, including risk and margin telemetry, cart comparison and activity interfaces. I also managed deployment and authored project documentation. Model development, data engineering, backend services and customer storefront work were shared with teammates; I do not claim the full system as solo work.', 'future': 'Evaluate the model on an appropriate held-out split, test how shoppers understand the fit guidance, and measure actual intervention outcomes before claiming fewer returns or higher realised margin.', 'links': [('Open RetainCart', 'https://retain-cart.onrender.com')], 'diagram': 'commerce', 'source_note': 'Team project overview and my recorded contribution, reviewed 7 December 2026. Only the public application is linked; private team source, datasets and model artifacts are not reproduced. No new benchmark or commercial impact is claimed.'}
]

def svg(p):
 k=p['diagram']; head=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-labelledby="{p["slug"]}-diagram-title"><title id="{p["slug"]}-diagram-title">'
 title={'language':'Conceptual language identification pipeline, with ambiguous tokens retained','quantum':'Five data bits with four neighbouring parity checks','graph':'Proposed transaction graph, anonymous accounts linked through a shared account','uncertainty':'Planned calibration study from prediction to reliability evaluation','learner':'Historical training and test cohorts separated in time','retrieval':'Document ingestion, passage ranking and source inspection','speech':'Audio to local transcription and reference-based evaluation','commerce':'Two garment sizes lead to fit guidance, risk evaluation and an optional shopper choice'}[k]
 s=head+title+'</title><defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M 24 0 L 0 0 0 24" fill="none" stroke="currentColor" opacity=".06"/></pattern></defs><rect width="640" height="300" fill="url(#grid)"/>'
 def text(x,y,t,size=15,extra=''):return f'<text x="{x}" y="{y}" font-size="{size}" fill="currentColor" {extra}>{E(t)}</text>'
 def rect(x,y,w,h):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="var(--panel,#0B1426)" stroke="currentColor" stroke-opacity=".35"/>'
 def line(x,y,x2,y2):return f'<path d="M{x} {y} L{x2} {y2}" fill="none" stroke="currentColor" stroke-opacity=".5"/>'
 if k=='language':
  s+=text(38,40,'TOKEN-LEVEL IDENTIFICATION',12)
  for i,t in enumerate(['Hindi','Urdu','Punjabi','Pashto']):s+=rect(38+i*146,65,126,50)+text(54+i*146,96,t,17)
  s+=line(102,115,102,162)+line(248,115,248,162)+line(394,115,394,162)+line(540,115,540,162)+line(102,162,540,162)+line(320,162,320,192)+rect(130,192,380,59)+text(150,218,'spelling + context → token label',18)+text(150,239,'shared vocabulary ≠ a certain label',12)
 elif k=='quantum':
  s+=text(38,40,'A SYNDROME SEES DISAGREEMENT',12)
  for i,v in enumerate([0,0,1,0,0]):
   x=80+i*120
   if i<4:s+=line(x,118,x+120,118)+line(x+60,118,x+60,190)+rect(x+43,183,34,34)+text(x+55,206,str(int(i in [1,2])),16)
   s+=f'<circle cx="{x}" cy="118" r="26" fill="{ "var(--accent,#D9A65A)" if v else "var(--panel,#0B1426)"}" stroke="currentColor"/>'+text(x-5,124,str(v),18,'style="fill:'+('#050711' if v else 'currentColor')+'"')
  s+=text(38,265,'One bit flip changes two neighbouring checks.',13)
 elif k=='graph':
  points=[(85,90),(85,220),(285,150),(475,65),(540,175),(440,245)]
  for a,b in [(0,2),(1,2),(2,3),(2,4),(2,5)]:s+=line(*points[a],*points[b])
  for i,(x,y) in enumerate(points):s+=f'<circle cx="{x}" cy="{y}" r="25" fill="var(--panel,#0B1426)" stroke="currentColor"/>'+text(x-8,y+5,chr(65+i),16)
  s+=text(32,34,'ILLUSTRATIVE TRANSACTION NETWORK',12)
 elif k=='commerce':
  s+=text(32,38,'SIZE UNCERTAINTY → AN INFORMED CHOICE',12)
  for x,label in [(42,'Size M'),(185,'Size L')]:s+=rect(x,75,120,75)+text(x+20,119,label,19)
  s+=line(103,150,103,180)+line(246,150,246,180)+line(103,180,320,180)+line(320,180,320,125)+line(320,125,365,125)+rect(365,75,235,104)+text(383,111,'Fit + return-risk',18)+text(383,140,'Optional guidance',14)
  s+=text(42,238,'CUSTOMER: choose a size or keep the original cart',12)+text(42,267,'MERCHANT: inspect risk, margin and activity',12)
 elif k=='learner':
  s+=text(35,40,'TIME SPLIT + STUDENT-OVERLAP EXCLUSION',12)+line(40,150,600,150)
  for x,title,n in [(45,'Earlier presentations','16,974 train'),(350,'2014J presentations','9,214 test')]:s+=rect(x,76,240,134)+text(x+18,108,title,16)+text(x+18,153,n,25)
  s+=text(44,253,'Features: days 0–27 only · 1,347 overlapping records excluded',13)
 else:
  labels={'uncertainty':[('Predict','Uncalibrated baseline'),('Calibrate','Separate calibration split'),('Stress-test','Shift + coverage analysis')],'retrieval':[('Read','PDF / TXT / Markdown'),('Retrieve','Passages → BM25'),('Inspect','Source + page + context')],'speech':[('Audio','Decode locally'),('Transcribe','Whisper Tiny q8'),('Review','Timestamps + WER')]}[k]
  s+=text(32,46,{'uncertainty':'PROPOSED CALIBRATION EXPERIMENT','retrieval':'BROWSER RETRIEVAL','speech':'LOCAL UPLOAD PROCESSING'}[k],12)
  for i,(a,b) in enumerate(labels):
   x=28+i*205;s+=rect(x,100,180,112)+text(x+16,140,a,23)+text(x+16,174,b,11)
   if i<2:s+=line(x+180,156,x+205,156)
 s+='</svg>';return s.replace('id="grid"', 'id="grid-'+p['slug']+'"').replace('url(#grid)', 'url(#grid-'+p['slug']+')')

experiment='''<aside class="experiment" aria-labelledby="experiment-title"><div class="experiment-top"><span class="eyebrow">Parity checks</span><span class="small-label">Interactive study</span></div><h2 id="experiment-title">Find a flipped bit</h2><p>Flip a bit. Watch the adjacent parity checks change.</p><div class="bit-lab" data-bit-lab><div class="bit-row" role="group" aria-label="Toggle data bits">'''+''.join(f'<button class="bit" aria-label="Toggle bit {i+1}" aria-pressed="false" data-bit="{i}"><span class="bit-index">q{i+1}</span><span class="bit-value">0</span></button>' for i in range(5))+'''</div><div class="parity-row" aria-label="Parity checks">'''+''.join(f'<span class="parity" data-check="{i}">0</span>' for i in range(4))+'''</div><div class="readout"><span class="eyebrow">SYNDROME</span><output id="syndrome" aria-live="polite">0000</output><button class="reset-bits" type="button">Reset ↺</button></div><p class="lab-note" id="lab-note">All bits agree. No disagreement is detected.</p></div><p class="experiment-foot">Different error patterns can leave the same footprint. That’s where decoding begins.</p><a class="text-link" href="#method">Continue to the method ↓</a><noscript><p>Enable JavaScript to try the experiment. The full explanation is available in the case study.</p></noscript></aside>'''

pipelines={
 'retaincart':('Customer and merchant workflow',['React storefront · cart + fit preferences','FastAPI · feature lookup + risk evaluation','Fit guidance · eligible incentive + shopper choice','Merchant workspace · margin, cart comparison + activity']),
 'hupp-lid':('Research comparison outline',['Code-mixed token sequence','Spelling + context representations','Dictionary / SVM / neural comparisons','Token label + ambiguity policy']),
 'quantum-decoder':('Implemented decoder path',['Error pattern → adjacent XOR syndrome','BiLSTM · 32 units in each direction','Linear head → probability of first error bit','XOR recurrence → correction pattern']),
 'upi-fraud':('Proposed architecture',['Transactions available at time t','Time-window + graph features','Risk model + inspectable explanation','Human review and recorded outcome']),
 'secondguess':('Planned experiment',['Freeze a reproducible baseline','Fit on separate calibration data','Evaluate controlled distribution shifts','Compare reliability, coverage and cost']),
 'personalearn':('Implemented system components',['Early activity features · days 0–27','XGBoost · non-pass prediction','K-Means · descriptive activity profile','Transparent rule-based study suggestions']),
 'docchat':('Live browser retrieval path',['PDF.js / text ingestion','Sentence-aware overlapping passages','BM25 ranking + document filtering','Source pages, passages + local storage']),
 'seamless-minds':('Local upload processing path',['Decode browser-supported audio','Quantised Whisper Tiny in a worker','Timestamped transcript / English translation','Review, reference comparison + SRT export'])
}

# These four overviews use the technical details documented in the walkthroughs.
engineering_details = {
    'stackspace': {
        'tools': 'Flutter Web · ChangeNotifier · GitHub API · JSON',
        'problem': 'A deadline can appear in a task list, a project view and a calendar. Keeping those views in sync gets harder when people update them separately.',
        'method': 'A shared ChangeNotifier store handles changes to tasks and projects. The board and planner read from that store, and the app calculates progress from the underlying tasks.',
        'features': [
            'Organise work on a Kanban board and check deadlines on a calendar.',
            'Restore deleted items or export a JSON backup to move work between browsers.',
            'Inspect public GitHub repositories with feedback for timeouts and rate limits.',
        ],
    },
    'midnight-castle': {
        'tools': 'Three.js · Browser storage · Keyboard and touch controls',
        'problem': 'In an unfamiliar 3D space, visitors need a way to learn how to move, find objects and understand which parts of the environment they can use.',
        'method': 'The cathedral, library, observatory and conservatory share a single Three.js scene. The camera follows a traveller, and nearby objects respond to keyboard or on-screen controls.',
        'features': [
            'Follow a chapter of the in-world tutorial, pause it and take control.',
            'Explore the observatory, climb stairs and open drawers.',
            'Read and write letters that stay on the current device.',
        ],
    },
    'fashion-queen': {
        'tools': 'Responsive web design · Frontend development',
        'problem': 'A boutique visitor needs to see the collections clearly on a phone and know how to ask the shop about a specific item.',
        'method': 'The layout groups the collections into browsable sections. Consistent navigation and direct enquiry links connect the collection pages to the boutique.',
        'features': [
            'Browse the boutique’s collections on mobile and desktop.',
            'Follow an enquiry link to ask the boutique about an item.',
        ],
    },
    'anusha-art-academy': {
        'tools': 'HTML · CSS · JavaScript',
        'problem': 'Prospective students need to compare courses, find class times and see examples of work before contacting the academy.',
        'method': 'A static site brings course descriptions, the timetable and the album together. JavaScript handles course and gallery interactions, while separate content settings let the academy update information.',
        'features': [
            'Explore course details, a class timetable and tutor information.',
            'Browse the academy album and preview the registration form.',
        ],
    },
}

research_slugs = {'hupp-lid', 'quantum-decoder', 'secondguess'}
planned = {'hupp-lid', 'upi-fraud', 'secondguess'}
diagrams = {
    'language': 'The same spelling can call for different labels depending on context.',
    'quantum': 'A single flip changes both adjacent parity checks.',
    'uncertainty': 'The planned comparison uses separate data for calibration and testing.',
    'graph': 'An example network showing payments through a shared account.',
    'learner': 'The training and test cohorts come from different periods.',
    'retrieval': 'The browser retrieves ranked passages and links back to the source.',
    'speech': 'Audio stays on the device throughout transcription and review.',
    'commerce': 'Size guidance leaves the final cart choice with the shopper.',
}
stories = {item['slug']: item for item in json.loads((ROOT / 'scripts/video/storyboards.json').read_text())}
media = {item['slug']: item for item in json.loads((ROOT / 'assets/videos/manifest.json').read_text())}


SHELL = Template((ROOT / 'scripts/templates/inner.html').read_text())


def page(title, description, route, body):
    prefix = '../' * route.count('/')
    items = []
    for name in ('About', 'Research', 'Projects', 'Videos'):
        target = name.lower() + '/'
        state = ' aria-current="page"' if target == route else ''
        destination = 'videos/index.html' if name == 'Videos' else 'index.html#' + name.lower()
        items.append(f'<a href="{prefix}{destination}"{state}>{name}</a>')
    return SHELL.substitute(title=E(title), description=E(description), canonical=BASE + route,
                            nav=' '.join(items), prefix=prefix, body='\n'.join(line.rstrip() for line in body.splitlines()))


def write_page(route, title, description, body):
    directory = ROOT / route
    directory.mkdir(exist_ok=True, parents=True)
    (directory / 'index.html').write_text(page(title, description, route, body), encoding='utf-8')


def duration(slug):
    seconds = round(media[slug]['duration_seconds'])
    return f'{seconds // 60}:{seconds % 60:02}'


def project_video(project):
    slug = project['slug']
    base = '../../assets/videos/' + slug
    transcript = ''.join(
        f'<h3>{E(scene["title"])}</h3><p>{E(scene["speech"])}</p>'
        for scene in stories[slug]['scenes']
    )
    return f'''<section class="project-video" id="video" aria-labelledby="video-title">
      <div class="video-heading">
        <div><p class="eyebrow">Project explainer</p><h2 id="video-title">The project, explained.</h2></div>
        <span>{duration(slug)} · English captions</span>
      </div>
      <video controls playsinline preload="none" poster="{base}-poster.jpg" width="1280" height="720" aria-label="{E(project["name"])} narrated overview">
        <source src="{base}.mp4?v=neerja-20261208" type="video/mp4">
        <track kind="captions" src="{base}.vtt?v=neerja-20261208" srclang="en" label="English">
        <p><a href="{base}.mp4">Download the video</a></p>
      </video>
      <div class="video-actions">
        <span>Indian English narration</span>
        <a href="{base}.mp4" download>Download MP4 ↓</a>
      </div>
      <details class="video-transcript">
        <summary>Read the transcript</summary>
        <div>{transcript}</div>
      </details>
    </section>'''


def diagram(project):
    return f'''<figure class="case-figure">
      {svg(project)}
      <figcaption>{E(diagrams[project["diagram"]])}</figcaption>
    </figure>'''


def method_steps(slug):
    label, steps = pipelines[slug]
    items = ''.join(f'<li><small>{i:02}</small>{E(step)}</li>' for i, step in enumerate(steps, 1))
    result = f'<h3>{E(label)}</h3><ol class="method-pipeline">{items}</ol>'
    if slug == 'personalearn':
        result += '<p>Classification and clustering use the same early activity. The risk prediction does not determine the activity cluster.</p>'
    return result


def results(slug):
    if slug == 'personalearn':
        return '''<figure class="metric-figure">
          <h3>Held-out accuracy · 2014J</h3>
          <div class="benchmark"><span>XGBoost</span><div><i style="width:68.092%"></i></div><strong>68.09%</strong></div>
          <div class="benchmark"><span>Majority baseline</span><div><i class="baseline" style="width:59.214%"></i></div><strong>59.21%</strong></div>
          <figcaption>Both scores use the same 9,214 test records and a threshold of 0.50. The figures are rounded from the model artifact. Accuracy alone cannot establish the benefit of an intervention.</figcaption>
        </figure>'''
    if slug == 'quantum-decoder':
        rows = []
        for distance in (3, 5, 7):
            probability = sum(math.comb(distance, k) * .1**k * .9**(distance - k)
                              for k in range((distance + 1) // 2, distance + 1))
            rows.append(f'<tr><th scope="row">{distance}</th><td>{probability:.6f}</td><td>Same syndrome decisions</td></tr>')
        return f'''<figure class="metric-figure">
          <div class="table-scroll"><table>
            <caption>Exact logical-error probability at p = 0.10</caption>
            <thead><tr><th scope="col">Distance</th><th scope="col">Minimum-weight decoder</th><th scope="col">BiLSTM decisions</th></tr></thead>
            <tbody>{''.join(rows)}</tbody>
          </table></div>
          <figcaption>The minimum-weight baseline uses the binomial tail, summing C(d,k) pᵏ(1−p)ᵈ⁻ᵏ from k = (d+1)/2 to d. The BiLSTM comparisons come from the repository’s recorded predictions.</figcaption>
        </figure>'''
    return ''


def sections(project):
    slug = project['slug']
    proposed = slug in planned
    parts = [
        ('question', 'The problem', E(project['problem'])),
        ('method', 'Proposed approach' if proposed else 'Technical approach', E(project['method'])),
    ]
    if 'features' in project:
        parts.append(('features', 'Key features', project['features']))
        parts.append(('limits', 'Scope', E(project['scope'])))
        return parts

    if not proposed:
        parts.append(('data', 'Data and assumptions', E(project['data'])))
    parts.extend([
        ('evaluation', 'Evaluation plan' if proposed else 'Evaluation', E(project['evaluation'])),
        ('findings', 'Results' if slug in {'quantum-decoder', 'personalearn'} else 'Key features', E(project['finding'])),
        ('limits', 'Limitations', E(project['limits'])),
        ('contribution', 'My contribution', E(project['contribution'])),
        ('next', 'Next steps', E(project['future'])),
    ])
    return [part for part in parts if not (proposed and part[0] == 'findings')]




def resource_links(project):
    return ' '.join(f'<a class="text-link" href="{E(url)}">{E(label)} ↗</a>'
                    for label, url in project['links'])


def study(project, following):
    slug = project['slug']
    category = 'Research' if slug in research_slugs else 'Projects'
    topics = sections(project)
    toc = ''.join(f'<a href="#{anchor}">{title}</a>' for anchor, title, _ in topics)
    blocks = []
    for anchor, title, text in topics:
        if anchor == 'features':
            content = '<ul>' + ''.join(f'<li>{E(item)}</li>' for item in text) + '</ul>'
        else:
            content = f'<p>{text}</p>'
        if anchor == 'question' and slug == 'quantum-decoder':
            content += experiment
        if anchor == 'method' and slug in pipelines:
            content += method_steps(slug)
        if anchor == ('method' if slug in planned else 'data') and 'math' in project:
            content += f'<div class="math-note"><p class="equation">{E(project["math"])}</p><p>{E(project["mathtext"])}</p></div>'
        if anchor == 'findings':
            content += results(slug)
        blocks.append(f'<section class="case-section" id="{anchor}"><h2>{title}</h2>{content}</section>')

    sources = project.get('source_note', '')
    if not sources and 'diagram' in project:
        sources = ('Public project documentation and artifacts, reviewed in December 2026.'
                   if project['links'] else 'This research plan describes work in development.')
    notes = f'<section class="case-sources"><h2>Source notes</h2><p>{E(sources)}</p></section>' if sources else ''
    thesis = project.get('title', project['short'])
    overview = f'<p class="case-overview">{E(project["overview"])}</p>' if 'overview' in project else ''
    return f'''<div class="wrap">
      <a class="back-link" href="../../index.html#{category.lower()}">← {category}</a>
      <section class="case-hero">
        <p class="eyebrow">{E(project['kind'])} / Case study</p>
        <h1>{E(project['name'])}</h1>
        <p class="case-thesis">{E(thesis)}</p>
        <div class="case-facts"><span class="tag">{E(project['status'])}</span><span>{E(project['tools'])}</span></div>
        {overview}<div class="actions">{resource_links(project)}</div>
      </section>
      {project_video(project)}
      {diagram(project) if 'diagram' in project else ''}
      <div class="case-layout">
        <aside class="case-toc"><p class="eyebrow">In this study</p><nav aria-label="Case study sections">{toc}</nav></aside>
        <div class="case-copy">{''.join(blocks)}</div>
      </div>
      {notes}
      <a class="next-case" href="../{following['slug']}/index.html"><span class="eyebrow">Next case study</span><span>{E(following['name'])} ↗</span></a>
    </div>'''


def card(project, prefix, anchor='', wide=False):
    target = f'{prefix}projects/{project["slug"]}/index.html'
    anchor_attr = f' id="{anchor}"' if anchor else ''
    layout = ' project-wide' if wide else ''
    return f'''<article class="project-card{layout}"{anchor_attr}>
      <a class="project-cover {project['diagram']}" href="{target}" tabindex="-1" aria-hidden="true">{svg(project)}</a>
      <div class="project-body">
        <div class="eyebrow"><span>{E(project['kind'])}</span><span aria-hidden="true">↗</span></div>
        <h3><a href="{target}">{E(project['name'])}</a></h3>
        <p class="project-question">{E(project['title'])}</p>
        <p>{E(project['short'])}</p>
        <a class="project-watch" href="{target}#video">Watch overview ▷</a>
        <div class="project-meta"><span class="status-dot"></span>{E(project['status'])}</div>
      </div>
    </article>'''


def research_index(items, prefix='../', heading='h1'):
    lab = experiment.replace('href="#method"', f'href="{prefix}projects/quantum-decoder/index.html#method"')
    return f'''<section class="wrap section" id="research">
      <div class="section-heading"><{heading}>Research</{heading}><p>Multilingual NLP, scientific machine learning<br>and model reliability.</p></div>
      <div class="project-grid feature-grid">
        {card(items['hupp-lid'], prefix, 'language')}
        {card(items['quantum-decoder'], prefix, 'quantum')}
      </div>
      <article class="ongoing-panel" id="reliability">
        <div><p class="eyebrow">Ongoing / Trustworthy AI</p><h3>SecondGuess</h3>
          <p class="ongoing-question">What if AI could question<br>its own predictions?</p></div>
        <div><p>{E(items['secondguess']['short'])}</p><span class="tag">{E(items['secondguess']['status'])}</span>
          <div class="actions"><a class="text-link" href="{prefix}projects/secondguess/index.html">Read the research plan ↗</a>
          <a class="text-link" href="{prefix}projects/secondguess/index.html#video">Watch overview ▷</a></div></div>
      </article>
      <div class="index-lab">{lab}</div>
    </section>'''


def software_row(project, prefix):
    target = f'{prefix}projects/{project["slug"]}/index.html'
    return f'''<article><p class="eyebrow">{E(project['kind'])}</p>
      <h3><a href="{target}">{E(project['name'])}</a></h3><p>{E(project['short'])}</p>
      <div class="actions">{resource_links(project)} <a href="{target}#video">Watch overview ▷</a></div></article>'''


def projects_index(items, prefix='../', heading='h1'):
    return f'''<section class="wrap section" id="projects">
      <div class="section-heading" id="work"><{heading}>Projects</{heading}><p>Applied machine learning, interactive software<br>and client websites.</p></div>
      <div class="section-label" id="applied"><h2>Applied machine learning</h2></div>
      <div class="project-grid">{card(items['upi-fraud'], prefix)}{card(items['personalearn'], prefix)}{card(items['retaincart'], prefix, wide=True)}</div>
      <div class="section-label"><h2>Engineering practice</h2></div>
      <div class="project-grid">{card(items['docchat'], prefix)}{card(items['seamless-minds'], prefix)}</div>
      <div class="section-label" id="experiments"><h2>Interactive software</h2></div>
      <div class="experiment-builds">{software_row(items['stackspace'], prefix)}{software_row(items['midnight-castle'], prefix)}</div>
      <div class="section-label" id="engineering"><h2>Client websites</h2></div>
      <div class="experiment-builds">{software_row(items['fashion-queen'], prefix)}{software_row(items['anusha-art-academy'], prefix)}</div>
    </section>'''


def video_index(studies):
    cards = []
    for project in studies:
        slug = project['slug']
        url = f'../projects/{slug}/index.html#video'
        cards.append(f'''<article>
          <a class="video-library-cover" href="{url}">
            <img src="../assets/videos/{slug}-poster.jpg" width="1280" height="720" alt="" loading="lazy">
            <h2>{E(project['name'])}</h2>
          </a>
          <p>{E(project['status'])}</p><span>{duration(slug)} · Indian-English narration · captions</span>
          <p><a class="text-link" href="{url}">Watch overview ▷</a></p>
        </article>''')
    return f'''<div class="wrap"><header class="case-hero">
      <p class="eyebrow">Project explainers</p><h1>Ideas, explained.</h1>
      <p class="case-thesis">Research, applications and things I’ve built.</p>
      <p class="case-overview">Short narrated overviews with captions and transcripts.</p>
    </header><div class="video-library">{''.join(cards)}</div></div>'''


def build():
    from build_profile import profile_content
    engineering = json.loads((ROOT / 'content/engineering-projects.json').read_text())
    for item in engineering:
        item.update(engineering_details[item['slug']])
    studies = projects + engineering
    items = {item['slug']: item for item in studies}
    homepage = Template((ROOT / 'scripts/templates/home.html').read_text())
    sections = [
        research_index(items, prefix='', heading='h2'),
        projects_index(items, prefix='', heading='h2'),
        profile_content(prefix='', heading='h2', skills_after_education=True),
    ]
    (ROOT / 'index.html').write_text(homepage.substitute(sections='\n'.join(sections)), encoding='utf-8')
    write_page('research/', 'Research', 'Language identification, quantum decoding and model reliability.', research_index(items))
    write_page('projects/', 'Projects', 'Applied machine learning, interactive software and client websites.', projects_index(items))
    write_page('about/', 'About', 'Education, research interests, internships, skills and contact details.', profile_content())
    write_page('videos/', 'Project videos', 'Narrated portfolio walkthroughs with captions and transcripts.', video_index(studies))
    routes = ['', 'about/', 'research/', 'projects/', 'videos/']
    for index, project in enumerate(studies):
        route = f'projects/{project["slug"]}/'
        following = studies[(index + 1) % len(studies)]
        write_page(route, project['name'], project['short'], study(project, following))
        routes.append(route)
    entries = ''.join(f'  <url><loc>{BASE}{route}</loc></url>\n' for route in routes)
    (ROOT / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}</urlset>\n')
    print(f'Built the homepage, four indexes and {len(studies)} case studies.')


if __name__ == '__main__':
    build()
