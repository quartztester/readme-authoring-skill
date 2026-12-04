import os, re, json, statistics

D = '/root/workspace/ar_readmes'
files = sorted(f for f in os.listdir(D) if f.endswith('.md') and not f.startswith(('arch__','tool__')))
manifest = json.load(open('/root/workspace/ar_manifest.json'))
descs = {f"{e['owner']}__{e['repo']}": e['desc'] for e in manifest['examples']}

SEC_PATTERNS = {
 'features': r'^#{1,3}.*\b(feature|what (?:it|this) does|capabilities)',
 'install': r'^#{1,3}.*\b(install|getting started|quick ?start|quickstart|setup|download|usage and installation)',
 'usage': r'^#{1,3}.*\b(usage|how to use|examples?|api|configuration|tutorial|walkthrough|guide)',
 'contributing': r'^#{1,3}.*\b(contribut|develop|hack on|build(ing)? (from|the))',
 'license': r'^#{1,3}.*\b(license|licence|copying)',
 'faq': r'^#{1,3}.*\b(faq|question)',
 'roadmap': r'^#{1,3}.*\b(roadmap|todo|plan|next steps|status)',
 'architecture': r'^#{1,3}.*\b(architecture|how it works|design|internals|structure|concept)',
 'acknowledge': r'^#{1,3}.*\b(acknowledge|credit|thanks|thank you|attribution|special thanks)',
 'sponsors': r'^#{1,3}.*\b(sponsor|donat|backer|funding|patreon|buy me a coffee|support)',
 'community': r'^#{1,3}.*\b(community|discord|chat|matrix|slack|telegram|contact|connect|social)',
 'docs_link': r'^#{1,3}.*\b(documentation|docs|wiki|resources|learn more|further reading|references)',
 'demo': r'^#{1,3}.*\b(demo|showcase|preview|screenshot|gallery|in action|live)',
 'motivation': r'^#{1,3}.*\b(why|motivation|philosophy|vision|goals?|story|background|problem)',
 'techstack': r'^#{1,3}.*\b(tech(stack|nologies)?|built with|stack|dependencies|built using)',
 'alternatives': r'^#{1,3}.*\b(alternative|comparison|versus| vs\.?|similar|prior art)',
 'toc': r'^#{1,3}.*\b(table of contents|contents|toc)',
 'starhist': r'^#{1,3}.*\b(star history|stars)',
 'deploy': r'^#{1,3}.*\b(deploy|docker|hosting|kubernetes|helm|install with docker)',
 'cite': r'^#{1,3}.*\b(cite|citation|publication|paper)',
 'tests': r'^#{1,3}.*\b(test|testing|coverage)',
 'troubleshoot': r'^#{1,3}.*\b(troubleshoot|common (issues|errors)|known issues|help)',
}

