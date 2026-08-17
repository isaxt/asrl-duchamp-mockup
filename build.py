#!/usr/bin/env python3
"""Static generator for the Marcelduchamp.net recreation.
Run: python3 build.py
Outputs finished .html files into the project root (next to assets/).
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

NAV_LEFT = [
    ("Duchampian", "News & Views", "duchampian-news-views.html"),
    ("Duchampian", "Images", "duchampian-images.html"),
    ("Duchampian", "About us", "about-us.html"),
]
NAV_RIGHT = [
    ("Duchamp", "Artworks", "duchamp-artworks.html"),
    ("Duchamp", "Books", "duchamp-books.html"),
    ("Duchamp", "Videos", "duchamp-videos.html"),
]
NAV_ITEMS = [(f"{a} {b}", href) for a, b, href in NAV_LEFT + NAV_RIGHT]

FOOTER_ITEMS = [
    ("Duchampian News & Views", "duchampian-news-views.html"),
    ("Duchampian Images", "duchampian-images.html"),
    ("Duchampian Multimedia", "duchampian-multimedia.html"),
    ("Who is Marcel Duchamp", "who-is-marcel-duchamp.html"),
    ("Duchamp Artworks", "duchamp-artworks.html"),
    ("Duchamp Books", "duchamp-books.html"),
    ("Duchamp Videos", "duchamp-videos.html"),
    ("Duchamp Links", "duchamp-links.html"),
    ("Help Us, Help Scholars", "help-us-help-scholars.html"),
    ("Contact Us", "contact-us.html"),
]


def head(title, description):
    return f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bitter:wght@400;600;700&family=Raleway:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
"""


def header(active_href):
    def render(items, with_dividers):
        parts = []
        for i, (eyebrow, label, href) in enumerate(items):
            current = ' aria-current="page"' if href == active_href else ''
            parts.append(
                f'<li><a href="{href}"{current}>'
                f'<span class="nav-eyebrow">{eyebrow}</span>'
                f'<span class="nav-label">{label}</span>'
                f'</a></li>'
            )
            if with_dividers and i < len(items) - 1:
                parts.append('<li class="nav-divider" aria-hidden="true"></li>')
        return "\n".join(parts)

    return f"""<header class="site-header">
  <div class="header-top">
    <nav class="main-nav nav-left" aria-label="Primary">
      <ul>
        {render(NAV_LEFT, True)}
      </ul>
    </nav>

    <a class="brand" href="index.html">
      <div class="brand-bump" aria-hidden="true"></div>
      <img src="assets/img/header-logo.png" alt="Marcelduchamp.net logo">
      <div class="brand-text">
        <h1>Marcel Duchamp.Net</h1>
        <p>Marcel Duchamp World Community</p>
      </div>
    </a>

    <nav class="main-nav nav-right" aria-label="Secondary">
      <ul>
        {render(NAV_RIGHT, False)}
      </ul>
    </nav>

    <button class="menu-toggle" aria-expanded="false">Menu</button>
  </div>

  <div class="header-bottom">
    <div class="social-icons">
      <a href="#" aria-label="Facebook"><img src="assets/img/icon-facebook.png" alt=""></a>
      <a href="#" aria-label="Twitter / X"><img src="assets/img/icon-twitter.png" alt=""></a>
      <a href="#" aria-label="Instagram"><img src="assets/img/icon-instagram.png" alt=""></a>
    </div>
    <form class="search-form" role="search" action="#" method="get">
      <label class="skip-link" for="s">Search</label>
      <input id="s" type="search" name="s" placeholder="Search &hellip;">
      <button type="submit">Go</button>
    </form>
  </div>
</header>
"""


def footer():
    items = "\n".join(f'<li><a href="{href}">{label}</a></li>' for label, href in FOOTER_ITEMS)
    return f"""<footer class="site-footer">
  <div class="wrap footer-inner">
    <a class="footer-brand" href="index.html">
      <img src="assets/img/header-logo.png" alt="Marcelduchamp.net logo">
    </a>
    <ul class="footer-grid">
      {items}
    </ul>
    <p class="footer-bottom">Copyright &copy; <span id="year"></span> Marcelduchamp.net. All Rights Reserved.</p>
  </div>
</footer>
"""


