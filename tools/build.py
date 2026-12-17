import re, html
OUT='/home/claude/qm-multi/'
old=open('/home/claude/qm-site/index.html').read()

# concept build cards from the single-page version
a=old.index('<div class="grid">')
b=old.index('</article>\n    </div>\n  </div>\n</section>',a)+len('</article>\n    </div>')
grid=old[a:b]
grid=grid.replace('<article class="card a">','<article class="card a" id="lead-follow-up">').replace('<article class="card b">','<article class="card b" id="landing-page">').replace('<article class="card c">','<article class="card c" id="reel">').replace('href="#contact"','href="start.html"')

HOT=re.search(r'<script type="module">.*?</script>',old,re.S).group(0)

TEAMS=[
 dict(slug='dev-ai',file='dev-ai.html',name='Dev & AI',word='dev & ai',tone='t0',short='Software and automation'),
 dict(slug='media',file='media.html',name='Media',word='media',tone='t1',short='Edits and social content'),
 dict(slug='lead-ops',file='lead-ops.html',name='Lead Ops',word='lead ops',tone='t2',short='Pipeline and outreach'),
 dict(slug='closing',file='closing.html',name='Closing',word='closing',tone='t3',short='Sales and deal execution'),
]
E=lambda s:html.escape(s,quote=False)

def head(title,desc,active=None,extra=''):
    links=''.join(f'<a class="l" href="{t["file"]}"{" aria-current=\"page\"" if active==t["slug"] else ""}>{E(t["name"])}</a>' for t in TEAMS)
    links+=f'<a class="l" href="work.html"{" aria-current=\"page\"" if active=="work" else ""}>Work</a>'
    links+='<a class="l only-m" href="start.html">Start a project</a>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Outfit:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{extra}</head>
<body>
<a class="sr" href="#main">Skip to content</a>
<header class="site-head" id="top">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Quadra mint co, home"><img src="assets/mark.png" alt="" width="34" height="34"><span>quadra mint co<span class="d">.</span></span></a>
    <nav class="nav" aria-label="Main">
      <div class="links" id="links">{links}</div>
      <a class="btn" href="start.html">Start a project</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="links">Menu</button>
    </nav>
  </div>
  <div class="progress" aria-hidden="true"></div>
</header>
<main id="main">
'''

def foot(extra_js=''):
    cols=''.join(f'<a href="{t["file"]}">{E(t["name"])}</a>' for t in TEAMS)+'<a href="work.html">Work</a><a href="start.html">Start a project</a>'
    return f'''</main>
<footer>
  <div class="wrap">
    <div class="foot">
      <img src="assets/lockup.png" alt="Quadra mint co logo" width="629" height="525">
      <p class="mis">Build smarter business solutions. Create measurable impact. Enable growth.</p>
    </div>
    <nav class="cols" aria-label="Footer">{cols}</nav>
    <div class="fine"><span>2026 QUADRAMINT.CO, India</span><span>Code, content, leads, closed. Four teams, one complete pipeline.</span></div>
  </div>
</footer>
<script src="assets/site.js"></script>
{extra_js}</body>
</html>
'''

def band(title,btn='Start a project',href='start.html'):
    return f'''<section class="sec band"><div class="wrap in"><h2>{title}</h2><a class="btn" href="{href}">{btn}</a></div></section>
