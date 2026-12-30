import hashlib, os, sys
OUT = sys.argv[1]

def asset_url(name):
    digest = hashlib.sha256(open(os.path.join(OUT, name), 'rb').read()).hexdigest()[:12]
    return f'/{name}?v={digest}'

CSS_URL = asset_url('styles.css')
JS_URL = asset_url('site.js')

ARROW = '<svg class="arrow" role="img" aria-label="to"><use href="#arrow"/></svg>'
ARROW_H = '<svg class="arrow" aria-hidden="true"><use href="#arrow"/></svg>'
DOWN = '<svg class="arrow down" aria-hidden="true"><use href="#arrow"/></svg>'

SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="arrow" viewBox="0 0 26 20">
    <path d="M1.5 10h22M15 2l8.5 8-8.5 8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
  </symbol>
  <symbol id="ok" viewBox="0 0 20 20">
    <circle cx="10" cy="10" r="9" fill="#1F6B45"/><path d="M5.8 10.4l2.8 2.8 5.6-6" fill="none" stroke="#F4EEDC" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </symbol>
  <symbol id="hold" viewBox="0 0 20 20">
    <circle cx="10" cy="10" r="9" fill="#B3311B"/><path d="M10 5.4v5.4" stroke="#F4EEDC" stroke-width="2.2" stroke-linecap="round"/><circle cx="10" cy="14.2" r="1.3" fill="#F4EEDC"/>
  </symbol>
</svg>'''

def head(title, desc, path, body_class):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://hunkoyura.com{path}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://hunkoyura.com{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://hunkoyura.com/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://hunkoyura.com/og.jpg">
<meta name="theme-color" content="#0B0B0C" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#F1F1EC" media="(prefers-color-scheme: light)">
<meta name="color-scheme" content="dark light">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script>try{{var t=localStorage.getItem('theme');if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<link rel="preload" href="/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{CSS_URL}">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-8R37BRJNRV"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());

  gtag('config', 'G-8R37BRJNRV');
</script>
</head>
<body class="{body_class}">

{SPRITE}

<a class="skip" href="#main">Skip to content</a>

<header class="top">
  <div class="wrap top-in">
    <a class="name" href="/"><span class="mark" aria-hidden="true">YH</span>Yurii Hunko</a>
    <nav aria-label="Site">
      <a href="/#tools">Tools</a>
      <a href="/#contact">Contact</a>
      <button type="button" class="theme" id="theme-toggle" aria-label="Switch theme">Light</button>
    </nav>
  </div>
</header>
'''

FOOT = f'''
<script src="{JS_URL}"></script>
</body>
</html>
'''

def beats(rows, caption):
    return ''.join(
        f'<div class="beat"><div class="when"><b>{k}</b>{t}</div>'
        f'<div><div class="say">{say}</div><span class="screen">On screen: {scr}</span></div></div>'
        for t, k, say, scr in rows) + f'<p class="note">Caption: {caption}</p>'

CALM = beats([
  ('0:00', 'Hook', 'I stopped buying water on the go a while back. This is why.', 'No more plastic bottles'),
  ('0:04', 'Body', 'This is Pebble. I fill it at home in the morning and it is still cold when I head back in the evening.', 'Cold all day'),
  ('0:16', 'Proof', 'I left it in the car at noon on purpose. The ice was still there at six.', 'Ice at 6 pm'),
  ('0:24', 'CTA', 'Code MILA gets you a discount. The link is in my bio.', 'Code MILA'),
], 'Cold water from morning to evening. Code MILA. #ad #pebblepartner')

SHOT_ROWS = [('Views','48,200'),('Reach','31,900'),('Likes','3,410'),('Comments','126'),('Shares','284'),('Saves','512')]
SHOT_IN = '<div class="who"><i></i>Creator A, Reel</div>' + ''.join(f'<div class="line"><span>{k}</span><b>{v}</b></div>' for k, v in SHOT_ROWS)
SHOT_OUT = '<div class="metrics">' + ''.join(f'<div><span>{k}</span><b>{v}</b></div>' for k, v in SHOT_ROWS) + '</div>' + \
  '<div class="verdict"><svg aria-hidden="true"><use href="#ok"/></svg><div><strong>Passed. Added to the campaign report.</strong><ul><li>Engagement rate 13.6% of reach</li></ul></div></div>'

