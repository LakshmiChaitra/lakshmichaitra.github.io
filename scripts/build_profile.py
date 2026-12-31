"""Render the original portfolio's profile sections from the shared source data."""
from datetime import datetime
from html import escape as E
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DUTIES = {
    "WebRocket.biz": "I support AI product research, document requirements and test new features.",
    "Seaweedz Energy": "I helped develop and test applications, researched technical questions and wrote documentation.",
}


def end_month(item):
    return datetime.strptime(item["d"].split(" – ")[-1], "%b %Y") if item["d"] else datetime.min


def section(anchor, heading, layout, articles):
    return f'''<section id="{anchor}" class="section wrap credentials-section">
      <div class="section-heading"><h2>{heading}</h2></div>
      <div class="{layout}">{''.join(articles)}</div>
    </section>'''


def experience(item, prefix):
    url = item.get('url', '')
    if url.startswith('#'):
        url = (prefix + 'projects/index.html' if prefix else '') + url
    elif url.startswith('projects/'):
        url = prefix + url.rstrip('/') + '/index.html'
    link = f'<a class="text-link" href="{E(url)}">{E(item["link"])} ↗</a>' if url else ''
    duties = item['text'] or DUTIES.get(item['org'], '')
    return f'''<article><p class="eyebrow">{E(item['when'])}</p>
      <div><h3>{E(item['role'])}</h3><p class="credential-org">{E(item['org'])}</p>
      <p>{E(duties)}</p>{link}</div></article>'''


def profile_content(prefix='../', heading='h1', skills_after_education=False):
    credentials = json.loads((ROOT / 'content/credentials.json').read_text())
    skills = json.loads((ROOT / 'content/skills.json').read_text())
    education = ''.join(
        f'<article><p class="eyebrow">{E(item["d"])}</p><h3>{E(item["t"])}</h3><p>{E(item["s"])}</p></article>'
        for item in credentials['education']
    )
    profile = [f'''<section class="section wrap about-section" id="about">
      <div class="about-intro"><{heading}>About me</{heading}>
        <p>I’m P. Lakshmi Chaitra, a third-year computer science student in Hyderabad. I study how models handle ambiguity in language and noise in quantum measurements.</p>
        <p>I’m looking for AI and machine learning research internships where I can turn ideas from papers into experiments and test the results.</p></div>
      <div class="timeline" id="education"><h2>Education</h2>{education}</div>
    </section>''']
    work_history = section('experience', 'Experience', 'experience-rows', (experience(item, prefix) for item in credentials['experience']))
    training = section('training', 'Training', 'training-list', (
        f'<article><div><h3>{E(item["n"])}</h3><p class="credential-org">{E(item["o"])}</p><p>{E(item["t"])}</p></div><span class="eyebrow">{E(item["d"])}</span></article>'
        for item in sorted(credentials['training'], key=end_month, reverse=True)
    ))
    skill_groups = section('skills', 'Technical skills', 'skills-matrix', (
        f'<article><h3>{E(group)}</h3><ul>' + ''.join(f'<li>{E(name)}</li>' for name in names) + '</ul></article>'
        for _, group, names in skills
    ))
    profile.extend([skill_groups, work_history, training] if skills_after_education
                   else [work_history, training, skill_groups])
    certs = []
    for item in sorted(credentials['certifications'], key=end_month, reverse=True):
        link = f'<a class="text-link" href="{E(item["url"])}">Verify credential ↗</a>' if item.get('url') else ''
        certs.append(f'''<article><div class="credential-meta">{E(item["d"])}</div>
          <h3>{E(item["n"])}</h3><p class="credential-org">{E(item["o"])}</p>{link}</article>''')
    profile.append(section('certifications', 'Certifications &amp; courses', 'credential-grid', certs))
    profile.append(f'''<section class="contact-section" id="contact"><div class="wrap contact-layout"><div>
      <h2>Contact</h2><a class="contact-email" href="mailto:chaitracollege@gmail.com">chaitracollege@gmail.com ↗</a></div>
      <div class="contact-links"><a href="{prefix}Lakshmi_Chaitra_Resume.pdf?v=fbeaa70e7d" download>Résumé ↓</a>
      <a href="https://github.com/LakshmiChaitra">GitHub ↗</a><a href="https://linkedin.com/in/chaitra-p-717157442">LinkedIn ↗</a></div>
    </div></section>''')
    return '\n'.join(profile)