'''

# ---------------- HOME ----------------
def home():
    panels=''
    data={
     'dev-ai':('Dev &amp; AI','Software and automation',['Business websites and landing pages','E-commerce stores','Web apps and internal tools','AI agents and workflow automation','WhatsApp, CRM and API integrations'],'Hands every inquiry to Lead Ops with tracking attached.'),
     'media':('Media','Edits and social content',['Reels and YouTube Shorts','Clipping long videos into short ones','Thumbnails and graphic design','Branding and creative assets'],'Cuts the content Lead Ops publishes and promotes.'),
     'lead-ops':('Lead Ops','Pipeline and outreach',['Social media management','SEO and paid advertising','Lead generation and outreach','Follow-up automation','Campaign reporting'],'Passes qualified leads to Closing with their history.'),
     'closing':('Closing','Sales and deal execution',['Calls with qualified leads','Proposals, quotes and follow-ups','Handover of signed deals to delivery'],'Closes the loop back to Dev &amp; AI for the next build.')}
    for i,t in enumerate(TEAMS):
        n,sub,items,hand=data[t['slug']]
        lis=''.join(f'<li>{x}</li>' for x in items)
        panels+=f'''      <article class="panel {t['tone']}" data-open="{'true' if i==0 else 'false'}">
        <button class="tab" aria-expanded="{'true' if i==0 else 'false'}" aria-controls="p{i}"><span class="idx">{i+1}</span><span class="vname">{n}</span></button>
        <div class="cw" id="p{i}"><div class="in">
          <h3>{n}</h3><p class="sub">{sub}</p>
          <ul>{lis}</ul>
          <a class="more" href="{t['file']}">Read about {n}</a>
          <p class="hand">{hand}</p>
        </div></div>
      </article>
'''
    s=head('Quadramint.co','Home page of QUADRAMINT.CO, an Indian digital studio with four teams (Dev and AI, Media, Lead Ops, Closing) that run as one pipeline. Animated pipeline hero, expanding team panels, a teaser of working concept builds, a path picker and a project brief. Mint green and charcoal on off-white, geometric lowercase type.')
    s+='''<section class="hero" id="hero">
  <div class="wrap hero-grid">
      <h1 class="pipe" aria-label="Code. Content. Leads. Closed.">
        <span class="stage" style="--i:0" aria-hidden="true"><i class="node"></i><span class="mask"><span class="word">code</span><span class="dot">.</span></span></span>
        <span class="stage" style="--i:1" aria-hidden="true"><i class="node"></i><span class="mask"><span class="word">content</span><span class="dot">.</span></span></span>
        <span class="stage" style="--i:2" aria-hidden="true"><i class="node"></i><span class="mask"><span class="word">leads</span><span class="dot">.</span></span></span>
        <span class="stage" style="--i:3" aria-hidden="true"><i class="node"></i><span class="mask"><span class="word">closed</span><span class="dot">.</span></span></span>
      </h1>
      <div class="hero-copy">
      <p class="hero-sub">Quadramint is four teams on one pipeline: developers, editors, lead operators and closers. You brief us once, and the work moves from team to team without you carrying it.</p>
      <div class="cta-row">
        <a class="btn" href="start.html">Start a project</a>
        <a class="btn ghost" href="#teams">Meet the four teams</a>
      </div>
      <p class="status"><i aria-hidden="true"></i>Based in India. Taking on our first clients now, with founders on every project.</p>
    </div>
    <div class="mark-col" aria-hidden="true">
      <span class="crop a"></span><span class="crop b"></span><span class="crop c"></span><span class="crop d"></span>
      <img class="hmark" id="heroMark" src="assets/mark.png" alt="" width="387" height="388">
    </div>
  </div>
  <div class="xh" id="xh" aria-hidden="true"><i class="h"></i><i class="v"></i><b id="xhv">x 0  y 0</b></div>
</section>

<section class="sec" id="teams" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <h2>Four teams. Each one ships on its own.</h2>
      <p>Hire one team or all four. They share briefs, files and one calendar, so a website from Dev &amp; AI reaches Lead Ops with its tracking already in place.</p>
    </div>
    <div class="panels" id="panels">
'''+panels+'''    </div>
  </div>
</section>