MAILS = [
  ('Anna', 'Sounds great, I am in. When do you need the first draft?'),
  ('Tomas', 'My rate for a 30 second TikTok is 400 EUR, usage rights are extra.'),
  ('Ines', 'Thanks for thinking of me, but I am fully booked until spring.'),
  ('Growth Team', 'Boost your followers fast!!! Limited offer inside'),
]
MAIL_LIST = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-i="{i}"><b>{f}</b><span>{t}</span></button>' for i, (f, t) in enumerate(MAILS))
MAIL_OUT = '<div class="tagline"><span class="tag">Interested</span><span class="tag soft">High priority</span></div>' + \
  '<div class="row" style="border-top:0"><span>Message</span><span>Sounds great, I am in. When do you need the first draft?</span></div>' + \
  '<div class="row"><span>Pulled out</span><span>Asks for the draft deadline</span></div>' + \
  '<div class="draft"><small>Draft reply</small>Hi Anna, glad you are in. I will send the brief today. The first draft is due <em>deadline needed from you</em>.</div>' + \
  '<p class="note">Draft saved in Gmail, logged to the sheet. Not sent.</p>'

def name_html(t):
    if t.get('lead'):
        return f'<span class="name-lead">{t["lead"]}</span> <em>{t["mark"]}</em>'
    return f'<em>{t["mark"]}</em>'

