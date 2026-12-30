#!/usr/bin/env python3
"""build_videos_page.py - writes videos.html, the Real-Work Videos page (2026-12-29).
Same look as the homepage (gai-ads.css) plus videos.css. Drawn demo art comes from clipcode_videos.py.
No price yet: the price line comes from clipcode_pricing.videos_price_line(). Run: python3 tools/build_videos_page.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clipcode_pricing import videos_price_line, VIDEOS_FROM
import clipcode_videos as vid
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASK = 'index.html?interest=videos#contact'
PRICE_NOTE = videos_price_line() if VIDEOS_FROM else 'Priced per business. Asking is free.'

FORMATS = [  # title, line, inner html of the 9:16 screen
 ('Before / after', 'The same spot, then and now.',
  vid.scene('green') + '<span class="vfmt__after">' + vid.scene('clean') + '</span><i class="vfmt__line"></i><span class="vfmt__cap">then. now.</span>'),
 ('The job, sped up', 'A whole day in a few seconds.',
  vid.scene('green', '20 30 230 409') + '<span class="vfmt__chip">8&times; speed</span><span class="vfmt__cap">day one.</span>'),
 ('The details', 'Close-ups that show the craft.',
  vid.scene('clean', '110 130 120 213') + '<span class="vfmt__cap">the details.</span>'),
 ('The reveal', 'A slow pass over the finished job.',
  vid.scene('clean', '30 60 210 373') + '<span class="vfmt__cap">the reveal.</span>'),
 ('Seasonal offer', 'Your real work, with a reason to call.',
  vid.scene('clean', '20 60 230 409') + '<span class="vfmt__cap">summer&rsquo;s coming.</span><span class="vfmt__pill">Book your spot</span>'),
]

def formats():
    return '\n'.join(f'<figure class="vfmt rv" style="--d:{i*.06:.2f}s"><div class="vfmt__s" aria-hidden="true">{s}<span class="vfmt__demo">Demo</span></div><figcaption><b>{t}</b><span>{l}</span></figcaption></figure>' for i, (t, l, s) in enumerate(FORMATS))

def timeline():
    clips = ''.join(f'<span class="tl__clip">{vid.scene(s, vb)}</span>' for s, vb in [('green', '0 70 270 270'), ('green', '20 110 230 230'), ('clean', '20 110 230 230'), ('clean', '120 130 110 110'), ('clean', '0 60 270 270')])
    bars = ''.join(f'<i style="--h:{h}"></i>' for h in [30, 55, 40, 75, 60, 90, 45, 70, 35, 80, 65, 50, 85, 40, 60, 30, 70, 55, 90, 45, 65, 35, 75, 50])
    return f'''<div class="tl" aria-hidden="true">
        <div class="tl__row"><small>Clips</small><div class="tl__track">{clips}</div></div>
        <div class="tl__row"><small>Text</small><div class="tl__track tl__track--txt"><span>green.</span><span>clean.</span><span>your number</span></div></div>
        <div class="tl__row"><small>Music</small><div class="tl__track tl__track--wave">{bars}</div></div>
        <i class="tl__head"></i>
      </div>'''

def aspects():
    return f'''<div class="asp" aria-hidden="true">
        <div class="asp__f asp__f--916">{vid.scene('clean', '0 0 270 480')}</div>
        <div class="asp__f asp__f--11">{vid.scene('clean', '0 105 270 270')}</div>
        <div class="asp__f asp__f--169">{vid.scene('clean', '0 164 270 152')}</div>
      </div>'''

HTML = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Real-Work Videos | Clipcode</title>
<meta name="description" content="Clipcode turns the photos and clips from your jobs into short videos for Reels, TikTok, YouTube Shorts and ads. Your real work, your crew, no stock footage. Ask for a price.">
<link rel="canonical" href="https://greenaidigital.com/videos.html">
<meta name="theme-color" content="#070B1E">
<meta property="og:type" content="website">
<meta property="og:title" content="Real-Work Videos | Clipcode">
<meta property="og:description" content="Send us your job photos and clips. We turn them into short videos made for the feeds people scroll.">
<meta property="og:url" content="https://greenaidigital.com/videos.html">
<meta property="og:image" content="https://greenaidigital.com/assets/brand/clipcode-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/brand/clipcode-favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/brand/clipcode-apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Montserrat-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="gai-ads.css?v=8">
<link rel="stylesheet" href="videos.css?v=1">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="is-vid">
{vid.SVG_DEFS}
<div class="progress" id="progress" aria-hidden="true"></div>
<a class="skip" href="#main">Skip to content</a>

<header class="nav" id="nav">
  <div class="wrap nav__in">
    <a class="brand" href="index.html" aria-label="Clipcode home"><img src="assets/brand/clipcode-wordmark.svg" alt="clipcode.ai" width="129" height="30"></a>
    <nav class="links" id="links" aria-label="Site">
      <a href="index.html#seo">SEO</a><a href="index.html#ads">Ads</a><a href="index.html#automations">Automation</a><a href="videos.html" class="act" aria-current="page">Videos</a><a href="index.html#plans">Pricing</a><a href="index.html#contact">Contact</a>
    </nav>
    <a class="btn btn--go nav__cta" href="{ASK}">Ask for a price</a>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="links" aria-label="Menu"><span></span><span></span></button>
  </div>
</header>

<main id="main">

<section class="hero vhero" id="top">
  <div class="wrap hero__grid">
    <div>
      <span class="kicker rise" style="--d:.15s">Real-work videos &middot; Clipcode</span>
      <h1 class="rise" style="--d:.3s">Your real work. <span class="sp">Made to be seen.</span></h1>
      <p class="lede rise" style="--d:.5s">Send us the photos and clips from your jobs. We turn them into short videos for Reels, TikTok and Shorts. Your jobs, your crew, your trucks. No stock footage, no actors.</p>
      <div class="hero__cta rise" style="--d:.7s">
        <a class="btn btn--go btn--lg" href="{ASK}">Ask for a price <span class="arrow">&rarr;</span></a>
        <a class="btn btn--ghost btn--lg" href="#how">How it works</a>
      </div>
      <p class="hero__note rise" style="--d:.9s">{PRICE_NOTE}</p>
    </div>
    <div class="vstage rv">
      {vid.roll(9, 'vstage__roll')}
      {vid.phone()}
      <p class="vstage__cap">Demo, drawn by us. Yours is made from your own photos and clips.</p>
    </div>
  </div>
</section>

<section class="sec" id="how">
  <div class="wrap">
    <div class="sechead sechead--row">
      <div><span class="kicker rv">How it works</span><h2 class="rv" style="--d:.05s">You send it. <span class="sp">We make it.</span></h2></div>
      <p class="lede rv" style="--d:.1s">No filming day, no script to learn. The photos already on your phone are the start.</p>
    </div>
    <ol class="vsteps">
      <li class="vstep rv"><div class="vstep__v">{vid.roll(6, 'roll--mini')}</div><small>01 &middot; You send</small><h3>Your job photos and clips</h3><p>Text them or upload them, whenever a job wraps.</p></li>
      <li class="vstep rv" style="--d:.08s"><div class="vstep__v">{timeline()}</div><small>02 &middot; We make</small><h3>Short videos, ready to post</h3><p>Cut, cleaned up and enhanced with AI. Captions, music, your name and number.</p></li>
      <li class="vstep rv" style="--d:.16s"><div class="vstep__v">{aspects()}</div><small>03 &middot; You post</small><h3>Or we run them as ads</h3><p>Sized for every feed. Post them, or we put them in your ads.</p></li>
    </ol>
  </div>
</section>

<section class="sec" id="formats" style="padding-top:0">
  <div class="wrap">
    <div class="sechead sechead--row">
      <div><span class="kicker rv">What we make</span><h2 class="rv" style="--d:.05s">One job. <span class="sp">Five ways to show it.</span></h2></div>
      <p class="lede rv" style="--d:.1s">Every job you finish is more than one post.</p>
    </div>
    <div class="vfmts">
{formats()}
    </div>
    <p class="rw-demo rv">Demo layouts, drawn by us with a pool job. The same works for roofs, HVAC, landscaping, remodels and any trade with work you can see.</p>
  </div>
</section>

<section class="sec vfeeds" id="seen">
  <div class="wrap vfeeds__in">
    <div>
      <span class="kicker rv">Exposure</span>
      <h2 class="rv" style="--d:.05s">Made for the feeds <span class="sp">people scroll.</span></h2>
      <p class="lede rv" style="--d:.1s">Vertical, captioned, the change shown first. And a steady batch, so your work keeps showing up instead of one video a year.</p>
      <div class="chips__in rv" style="--d:.15s">{vid.feeds()}</div>
      <p class="fine rv">We never promise views, followers or going viral. Nobody honestly can. We make the videos well, and often.</p>
    </div>
    <a class="vads rv is-ads" href="index.html#ads"><small>Want more than your followers to see it?</small><b>We run them as ads, too.</b><span>Your real-work videos make the best ad creative. See ad management <span class="arrow">&rarr;</span></span></a>
  </div>
</section>

<section class="sec" id="send">
  <div class="wrap vsend">
    <div>
      <span class="kicker rv">What to send</span>
      <h2 class="rv" style="--d:.05s">The photos <span class="sp">you already take.</span></h2>
    </div>
    <div class="vsend__lists rv">
      <div><b>Send us</b><ul><li>Before and after photos of a job</li><li>Short clips of the crew at work</li><li>Your trucks, your shop, your team</li><li>The finished job, from a few angles</li><li>Your logo, if you have one</li></ul></div>
      <div><b>Shooting tips</b><ul><li>Hold the phone upright</li><li>Take the before and after from the same spot</li><li>10 to 30 seconds a clip is plenty</li><li>Daylight beats flash</li><li>Nobody has to be on camera</li></ul></div>
    </div>
  </div>
</section>

<section class="sec" id="faq" style="padding-top:0">
  <div class="wrap faq">
    <div class="sechead"><span class="kicker rv">Straight answers</span><h2 class="rv" style="--d:.05s">Before you <span class="sp">ask.</span></h2></div>
    <details><summary>Is it real, or made up by AI?</summary><p>The job in the video is always your real job, from your own photos and clips. We use AI to clean them up, steady them, add motion between photos, captions and music. We do not invent work you did not do.</p></details>
    <details><summary>Will it get me views?</summary><p>We never promise views, followers or going viral; nobody honestly can. What we control: every video is made for how that feed works, and you get them often enough to keep showing up. If you want them seen beyond your followers, we can run them as ads.</p></details>
    <details><summary>How much does it cost?</summary><p>We quote it per business, after we see what you have and how often you want new videos. Asking is free, and you can add it to your free growth check.</p></details>
    <details><summary>Do I have to be on camera?</summary><p>No. Hands, tools, trucks and the finished job are enough. If you want to be in them, great.</p></details>
    <details><summary>My photos are just from my phone. Is that OK?</summary><p>Yes. Phone photos and clips are what we expect. The tips above help, but we work with what you have.</p></details>
    <details><summary>Who posts them?</summary><p>Your choice. We send them ready to post, or we run them through the ad management we already do for Google and Instagram.</p></details>
  </div>
</section>

<section class="sec cta vcta" id="ask">
  <div class="wrap vcta__in">
    <div>
      <h2 class="rv">Show us <span class="sp">your work.</span></h2>
      <p class="lede rv" style="--d:.05s">Tell us what you do and send a few job photos. We will tell you what we would make, and the price.</p>
    </div>
    <div class="vcta__go rv" style="--d:.1s">
      <a class="btn btn--go btn--lg" href="{ASK}">Ask for a price <span class="arrow">&rarr;</span></a>
      <a class="dm" href="https://www.instagram.com/clipcode.ai/" target="_blank" rel="noopener"><b>DM</b><span>Rather use Instagram?<br>Message @clipcode.ai</span></a>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap foot">
    <div class="l"><a class="brand" href="index.html" aria-label="Clipcode home"><img src="assets/brand/clipcode-wordmark.svg" alt="clipcode.ai" width="129" height="30"></a><a href="index.html#seo">SEO</a><a href="index.html#ads">Ads</a><a href="index.html#automations">Automation</a><a href="videos.html">Videos</a><a href="poolprime/">PoolPrime.ai</a><a href="https://www.instagram.com/clipcode.ai/" target="_blank" rel="noopener">Instagram</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></div>
    <div>&copy; <span id="yr">2026</span> Clipcode (formerly GreenAI Digital) &middot; Jaden Green, Gilbert, Arizona</div>
  </div>
</footer>
<script>
(function(){{
  var $=function(s){{return document.querySelector(s)}};
  var nav=$('#nav'),prog=$('#progress'),burger=$('#burger'),links=$('#links'),yr=$('#yr');
  if(yr) yr.textContent=new Date().getFullYear();
  function onScroll(){{nav.classList.toggle('on',scrollY>30);var m=document.documentElement.scrollHeight-innerHeight;prog.style.transform='scaleX('+(m>0?Math.min(1,scrollY/m):0)+')';}}
  onScroll(); addEventListener('scroll',onScroll,{{passive:true}});
  burger.addEventListener('click',function(){{var o=links.classList.toggle('open');burger.setAttribute('aria-expanded',o);}});
  var els=[].slice.call(document.querySelectorAll('.rv'));
  if('IntersectionObserver' in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{threshold:.12,rootMargin:'0px 0px -6% 0px'}});els.forEach(function(el){{io.observe(el);}});}}
  else els.forEach(function(el){{el.classList.add('in');}});
}})();
</script>
</body>
</html>
'''
open(os.path.join(ROOT, 'videos.html'), 'w').write(HTML)
print('videos.html written', len(HTML), 'bytes')
