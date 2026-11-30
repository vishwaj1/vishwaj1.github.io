"""Builds the public site (vishwaj1.github.io) from one layout so every page shares the header, nav and footer.
Run from this folder:  python3 build_site.py      (writes *.html here and the /podvault copies in ../site)
Privacy/terms text lives in src/privacy.body.html and src/terms.body.html (single source).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUB = HERE.parent / "site"          # vishwaj1/podvault repo, served at /podvault/
EMAIL = "vishwanth2620@gmail.com"
IG = "https://www.instagram.com/the_pod_vault_/"
TT = "https://www.tiktok.com/@the.podvault"
YT = "https://www.youtube.com/channel/UCkgCf3UNz4zlgDCKA4uA0pQ"
GVERIFY = '<meta name="google-site-verification" content="LPVfxNAZ9yYWn08Fq04EOOf3cPE-n6IWj5dHk453aaM" />'

NAV = [("/", "Home"), ("/publisher.html", "The Publisher"), ("/podcasters.html", "For podcasters"),
       ("/about.html", "About"), ("/contact.html", "Contact")]


def page(path, title, desc, body, extra_head=""):
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == path else ""}>{t}</a>' for h, t in NAV)
    full = "The Pod Vault" if path == "/" else f"{title} · The Pod Vault"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">{extra_head}
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{desc}">
<link rel="stylesheet" href="/style.css"><link rel="icon" href="/logo.png"><title>{full}</title></head>
<body>
<header class="top"><div class="wrap bar">
<a class="brand" href="/"><img src="/logo.png" alt="" width="40" height="40"><span>The Pod Vault</span></a>
<nav aria-label="Main">{nav}</nav></div></header>
<main>
{body}
</main>
<footer><div class="wrap foot">
<div><a class="brand" href="/"><img src="/logo.png" alt="" width="32" height="32"><span>The Pod Vault</span></a>
<p class="mut">The best moments from long-form podcasts, cut into short vertical clips.</p></div>
<div><h3>Site</h3>{"".join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</div>
<div><h3>Follow</h3><a href="{IG}">Instagram @the_pod_vault_</a><a href="{TT}">TikTok @the.podvault</a><a href="{YT}">YouTube @thepodvault</a></div>
<div><h3>Legal</h3><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Service</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div><div class="wrap mut small">© 2026 The Pod Vault. TikTok, Instagram and YouTube are trademarks of their owners; The Pod Vault is not affiliated with them.</div></footer>
</body></html>
"""


HOME = f"""
<section class="hero"><div class="wrap">
<p class="eyebrow">Podcast clips · TikTok · Instagram · YouTube Shorts</p>
<h1>The best minute of every podcast, made for your feed.</h1>
<p class="lead">The Pod Vault watches long-form podcast episodes and cuts the moments worth sharing into short vertical clips,
with word-by-word captions, a clear hook and a clean edit. We post them on our own channels and clip shows for podcasters
who want to reach new listeners.</p>
<p class="cta"><a class="btn" href="/podcasters.html">Get your podcast clipped</a><a class="btn ghost" href="/publisher.html">How we publish</a></p>
</div></section>

<section class="wrap"><h2>What we do</h2>
<div class="grid3">
<div class="card"><h3>Find the moment</h3><p>We read the full transcript of an episode and pick the stories, insights and reactions that make sense on their own, with no context needed.</p></div>
<div class="card"><h3>Edit for short form</h3><p>Each clip is reframed to 9:16, tightened, and given burned-in captions, a hook on screen and labels on the key lines, so it works with the sound off.</p></div>
<div class="card"><h3>Publish on schedule</h3><p>Our own scheduling tool, the Pod Vault Publisher, posts approved clips to TikTok, Instagram and YouTube at the time the account owner picks.</p></div>
</div></section>

<section class="wrap"><h2>How a clip is made</h2>
<ol class="steps">
<li><strong>Source.</strong> We start from a full episode a show has published or shared with us, and follow that show's rules on what can be clipped.</li>
<li><strong>Pick.</strong> We score candidate moments on hook, payoff and whether a stranger would follow it, and keep the strongest ones.</li>
<li><strong>Edit.</strong> Captions are timed to every word, pauses are trimmed, and an automatic checklist reviews length, pacing and endings.</li>
<li><strong>Review.</strong> The account owner checks each clip's caption and post settings and approves it.</li>
<li><strong>Post and measure.</strong> The clip goes live at the approved time, and we track views and engagement to learn which formats work.</li>
</ol></section>

<section class="wrap"><h2>What we clip</h2>
<div class="grid3">
<div class="card"><h3>Business and finance</h3><p>Founders, investors and operators explaining how markets, money and companies actually work.</p></div>
<div class="card"><h3>Careers and life lessons</h3><p>Stories about first jobs, big decisions and the advice guests wish they had heard sooner.</p></div>
<div class="card"><h3>Technology</h3><p>Plain-English takes on AI, crypto and the products changing how people work.</p></div>
</div></section>

<section class="wrap"><h2>Follow The Pod Vault</h2>
<div class="grid3">
<a class="card link" href="{TT}"><h3>TikTok</h3><p>@the.podvault</p></a>
<a class="card link" href="{IG}"><h3>Instagram</h3><p>@the_pod_vault_</p></a>
<a class="card link" href="{YT}"><h3>YouTube Shorts</h3><p>@thepodvault</p></a>
</div></section>

<section class="wrap"><h2>Questions</h2>
<details><summary>Do you own the podcasts you clip?</summary><p>No. We clip episodes whose owners allow clipping, either through an official clipping program or by working with us directly, and we follow each show's rules. Every clip credits the show.</p></details>
<details><summary>What is the Pod Vault Publisher?</summary><p>Our scheduling tool. An account owner connects their TikTok, Instagram or YouTube account, reviews each clip and its settings, and the tool publishes it at the approved time. <a href="/publisher.html">Read how it works</a>.</p></details>
<details><summary>Does the Publisher post without permission?</summary><p>Never. Nothing is posted until the account owner approves that specific clip with its caption and privacy settings.</p></details>
<details><summary>How do I remove my account's access?</summary><p>Revoke it at any time in the platform's settings, or email us and we delete stored tokens and data within 30 days. See the <a href="/privacy.html">Privacy Policy</a>.</p></details>
</section>

<section class="wrap band"><h2>Have a podcast?</h2><p>We turn your episodes into clips that bring new listeners back to the full show.</p>
<p><a class="btn" href="/contact.html">Talk to us</a></p></section>
"""