TOOLS = [
 dict(slug='brief-to-script', name='First Take', lead='First', mark='Take', plain='Brief in. Script out.',
  status='Live', wip=False,
  title='First Take: a first script draft in the creator\'s voice, by Yurii Hunko',
  line='A brand brief and a creator\'s tone in. A first script draft out. I still edit it before it goes out.',
  desc='First Take turns a brand brief and a creator\'s tone into a first script draft: hook, body, proof and call to action. Live, and I still make the final edit.',
  lede='Give me a brand brief and a creator\'s tone, and I get back a first script draft on a timeline: hook, body, proof and call to action, with on-screen text, a caption and hashtags. I still edit it. Usually the hook.',
  inp='A brand brief and a creator\'s tone', out='A first script draft',
  facts=[('Modes','One creator, a whole batch in one pass, or saved presets for creators you work with often'),
         ('Export','Google Docs or a .doc file'),
         ('Safety net','Falls back to local templates when the AI is unavailable, so it never returns nothing'),
         ('Built with','Cloudflare Workers, Claude API')],
  specimen=f'''    <div class="specimen">
      <div class="win-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="win-title">First Take</span><span class="win-kind">Interactive demo</span></div>
      <div class="specimen-bar">
        <div class="picker" id="style-picker">
          <span>Creator tone</span>
          <button type="button" aria-pressed="true" data-style="calm">Calm, talks to camera</button>
          <button type="button" aria-pressed="false" data-style="fast">Fast, jump cuts</button>
          <button type="button" aria-pressed="false" data-style="dry">Dry humor</button>
        </div>
        <span class="sample">Sample data</span>
      </div>
      <div class="flow">
        <div class="paper in">
          <h3>Brief</h3>
          <div class="row"><span>Brand</span><span>Pebble, a reusable bottle</span></div>
          <div class="row"><span>Platform</span><span>Reels, 30 seconds</span></div>
          <div class="row"><span>Message</span><span>Keeps drinks cold all day</span></div>
          <div class="row"><span>CTA</span><span>Promo code push</span></div>
          <div class="row"><span>Tone</span><span id="tone-echo">Calm, talks to camera</span></div>
          <p class="note">Same brief, different creator. Change the tone and the script is rewritten in their voice.</p>
        </div>
        ARROWH
        <div class="paper out" aria-live="polite">
          <h3>Script draft</h3>
          <div class="swap" id="script-out">{CALM}</div>
        </div>
      </div>
    </div>''',
  actions='''    <div class="actions">
      <a class="open" href="https://brief-to-script.hunkoyura.workers.dev/" target="_blank" rel="noopener">Open the app ARROWH</a>
      <a class="src" href="https://github.com/hunkoyura-ops/brief-to-script" target="_blank" rel="noopener">View source on GitHub</a>
    </div>''',
  story=[
   ('Why it exists', '<p>One creator script used to take me 15 to 20 minutes. Every creator on a campaign needs their own, in their own voice. The brief stays the same. Only the voice changes.</p><p>That is repetitive work with a clear pattern, so I built a tool for it.</p>'),
   ('What goes in, what comes out', '<p>You set the brand or product, the key message, the platform (Stories, TikTok, Reels or Shorts), the video length (15, 30 or 60 seconds), the creator\'s tone and the call to action: a soft mention, a promo code push, link in bio or an app install.</p><p>Back comes a script on a timeline. Each beat has the spoken line and a cue for on-screen text. A caption and hashtags come with it. Drafts can be saved to a library, opened in Google Docs or downloaded as a .doc file.</p>'),
   ('Decisions I made', '<ul><li><b>It never returns nothing.</b> Requests go through my own backend, a Cloudflare Worker that calls the Claude API. If the AI is unavailable, the tool falls back to local templates.</li><li><b>The script has to fit the clock.</b> The prompt holds the text to a speaking-pace budget for the chosen length.</li><li><b>No invented facts.</b> The model may not make up claims about the product that are not in the brief.</li><li><b>Disclosure stays a human job.</b> The tool reminds you about the paid partnership label or #ad, and does not add it for you.</li><li><b>A draft is a draft.</b> I still edit every one before it goes out, usually the hook.</li></ul>')]),
 dict(slug='post-to-report', name='Receipts', lead='', mark='Receipts', plain='Screenshot in. Report out.',
  status='Live, team access', wip=False,
  title='Receipts: creator screenshots into a campaign report, by Yurii Hunko',
  line='Numbers from a creator\'s screenshot, filed into the campaign report. Suspicious ones are held back.',
  desc='Receipts reads post stats from creator screenshots, holds impossible numbers for manual review and builds the campaign report for the brand.',
  lede='Creators send screenshots of their stats. I used to retype the numbers. This reads views, reach, likes, comments, shares and saves, and builds the campaign report for the brand. Anything that can\'t be true is held back for a person to check, with the reason attached.',
  inp='A screenshot of a creator\'s stats', out='A checked campaign report',
  facts=[('Reads','Views, reach, likes, comments, shares, saves'),
         ('Two views','By campaign, with totals and a written summary. By creator, across every campaign they did'),
         ('Checks','Likes above views, engagement over 100%, reach far beyond the follower count'),
         ('Built with','Node.js, Claude Vision, Railway. Creator profiles are plain arithmetic, no AI call')],
  specimen=f'''    <div class="specimen">
      <div class="win-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="win-title">Receipts</span><span class="win-kind">Interactive demo</span></div>
      <div class="specimen-bar">
        <div class="picker" id="shot-picker">
          <span>Screenshot</span>
          <button type="button" aria-pressed="true" data-shot="clean">Reads cleanly</button>
          <button type="button" aria-pressed="false" data-shot="odd">Misread numbers</button>
        </div>
        <span class="sample">Sample data</span>
      </div>
      <div class="flow">
        <div class="paper in">
          <h3>Screenshot from the creator</h3>
          <div class="shot swap" id="shot-in">{SHOT_IN}</div>
        </div>
        ARROWH
        <div class="paper out" aria-live="polite">
          <h3>What the tool recorded</h3>
          <div class="swap" id="shot-out">{SHOT_OUT}</div>
        </div>
      </div>
    </div>''',
  actions='''    <div class="actions">
      <a class="open" href="https://post-tracker-simple-production.up.railway.app" target="_blank" rel="noopener">Open the app ARROWH</a>
      <a class="src" href="https://github.com/hunkoyura-ops/post-tracker-simple" target="_blank" rel="noopener">View source on GitHub</a>
    </div>
    <p class="aside">The tool asks you to sign in. Access is limited to my team.</p>''',
  story=[
   ('Why it exists', '<p>Creators send screenshots of their stats, and I used to retype the numbers into a spreadsheet. It is slow, and one mistyped digit ends up in a report the brand reads.</p>'),
   ('What goes in, what comes out', '<p>You upload the screenshot. The tool reads views, reach, likes, comments, shares and saves, and files them under the campaign and the creator.</p><p>The campaign view shows total views and reach, the average engagement rate and a written conclusion: top performers, anomalies, recommendations. The creator view is a profile across every campaign, with each post and its engagement rate, so you can see who delivers every time, not only once.</p>'),
   ('Decisions I made', '<ul><li><b>A recognition error must not reach the brand.</b> Every reading passes a validation layer. More likes than views, engagement above 100%, reach more than 20 times the follower count, a negative value: any of these sends the record to a manual review queue with the reason written out.</li><li><b>Clean records go straight through.</b> The queue only holds what needs a person.</li><li><b>No reach metric, no guess.</b> If the tool cannot read views, reach or impressions at all, it asks for manual input.</li><li><b>Creator profiles use no AI.</b> They are local arithmetic, so they open instantly and cost nothing in API quota.</li></ul>')]),
 dict(slug='inbox-to-triage', name="Who's In", lead="Who's", mark='In', plain='Replies in. Drafts out.',
  status='Live in n8n', wip=False,
  title="Who's In: creator replies sorted, draft answers in Gmail, by Yurii Hunko",
  line='Which creators are interested, negotiating or out, with a draft answer left in Gmail. Nothing is sent without me.',
  desc="Who's In sorts creator replies by intent, extracts prices and deadlines, and leaves a draft answer in Gmail. Nothing is sent without me.",
  lede='After outreach the replies pile up and the good ones get lost. This sorts each one by what the creator wants, pulls out the specifics and leaves a draft answer in Gmail. Nothing is sent without me.',
  inp='A pile of creator replies', out='Sorted replies and draft answers',
  facts=[('Sorts into','Interested, negotiating, question, declined, spam'),
         ('Pulls out','Quoted prices, deadlines, open questions'),
         ('Guardrails','The model may not invent budgets or dates. A malformed answer gets logged, the flow keeps running'),
         ('Built with','n8n, Claude API, Gmail, Google Sheets')],
  specimen=f'''    <div class="specimen">
      <div class="win-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="win-title">Who's In</span><span class="win-kind">Interactive demo</span></div>
      <div class="specimen-bar">
        <span>Pick a reply</span>
        <span class="sample">Sample data</span>
      </div>
      <div class="flow">
        <div class="paper in">
          <h3>Replies in the inbox</h3>
          <div class="mails" id="mails">{MAIL_LIST}</div>
        </div>
        ARROWH
        <div class="paper out" aria-live="polite">
          <h3>Sorted reply</h3>
          <div class="swap" id="mail-out">{MAIL_OUT}</div>
        </div>
      </div>
    </div>''',
  actions='''    <p class="aside">Runs inside my own n8n workspace, so there is no public link. <a class="src" href="https://github.com/hunkoyura-ops/Inbox-Triage" target="_blank" rel="noopener">View the workflow on GitHub</a></p>''',
  story=[
   ('Why it exists', '<p>After creator outreach, dozens of replies land in the inbox. Some creators are interested, some negotiate the price, some decline, some write off-topic. Sorting them by hand is half an hour a day of reading and copying into a spreadsheet, and the hot replies get lost among the rest.</p>'),
   ('The flow, step by step', '<ol><li>Gmail picks up a new email with the creators label.</li><li>Claude classifies the intent, sets a priority and extracts the creator\'s name, quoted prices, deadlines and questions.</li><li>A switch branches by category.</li><li>For substantive replies, Claude writes a draft answer. Declines and spam skip this step.</li><li>The result is logged to a Google Sheet.</li><li>The draft is saved to Gmail Drafts.</li></ol>'),
   ('Decisions I made', '<ul><li><b>A draft, not an auto-send.</b> Automating the last step is easy, but a mistake in a conversation with a creator costs more than the minute saved.</li><li><b>Direct API calls instead of ready-made nodes.</b> Claude is called through an HTTP request, which gives full control over the prompt and parameters.</li><li><b>Errors are handled, not hoped away.</b> If the model returns something other than JSON, the flow logs the problem and keeps running. The switch has a fallback for an unexpected category.</li><li><b>No invented terms.</b> The model is forbidden to make up budgets, deadlines or conditions that are not in the email. What is missing gets marked as needing clarification.</li></ul>')]),
 dict(slug='search-to-shortlist', name='Casting Call', lead='Casting', mark='Call', plain='Criteria in. Shortlist out.',
  status='In progress', wip=True,
  title='Casting Call: campaign criteria into a ranked creator list, by Yurii Hunko',
  line='Campaign criteria toward a ranked list of creators worth writing to. Still being built.',
  desc='Casting Call is a creator search tool in progress: campaign criteria in, a ranked shortlist of creators out.',
  lede='Building a shortlist by hand means hours of scrolling. This takes the criteria for a campaign and is being built to return a ranked list of creators worth writing to. It is not finished. The preview shows the intended result.',
  inp='Campaign criteria', out='A ranked shortlist, best fit first',
  facts=[('Takes','Platform, niche, audience size, engagement rate, location'),
         ('Returns','A ranked list, best fit first'),
         ('Status','Being built. The preview shows the intended result')],
  specimen=f'''    <div class="specimen">
      <div class="win-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="win-title">Casting Call</span><span class="win-kind">Design preview</span></div>
      <div class="specimen-bar">
        <span class="dup-label">Design preview</span>
        <span class="sample">Sample data</span>
      </div>
      <div class="flow">
        <div class="paper in">
          <h3>Criteria</h3>
          <div class="row"><span>Platform</span><span>TikTok</span></div>
          <div class="row"><span>Niche</span><span>Fitness</span></div>
          <div class="row"><span>Audience</span><span>10K to 50K</span></div>
          <div class="row"><span>Engagement</span><span>Above 4%</span></div>
          <div class="row"><span>Location</span><span>Poland</span></div>
        </div>
        ARROWH
        <div class="paper out">
          <h3>Shortlist, best fit first</h3>
          <ol class="rank">
            <li><span class="n">1</span><div><b>Creator A</b><span class="sub">38K followers, 7.2% engagement</span></div><div class="fit" role="img" aria-label="Fit 94 of 100"><i style="width:94%"></i></div></li>
            <li><span class="n">2</span><div><b>Creator B</b><span class="sub">21K followers, 6.1% engagement</span></div><div class="fit" role="img" aria-label="Fit 86 of 100"><i style="width:86%"></i></div></li>
            <li><span class="n">3</span><div><b>Creator C</b><span class="sub">46K followers, 4.8% engagement</span></div><div class="fit" role="img" aria-label="Fit 71 of 100"><i style="width:71%"></i></div></li>
            <li><span class="n">4</span><div><b>Creator D</b><span class="sub">12K followers, 4.3% engagement</span></div><div class="fit" role="img" aria-label="Fit 58 of 100"><i style="width:58%"></i></div></li>
          </ol>
        </div>
      </div>
    </div>''',
  actions='',
  story=[
   ('Why it exists', '<p>Building a shortlist by hand means hours of scrolling through profiles, checking audience size and engagement one creator at a time. The criteria are known before the search starts, so the search itself can be done by a tool.</p>'),
   ('Where it stands', '<p>This one is not finished. The preview above shows the result I am building toward: you set the platform, niche, audience size, engagement rate and location, and get back a ranked list with the best fit first.</p>')]),
]