rows = []
heading_counter = {}
for f in files:
    p = os.path.join(D, f)
    t = open(p, encoding='utf-8', errors='ignore').read()
    lines = t.splitlines()
    low = t.lower()
    md = re.sub(r'```.*?```', '', t, flags=re.S)  # off code blocks for some counts
    badges = len(re.findall(r'img\.shields\.io|badge\.svg|badge\.flat|badge.svg|flat badge', md)) + len(re.findall(r'!\[[^\]]*badge', md))
    badges += t.count('badge.svg') + t.count('/badge.svg')
    badges = max(badges, len(re.findall(r'https?://(?:img\.shields\.io|badgen\.net|flat-badges|shields\.io|badge\.fury\.io)', md)))
    imgs = len(re.findall(r'!\[', md)) + len(re.findall(r'<img\b', md))
    gifs = len(re.findall(r'!\[[^\]]*\]\([^)]*\.gif', md, re.I)) + len(re.findall(r'<img[^>]*\.gif', md, re.I))
    html_div = 1 if re.search(r'<div\b|<p align|<h1 align|<table\b|<picture|<details|<summary|<a name|<kbd', t) else 0
    details = t.lower().count('<details')
    code_blocks = t.count('```') // 2 + len(re.findall(r'<pre|~~~', t))
    tables = len(re.findall(r'^\|.*\|\s*$', md, re.M))
    heads2 = [h.strip() for h in re.findall(r'^##\s+(.+)$', md, re.M)]
    for h in heads2:
        key = re.sub(r'[#*`\[\]()!:\-_—📌✨🚀📖⚡️🔥]+', '', h).strip().lower()
        key = re.sub(r'\s+', ' ', key)[:40]
        if key: heading_counter[key] = heading_counter.get(key, 0) + 1
    secs = {k: 1 if re.search(pat, md, re.M | re.I) else 0 for k, pat in SEC_PATTERNS.items()}
    h1s = re.findall(r'^#\s+(.+)$', md, re.M)
    first10 = "\n".join(lines[:10])
    rows.append(dict(
        file=f, stars=None, lines=len(lines), bytes=len(t.encode()),
        centered=1 if re.search(r'align=["\']?center|<div align|<p align', first10) else 0,
        lead_img=1 if re.search(r'!\[|<img|!\[image', first10) else 0,
        lead_badge=1 if re.search(r'badge|shields\.io', first10) else 0,
        badges=badges, imgs=imgs, gifs=gifs, html_div=html_div, details=details,
        code_blocks=code_blocks, tables=tables,
        h1_count=len(h1s), n_h2=len(heads2),
        emoji_in_head=1 if any(ord(c) > 0x2600 for h in heads2 for c in h) else 0,
        backtotop=1 if 'back to top' in low or '#readme' in low or '⬆' in t or '↑' in t or '🔝' in t else 0,
        starhist_url=1 if 'star-history' in low or 'star_history' in low else 0,
        toc=secs['toc'], video=1 if 'youtube' in low or 'youtu.be' in low or 'watch?v' in low else 0,
        license_word=1 if re.search(r'\b(MIT|GPL|Apache|BSD|AGPL|MPL|Unlicense|LGPL)', t) else 0,
        donate=1 if re.search(r'(sponsor|donate|patreon|opencollective|liberapay|ko-fi|buymeacoffee)', low) else 0,
        giscus_disc=1 if re.search(r'discord|telegram|slack|matrix|gitter|irc', low) else 0,        weblate=1 if re.search(r'weblate|crowdin|transifex', low) else 0,
        contrib_wall=1 if re.search(r'contributor(https?)|contrib\.rocks|contributors\.svg|all-contributors|opencollective贡献|contributors-image', low) or 'all-contributors' in low else 0,
        mermaid=1 if 'mermaid' in low else 0,
        t=t, **{('sec_'+k if k=='toc' else k):v for k,v in secs.items()}
    ))

for r in rows:
    r.pop('t')

n = len(rows)
def pct(k): return f"{100*sum(r[k] for r in rows)/n:.0f}%"
def med(k): return statistics.median(r[k] for r in rows)

summary = dict(n=n)
for k in ['lines','bytes','badges','imgs','gifs','code_blocks','tables','n_h2']:
    summary[k+'_med'] = med(k)
    summary[k+'_mean'] = round(statistics.mean(r[k] for r in rows), 1)
for k in ['centered','lead_img','lead_badge','html_div','backtotop','starhist_url','toc','video','license_word','donate','giscus_disc','weblate','contrib_wall','mermaid','emoji_in_head','details']:
    summary[k] = pct(k)
for k in SEC_PATTERNS: summary['sec_'+k] = pct(k)

print(json.dumps(summary, indent=1))
json.dump(rows, open('/root/workspace/ar_stats.json','w'))
top = sorted(heading_counter.items(), key=lambda x:-x[1])[:45]
print("\nTOP H2 HEADINGS:")
for h,c in top: print(f"{c:3d} {h}")
print("\nSIZE DIST: lines")
import collections
b = collections.Counter()
for r in rows:
    l=r['lines']
    b['<60' if l<60 else '60-120' if l<120 else '120-200' if l<200 else '200-350' if l<350 else '350+']+=1
print(dict(b))