PUBLISHER = f"""
<section class="wrap narrow"><p class="eyebrow">Product</p><h1>The Pod Vault Publisher</h1>
<p class="lead">A scheduling tool that publishes short vertical clips to TikTok, Instagram and YouTube, only after the account owner has reviewed and approved each one.</p>

<h2>Who uses it</h2>
<p>The Pod Vault uses the Publisher for its own accounts, and for creators and podcasters who authorize it to post clips to their accounts. It is not a public self-serve app; access is set up with each account owner.</p>

<h2>How it works</h2>
<ol class="steps">
<li><strong>Connect.</strong> The account owner signs in with TikTok, Instagram or YouTube through the platform's official login and grants posting permission.</li>
<li><strong>Prepare.</strong> Finished clips are added to the owner's queue with a suggested caption and post time.</li>
<li><strong>Review.</strong> For each clip the owner sees their account name and avatar, a preview of the video, and an editable caption.
They choose who can view the post (there is no default), turn comments, Duet and Stitch on or off, and disclose branded or promotional content where it applies.</li>
<li><strong>Approve.</strong> Nothing is published until the owner approves that clip. On TikTok the owner also sees TikTok's Music Usage Confirmation before approving.</li>
<li><strong>Publish.</strong> At the approved time the Publisher posts the clip with exactly the settings the owner chose, and shows the owner its status and link.</li>
</ol>

<h2>Platforms</h2>
<div class="grid3">
<div class="card"><h3>TikTok</h3><p>Login Kit for sign-in, and the Content Posting API to post approved videos directly or send them to the owner's TikTok inbox to finish in the app.</p></div>
<div class="card"><h3>Instagram</h3><p>Publishes approved Reels to the connected professional account.</p></div>
<div class="card"><h3>YouTube</h3><p>Uploads approved Shorts with the title, description and visibility the owner chose.</p></div>
</div>

<h2>What it accesses, and what it doesn't</h2>
<ul>
<li>It reads basic profile information (account ID, display name, avatar) to show which account is connected.</li>
<li>It uses access tokens only to publish what the owner approved, and stores them encrypted.</li>
<li>It does not read messages, does not collect followers' data, and does not sell or share any data.</li>
</ul>
<p>Full details are in our <a href="/privacy.html">Privacy Policy</a> and <a href="/terms.html">Terms of Service</a>.</p>

<h2>Removing access</h2>
<p>Owners can disconnect at any time: TikTok → Settings and privacy → Security → Apps and services (manage app permissions); Instagram → Settings → Apps and websites; Google → <a href="https://myaccount.google.com/permissions">Third-party connections</a>.
Email <a href="mailto:{EMAIL}">{EMAIL}</a> to have stored data deleted.</p>
</section>
"""