PREVIEWS = {
 'brief-to-script': f'''<div class="mini mini-script" aria-hidden="true">
          <div class="mini-in"><span>Brief</span><i></i><i></i><i class="s"></i></div>
          <div class="mini-arrow">{ARROW_H}</div>
          <div class="mini-out"><span>Script draft</span><b>0:00 Hook</b><b>0:04 Body</b><b>0:16 Proof</b><b>0:24 CTA</b></div>
        </div>''',
 'post-to-report': f'''<div class="mini mini-shot" aria-hidden="true">
          <div class="mini-in shot-tilt"><span>Screenshot</span><em>48,200</em><em>31,900</em><em>3,410</em></div>
          <div class="mini-arrow">{ARROW_H}</div>
          <div class="mini-out"><span>Report</span><b>Views 48,200</b><b>Reach 31,900</b><b class="ok">Passed</b></div>
        </div>''',
 'inbox-to-triage': f'''<div class="mini mini-mail" aria-hidden="true">
          <div class="mini-in"><span>Replies</span><i class="r1"></i><i class="r2"></i><i class="r3"></i></div>
          <div class="mini-arrow">{ARROW_H}</div>
          <div class="mini-out"><span>Sorted</span><b>Anna <u>Interested</u></b><b>Tomas <u>Negotiating</u></b><b>Ines <u>Declined</u></b></div>
        </div>''',
 'search-to-shortlist': f'''<div class="mini mini-rank" aria-hidden="true">
          <div class="mini-in"><span>Criteria</span><i></i><i class="s"></i><i></i></div>
          <div class="mini-arrow">{ARROW_H}</div>
          <div class="mini-out"><span>Shortlist</span><b><i style="width:94%"></i></b><b><i style="width:86%"></i></b><b><i style="width:71%"></i></b><b><i style="width:58%"></i></b></div>
        </div>''',
}