<section class="sec builds" id="builds">
  <div class="wrap">
    <div class="sec-head">
      <h2>Concept builds you can use right now.</h2>
      <p>We have no client case studies yet and won't invent any. These are our own concept builds, each labeled. Real client projects replace them as we ship.</p>
    </div>
    <div class="tz">
      <a href="work.html#lead-follow-up"><b>A new lead gets a reply in seconds</b><span>WhatsApp qualifies the lead, books a call and sets the CRM stage.</span><em>Dev &amp; AI with Lead Ops</em></a>
      <a href="work.html#landing-page"><b>A landing page that asks for one thing</b><span>One offer, three reasons, one form. Scrolls on hover.</span><em>Dev &amp; AI</em></a>
      <a href="work.html#reel"><b>A 15 second reel, cut on a timeline</b><span>Hook, steps, offer, with captions that change as you play it.</span><em>Media</em></a>
    </div>
    <div class="tz-foot"><a class="btn ghost" href="work.html">Open the concept builds</a></div>
  </div>
</section>

<section class="sec start" id="start">
  <div class="wrap">
    <div class="sec-head">
      <h2>You don't need all four teams on day one.</h2>
      <p>Pick the sentence that sounds like your business. We show where we'd start, and what you would have in your hands first.</p>
    </div>
    <fieldset class="opts" id="opts" style="border:0;margin:0;padding:0">
      <legend class="sr">Where is your business today?</legend>
      <div class="opt"><input type="radio" name="sit" id="sit-1" value="nosite" checked><label for="sit-1">I have no website yet</label></div>
      <div class="opt"><input type="radio" name="sit" id="sit-2" value="nolead"><label for="sit-2">I have a site, but no inquiries</label></div>
      <div class="opt"><input type="radio" name="sit" id="sit-3" value="cold"><label for="sit-3">Inquiries arrive, then go cold</label></div>
      <div class="opt"><input type="radio" name="sit" id="sit-4" value="post"><label for="sit-4">I post when I find the time</label></div>
    </fieldset>
    <div class="path" aria-live="polite">
      <div class="chain-wrap"><div class="chain" id="chain"></div></div>
      <div class="first"><h4>First thing you receive</h4><p id="first"></p><p class="why" id="why"></p></div>
    </div>
  </div>