def closing_scripts():
    return """<div id="lightbox" class="lightbox">
  <div class="lightbox-inner"></div>
</div>

<script>document.getElementById('year').textContent = new Date().getFullYear();</script>
<script src="assets/js/main.js"></script>
</body>
</html>
"""


def page_header(eyebrow, title, description):
    return f"""<div class="page-header">
  <div class="wrap">
    <p class="breadcrumb"><a href="index.html">Home</a> / {eyebrow}</p>
    <h1>{title}</h1>
    <p>{description}</p>
  </div>
</div>
"""


def write(filename, title, description, active_href, body):
    html = (
        head(title, description)
        + '<div class="site-card">'
        + header(active_href)
        + '<main id="main">' + body + '</main>'
        + footer()
        + '</div>'
        + closing_scripts()
    )
    path = os.path.join(ROOT, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', filename)


# =========================================================
# HOMEPAGE
# =========================================================
def homepage():
    body = """
<div class="wrap">
  <div class="home-grid">

    <div class="home-col">

      <section>
        <p class="eyebrow">Duchamp &amp; Friends in the News <a class="view-all" href="duchampian-news-views.html">view all</a></p>
        <ul class="feed-list">
          <li>Duchamp, Susan Polgar and the 64 squares
            <span class="feed-meta">TheArticle &middot; Aug 15, 2026</span></li>
          <li>5 Artists Share What Makes Them Optimistic About the Art World
            <span class="feed-meta">The New York Times &middot; Aug 13, 2026</span></li>
          <li>Easel fills in for Marcel Duchamp&rsquo;s &lsquo;fountain&rsquo;
            <span class="feed-meta">jamestownsun.com &middot; Aug 12, 2026</span></li>
          <li>In Advance of the Broken Arm &mdash; on the fourth version, 1964
            <span class="feed-meta">MoMA &middot; Aug 7, 2026</span></li>
          <li>Is Chess a Form of Art?
            <span class="feed-meta">nytimes.com &middot; Aug 2, 2026</span></li>
          <li>A Legacy of Contradictions: Duchamp and Greenwich Village
            <span class="feed-meta">Village Preservation &middot; Jul 30, 2026</span></li>
        </ul>
      </section>

      <section>
        <p class="eyebrow">About Us</p>
        <p>The Marcel Duchamp World Community website offers a neutral, unbiased internet
        location for the meeting and exchange of ideas among the international community of
        people interested in Marcel Duchamp studies. The site welcomes news, events,
        publications, papers &mdash; anything related to Marcel Duchamp and his larger circle
        of friends in Dada and Surrealism.</p>
      </section>

      <section class="panel">
        <p class="eyebrow" style="margin-bottom:12px;">Toutfait.com <a class="view-all" href="http://toutfait.com/" rel="nofollow" target="_blank">view all</a></p>
        <a href="http://toutfait.com/" rel="nofollow" target="_blank">
          <img class="feature" src="assets/img/toutfait.jpg" alt="Toutfait.com">
        </a>
        <p style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--ink-soft);margin:14px 0 6px;">Recent Toutfait.com Postings</p>
        <ul>
          <li><a href="http://toutfait.com/" rel="nofollow" target="_blank">On &ldquo;The Creative Act&rdquo;</a></li>
          <li><a href="http://toutfait.com/" rel="nofollow" target="_blank">An Exit: Marcel Duchamp and Jules Laforgue</a></li>
          <li><a href="http://toutfait.com/" rel="nofollow" target="_blank">Opposition and Sister Squares: Duchamp and Samuel Beckett</a></li>
          <li><a href="http://toutfait.com/" rel="nofollow" target="_blank">Belle Haleine: Eau de Voilette, 1921</a></li>
          <li><a href="http://toutfait.com/" rel="nofollow" target="_blank">Marcel Duchamp &mdash; Spring, 1911: Where It All Begins</a></li>
        </ul>
      </section>

    </div>

    <div class="home-col">

      <section>
        <p class="eyebrow">Duchampian News &amp; Views <a class="view-all" href="duchampian-news-views.html">view all</a></p>
        <div class="news-featured">
          <img src="assets/img/news-featured.jpg" alt="MoMA Duchamp retrospective">
          <div>
            <span class="news-date">Posted: April 29, 2026</span>
            <h3>The First American Duchamp Retrospective in Over 50 Years, Now on View at MoMA</h3>
            <p>The retrospective runs at the Museum of Modern Art from April 12 through
            August 22, 2026, and brings together more than 300 works spanning the entirety
            of Duchamp&rsquo;s career.</p>
            <a class="read-more" href="duchampian-news-views.html">Read more &rarr;</a>
          </div>
        </div>
        <ul class="news-secondary">
          <li>
            <h4>New Book: Duchamp&rsquo;s Last Day on Earth</h4>
            <p>After pondering his paintings and ephemeral works for years, a new account
            revisits the final hours of Duchamp&rsquo;s life.</p>
          </li>
          <li>
            <h4>No More Estate Income? &ldquo;The Bride Stripped Bare&rdquo; Now Copyright-Free</h4>
            <p>As of January 1, anyone can freely read, cite, or republish material from
            Duchamp&rsquo;s major work under public domain terms.</p>
          </li>
          <li>
            <h4>Alec Nevala-Lee, Author Inspired by Duchamp</h4>
            <p>The novelist reflects on the moment Duchamp&rsquo;s influence first struck
            while doing unrelated research.</p>
          </li>
        </ul>
      </section>

      <section>
        <p class="eyebrow">Image of the Day <a class="view-all" href="duchampian-images.html">view all</a></p>
        <div class="slider" data-slider>
          <img class="is-active" src="assets/img/gallery-1.jpg" alt="Duchamp archival image, 1" data-caption="Duchampian Images archive, no. 1">
          <img src="assets/img/gallery-2.jpg" alt="Duchamp archival image, 2" data-caption="Duchampian Images archive, no. 2">
          <img src="assets/img/gallery-3.jpg" alt="Duchamp archival image, 3" data-caption="Duchampian Images archive, no. 3">
          <img src="assets/img/gallery-4.jpg" alt="Duchamp archival image, 4" data-caption="Duchampian Images archive, no. 4">
          <button class="slider-btn prev" aria-label="Previous image">&lsaquo;</button>
          <button class="slider-btn next" aria-label="Next image">&rsaquo;</button>
        </div>
        <p class="slider-caption" data-slider-caption>Duchampian Images archive, no. 1</p>
        <ul class="thumb-strip" data-slider-thumbs>
          <li><button class="is-active" data-index="0"><img src="assets/img/gallery-1.jpg" alt=""></button></li>
          <li><button data-index="1"><img src="assets/img/gallery-2.jpg" alt=""></button></li>
          <li><button data-index="2"><img src="assets/img/gallery-3.jpg" alt=""></button></li>
          <li><button data-index="3"><img src="assets/img/gallery-4.jpg" alt=""></button></li>
        </ul>
      </section>

      <section>
        <p class="eyebrow">Videos <a class="view-all" href="duchamp-videos.html">view all</a></p>
        <ul class="video-grid">
          <li><button class="video-thumb" data-youtube="mJ5Cl30_KvE">
            <img src="assets/img/video-thumb-1.jpg" alt="Duchamp video 1"><span class="play-badge"><span></span></span></button></li>
          <li><button class="video-thumb" data-youtube="ZUYovIM8WQc">
            <img src="assets/img/video-thumb-2.jpg" alt="Duchamp video 2"><span class="play-badge"><span></span></span></button></li>
          <li><button class="video-thumb" data-youtube="YHp1zbW_IE8">
            <img src="assets/img/video-thumb-3.jpg" alt="Duchamp video 3"><span class="play-badge"><span></span></span></button></li>
          <li><button class="video-thumb" data-youtube="NbzQSRF68yw">
            <img src="assets/img/video-thumb-4.jpg" alt="Duchamp video 4"><span class="play-badge"><span></span></span></button></li>
        </ul>
      </section>

      <section>
        <p class="eyebrow">Podcasts, Decks &amp; More <a class="view-all" href="duchampian-multimedia.html">view all</a></p>
        <div class="media-grid">
          <div class="media-card" data-video-src="">
            <img src="assets/img/video-thumb-podcast.png" alt="Video thumbnail">
            <span class="media-overlay"><span class="play-badge"><span></span></span></span>
          </div>
          <div class="media-card panel">
            <div>
              <p class="kicker">Podcast</p>
              <p>The Dirty Secrets of Duchamp&rsquo;s L.H.O.O.Q.</p>
            </div>
            <audio controls></audio>
          </div>
          <a class="media-card" href="#" style="text-decoration:none;">
            <img src="assets/img/pdf-thumb.png" alt="PDF slides thumbnail">
            <span class="media-overlay"><span class="media-tag">PDF</span></span>
          </a>
          <button class="media-card" data-youtube="Bj7FJGrxtXY" style="border:none;">
            <img src="assets/img/yt-thumb-1.jpg" alt="YouTube video"><span class="media-overlay"><span class="play-badge"><span></span></span></span>
          </button>
          <button class="media-card" data-youtube="Wuf_GHmjxLM" style="border:none;">
            <img src="assets/img/yt-thumb-2.jpg" alt="YouTube video"><span class="media-overlay"><span class="play-badge"><span></span></span></span>
          </button>
          <button class="media-card" data-youtube="tqySnbbyB2U" style="border:none;">
            <img src="assets/img/yt-thumb-3.jpg" alt="YouTube video"><span class="media-overlay"><span class="play-badge"><span></span></span></span>
          </button>
        </div>
      </section>

    </div>
  </div>
</div>
"""
    write('index.html',
          'Home &mdash; Marcelduchamp.net',
          'Marcelduchamp.net &mdash; Marcel Duchamp World Community. Dada, Surrealism, art work, and paintings.',
          'index.html', body)


# =========================================================
# NEWS & VIEWS (list page)
# =========================================================
def news_page():
    items = [
        ("April 29, 2026", "The First American Duchamp Retrospective in Over 50 Years, Now on View at MoMA",
         "The retrospective runs at MoMA from April 12 through August 22, 2026, bringing together more than 300 works spanning Duchamp's career."),
        ("January 31, 2019", "New Book: Duchamp's Last Day on Earth",
         "After pondering his paintings and ephemeral works for years, a new account revisits the final hours of Duchamp's life."),
        ("January 31, 2019", "No More Estate Income? \u201cThe Bride Stripped Bare\u201d Now Copyright-Free",
         "As of January 1, anyone can freely read, cite, or republish material from Duchamp's major work under public domain terms."),
        ("March 3, 2012", "Alec Nevala-Lee, Author Inspired by Duchamp",
         "The novelist reflects on the moment Duchamp's influence first struck while doing unrelated research."),
    ]
    rows = "\n".join(f"""<li>
      <span class="list-meta">Posted: {date}</span>
      <h3>{title}</h3>
      <p>{desc}</p>
    </li>""" for date, title, desc in items)
    body = page_header("Duchampian News &amp; Views", "Duchampian News &amp; Views",
                        "Current articles, essays, and press coverage from around the world of Duchamp studies.") + \
        f'<div class="wrap list-page"><ul>{rows}</ul></div>'
    write('duchampian-news-views.html', 'Duchampian News &amp; Views &mdash; Marcelduchamp.net',
          'News, essays and press coverage on Marcel Duchamp, Dada and Surrealism.',
          'duchampian-news-views.html', body)


# =========================================================
# IMAGES gallery
# =========================================================
def images_page():
    cards = "\n".join(f"""<div class="card">
      <figure><img src="assets/img/gallery-{i}.jpg" alt="Duchamp archival image {i}"></figure>
      <div class="card-body"><h3>Archive Image {i:02d}</h3><p>Duchampian Images collection</p></div>
    </div>""" for i in range(1, 5))
    body = page_header("Duchampian Images", "Duchampian Images",
                        "A rotating archive of photographs, ephemera, and artwork reproductions from the Duchamp community.") + \
        f'<div class="wrap"><div class="card-grid">{cards}</div></div>'
    write('duchampian-images.html', 'Duchampian Images &mdash; Marcelduchamp.net',
          'Archival photographs and image ephemera related to Marcel Duchamp.',
          'duchampian-images.html', body)


# =========================================================
# ABOUT US
# =========================================================
def about_page():
    body = page_header("About Us", "About Us",
                        "Who we are and why this site exists.") + """
<div class="wrap content-block">
  <p><b>The Marcel Duchamp World Community</b> website offers a neutral, unbiased internet
  location for the meeting and exchange of ideas among the international community of people
  interested in Marcel Duchamp studies. The site welcomes news, events, publications, and
  papers &mdash; anything related to Marcel Duchamp and his larger circle of friends in Dada
  and Surrealism.</p>
  <h2>What you'll find here</h2>
  <p>Curated news and press coverage, a rotating image archive, video and audio features,
  a growing library of Duchamp scholarship, and links out to the wider community of
  researchers, archives, and institutions working on Duchamp's legacy.</p>
  <h2>Get involved</h2>
  <p>If you have a publication, event, or resource you'd like considered for the site,
  please get in touch via the <a href="contact-us.html">contact page</a>.</p>
</div>
"""
    write('about-us.html', 'About Us &mdash; Marcelduchamp.net',
          'About the Marcel Duchamp World Community website.', 'about-us.html', body)


# =========================================================
# ARTWORKS
# =========================================================
def artworks_page():
    works = [
        "Nude Descending a Staircase, No. 2 (1912)",
        "Fountain (1917)",
        "The Bride Stripped Bare by Her Bachelors, Even (1915\u20131923)",
        "L.H.O.O.Q. (1919)",
        "Bicycle Wheel (1913)",
        "\u00c9tant donn\u00e9s (1946\u20131966)",
    ]
    cards = "\n".join(f"""<div class="card">
      <figure><img src="assets/img/gallery-{(i % 4) + 1}.jpg" alt="{w}"></figure>
      <div class="card-body"><h3>{w}</h3><p>Duchamp Artworks archive</p></div>
    </div>""" for i, w in enumerate(works))
    body = page_header("Duchamp Artworks", "Duchamp Artworks",
                        "A survey of major works across Duchamp's career, from early painting to the readymades.") + \
        f'<div class="wrap"><div class="card-grid">{cards}</div></div>'
    write('duchamp-artworks.html', 'Duchamp Artworks &mdash; Marcelduchamp.net',
          'Major works by Marcel Duchamp, from early painting to the readymades.',
          'duchamp-artworks.html', body)


# =========================================================
# BOOKS
# =========================================================
def books_page():
    books = [
        ("Duchamp's Last Day", "Donald Shambroom"),
        ("The Afternoon Interviews", "Marcel Duchamp & Calvin Tomkins"),
        ("Dialogues with Marcel Duchamp", "Pierre Cabanne"),
        ("Marcel Duchamp: A Biography", "Calvin Tomkins"),
        ("The Bride and the Bachelors", "Octavio Paz"),
        ("Duchamp in Context", "Linda Dalrymple Henderson"),
    ]
    cards = "\n".join(f"""<div class="card">
      <figure><img src="assets/img/gallery-{(i % 4) + 1}.jpg" alt="{title} cover"></figure>
      <div class="card-body"><h3>{title}</h3><p>{author}</p></div>
    </div>""" for i, (title, author) in enumerate(books))
    body = page_header("Duchamp Books", "Duchamp Books",
                        "A reading list of biographies, interviews, and criticism on Marcel Duchamp.") + \
        f'<div class="wrap"><div class="card-grid">{cards}</div></div>'
    write('duchamp-books.html', 'Duchamp Books &mdash; Marcelduchamp.net',
          'A reading list of biographies, interviews and criticism on Marcel Duchamp.',
          'duchamp-books.html', body)


# =========================================================
# VIDEOS
# =========================================================
def videos_page():
    ids = ["mJ5Cl30_KvE", "ZUYovIM8WQc", "YHp1zbW_IE8", "NbzQSRF68yw", "Bj7FJGrxtXY", "Wuf_GHmjxLM"]
    thumbs = ["video-thumb-1.jpg", "video-thumb-2.jpg", "video-thumb-3.jpg",
              "video-thumb-4.jpg", "yt-thumb-1.jpg", "yt-thumb-2.jpg"]
    items = "\n".join(f"""<li>
      <button class="video-thumb" data-youtube="{vid}" style="aspect-ratio:16/9;">
        <img src="assets/img/{thumb}" alt="Duchamp video"><span class="play-badge"><span></span></span>
      </button>
    </li>""" for vid, thumb in zip(ids, thumbs))
    body = page_header("Duchamp Videos", "Duchamp Videos",
                        "Documentaries, interviews, and talks on Duchamp, Dada, and Surrealism.") + \
        f'<div class="wrap"><ul class="video-grid" style="grid-template-columns:repeat(3,1fr);gap:16px;padding:40px 0 70px;list-style:none;">{items}</ul></div>'
    write('duchamp-videos.html', 'Duchamp Videos &mdash; Marcelduchamp.net',
          'Documentaries, interviews and talks on Marcel Duchamp, Dada and Surrealism.',
          'duchamp-videos.html', body)


# =========================================================
# MULTIMEDIA
# =========================================================
def multimedia_page():
    body = page_header("Duchampian Multimedia", "Duchampian Multimedia",
                        "Podcasts, presentation decks, and audio features from the Duchamp community.") + """
<div class="wrap">
  <div class="media-grid" style="max-width:720px;padding-bottom:70px;">
    <div class="media-card" data-video-src="">
      <img src="assets/img/video-thumb-podcast.png" alt="Video thumbnail">
      <span class="media-overlay"><span class="play-badge"><span></span></span></span>
    </div>
    <div class="media-card panel">
      <div>
        <p class="kicker">Podcast</p>
        <p>The Dirty Secrets of Duchamp&rsquo;s L.H.O.O.Q.</p>
      </div>
      <audio controls></audio>
    </div>
    <a class="media-card" href="#" style="text-decoration:none;">
      <img src="assets/img/pdf-thumb.png" alt="PDF slides thumbnail">
      <span class="media-overlay"><span class="media-tag">PDF</span></span>
    </a>
    <button class="media-card" data-youtube="Bj7FJGrxtXY" style="border:none;">
      <img src="assets/img/yt-thumb-1.jpg" alt="YouTube video"><span class="media-overlay"><span class="play-badge"><span></span></span></span>
    </button>
  </div>
</div>
"""
    write('duchampian-multimedia.html', 'Duchampian Multimedia &mdash; Marcelduchamp.net',
          'Podcasts, decks and audio features on Marcel Duchamp.', 'duchampian-multimedia.html', body)


# =========================================================
# WHO IS MARCEL DUCHAMP
# =========================================================
def who_is_page():
    body = page_header("Who is Marcel Duchamp", "Who is Marcel Duchamp",
                        "A brief introduction for newcomers to Duchamp's life and work.") + """
<div class="wrap content-block">
  <p>Marcel Duchamp (1887&ndash;1968) was a French-American artist whose work fundamentally
  reshaped how art could be made, exhibited, and understood in the twentieth century. Associated
  early on with Cubism and later with Dada and Surrealism, Duchamp is best known for introducing
  the &ldquo;readymade&rdquo; &mdash; ordinary manufactured objects designated as art &mdash;
  challenging longstanding assumptions about authorship, craft, and taste.</p>
  <h2>A life in brief</h2>
  <p>Born in Blainville-Crevon, France, Duchamp trained alongside his artist siblings before
  moving toward radical formal experimentation. His 1912 painting <i>Nude Descending a
  Staircase, No. 2</i> caused a sensation at New York's 1913 Armory Show, introducing American
  audiences to European modernism.</p>
  <h2>Legacy</h2>
  <p>Duchamp's influence extends across conceptual art, installation, and every movement that
  treats an idea, rather than a technique, as the work itself. This site exists to gather and
  share ongoing scholarship, news, and community discussion around that legacy.</p>
</div>
"""
    write('who-is-marcel-duchamp.html', 'Who is Marcel Duchamp &mdash; Marcelduchamp.net',
          'A brief introduction to the life and work of Marcel Duchamp.',
          'who-is-marcel-duchamp.html', body)


# =========================================================
# LINKS
# =========================================================
def links_page():
    links = [
        ("Museum of Modern Art (MoMA)", "https://www.moma.org", "Home to one of the largest Duchamp holdings in the world."),
        ("Philadelphia Museum of Art", "https://www.philamuseum.org", "Houses the Arensberg and Louise and Walter Arensberg Duchamp collections, including \u00c9tant donn\u00e9s."),
        ("Association Marcel Duchamp", "#", "French association dedicated to Duchamp research and archives."),
        ("Toutfait.com", "http://toutfait.com/", "Online journal of Duchamp studies."),
    ]
    rows = "\n".join(f"""<li>
      <h3><a href="{url}" target="_blank" rel="noopener nofollow">{name}</a></h3>
      <p>{desc}</p>
    </li>""" for name, url, desc in links)
    body = page_header("Duchamp Links", "Duchamp Links",
                        "Museums, archives, and organizations doing ongoing Duchamp scholarship.") + \
        f'<div class="wrap list-page"><ul>{rows}</ul></div>'
    write('duchamp-links.html', 'Duchamp Links &mdash; Marcelduchamp.net',
          'Museums, archives and organizations doing Duchamp scholarship.',
          'duchamp-links.html', body)


# =========================================================
# HELP SCHOLARS
# =========================================================
def help_page():
    body = page_header("Help Us, Help Scholars", "Help Us, Help Scholars",
                        "How to support ongoing Duchamp research and keep this community resource running.") + """
<div class="wrap content-block">
  <p>This site is maintained as a free, ad-light resource for students, researchers, and
  enthusiasts studying Marcel Duchamp, Dada, and Surrealism. Keeping it running &mdash;
  and expanding its archive of images, video, and scholarship &mdash; takes ongoing time
  and small operating costs.</p>
  <h2>Ways to help</h2>
  <p>Share a publication, correction, or resource we should include. Point emerging
  scholars our way. Or simply spread the word about the site within your own research
  community.</p>
  <p>To get in touch, visit the <a href="contact-us.html">Contact Us</a> page.</p>
</div>
"""
    write('help-us-help-scholars.html', 'Help Us, Help Scholars &mdash; Marcelduchamp.net',
          'How to support ongoing Marcel Duchamp research and this community resource.',
          'help-us-help-scholars.html', body)


# =========================================================
# CONTACT
# =========================================================
def contact_page():
    body = page_header("Contact Us", "Contact Us",
                        "Questions, corrections, or submissions &mdash; we'd like to hear from you.") + """
<div class="wrap content-block">
  <form class="contact-form" action="#" method="post">
    <label for="name">Name</label>
    <input id="name" name="name" type="text" required>

    <label for="email">Email</label>
    <input id="email" name="email" type="email" required>

    <label for="subject">Subject</label>
    <input id="subject" name="subject" type="text">

    <label for="message">Message</label>
    <textarea id="message" name="message" required></textarea>

    <button class="btn" type="submit">Send Message</button>
  </form>
</div>
"""
    write('contact-us.html', 'Contact Us &mdash; Marcelduchamp.net',
          'Get in touch with the Marcel Duchamp World Community.', 'contact-us.html', body)


if __name__ == '__main__':
    homepage()
    news_page()
    images_page()
    about_page()
    artworks_page()
    books_page()
    videos_page()
    multimedia_page()
    who_is_page()
    links_page()
    help_page()
    contact_page()
    print('\nDone.')
