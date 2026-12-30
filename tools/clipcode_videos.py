"""clipcode_videos.py - shared pieces for the Real-Work Videos service (2026-12-29).
Imported by build_studio_home.py (homepage #videos section) and build_videos_page.py (videos.html).

Every picture here is DRAWN (inline SVG + CSS), not a photo and not client work: a backyard pool
job shown as a camera roll and as the finished short video. It is labelled "demo" wherever it shows.
Styles live in gai-ads.css under "real-work videos"."""

# One pool job, drawn top-down at 9:16 (270 x 480). The same drawing is the camera roll and the video.
SVG_DEFS = '''<svg class="rw-defs" width="0" height="0" aria-hidden="true" focusable="false">
<defs>
 <linearGradient id="rwDeck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EFE2C8"/><stop offset="1" stop-color="#D8C49F"/></linearGradient>
 <pattern id="rwTile" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#C3AC82" stroke-width="1"/></pattern>
 <pattern id="rwGravel" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#B8874F"/><circle cx="3" cy="4" r="1.4" fill="#D3A66C"/><circle cx="9" cy="9" r="1.1" fill="#8F6334"/><circle cx="8" cy="2" r=".8" fill="#E2BB85"/></pattern>
 <linearGradient id="rwClean" x1="0" y1="0" x2=".55" y2="1"><stop offset="0" stop-color="#5BF6F2"/><stop offset=".45" stop-color="#16BEDF"/><stop offset="1" stop-color="#0866B0"/></linearGradient>
 <linearGradient id="rwGreen" x1="0" y1="0" x2=".55" y2="1"><stop offset="0" stop-color="#9DAE3E"/><stop offset=".5" stop-color="#617D25"/><stop offset="1" stop-color="#2F4317"/></linearGradient>
 <pattern id="rwCaustic" width="54" height="34" patternUnits="userSpaceOnUse" patternTransform="rotate(-8)"><path d="M0 17 Q13.5 7 27 17 T54 17" fill="none" stroke="#fff" stroke-opacity=".32" stroke-width="1.8"/><path d="M-27 34 Q-13.5 25 0 34 T27 34 T54 34" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="1.4"/></pattern>
 <radialGradient id="rwGlint" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
 <radialGradient id="rwMurk" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#1F2C0C" stop-opacity=".55"/><stop offset="1" stop-color="#1F2C0C" stop-opacity="0"/></radialGradient>
 <symbol id="rwYard" viewBox="0 0 270 480">
  <rect width="270" height="480" fill="url(#rwDeck)"/><rect width="270" height="480" fill="url(#rwTile)"/>
  <rect width="270" height="74" fill="url(#rwGravel)"/><rect y="72" width="270" height="4" fill="#A9916A" opacity=".6"/>
  <circle cx="34" cy="34" r="25" fill="#4F7230"/><circle cx="28" cy="27" r="13" fill="#6C9440"/>
  <circle cx="238" cy="26" r="29" fill="#4A6B2C"/><circle cx="231" cy="18" r="15" fill="#6A913F"/>
  <circle cx="140" cy="44" r="9" fill="#5B8236"/>
  <rect x="36" y="112" width="198" height="282" rx="36" fill="#000" opacity=".12" transform="translate(4 6)"/>
  <rect x="36" y="112" width="198" height="282" rx="36" fill="#F8F2E6"/>
  <g opacity=".55"><rect x="62" y="420" width="54" height="44" rx="6" fill="#000" opacity=".16" transform="translate(4 5)"/><rect x="152" y="420" width="54" height="44" rx="6" fill="#000" opacity=".16" transform="translate(4 5)"/></g>
  <rect x="62" y="420" width="54" height="44" rx="6" fill="#FFFFFF"/><rect x="62" y="420" width="54" height="11" rx="5" fill="#E9E2D3"/><rect x="76" y="436" width="26" height="28" fill="#FF5A7A" opacity=".9"/>
  <rect x="152" y="420" width="54" height="44" rx="6" fill="#FFFFFF"/><rect x="152" y="420" width="54" height="11" rx="5" fill="#E9E2D3"/><rect x="166" y="436" width="26" height="28" fill="#12C9D9" opacity=".9"/>
 </symbol>
 <symbol id="rwPoolGreen" viewBox="0 0 270 480">
  <use href="#rwYard" width="270" height="480"/>
  <rect x="46" y="122" width="178" height="262" rx="28" fill="url(#rwGreen)"/>
  <ellipse cx="96" cy="200" rx="46" ry="34" fill="url(#rwMurk)"/><ellipse cx="178" cy="312" rx="52" ry="40" fill="url(#rwMurk)"/>
  <g fill="#A8BD4A" opacity=".45"><circle cx="150" cy="170" r="14"/><circle cx="84" cy="300" r="18"/><circle cx="196" cy="226" r="10"/></g>
  <g fill="#3A2A12" opacity=".8"><ellipse cx="120" cy="150" rx="5" ry="2.4" transform="rotate(30 120 150)"/><ellipse cx="170" cy="196" rx="6" ry="2.6" transform="rotate(-20 170 196)"/><ellipse cx="88" cy="244" rx="5" ry="2.2" transform="rotate(70 88 244)"/><ellipse cx="140" cy="276" rx="6" ry="2.6" transform="rotate(10 140 276)"/><ellipse cx="200" cy="350" rx="5" ry="2.3" transform="rotate(-50 200 350)"/><ellipse cx="72" cy="356" rx="5" ry="2.4" transform="rotate(40 72 356)"/><ellipse cx="190" cy="140" rx="4" ry="2" transform="rotate(80 190 140)"/></g>
  <path d="M60 140 a22 22 0 0 1 22 -18 M60 156 a34 34 0 0 1 34 -34" fill="none" stroke="#C7C9A5" stroke-width="3" opacity=".55"/>
  <rect x="46" y="122" width="178" height="262" rx="28" fill="none" stroke="#000" stroke-opacity=".22" stroke-width="6"/>
 </symbol>
 <symbol id="rwPoolClean" viewBox="0 0 270 480">
  <use href="#rwYard" width="270" height="480"/>
  <rect x="46" y="122" width="178" height="262" rx="28" fill="url(#rwClean)"/>
  <rect x="46" y="122" width="178" height="262" rx="28" fill="url(#rwCaustic)"/>
  <ellipse cx="170" cy="168" rx="40" ry="16" fill="url(#rwGlint)"/>
  <circle cx="135" cy="300" r="7" fill="#0A4F86" opacity=".5"/><circle cx="135" cy="300" r="3.2" fill="#BFF6FF" opacity=".55"/>
  <path d="M60 140 a22 22 0 0 1 22 -18 M60 156 a34 34 0 0 1 34 -34" fill="none" stroke="#E9FFFF" stroke-width="3" opacity=".8"/>
  <rect x="46" y="122" width="178" height="262" rx="28" fill="none" stroke="#04345E" stroke-opacity=".28" stroke-width="6"/>
 </symbol>
</defs></svg>'''