</section>
'''+band('Tell us what you need.')
    s+=foot()
    return s

# ---------------- TEAM PAGES ----------------
T={
'dev-ai':dict(
 title='Dev & AI at Quadramint',
 desc='Dev and AI team page for QUADRAMINT.CO: websites, landing pages, e-commerce, web apps, internal tools, AI agents, WhatsApp and CRM automation. Shows services, how a project runs and where the team hands off in the pipeline.',
 sub='We build the websites, tools and automations a business runs on, and wire them to the rest of the pipeline.',
 h2='What we build',lead='Pick one thing or a stack of them. Every build ends with a form, a number or a message that reaches a person.',
 groups=[('Websites and stores',[('Business websites','Multi-page sites that explain what you sell and make it easy to ask for it.'),('Landing pages','One page for one offer, with a form that sends every enquiry somewhere you check.'),('E-commerce stores','A catalogue, a cart and payments, set up so you can update products yourself.')]),
  ('Software and tools',[('Web applications','Customer portals, booking systems and dashboards built around how you work.'),('Internal tools','The spreadsheet that runs your business, rebuilt with logins and history.'),('Custom business software','When no off-the-shelf tool fits, we build the one that does.')]),
  ('AI and automation',[('AI agents','Assistants that answer common questions and pass the rest to a person.'),('WhatsApp automation','Replies, reminders and bookings inside the app your customers already use.'),('CRM and workflow automation','Leads, follow-ups and tasks move between tools without copy and paste.'),('API integrations','Connect the tools you already pay for so they share data.')])],
 note=None,
 steps=[('Scope call','We write down what gets built, what doesn\'t, and the price. Work starts after you agree.'),('Build in view','You see working pages while we build, not one reveal at the end.'),('Launch','Domain, forms and tracking go live, and we test every form end to end.'),('Handover','Lead Ops gets the tracking. You get the files, the logins and a walkthrough.')],
 prev=None,prevtxt=('You','A brief and the tools you use today. We start from what you already have.'),
 nxt=('media','Media','Once the site is live, Media makes the content that fills it, in the same colors and type.'),
 demo=('See a concept build','work.html#landing-page'),ctaTitle='Need a website, a tool or an automation?'),
'media':dict(
 title='Media at Quadramint',
 desc='Media team page for QUADRAMINT.CO: short-form video, Reels and Shorts, content clipping, thumbnails, graphic design and branding. Shows services, how a batch runs and where the team hands off in the pipeline.',
 sub='We edit the videos and design the graphics that keep a business visible, on a rhythm you can keep.',
 h2='What we make',lead='Send us raw footage or a brand and we return files that are ready to post.',
 groups=[('Video',[('Reels and Shorts','Short vertical videos cut for Instagram and YouTube, with captions and a hook in the first seconds.'),('Content clipping','Long videos, podcasts and webinars cut into short clips worth posting.')]),
  ('Design',[('Thumbnails','Covers that make people click, in your brand\'s colors and type.'),('Graphic design','Posts, carousels, flyers and ads that look like one brand.'),('Branding','Logo, colors, type and a one-page guide, so everything after it matches.'),('Creative assets','Reusable templates, so the next post takes minutes.')])],
 note=None,
 steps=[('Brief and footage','You send raw footage and examples you like. We agree the format and the posting rhythm.'),('First cut','One sample video before we cut the rest, so the style is fixed early.'),('Revisions','Changes are collected in one place and made together.'),('Delivery','Files in every format you need, with captions and a posting calendar.')],
 prev=('dev-ai','Dev & AI','Your site, brand colors and the offers it promotes, so content matches the pages.'),prevtxt=None,
 nxt=('lead-ops','Lead Ops','Finished videos and graphics, with captions and a calendar, ready to publish and promote.'),
 demo=('See a concept build','work.html#reel'),ctaTitle='Need content that gets posted?'),
'lead-ops':dict(
 title='Lead Ops at Quadramint',
 desc='Lead Ops team page for QUADRAMINT.CO: social media management, SEO, paid advertising, lead generation, follow-up automation and reporting. Shows services, how a month runs and where the team hands off in the pipeline.',
 sub='We bring enquiries in, reply to them fast and report what happened, so you know which channel is working.',
 h2='What we run',lead='One team owns the whole path from a stranger seeing you to a qualified lead.',
 groups=[('Getting seen',[('Social media management','A posting calendar, publishing, and replies to comments and messages.'),('SEO','Fix what stops your site showing up for what customers search, then publish pages that match those searches.'),('Paid advertising','Search and social campaigns with a budget you approve and a clear goal, such as calls booked.')]),
  ('Getting enquiries',[('Lead generation','Outreach to businesses that match your ideal customer, run from one list with tracked replies.'),('Follow-up automation','Every enquiry gets a prompt reply, and the next person who needs to act gets a reminder.')]),
  ('Knowing what worked',[('Reporting','A monthly summary of leads, cost per lead and what changed, in plain language.')])],
 note='We do not promise rankings, follower counts or sales. We promise a plan, regular work and reports that show what happened.',
 steps=[('Audit','We look at your site, profiles, ads and past enquiries to find where people drop out.'),('Plan','One page: channels, budget, what we publish and what counts as a good month.'),('Run','We publish, advertise and follow up. Replies go to Closing as they come in.'),('Report','Each month: leads, cost per lead, what worked and what we change.')],
 prev=('media','Media','Finished videos and graphics with captions and a posting calendar.'),prevtxt=None,
 nxt=('closing','Closing','Qualified leads, with the conversation history attached.'),
 demo=('See a concept build','work.html#lead-follow-up'),ctaTitle='Need more of the right enquiries?'),
'closing':dict(
 title='Closing at Quadramint',
 desc='Closing team page for QUADRAMINT.CO: calls with qualified leads, proposals and quotes, follow-up and handover of signed deals to delivery. Shows services, how a deal moves and where the team connects in the pipeline.',
 sub='We talk to qualified leads, write the proposal and hand signed work to the team that delivers it.',
 h2='What we handle',lead='The step between an interested lead and a signed project, so nothing goes quiet.',
 groups=[('From lead to signed',[('Lead calls','A call with each qualified lead to confirm the need, the budget and the timing.'),('Proposals and quotes','A written scope and price that matches what was discussed on the call.'),('Follow-up','A steady rhythm of check-ins, so no interested lead goes quiet.'),('Handover','Signed work goes to the right team with the full conversation attached.')])],
 note=None,
 steps=[('Qualify','We check each lead against your ideal customer before anyone books a call.'),('Call','A short call to confirm need, budget and timing.'),('Propose','A written scope and price, sent after the call.'),('Hand over','Signed work moves to delivery with everything the client already told us.')],
 prev=('lead-ops','Lead Ops','Qualified leads with their history: where they came from and what they asked.'),prevtxt=None,
 nxt=('dev-ai','Dev & AI','Signed deals return to Dev & AI for the next build, and the pipeline starts again.'),
 demo=None,ctaTitle='Need someone to close the deals you already attract?'),
}

def team(t,i):
    d=T[t['slug']]
    rail=''
    for j,x in enumerate(TEAMS):
        cls='cur' if j==i else ('done' if j<i else 'next')
        inner=f'<b>{E(x["name"])}</b><small>{E(x["short"])}</small>'
        node=f'<span class="n">{inner}</span>' if j==i else f'<a href="{x["file"]}">{inner}</a>'
        rail+=f'<li class="{cls}" style="--k:{j}"><i></i>{node}</li>'
    word=E(t['word'])
    s=head(d['title'],d['desc'],active=t['slug'])
    cta2=f'<a class="btn ghost" href="{d["demo"][1]}">{d["demo"][0]}</a>' if d['demo'] else ''
    s+=f'''<section class="thero">
  <div class="wrap thero-grid">
    <div>
      <h1 class="tname" aria-label="{E(t['name'])}"><span class="mask" aria-hidden="true"><span class="word">{word}</span><span class="dot">.</span></span></h1>
      <p class="tsub">{E(d['sub'])}</p>
      <div class="cta-row"><a class="btn" href="start.html#{t['slug']}">Brief this team</a>{cta2}</div>
    </div>
    <aside class="rail-panel {t['tone']}" aria-label="Where this team sits in the pipeline">
      <h2>Where it sits in the pipeline</h2>
      <ol class="rail">{rail}</ol>
    </aside>
  </div>