PODCASTERS = f"""
<section class="wrap narrow"><p class="eyebrow">For podcasters</p><h1>Get your podcast clipped</h1>
<p class="lead">Long episodes are hard to discover. Short clips are how most new listeners find a show today. We make those clips for you.</p>

<h2>What you get</h2>
<ul>
<li>Moments picked from the full transcript: stories, insights and strong opinions that work without context.</li>
<li>Vertical 9:16 edits with word-by-word captions, an on-screen hook and labels on key lines.</li>
<li>Your rules respected: topics to avoid, required credits, tags and links in every caption.</li>
<li>Posting on The Pod Vault's channels, or on your own accounts through the <a href="/publisher.html">Pod Vault Publisher</a> after you approve each clip.</li>
<li>Results reported back: which clips and formats brought views and engagement.</li>
</ul>

<h2>How to start</h2>
<ol class="steps">
<li><strong>Send us your show.</strong> A link to your podcast and any rules for clipping it.</li>
<li><strong>Sample clips.</strong> We cut a few clips from a recent episode for you to review.</li>
<li><strong>Ongoing clipping.</strong> If you like them, we clip new episodes as they come out.</li>
</ol>
<p class="cta"><a class="btn" href="/contact.html">Contact us</a></p>
</section>
"""

ABOUT = f"""
<section class="wrap narrow"><p class="eyebrow">About</p><h1>About The Pod Vault</h1>
<p class="lead">The Pod Vault is a podcast clips brand. We believe the best ideas in long-form conversations deserve a wider audience than a two-hour runtime allows.</p>
<p>We started in 2026 with a simple workflow: listen to full episodes, find the minute that stands on its own, and edit it so it reads with the sound off.
Today we publish clips on <a href="{TT}">TikTok</a>, <a href="{IG}">Instagram</a> and <a href="{YT}">YouTube</a>, take part in official clipping programs run by podcasts,
and clip shows directly for podcasters.</p>
<h2>How we work</h2>
<ul>
<li><strong>Only allowed footage.</strong> We clip shows that permit it and follow each show's do-not-clip list.</li>
<li><strong>Transformed, not reposted.</strong> Every clip is edited, captioned and given its own hook.</li>
<li><strong>Honest hooks.</strong> A hook never promises something the clip doesn't deliver.</li>
<li><strong>Credit the show.</strong> Captions name and tag the podcast so viewers can find the full episode.</li>
</ul>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</section>
"""

CONTACT = f"""
<section class="wrap narrow"><p class="eyebrow">Contact</p><h1>Contact us</h1>
<p class="lead">Questions about clips, the Publisher, or working together. We reply within two business days.</p>
<div class="grid2">
<div class="card"><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="card"><h3>Social</h3><p><a href="{TT}">TikTok</a> · <a href="{IG}">Instagram</a> · <a href="{YT}">YouTube</a></p></div>
</div>
<h2>Podcasters</h2><p>Tell us your show's name, a link, and any clipping rules. See <a href="/podcasters.html">what we offer</a>.</p>
<h2>Data requests</h2><p>To disconnect an account or delete data held by the Pod Vault Publisher, email us from the address linked to your request, or follow the steps in the <a href="/privacy.html">Privacy Policy</a>.</p>
</section>
"""


def legal_body(src):
    body = (HERE / "src" / src.replace(".html", ".body.html")).read_text()   # the policy text (edit it there)
    return f'<section class="wrap narrow legal">{body}</section>'


def main():
    pages = {
        "index.html": page("/", "Home", "The Pod Vault turns long-form podcast episodes into short captioned clips for TikTok, Instagram and YouTube.", HOME, GVERIFY),
        "publisher.html": page("/publisher.html", "The Publisher", "The Pod Vault Publisher posts clips to TikTok, Instagram and YouTube after the account owner approves each one.", PUBLISHER),
        "podcasters.html": page("/podcasters.html", "For podcasters", "Get your podcast clipped into short vertical videos by The Pod Vault.", PODCASTERS),
        "about.html": page("/about.html", "About", "About The Pod Vault, a podcast clips brand.", ABOUT),
        "contact.html": page("/contact.html", "Contact", "Contact The Pod Vault.", CONTACT),
        "privacy.html": page("/privacy.html", "Privacy Policy", "Privacy Policy for The Pod Vault Publisher.", legal_body("privacy.html")),
        "terms.html": page("/terms.html", "Terms of Service", "Terms of Service for The Pod Vault Publisher.", legal_body("terms.html")),
    }
    for name, html in pages.items():
        (HERE / name).write_text(html)
    # /podvault/ keeps its URLs (TikTok app + Google point at them): same full layout, same text.
    for name in ("privacy.html", "terms.html"):
        (SUB / name).write_text(pages[name])
    (SUB / "index.html").write_text(pages["index.html"].replace(GVERIFY, ""))
    print("built", ", ".join(pages))


if __name__ == "__main__":
    main()
