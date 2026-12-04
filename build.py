#!/usr/bin/env python3
"""Generates the static Salty Springs pages with a shared header/footer.
Usage: python3 build.py .
"""
import sys, os

OUT = sys.argv[1] if len(sys.argv) > 1 else "."

ADDRESS = "123 Sesame Street, Salt Lake City, Utah"
EMAIL = "hello@saltyspringsslc.com"
TAGLINE = "Salt of the Earth. Living Water."
LIVESTREAM = "Can't make it? Watch live on YouTube, Sundays at 5 PM MT."

PHOTOS = {
    "hero": "photo-1507692049790-de58290a4334",
    "service": "photo-1478147427282-58a87a120781",
    "slc": "photo-1681391835354-63aeb171ff41",
    "snf": "photo-1665827492125-96061614a64b",
    "elders": "photo-1543269865-cbf427effbad",
    "apologetics": "photo-1509021436665-8f07dbf5bf1d",
    "young-adults": "photo-1529156069898-49953e39b3ac",
    "youth": "photo-1466358233012-14413ad4e76f",
    "kids": "photo-1613950190144-4f2a84c75e8c",
    "soda": "photo-1605712916345-6ef6bcc2e29c",
    "baptism": "photo-1550633794-58a2127a9027",
    "involved": "photo-1582298538104-fe2e74c27f59",
}

def src(key):
    return f"https://images.unsplash.com/{PHOTOS[key]}?w=1600&q=80&auto=format&fit=crop"

def photo(key, alt, cls="", eager=False):
    loading = "eager" if eager else "lazy"
    return f'<div class="photo {cls}"><img src="{src(key)}" alt="{alt}" loading="{loading}" decoding="async"></div>'

LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#1d5557"/><path d="M20 8c4.6 6 7.5 10.2 7.5 14a7.5 7.5 0 0 1-15 0c0-3.8 2.9-8 7.5-14z" fill="#f8f2e9"/><path d="M14.2 23.5c1.9 1.2 3.8 1.2 5.8 0s3.9-1.2 5.8 0" stroke="#c4694a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
FAVICON = LOGO.replace('"', "'").replace('#', '%23').replace(" aria-hidden='true'", " xmlns='http://www.w3.org/2000/svg'")
CUR = ' aria-current="page"'

SVG = {
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="4"/><path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.4h2.5l.4-2.9h-2.9V8.9c0-.8.2-1.4 1.4-1.4h1.6V4.9c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.1H7.9v2.9h2.5V21z"/></svg>',
    "food": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3v8M4.5 3v5a2.5 2.5 0 0 0 5 0V3M7 11v10M17 21V3c-2.2 1.3-3.5 3.9-3.5 7v3H17"/></svg>',
    "clock": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "live": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="2.5" fill="currentColor"/><path d="M7.8 7.8a6 6 0 0 0 0 8.4M16.2 7.8a6 6 0 0 1 0 8.4M5 5a10 10 0 0 0 0 14M19 5a10 10 0 0 1 0 14"/></svg>',
}

SOCIALS = [
    ("instagram", "Instagram", "@saltyspringsslc"),
    ("youtube", "YouTube", "@SaltySpringsSLC"),
    ("facebook", "Facebook", "Salty Springs SLC"),
]

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("ministries.html", "Ministries"),
    ("get-involved.html", "Get Involved"),
    ("give.html", "Give"),
    ("contact.html", "Contact"),
]