</section>

<section class="sec tight">
  <div class="wrap split">
    <div><h2>{E(d['h2'])}</h2><p class="lead">{E(d['lead'])}</p></div>
    <div>
'''
    for g,items in d['groups']:
        s+=f'      <div class="grp"><h3>{E(g)}</h3>'
        for n,tx in items:
            s+=f'<div class="svc"><b>{E(n)}</b><p>{E(tx)}</p></div>'
        s+='</div>\n'
    if d['note']:
        s+=f'      <p class="note-box">{E(d["note"])}</p>\n'
    s+='''    </div>
  </div>
</section>

<section class="sec builds">
  <div class="wrap">
    <div class="sec-head"><h2>How a project runs</h2><p>Four steps, in this order. Scope and price are agreed in writing before any work starts.</p></div>
    <ol class="steps">
'''
    for n,tx in d['steps']:
        s+=f'      <li><b>{E(n)}</b><p>{E(tx)}</p></li>\n'
    s+='''    </ol>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2>Where it connects</h2><p>Each team receives from the one before it and hands to the next, so you don't relay anything.</p></div>
    <div class="pager">
'''
    if d['prev']:
        ps,pn,pt=d['prev'];tone=[x for x in TEAMS if x['slug']==ps][0]
        s+=f'      <a class="pg-link {tone["tone"]}" href="{tone["file"]}"><small>Comes in from</small><b>{E(pn)}</b><p>{E(pt)}</p></a>\n'
    else:
        pn,pt=d['prevtxt']
        s+=f'      <div class="pg-plain"><small>Comes in from</small><b>{E(pn)}</b><p>{E(pt)}</p></div>\n'
    ns,nn,nt=d['nxt'];tone=[x for x in TEAMS if x['slug']==ns][0]
    s+=f'      <a class="pg-link {tone["tone"]}" href="{tone["file"]}"><small>Goes out to</small><b>{E(nn)}</b><p>{E(nt)}</p></a>\n'
    s+='''    </div>
  </div>