def status(t):
    return f'<span class="status{" wip" if t["wip"] else ""}">{t["status"]}</span>'

TICK = ''.join(f'<span>{t["name"]}</span><span class="sep">/</span>' for t in TOOLS)
TICKER = f'''  <div class="ticker" aria-hidden="true">
    <div class="ticker-track">{TICK}{TICK}{TICK}{TICK}</div>
  </div>'''

# ---------- home ----------
rows = ''
for i, t in enumerate(TOOLS):
    rows += f'''    <a class="entry" href="/{t['slug']}/">
      <span class="num">0{i+1}</span>
      <h3><span class="tool-name">{name_html(t)}</span><span class="tool-plain">{t['plain']}</span></h3>
      <p>{t['line']}</p>
      {status(t)}
      {PREVIEWS[t['slug']]}
      <span class="go" aria-hidden="true">{ARROW_H}</span>
    </a>
'''

home = head('Messy in, finished out: influencer marketing tools by Yurii Hunko',
            'I build tools for the routine parts of influencer marketing: first script drafts, campaign reports from screenshots, sorted creator replies, and creator search. A person makes the final call.',
            '/', 'home') + f'''
<main id="main">

  <section class="hero wrap">
    <p class="kicker"><span>Tools for influencer marketing</span><span>Built by Yurii Hunko</span></p>
    <h1 class="display">
      <span class="line l1">Messy in.</span>
      <span class="line l2"><em>Finished</em></span>
      <span class="line l3">out.</span>
    </h1>
    <div class="hero-grid">
      <div class="hero-copy">
        <p class="lede">Writing scripts, retyping stats from screenshots, sorting replies, scrolling for creators. I built a tool for each one. They do the routine work, and a person makes the final call.</p>
        <div class="hero-cta">
          <a class="btn primary" href="#tools">See the tools {DOWN}</a>
          <a class="btn" href="#contact">Write to me</a>
        </div>
        <p class="hero-meta"><span><b>03</b> live</span><span><b>01</b> in progress</span></p>
      </div>

      <div class="machine" aria-label="First Take demo, sample data">
        <div class="scraps" aria-hidden="true">
          <span class="scrap s1">brief: pebble bottle, reels 30s</span>
          <span class="scrap s2">tone: ???</span>
          <span class="scrap s3">msg: keeps drinks cold</span>
          <span class="scrap s4">cta: promo code</span>
        </div>
        <div class="machine-arrow" aria-hidden="true">{ARROW_H}</div>
        <div class="specimen compact">
          <div class="win-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="win-title">First Take</span><span class="win-kind">Try a tone</span></div>
          <div class="specimen-bar">
            <div class="picker" id="style-picker">
              <span>Creator tone</span>
              <button type="button" aria-pressed="true" data-style="calm">Calm, talks to camera</button>
              <button type="button" aria-pressed="false" data-style="fast">Fast, jump cuts</button>
              <button type="button" aria-pressed="false" data-style="dry">Dry humor</button>
            </div>
            <span class="sample">Sample data</span>
          </div>
          <div class="tone-line"><span>Tone</span><span id="tone-echo">Calm, talks to camera</span></div>
          <div class="paper out" aria-live="polite">
            <h3>Script draft</h3>
            <div class="swap" id="script-out">{CALM}</div>
          </div>
          <a class="machine-link" href="/brief-to-script/">Open the First Take page {ARROW_H}</a>
        </div>
      </div>
    </div>
  </section>

{TICKER}

  <section class="tools wrap" id="tools" aria-labelledby="tools-title">
    <div class="sec-head">
      <h2 id="tools-title" class="display">The tools</h2>
      <span class="kicker">04 projects</span>
    </div>
    <div class="index">
{rows}    </div>
  </section>

  <section class="reach" id="contact">
    <div class="wrap">
      <p class="kicker">Questions? Write to me.</p>
      <a class="mail display" href="mailto:i@hunkoyura.com">i@hunkoyura.com</a>
    </div>
  </section>

  <footer class="foot wrap"><span>© 2026 Yurii Hunko</span><a href="#main">Back to top</a></footer>

</main>
''' + FOOT
open(os.path.join(OUT,'index.html'),'w',encoding='utf-8').write(home)