def scene(sym, vb='0 0 270 480', cls='', label=''):
    """One drawing, cropped by viewBox. sym: 'green' or 'clean'."""
    sid = 'rwPoolGreen' if sym == 'green' else 'rwPoolClean'
    aria = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true" focusable="false"'
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} viewBox="{vb}" preserveAspectRatio="xMidYMid slice"{aria}><use href="#{sid}" width="270" height="480"/></svg>'


CHECK = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.3l2.3 2.3 4.7-5" fill="none" stroke="#070B1E" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'

ROLL = [  # (scene, viewBox crop, clip length or '', picked)
 ('green', '0 70 270 270', '', True),
 ('green', '70 170 120 120', '', False),
 ('green', '20 110 230 230', '0:12', True),
 ('green', '120 260 120 120', '', False),
 ('clean', '20 110 230 230', '0:21', True),
 ('clean', '120 130 110 110', '', True),
 ('clean', '30 330 210 150', '', False),
 ('clean', '0 60 270 270', '0:08', True),
 ('logo', '', '', True),
]


def roll(n=9, cls=''):
    tiles = []
    k = 0
    for sym, vb, dur, picked in ROLL[:n]:
        ck = ''
        if picked:
            ck = f'<span class="roll__ck" style="--k:{k*.35:.2f}s">{CHECK}</span>'
            k += 1
        if sym == 'logo':
            body = '<span class="roll__logo">logo.png</span>'
        else:
            body = scene(sym, vb)
        d = f'<span class="roll__d">{dur}</span>' if dur else ''
        tiles.append(f'<span class="roll__t">{body}{d}{ck}</span>')
    return (f'<div class="roll{(" " + cls) if cls else ""}"><div class="roll__top">Camera roll<span>Today &middot; 1 job</span></div>'
            f'<div class="roll__g">{"".join(tiles)}</div>'
            f'<p class="roll__cap">Your photos and clips from the job. Phone quality is fine.</p></div>')


