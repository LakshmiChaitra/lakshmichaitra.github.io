
const CONFIG={email:"chaitracollege@gmail.com",github:"https://github.com/LakshmiChaitra",linkedin:"https://www.linkedin.com/in/chaitra-p-717157442",resume:"Lakshmi_Chaitra_Resume.pdf?v=20261110",web3formsKey:"YOUR_WEB3FORMS_ACCESS_KEY"};
const PROJECTS=[
{featured:true,emoji:"🗣️",label:"RESEARCH",title:"HUPP-LID: language ID for code-mixed text",kind:"Token-level, transliteration-aware language identification for Hindi, Urdu, Punjabi and Pashto",points:["Labels the language of every word in code-mixed text, including words written in a different script from their language.","Handles real Hindi/Urdu overlap with an ambiguity label and a measured human agreement ceiling.","Baselines from dictionary lookup and char n-gram SVM up to BiLSTM, XLM-R, MuRIL and Glot500, plus a gated model combining word and phonetic representations."],tags:["Python","PyTorch","NLP","MuRIL","XLM-R"],code:""},
{featured:true,emoji:"🗂️",label:"FLUTTER WEB APP",title:"Stack Space — project and task workspace",kind:"A responsive Flutter workspace for projects, priorities and your team",points:["Built a multi-screen Flutter web app with responsive layouts, reusable widgets, validated forms, animated transitions and ChangeNotifier state management.","Implemented project management, drag-and-drop Kanban tasks, member assignments, priorities, deadlines and public GitHub repository insights.","Added first-visit name setup, pastel and dark themes, browser-local persistence and JSON backup/restore. Team members are local directory records; online collaboration is future work.","Deployed on GitHub Pages with automated analysis, 14 tests and release builds through GitHub Actions."],tags:["Flutter","Dart","REST APIs","State Management","GitHub Actions"],live:"https://lakshmichaitra.github.io/stack-space/",liveLabel:"Open Stack Space",code:"https://github.com/LakshmiChaitra/stack-space"},
{emoji:"⚛️",label:"MACHINE LEARNING",title:"Quantum Error Correction ML Decoder",kind:"Interactive quantum error-correction lab",points:["Trained BiLSTM decoders for 3-, 5- and 7-qubit repetition codes.","Inject errors, inspect parity checks and compare decoder performance in the browser.","This live demo covers repetition codes; surface-code support is future work."],tags:["Python","PyTorch","BiLSTM","JavaScript"],live:"https://lakshmichaitra.github.io/quantum-error-correction/",code:"https://github.com/LakshmiChaitra/quantum-error-correction"},
{emoji:"🧭",label:"PERSONALIZED LEARNING",title:"PersonaLearn",kind:"Learner analytics and interactive model predictions",points:["XGBoost risk predictions and three K-Means activity clusters using historical OULAD data.","Explore cohort analytics, learner profiles and rule-based study plans.","Interactive dashboard and model inference run on GitHub Pages.","IBM SkillsBuild x CSRBOX Boot Camp 2026 project."],tags:["Python","XGBoost","K-Means","JavaScript","GitHub Pages"],live:"https://lakshmichaitra.github.io/persona-learn/",code:"https://github.com/LakshmiChaitra/persona-learn"},
{emoji:"🎧",label:"SPEECH + TRANSLATION",title:"Seamless Minds",kind:"Transcription and English speech translation",points:["Whisper transcribes uploaded audio and browser-decodable video tracks on your device.","English speech translation, timed SRT subtitles and printable reports.","Compare transcripts with WER, BLEU and word edit similarity.","Live recording depends on browser support; video links, other translation outputs and visual explanations require a separate AI service."],tags:["JavaScript","Whisper","WebAssembly","HTML/CSS"],live:"https://lakshmichaitra.github.io/transcription-/",code:"https://github.com/LakshmiChaitra/transcription-"},
{emoji:"📚",label:"DOCUMENT SEARCH",title:"DoChat",kind:"Search your documents with source citations",points:["Upload PDFs or text and search for relevant source passages.","Browser-based PDF reading, BM25 search, saved conversations and clickable citations.","The live app returns document excerpts. The original Python RAG API is retained as a separate backend prototype."],tags:["JavaScript","PDF.js","BM25","IndexedDB"],live:"https://lakshmichaitra.github.io/dochat/",code:"https://github.com/LakshmiChaitra/dochat"},
{emoji:"🌐",label:"CLIENT WEBSITES",title:"Client Websites — academies and boutiques",kind:"Responsive websites for academies and boutiques",points:["Designed and built responsive websites for academies and boutiques.","Fashion Queen Collections: a boutique website showcasing collections with links for enquiries."],tags:["HTML/CSS","JavaScript","Responsive Design"],live:"https://fashionqueencollections.web.app",liveLabel:"Visit Fashion Queen Collections"},
{emoji:"🎮",label:"GAME",title:"Midnight Castle",kind:"An interactive 3D browser adventure",points:["Created Midnight Castle, an interactive 3D browser adventure built with JavaScript and Three.js.","Explore four connected realms, interact with drawers and the observatory, and read or write letters saved on your device.","Choose a traveler and explore using keyboard or on-screen controls, or follow the guided tour."],tags:["JavaScript","Three.js","HTML/CSS","GitHub Pages"],live:"https://lakshmichaitra.github.io/midnight-castle/",liveLabel:"Play Midnight Castle"},
{"emoji": "🛍️", "label": "APPLIED ML · E-COMMERCE", "title": "RetainCart", "kind": "Return-risk insights and size guidance for apparel checkout", "points": ["Detects different sizes of the same item and offers fit guidance with eligible incentives.", "Separate customer and merchant views, with cart comparison, activity and risk/margin displays.", "My role: merchant workspace, deployment and documentation, as part of the Infosys Springboard team project."], "tags": ["React", "FastAPI", "Python", "Machine Learning"], "live": "https://retain-cart.onrender.com", "liveLabel": "Open RetainCart"}
];
const EXPERIENCE=[
{role:"Virtual Intern, Infosys Springboard Internship 7.0 (Batch 5)",org:"Infosys Springboard",when:"Oct 2026 – Present",text:"Selected for Batch 5 of the Infosys Springboard Virtual Internship 7.0."}
];
const SKILLS=[
{group:"Languages",items:["Python","TypeScript","Java","Dart","R","C"]},
{group:"AI & machine learning",items:["NLP","LLMs","Generative AI","Deep Learning","Prompt Engineering","Transformers","RAG","BiLSTM / Seq Models"]},
{group:"Frameworks & tools",items:["JavaScript","SQL","HTML/CSS","Ruby","Flask","Streamlit","Scikit-learn","XGBoost","Pandas","NumPy","Matplotlib","OpenAI GPT","IBM Watson","AWS","Azure ML","PyTorch","FAISS","SQLite","Stim","Claude API","Three.js","PDF.js","Transformers.js"]},
{group:"Data science",items:["K-Means","TF-IDF","Predictive Modeling","Statistical Analysis","Recommendation Systems","Information Retrieval (BM25)","Document Chunking"]},
{group:"Web & app development",items:["Responsive Design","React.js","Node.js","Browser ML Inference","Next.js","REST APIs","FastAPI","Flutter","GitHub Pages","Vercel","Render","Web Workers","Web Audio API","WebAssembly"]},
{group:"Core CS & tools",items:["Data Structures and Algorithms","DBMS","Operating Systems","Git","GitHub","Docker (basics)"]},
{group:"Creative & content",wide:true,items:["UI design","Figma","Canva","Google Flow","Veo","AI video generation"]}
];
const TRAINING=[
{n:"AI and Machine Learning Training Program",o:"iHub-Data, IIIT Hyderabad",d:"Feb – Aug 2026",t:"24-week program in artificial intelligence and machine learning."},
{n:"AI Strategy and Business Intelligence Internship",o:"IBM SkillsBuild with CSRBOX and AICTE",d:"Mar – Apr 2026",t:"Six-week internship in AI strategy and business intelligence."},
{n:"Generative AI Boot Camp",o:"IBM SkillsBuild",d:"",t:"2-week intensive on generative AI and production deployment, including prompt engineering."},
{n:"AI and Prompt Engineering Internship",o:"VaultofCodes",d:"Nov 2025",t:"One-month internship in AI and prompt engineering."},
{n:"Pragati: Path to Future, Cohort 6",o:"Infosys Springboard",d:"Aug – Oct 2025",t:"Completed the cohort and its mandatory assignment."}
];
const CERTS=[
{n:"AWS AI Practitioner Challenge",o:"Udacity",d:"May 2026"},
{n:"McKinsey.org Forward",o:"McKinsey.org",d:"Jun 2026"},
{n:"Intelligent by Design: Build an AI Agent",o:"IBM SkillsBuild",d:"Feb 2026"},
{n:"Applied Generative AI",o:"Infosys Springboard",d:"Dec 2025"},
{n:"Understand the Transformer architecture and explore LLMs in Azure Machine Learning",o:"Microsoft",d:"Aug 2025"},
{n:"Solutions Architecture Job Simulation",o:"AWS, via Forage",d:"Jul 2025"},
{n:"Natural Language Processing Foundation",o:"Infosys Springboard",d:"Jul 2025"},
{n:"Google AI Essentials",o:"Google, via Coursera",d:"Oct 2024",url:"https://coursera.org/verify/URY88SBCOM7B"}
];
const EDUCATION=[
{t:"B.Tech, Computer Science and Engineering (Applied Mathematics)",s:"CR Rao Advanced Institute of Mathematics, Statistics and Computer Science, University of Hyderabad",d:"2024 – 2028"},
{t:"AI and Machine Learning Program",s:"iHub-Data, IIIT Hyderabad",d:"Feb – Aug 2026"}
];