# ---------- tool pages ----------
for i,t in enumerate(TOOLS):
    nxt = TOOLS[(i+1)%len(TOOLS)]
    facts = ''.join(f'        <div><dt>{k}</dt><dd>{v}</dd></div>\n' for k,v in t['facts'])
    story = ''.join(f'''  <section class="story wrap">
    <div class="story-head"><span class="num">0{j+1}</span><h2>{h}</h2></div>
    <div class="prose">{body}</div>
  </section>
''' for j,(h,body) in enumerate(t['story']))
    page = head(t['title'], t['desc'], f"/{t['slug']}/", 'tool-page') + f'''
<main id="main">

  <section class="tool wrap">
    <div class="tool-top">
      <a class="back" href="/#tools"><svg class="arrow" aria-hidden="true"><use href="#arrow"/></svg> All tools</a>
      <span class="kicker">Tool 0{i+1} / 04</span>
    </div>

    <div class="tool-head">
      <h1 class="display">{name_html(t)}</h1>
      {status(t)}
    </div>
    <p class="tool-plain">{t['plain']}</p>
    <p class="io"><span><b>In</b> {t['inp']}</span><span class="io-arrow" aria-hidden="true">{ARROW_H}</span><span><b>Out</b> {t['out']}</span></p>

    <div class="tool-body">
      <p class="lede">{t['lede']}</p>
      <dl class="facts">
{facts}      </dl>
    </div>

{t['specimen'].replace('ARROWH', ARROW_H)}

{t['actions'].replace('ARROWH', ARROW_H)}
  </section>

  <div class="stories">
{story}  </div>

  <a class="next" href="/{nxt['slug']}/">
    <span class="wrap next-in">
      <span class="next-label">Next tool</span>
      <strong class="display">{name_html(nxt)}</strong>
      <span class="next-plain">{nxt['plain']}</span>
      <span class="go" aria-hidden="true">{ARROW_H}</span>
    </span>
  </a>

  <footer class="foot wrap"><span>© 2026 Yurii Hunko</span><a href="/#contact">Contact</a></footer>

</main>
''' + FOOT
    d = os.path.join(OUT, t['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(page)

# sitemap
urls = ['/'] + [f"/{t['slug']}/" for t in TOOLS]
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>https://hunkoyura.com{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(os.path.join(OUT,'robots.txt'),'w').write('User-agent: *\nAllow: /\n\nSitemap: https://hunkoyura.com/sitemap.xml\n')
print('built', len(TOOLS)+1, 'pages')