</section>
'''+band(E(d['ctaTitle']),'Brief this team',f'start.html#{t["slug"]}')
    s+=foot()
    return s

# ---------------- WORK ----------------
def work():
    s=head('Work at Quadramint','Work page for QUADRAMINT.CO showing three labeled concept builds: a WhatsApp lead follow-up with a CRM stage, a landing page that scrolls on hover, and a 15 second reel on an editing timeline, plus an open slot for the first client project.',active='work')
    s+='''<section class="page-head"><div class="wrap">
  <h1>concept builds.</h1>
  <p>We have no client case studies yet and won't invent any. These are our own concept builds, each labeled and each working. Real client projects replace them as we ship.</p>
</div></section>
<section class="sec tight builds" style="padding-bottom:clamp(72px,10vw,136px)">
  <div class="wrap">
'''+grid+'''
  </div>
</section>
'''+band('Want yours to be the first real one?')
    s+=foot()
    return s

# ---------------- START ----------------
def start():
    s=head('Start a project with Quadramint','Start a project page for QUADRAMINT.CO. A short form builds a written project brief from your name, business, the teams you need, timing and notes, which you can copy and send.',active='start')
    s+='''<section class="sec" style="padding-top:clamp(32px,6vh,80px)">
  <div class="wrap contact-grid">
    <div>
      <h2>Tell us what you need.</h2>
      <p class="lead">Fill this in and you get a written brief to send us. Short is fine. We will propose a scope and a price before any work begins.</p>
    </div>
    <form id="form" autocomplete="off">
      <div class="two">
        <div class="f"><label for="f-name">Your name</label><input type="text" id="f-name" placeholder="Name"></div>
        <div class="f"><label for="f-biz">Business</label><input type="text" id="f-biz" placeholder="What you run"></div>
      </div>
      <fieldset class="f"><legend>Which teams do you need?</legend>
        <div class="checks">
          <span><input type="checkbox" id="t-dev" value="Dev &amp; AI"><label for="t-dev">Dev &amp; AI</label></span>
          <span><input type="checkbox" id="t-med" value="Media"><label for="t-med">Media</label></span>
          <span><input type="checkbox" id="t-lead" value="Lead Ops"><label for="t-lead">Lead Ops</label></span>
          <span><input type="checkbox" id="t-close" value="Closing"><label for="t-close">Closing</label></span>
          <span><input type="checkbox" id="t-unsure" value="Not sure yet"><label for="t-unsure">Not sure yet</label></span>
        </div>
      </fieldset>
      <div class="f"><label for="f-when">When do you want to start?</label>
        <select id="f-when"><option>Within a month</option><option>In one to three months</option><option>Just exploring</option></select></div>
      <div class="f"><label for="f-note">What should we know?</label><textarea id="f-note" placeholder="The problem, the deadline, links to what you have today"></textarea></div>
      <div><div class="brief" id="brief" aria-live="polite"></div></div>
      <div class="actions">
        <button class="btn" id="copy" type="button">Copy brief</button>
        <a class="btn ghost" id="mail" href="#" hidden>Email this brief</a>
        <a class="btn ghost" id="wa" href="#" hidden>Send on WhatsApp</a>
        <span class="note" id="note" role="status"></span>
      </div>
    </form>
  </div>
</section>
'''
    s+=foot(HOT+'\n')
    return s

open(OUT+'index.html','w').write(home())
for i,t in enumerate(TEAMS): open(OUT+t['file'],'w').write(team(t,i))
open(OUT+'work.html','w').write(work())
open(OUT+'start.html','w').write(start())
print('built')