def header(active):
    items = "\n".join(f'        <li><a href="{h}"{CUR if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="logo" href="index.html" aria-label="Salty Springs home">{LOGO}<span>Salty Springs</span></a>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      <ul>
{items}
      </ul>
    </nav>
    <a class="btn btn--primary header-cta" href="visit.html"{CUR if active == "visit.html" else ""}>Plan Your Visit</a>
    <button class="nav-toggle" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
  </div>
</header>'''

social_icons = "".join(f'<li><a href="#" aria-label="{name} {handle}">{SVG[k]}</a></li>' for k, name, handle in SOCIALS)

FOOTER = f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h2>Come as you are.</h2>
        <p>Salty Springs · {ADDRESS}<br>Sundays 5:00–6:30 PM<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <ul class="social-icons">{social_icons}</ul>
      </div>
      <div>
        <h3>Explore</h3>
        <ul>
          <li><a href="visit.html">Plan Your Visit</a></li>
          <li><a href="about.html">About</a></li>
          <li><a href="about.html#christian">What we believe</a></li>
          <li><a href="ministries.html">Ministries</a></li>
          <li><a href="index.html#events">Upcoming events</a></li>
          <li><a href="get-involved.html">Get Involved</a></li>
        </ul>
      </div>
      <div>
        <h3>Give & Watch</h3>
        <ul>
          <li><a href="give.html">Give online</a></li>
          <li><a href="#">{LIVESTREAM}</a></li>
          <li><a href="contact.html">Contact us</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> Salty Springs Church</span>
      <span>An evangelical Christian church in Salt Lake City</span>
    </div>
  </div>
</footer>'''

def page(fname, title, desc, body):
    full_title = "Salty Springs" if fname == "index.html" else f"{title} · Salty Springs"
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f8f2e9">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
<link rel="icon" href="data:image/svg+xml,{FAVICON}">
</head>
<body>
{header(fname)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="assets/main.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)

FOOD_BADGE = f'<span class="badge">{SVG["food"]}Food provided</span>'

def livestream_line():
    return f'<p class="livestream">{SVG["live"]}<span><a href="#">{LIVESTREAM}</a></span></p>'

# ---------------------------------------------------------------- EVENTS (homepage)
EVENTS = [
    dict(key="snf", alt="Friends cheering while watching a game from the couch",
         m="Jan", d="3", day="Sunday, January 3, 2027", time="Right after service",
         title="Sunday Night Football Watch Party",
         sub="Philadelphia Eagles at San Francisco 49ers · Kickoff 6:20 PM MT on NBC",
         desc="Stick around after service for the game on the big screen. Wings, pizza and dirty sodas on us. Bring a friend and wear your jersey.",
         id="snf"),
    dict(key="elders", alt="Friends talking and laughing around a table",
         m="Jan", d="6", day="Wednesday, January 6, 2027", time="7:00 PM",
         title="Meet the Elders Night", sub="",
         desc="Dinner's on us. Meet our 5 elders and the pastoral team, hear where Salty Springs is headed, and ask anything: how we're led, what we believe, how to get involved. Perfect if you're new or thinking about calling Salty Springs home.",
         id="meet-the-elders"),
    dict(key="apologetics", alt="An open Bible resting on a stone outdoors",
         m="Jan", d="20", day="Wednesday, January 20, 2027", time="5:30–7:00 PM",
         title="Apologetics Class & Discussion", sub="Topic: “Can I Trust the Bible?”",
         desc="A short teaching, then open discussion. Bring your hardest questions. Skeptics and doubters are genuinely welcome. Dinner provided.",
         id="apologetics"),
]

def event_card(e):
    sub = f'<p class="sub">{e["sub"]}</p>' if e["sub"] else ""
    return f'''<article class="card card--media event" id="{e["id"]}">
  {photo(e["key"], e["alt"], "photo--wide")}
  <div class="card__body">
    {FOOD_BADGE}
    <h3>{e["title"]}</h3>
    <div class="event__when">
      <div class="event__date" aria-hidden="true"><span class="m">{e["m"]}</span><span class="d">{e["d"]}</span></div>
      <p><strong>{e["day"]}</strong>{e["time"]}</p>
    </div>
    {sub}
    <p class="desc mb-0">{e["desc"]}</p>
  </div>
</article>'''

MINISTRIES = [
    dict(id="young-adults", key="young-adults", alt="A row of friends sitting arm in arm, looking out at the water",
         name="Young Adults", who="Ages 18–25", when="Tuesdays at 7:00 PM",
         short="Dinner, worship and real conversation.",
         desc="Dinner, worship and real conversation with other 18–25 year olds. Come for the food, stay for the friendships."),
    dict(id="youth", key="youth", alt="Teens sitting side by side on wooden steps",
         name="Youth", who="Grades 6–12", when="Thursdays at 6:30 PM",
         short="Middle and high schoolers growing in faith together.",
         desc="A place for middle and high schoolers to belong, ask questions, and follow Jesus together."),
    dict(id="kids", key="kids", alt="A child making a rainbow craft from paper scraps",
         name="Kids", who="Birth–5th grade", when="During Sunday service",
         short="Children's Church during the Sunday message.",
         desc="Kids worship with everyone first, then head to Children's Church, where they learn about Jesus through stories, games and worship."),
]

# ---------------------------------------------------------------- HOME
home_ministries = "".join(f'''<a class="link-card" href="ministries.html#{m["id"]}">
  {photo(m["key"], m["alt"])}
  <div class="card__body"><h3>{m["name"]}</h3><span class="age">{m["who"]} · {m["when"]}</span><p class="mb-0">{m["short"]}</p><span class="arrow">Learn more →</span></div>
</a>''' for m in MINISTRIES)

social_pills = "".join(f'<li><a href="#">{SVG[k]}<span>{name}<small>{handle}</small></span></a></li>' for k, name, handle in SOCIALS)

home = f'''
<section class="hero" aria-labelledby="hero-title">
  <div class="hero__media">
    <img src="{src("hero")}" alt="Worshipers with hands raised before a stage lit with the word JESUS" fetchpriority="high">
    <div class="container hero__content">
      <p class="eyebrow">A church in Salt Lake City, Utah</p>
      <h1 id="hero-title">Salty Springs</h1>
      <p class="hero__tagline">{TAGLINE}</p>
      <p class="hero__time">{SVG["clock"]} Sundays · 5:00–6:30 PM</p>
      <p class="hero__food">Come hungry. There's always food (and dirty sodas).</p>
      <div class="btn-row">
        <a class="btn btn--primary btn--lg" href="visit.html">Plan Your Visit</a>
        <a class="btn btn--ghost-light btn--lg" href="about.html">Who we are</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container narrow">
    <div>
      <p class="eyebrow">Welcome</p>
      <h2>Pull up a chair. You belong here.</h2>
      <p class="lead">We're a church in Salt Lake City for young adults (18–25) and young families.</p>
      <p>No pressure. Just real people, honest worship, teaching straight from the Bible, and plenty of good food. Bring your questions. Bring your friends. Bring your kids. We'll save you a seat and a plate.</p>
      <a class="btn btn--primary" href="visit.html">What to expect</a>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="section-head section-head--row">
      <div>
        <p class="eyebrow">Ministries</p>
        <h2 class="mb-0">Find your people</h2>
      </div>
      <a href="ministries.html">See all ministries →</a>
    </div>
    <div class="grid grid--3">
      {home_ministries}
    </div>
  </div>
</section>

<section class="section" id="events">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">Coming up</p>
      <h2 class="mb-0">Upcoming events</h2>
    </div>
    <div class="grid grid--3">
      {"".join(event_card(e) for e in EVENTS)}
    </div>
  </div>
</section>

<section class="section section--teal">
  <div class="container split">
    <div>
      <p class="eyebrow">What we believe</p>
      <h2>A Christian church, centered on Jesus.</h2>
      <p class="lead">We hold to historic, Bible-based Christianity: one God in three persons, salvation by grace through faith in Jesus, and the Bible as God's complete Word.</p>
      <p>We're often asked, so to be clear: Salty Springs is not affiliated with The Church of Jesus Christ of Latter-day Saints (LDS / Mormon), and our beliefs are different in important ways.</p>
      <a class="btn btn--light" href="about.html#christian">See how we're different</a>
    </div>
    {photo("service", "Hands raised in worship under a beam of stage light")}
  </div>
</section>

<section class="section" id="find-us">
  <div class="container split">
    {photo("slc", "Downtown Salt Lake City with snow-covered mountains behind it")}
    <div>
      <p class="eyebrow">Find us</p>
      <h2>Salty Springs, Salt Lake City</h2>
      <p class="lead">{ADDRESS}<br>Sundays, 5:00–6:30 PM</p>
      <ul class="socials">{social_pills}</ul>
    </div>
  </div>
</section>

<section class="section section--sand cta-band">
  <div class="container narrow">
    <h2>We'd love to meet you.</h2>
    <p class="lead">Sundays at 5:00 PM. Come hungry.</p>
    <div class="btn-row"><a class="btn btn--primary btn--lg" href="visit.html">Plan Your Visit</a></div>
  </div>
</section>
'''
page("index.html", "Home", "Salty Springs is an evangelical Christian church in Salt Lake City for young adults (18–25) and young families. Sundays 5:00–6:30 PM.", home)

# ---------------------------------------------------------------- VISIT
visit = f'''
<section class="page-hero">
  <div class="container">
    <p class="eyebrow">Plan your visit</p>
    <h1>Your first Sunday, made easy.</h1>
    <p class="lead">Here's everything you need to know before you come. Short version: come as you are, and come hungry.</p>
    <div class="btn-row"><a class="btn btn--primary" href="#rsvp">Let us know you're coming</a></div>
    {livestream_line()}
  </div>
</section>

<section class="section section--sand">
  <div class="container split">
    <div>
      <p class="eyebrow">Sundays · 5:00–6:30 PM</p>
      <h2>What to expect</h2>
      <ol class="timeline">
        <li><span class="dot" aria-hidden="true">1</span><span class="time">Before 5:00</span><h3>Grab a drink</h3><p>Come a few minutes early. Swing by our dirty soda bar. It's our little welcome gift, and a great way to meet people.</p></li>
        <li><span class="dot" aria-hidden="true">2</span><span class="time">5:00 PM</span><h3>Worship</h3><p>We sing four songs together. Sing loud, sing quietly, or just listen. All good.</p></li>
        <li><span class="dot" aria-hidden="true">3</span><span class="time">After worship</span><h3>Kids head to Children's Church</h3><p>Kids (birth–5th grade) are dismissed to Children's Church, where they'll learn about Jesus at their level.</p></li>
        <li><span class="dot" aria-hidden="true">4</span><span class="time">~45 minutes</span><h3>The message</h3><p>Practical, Bible-based teaching that connects with real life.</p></li>
        <li><span class="dot" aria-hidden="true">5</span><span class="time">Until 6:30 PM</span><h3>Closing song</h3><p>We end with one more song. Then stick around, hang out, and grab some food.</p></li>
      </ol>
    </div>
    {photo("service", "Hands raised in worship under a beam of stage light", "photo--tall")}
  </div>
</section>

<section class="section">
  <div class="container split split--reverse">
    <div>
      <p class="eyebrow">Our welcome gift</p>
      <h2>The dirty soda bar</h2>
      <p class="lead">Soda, cream, syrups, and good conversation.</p>
      <p>Dirty sodas are a Salt Lake City favorite, and our way of saying welcome. Grab one before service, then stick around afterward. There's always food, too.</p>
      {FOOD_BADGE}
    </div>
    {photo("soda", "A fizzy iced soda with a red straw")}
  </div>
</section>

<section class="section section--sand">
  <div class="container">
    <div class="grid grid--3">
      <div class="card">
        <h3>Come as you are</h3>
        <p>Jeans, sweats, Sunday best. Wear whatever you're comfortable in. Seriously, nobody's checking.</p>
      </div>
      <div class="card">
        <h3>Parking</h3>
        <p>Park at 123 Sesame Street and follow the smell of food. A friendly face at the door will point you in.</p>
      </div>
      <div class="card">
        <h3>Kids</h3>
        <p>Kids (birth–5th grade) worship with us first, then head to Children's Church for the rest of the service.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container narrow">
    <h2>Questions people ask</h2>
    <details class="faq"><summary>Do I have to know anything about church or the Bible?</summary><p>Nope. Whether you've been following Jesus for years or you're just curious, you're welcome here.</p></details>
    <details class="faq"><summary>Will I be singled out as a guest?</summary><p>No. We won't make you stand up or say anything. We'd just love to say hi if you're up for it.</p></details>
    <details class="faq"><summary>Are you Mormon / LDS?</summary><p>No. We're an evangelical Christian church and we're not affiliated with The Church of Jesus Christ of Latter-day Saints. Our beliefs about God, Jesus, the Bible, and salvation are different. <a href="about.html#christian">Here's how.</a></p></details>
    <details class="faq"><summary>How long is the service?</summary><p>About 90 minutes, from 5:00 to 6:30 PM.</p></details>
    <details class="faq"><summary>Can I watch online?</summary><p>Yes. We stream live on YouTube (@SaltySpringsSLC), Sundays at 5 PM MT.</p></details>
  </div>
</section>

<section class="section section--sand" id="rsvp">
  <div class="container narrow">
    <p class="eyebrow">RSVP</p>
    <h2>Let us know you're coming</h2>
    <p class="lead">Totally optional. It just helps us save you a seat, get your kids settled, and make sure there's enough food.</p>
    <form class="form" data-demo novalidate>
      <div class="form-row form-row--2">
        <div class="field"><label for="v-name">Name</label><input id="v-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="v-email">Email</label><input id="v-email" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="form-row form-row--2">
        <div class="field"><label for="v-phone">Phone <span class="hint">(optional)</span></label><input id="v-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="v-date">Which Sunday?</label><input id="v-date" name="date" type="date"></div>
      </div>
      <div class="form-row form-row--2">
        <div class="field"><label for="v-adults">Adults</label><select id="v-adults" name="adults"><option>1</option><option>2</option><option>3</option><option>4+</option></select></div>
        <div class="field"><label for="v-kids">Kids <span class="hint">(how many, and ages)</span></label><input id="v-kids" name="kids"></div>
      </div>
      <div class="field"><label for="v-notes">Anything we should know? <span class="hint">(questions, allergies, accessibility needs)</span></label><textarea id="v-notes" name="notes"></textarea></div>
      <button class="btn btn--primary btn--lg" type="submit">Count me in</button>
      <p class="form-success" role="status">Awesome! We can't wait to meet you. See you Sunday at 5.</p>
    </form>
  </div>
</section>
'''
page("visit.html", "Plan Your Visit", "What to expect at Salty Springs in Salt Lake City: worship, a ~45-minute message, Children's Church, food and dirty sodas.", visit)

# ---------------------------------------------------------------- ABOUT
compare_rows = [
    ("Who is God?",
     "There is one God, eternally existing in three persons: Father, Son, and Holy Spirit. God has always been God.",
     "Deuteronomy 6:4; Isaiah 43:10; Matthew 28:19",
     "The Father, Son, and Holy Ghost are three separate beings.",
     "Joseph Smith—History 1:17"),
    ("Who is Jesus?",
     "Jesus is fully God and fully man. He is eternal and uncreated, the one through whom all things were made.",
     "John 1:1–3, 14; Colossians 1:15–17; Hebrews 1:8",
     "Jesus is the firstborn spirit child of Heavenly Father, and the spirit brother of all people (and of Lucifer).",
     "Gospel Principles, ch. 2–3"),
    ("What is Scripture?",
     "The Bible alone is God's inspired, complete, and final written Word. It is our authority for faith and life.",
     "2 Timothy 3:16–17; Jude 3; Revelation 22:18",
     "The Bible (“as far as it is translated correctly”) plus the Book of Mormon, Doctrine &amp; Covenants, Pearl of Great Price, and ongoing revelation through modern prophets.",
     "Articles of Faith 8–9"),
    ("How are we saved?",
     "By God's grace alone, through faith alone in Jesus alone. Not by our works. Good works are the fruit of salvation, not the cause.",
     "Ephesians 2:8–9; Romans 3:23–24; Titus 3:5",
     "Grace plus obedience to laws and ordinances (baptism, temple covenants) is required for the highest degree of glory (exaltation).",
     "2 Nephi 25:23; Articles of Faith 3"),
    ("What about the Church?",
     "Jesus promised His church would never be destroyed. The true gospel has been preserved since the apostles.",
     "Matthew 16:18; Jude 3",
     "A “Great Apostasy” corrupted Christianity, and the true church had to be restored through Joseph Smith.",
     "Joseph Smith—History 1:19"),
    ("Baptism",
     "Baptisms are welcome! We hold baptisms every 3 months. If you're ready to take that step, <a href=\"contact.html\">let us know</a>.",
     "Matthew 28:19; Acts 2:38–41; Romans 6:3–4",
     "Baptism by immersion, usually at age 8 or older, performed by someone holding priesthood authority.",
     "Articles of Faith 4; Doctrine &amp; Covenants 68:27"),
]
compare_html = "\n".join(f'''<div class="compare__row">
  <h3>{q}</h3>
  <div class="compare__cols">
    <div class="compare__col compare__col--us"><h4>Salty Springs (historic Christianity)</h4><p>{us}</p><span class="ref">{usref}</span></div>
    <div class="compare__col compare__col--lds"><h4>LDS teaching</h4><p>{lds}</p><span class="ref">{ldsref}</span></div>
  </div>
</div>''' for q, us, usref, lds, ldsref in compare_rows)

about = f'''
<section class="page-hero">
  <div class="container split">
    <div>
      <p class="eyebrow">Who we are</p>
      <h1>Salt and living water.</h1>
      <p class="lead">Salty Springs is a church in Salt Lake City for young adults (18–25) and young families. Sunday evenings, a warm room, real people and good food. Come as you are.</p>
    </div>
    {photo("slc", "Downtown Salt Lake City with snow-covered mountains behind it", eager=True)}
  </div>
</section>

<section class="section section--sand" id="why">
  <div class="container narrow">
    <p class="eyebrow">Why we exist</p>
    <h2>Go and make disciples.</h2>
    <blockquote class="verse">“Go and make disciples of all nations.”<cite>Matthew 28:19</cite></blockquote>
    <p class="mission">We exist to make disciples of all nations, starting with our neighbors in Salt Lake City.</p>
    <p>Our name says how we want to do it.</p>
    <div class="grid grid--2">
      <div class="card"><p class="eyebrow">Matthew 5:13</p><h3>Salt of the earth</h3><p>Salt brings out flavor and makes things better. We want to bring flavor and goodness to our city.</p></div>
      <div class="card"><p class="eyebrow">John 4:14</p><h3>Living water</h3><p>We point people to Jesus, the spring that never runs dry.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid grid--2">
    <div class="card">
      <p class="eyebrow">How we got started</p>
      <h2>An assignment we loved</h2>
      <p>Honest answer: Salty Springs started as an assignment. We're students at Anchor House, and Rick Bundshuh had us design a church from the ground up: name, mission, ministries, everything. We had to do it, and we had a blast doing it.</p>
    </div>
    <div class="card" id="leadership">
      <p class="eyebrow">How we're led</p>
      <h2>Shared leadership</h2>
      <p>Salty Springs is led by 5 elders, who give final direction and help resolve disagreements, alongside our Head Pastor, Young Adult Pastor, Worship Pastor, Youth Pastor and Children's Ministry Leader. Want to meet them? Come to <a href="index.html#meet-the-elders">Meet the Elders Night on January 6</a>.</p>
    </div>
  </div>
</section>

<section class="section section--sand" id="christian" aria-labelledby="christian-title">
  <div class="container">
    <div class="section-head narrow">
      <p class="eyebrow">What we believe</p>
      <h2 id="christian-title">We're a Christian church. We're not Mormon.</h2>
      <p class="lead">People sometimes ask, so we want to be clear and honest about it.</p>
      <p>Salty Springs holds to historic, biblical Christianity, the faith summed up in the Apostles' and Nicene Creeds. We are <strong>not</strong> affiliated with The Church of Jesus Christ of Latter-day Saints (LDS / Mormon). We don't believe LDS teaching is consistent with biblical Christianity, because it differs from the Bible on who God is, who Jesus is, and how we're saved.</p>
    </div>
    <div class="compare">
{compare_html}
    </div>
  </div>
</section>

<section class="section" id="baptism">
  <div class="container split">
    {photo("baptism", "A young man being baptized as friends cheer around him")}
    <div>
      <p class="eyebrow">Baptism</p>
      <h2>Ready to take that step?</h2>
      <p class="lead">We hold baptisms every 3 months, and we'd love to celebrate with you.</p>
      <a class="btn btn--primary" href="contact.html">Let us know</a>
    </div>
  </div>
</section>
'''
page("about.html", "About", "Who we are, why we exist, how we started, how we're led, and what we believe. Salty Springs is an evangelical Christian church in Salt Lake City, not affiliated with the LDS church.", about)

# ---------------------------------------------------------------- MINISTRIES
def ministry(m):
    return f'''<article class="card card--media" id="{m["id"]}">
  {photo(m["key"], m["alt"])}
  <div class="card__body">
    <h3>{m["name"]}</h3>
    <p>{m["desc"]}</p>
    <ul class="card__meta">
      <li><strong>Who it's for:</strong> {m["who"]}</li>
      <li><strong>When:</strong> {m["when"]}</li>
    </ul>
    <a class="btn btn--primary" href="#signup" data-ministry="{m["name"]}">Sign up</a>
  </div>
</article>'''

ministries = f'''
<section class="page-hero">
  <div class="container">
    <p class="eyebrow">Ministries</p>
    <h1>There's a place for you.</h1>
    <p class="lead">Church happens on Sundays, but community happens all week. Find a group that fits your stage of life.</p>
  </div>
</section>

<section class="section section--sand">
  <div class="container grid grid--3">
    {"".join(ministry(m) for m in MINISTRIES)}
  </div>
</section>

<section class="section" id="signup">
  <div class="container narrow">
    <h2>Sign up</h2>
    <p class="lead">Drop your info and a leader will reach out with next steps.</p>
    <form class="form" data-demo novalidate>
      <div class="field"><label for="signup-ministry">Ministry</label>
        <select id="signup-ministry" name="ministry" required>
          <option>Young Adults</option><option>Youth</option><option>Kids</option>
        </select></div>
      <div class="form-row form-row--2">
        <div class="field"><label for="m-name">Name</label><input id="m-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="m-email">Email</label><input id="m-email" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="field"><label for="m-notes">Anything else? <span class="hint">(for Kids/Youth: child's name and age)</span></label><textarea id="m-notes" name="notes"></textarea></div>
      <button class="btn btn--primary btn--lg" type="submit">Sign me up</button>
      <p class="form-success" role="status">You're in! A leader will be in touch soon.</p>
    </form>
  </div>
</section>
'''
page("ministries.html", "Ministries", "Young Adults (18–25), Youth (grades 6–12), and Kids (birth–5th grade) ministries at Salty Springs in Salt Lake City.", ministries)

# ---------------------------------------------------------------- GET INVOLVED
teams = [
    ("worship", "Worship", "Vocals, instruments, and leading songs"),
    ("kids", "Kids", "Teaching and caring for kids in Children's Church"),
    ("youth", "Youth", "Mentoring middle and high schoolers"),
    ("hospitality", "Hospitality / Soda bar", "Greeting people and mixing dirty sodas"),
    ("events", "Events", "Planning and hosting events (and the food)"),
    ("tech", "Tech", "Sound, lights, slides, and livestream"),
]
checks = "".join(f'<label class="check"><input type="checkbox" name="teams" value="{v}"><span><strong>{t}</strong><span>{d}</span></span></label>' for v, t, d in teams)

involved = f'''
<section class="page-hero">
  <div class="container split">
    <div>
      <p class="eyebrow">Get involved</p>
      <h1>Find your place.</h1>
      <p class="lead">Church isn't something you watch. It's a family you're part of.</p>
      <p>Most people find their people by serving alongside them and showing up to community. Pick a team, try it out, and see where you fit. No experience needed.</p>
      <a class="btn btn--primary" href="#volunteer">Volunteer with us</a>
    </div>
    {photo("involved", "Friends laughing and high-fiving over coffee", eager=True)}
  </div>
</section>

<section class="section section--sand">
  <div class="container grid grid--3">
    <div class="card"><h3>Serve on a team</h3><p>Use your gifts to make Sundays and events great for everyone.</p></div>
    <div class="card"><h3>Join a ministry</h3><p>Young Adults, Youth, or Kids. <a href="ministries.html">Explore ministries</a></p></div>
    <div class="card"><h3>Show up to community</h3><p>Watch parties, dinners, and classes, with food at every one. <a href="index.html#events">See upcoming events</a></p></div>
  </div>
</section>

<section class="section" id="volunteer">
  <div class="container narrow">
    <h2>Volunteer form</h2>
    <p class="lead">Check any teams you're curious about. We'll follow up and help you get started.</p>
    <form class="form" data-demo novalidate>
      <div class="form-row form-row--2">
        <div class="field"><label for="g-name">Name</label><input id="g-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="g-email">Email</label><input id="g-email" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="field"><label for="g-phone">Phone <span class="hint">(optional)</span></label><input id="g-phone" name="phone" type="tel" autocomplete="tel"></div>
      <fieldset class="fieldset">
        <legend>Which teams interest you?</legend>
        <div class="checks">{checks}</div>
      </fieldset>
      <div class="field"><label for="g-notes">Tell us a bit about yourself <span class="hint">(skills, availability, questions)</span></label><textarea id="g-notes" name="notes"></textarea></div>
      <button class="btn btn--primary btn--lg" type="submit">I'm in</button>
      <p class="form-success" role="status">Thank you! Someone from the team will reach out soon.</p>
      <p class="form-note">Kids and youth volunteers complete a background check before serving.</p>
    </form>
  </div>
</section>
'''
page("get-involved.html", "Get Involved", "Find your place at Salty Springs. Volunteer on worship, kids, youth, hospitality, events, or tech.", involved)

# ---------------------------------------------------------------- GIVE
give = f'''
<section class="page-hero">
  <div class="container narrow">
    <p class="eyebrow">Give</p>
    <h1>Generosity changes things.</h1>
    <p class="lead">When we give, we get to be part of what God is doing in Salt Lake City. Thank you for helping Salty Springs grow.</p>
    <div class="btn-row"><a class="btn btn--primary btn--lg" href="#">Give Online</a></div>
  </div>
</section>

<section class="section section--sand">
  <div class="container grid grid--2">
    <div class="card">
      <h3>Tithes</h3>
      <p>A tithe is regular giving, traditionally 10%, as an act of worship and trust. It keeps the lights on, the food coming, and ministry moving forward.</p>
    </div>
    <div class="card">
      <h3>Offerings</h3>
      <p>Offerings are gifts above your regular giving, for special needs or whatever God puts on your heart.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container narrow">
    <h2>Other ways to give</h2>
    <ul class="ticks">
      <li><strong>In person:</strong> during any Sunday service.</li>
      <li><strong>By mail:</strong> Salty Springs, {ADDRESS}</li>
      <li><strong>Questions:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
  </div>
</section>
'''
page("give.html", "Give", "Give tithes and offerings to Salty Springs in Salt Lake City.", give)

# ---------------------------------------------------------------- CONTACT
contact = f'''
<section class="page-hero">
  <div class="container">
    <p class="eyebrow">Contact</p>
    <h1>Say hi.</h1>
    <p class="lead">Questions, prayer requests, baptism, or just want to grab a soda? We'd love to hear from you.</p>
  </div>
</section>

<section class="section section--sand">
  <div class="container split">
    <div class="stack">
      <div><h3>Address</h3><p class="mb-0">{ADDRESS}</p></div>
      <div><h3>Sundays</h3><p class="mb-0">5:00–6:30 PM</p></div>
      <div><h3>Email</h3><p class="mb-0"><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      <div><h3>Follow along</h3><ul class="socials">{social_pills}</ul></div>
    </div>
    {photo("slc", "Downtown Salt Lake City with snow-covered mountains behind it", eager=True)}
  </div>
</section>

<section class="section">
  <div class="container narrow">
    <h2>Send us a message</h2>
    <form class="form" data-demo novalidate>
      <div class="form-row form-row--2">
        <div class="field"><label for="c-name">Name</label><input id="c-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="field"><label for="c-topic">What's this about?</label>
        <select id="c-topic" name="topic"><option>General question</option><option>Prayer request</option><option>Visiting</option><option>Baptism</option><option>Questions about faith</option><option>Something else</option></select></div>
      <div class="field"><label for="c-msg">Message</label><textarea id="c-msg" name="message" required></textarea></div>
      <button class="btn btn--primary btn--lg" type="submit">Send message</button>
      <p class="form-success" role="status">Thanks for reaching out! We'll get back to you soon.</p>
    </form>
  </div>
</section>
'''
page("contact.html", "Contact", "Contact Salty Springs in Salt Lake City: address, email, socials, and a contact form.", contact)

print("built", len(NAV) + 1, "pages")