ICONS = {
 'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 'chat': '<path d="M5 18.5V6.5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H9z"/>',
 'send': '<path d="M20 4L4 11l6.5 2.5L13 20z"/><path d="M10.5 13.5L20 4"/>',
}


def phone(cls=''):
    rail = ''.join(f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><g fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round">{p}</g></svg>' for p in ICONS.values())
    return f'''<div class="rwp{(" " + cls) if cls else ""}" role="img" aria-label="Demo of a finished short video: a green backyard pool, a wipe to the same pool clean, then an end card with your logo, name and number.">
  <div class="rwp__screen" aria-hidden="true">
    {scene('green')}
    <div class="rwp__after">{scene('clean')}</div>
    <i class="rwp__wipe"></i>
    <i class="rwp__island"></i>
    <div class="rwp__bars"><i></i></div>
    <span class="rwp__chip rwp__chip--b">Before</span><span class="rwp__chip rwp__chip--a">After</span>
    <p class="rwp__cap"><span class="c1">green.</span><span class="c2">clean.</span></p>
    <div class="rwp__rail">{rail}</div>
    <div class="rwp__meta"><b>@yourbusiness</b><span>Green pool cleanup &middot; Mesa</span></div>
    <div class="rwp__end"><span class="rwp__logo">Your logo</span><b>Your name.<br>Your number.</b><span class="rwp__book">Book now</span></div>
  </div>
</div>'''


NOTES = [
 ('Before and after, same spot', 'The change people stop scrolling for.'),
 ('Big captions', 'Most people watch with the sound off.'),
 ('Your name and number last', 'So the next step is obvious.'),
]


def notes():
    return '<ol class="rw-notes">' + ''.join(f'<li><b>{t}</b><span>{l}</span></li>' for t, l in NOTES) + '</ol>'


STEPS = [
 ('01 &middot; You send', 'Your job photos and clips', 'Text them or upload them. Before and afters, the crew at work, the finished job.'),
 ('02 &middot; We make', 'Short videos, ready to post', 'Cut, cleaned up and enhanced with AI, captioned, and sized for every feed.'),
 ('03 &middot; You post', 'Or we run them as ads', 'Post them yourself, or we put them to work in your Google and Instagram ads.'),
]


def steps():
    return '<ol class="rw-steps">' + ''.join(f'<li class="rv" style="--d:{i*.08:.2f}s"><small>{k}</small><b>{t}</b><span>{l}</span></li>' for i, (k, t, l) in enumerate(STEPS)) + '</ol>'


FEEDS = ['Instagram Reels', 'TikTok', 'YouTube Shorts', 'Facebook', 'Your Google profile', 'Your website', 'Your ads']


def feeds():
    return ''.join(f'<span>{f}</span>' for f in FEEDS)


def stage():
    """Camera roll -> we cut it -> the finished video, with three notes. Homepage section."""
    return f'''<div class="rw rv">
      {roll()}
      <div class="rw__go" aria-hidden="true"><i></i><span>We cut it</span></div>
      {phone()}
      {notes()}
    </div>'''
