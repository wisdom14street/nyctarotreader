"""NYC Tarot Reader: a same-day tarot reading service for first-timers on West 14th Street, with a short walk-through and on-site reader profiles."""
import json, os
import engine as G
E = G.E
BUSINESS_TYPE = 'LocalBusiness'
THEME_COLOR = '#b4532a'
FONTS = 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap'
ORG_DESC = 'NYC Tarot Reader helps first-time visitors choose a tarot session at Namaste Bookshop near Union Square. Same-day appointments depend on reader availability.'
LLMS_NOTE = ('NYC Tarot Reader is a first-reading tarot service operated by Wealth Edge Ventures Inc. Readings take place inside Namaste Bookshop, 2 West 14th Street, New York. '
             'It is not a directory: each reader it lists has a profile here, and times are reserved on that reader\'s Square scheduling page.')
R = json.load(open(os.path.join(os.path.dirname(__file__), 'readers.json')))
FLOOR = [('tyler-t-mann-tarot', 'Upbeat and practical, a good fit if you want concrete next steps.'),
         ('andrea-dopewitchkira', 'A transpersonal life coach; tarot and oracle card-led sessions, plus longer "Witch Talk" conversations.'),
         ('priya', 'If you would like astrology in the mix, she reads both charts and cards.'),
         ('sophia-strange', 'Gentle sessions that end with a short poem she writes for you.'),
         ('alexander-d-santiago', 'Tarot, or tarot with a quick look at your chart.'),
         ('brinly-erin', 'Intuitive and encouraging, with a lot of focus on self-worth.'),
         ('lizanne', 'Likes to start from one clear question, which suits a short first session.')]
STEPS = [('pick', 'Pick fifteen or thirty minutes', 'For a first reading, short is fine. Fifteen minutes covers one question; thirty lets you ask a follow-up or two.'),
         ('choose', 'Choose walk-in or a booked time', 'Check the reader\'s schedule before visiting. Same-day bookings and walk-ins depend on open appointment times.'),
         ('ask', 'Think of one question', 'Something you actually care about. It does not need to be clever.'),
         ('sit', 'Sit down and listen', 'The reader shuffles, lays cards and talks you through them. Ask anything that is unclear.'),
         ('after', 'Take one thing with you', 'Write down the card or sentence that stuck. That is the part worth keeping.')]
MORE = {'rebecca-martinez': 'Hears guidance as she reads; sessions in Spanish or English.',
        'catherine-marks': 'A clairvoyant who can also bring mediumship into a first reading.',
        'anthony-fusco': 'Reads the Voyager deck; strong on timing and work questions.',
        'casey-deamoira': 'Thoth cards plus a look at your chart if you bring a birth time.',
        'high-priestess-judith': 'La Gitana. Love questions are her favorite kind.',
        'damon-stang': 'A long-time professional who blends cards with folk magic.',
        'jennifer-shanteau': 'Not tarot: hypnotherapy and a quick energy cleansing.',
        'dainichi-lazuli': 'Charges in 15-minute blocks, so a short first session is easy.',
        'mallika': 'Lenormand cards first, then tarot to explain them.',
        'lu-camy': 'Reads her own oracle deck; also a hypnotist.',
        'mychal-a-bryan': 'Hour-long chart or Qabalistic tarot sessions, from afar.'}
NAV = [('/', 'Today'), ('/book-today/', 'Readers'), ('/phone-tarot-readings/', 'Phone readings'), ('/walk-in-or-book/', 'Walk in or book'), ('/what-to-ask/', 'What to ask'), ('/what-it-costs/', 'Cost'), ('/at-the-table/', 'At the table'), ('/your-own-deck/', 'Your own deck'), ('/find-the-shop/', 'Find us')]
CART = True
SHOP_PATH = '/your-own-deck/'
import re
import minishop as MS
COLLECTIONS = ['beginner-tarot', 'start-your-tarot-journey', 'tarot-kits-learning-sets', 'rider-waite-smith-tarot-decks', 'pocket-tarot', 'tarot-books', 'most-popular-tarot-decks']
STYLES = [('rider-waite-smith-tarot-decks', 'Classic Rider-Waite-Smith scenes'), ('pocket-tarot', 'Pocket size'), ('most-popular-tarot-decks', 'Popular with first-timers'),
          ('tarot-kits-learning-sets', 'Book in the box')]
KINDS = {'deck': ('First deck', 'First decks'), 'kit': ('Starter kit', 'Starter kits'), 'book': ('Beginner book', 'Beginner books'),
         'cloth': ('Reading cloth', 'Reading cloths'), 'bag': ('Deck pouch', 'Pouches & bags')}
FIRST = r'beginner|for beginners|starter|first|easy|simple|made easy|basics|\b101\b|introduc|learn|everyday|quick|little book|complete guide|essential|how to|card a day|plain|your tarot'
def SELECT(p, C):
    t = p['title']; ty = (p.get('product_type') or '').strip(); h = p['handle']; tl = t.lower(); inc = lambda c: h in C.get(c, ())
    if re.search(r'wholesale|display of \d+|gift card|\bmins? reading', tl) or ty in ('Readings', 'Daily Reader'): return None
    if re.search(r'altar cloth|tarot cloth|reading cloth', tl): return 'cloth'
    if re.search(r'\b(pouch|bag)\b', tl) and re.search(r'tarot', tl) and ty not in ('books', 'Book', 'Tarot Deck', 'Oracle Cards', 'Oracle Deck'): return 'bag'
    starter = inc('beginner-tarot') or inc('start-your-tarot-journey') or inc('tarot-kits-learning-sets')
    if ty in ('books', 'Book', 'Books', 'Tarot Book') or inc('tarot-books'):
        if re.search(r'\bkit\b|box set|deck (and|&) book|book (and|&) (deck|cards)', tl) and 'tarot' in tl: return 'kit'
        return 'book' if 'tarot' in tl and re.search(FIRST, tl) else None
    if re.search(r'oracle|lenormand|kipper', tl): return None
    if inc('tarot-kits-learning-sets') or (ty in ('Tarot Set', 'Tarot Kit')) or (starter and re.search(r'\bkit\b|box set|deck (and|&) book|book set', tl)): return 'kit'
    if starter and ty in ('Tarot Deck', 'Mini Deck', ''): return 'deck'
    if ty in ('Tarot Deck', 'Mini Deck') and (inc('rider-waite-smith-tarot-decks') or inc('most-popular-tarot-decks') or inc('pocket-tarot')): return 'deck'
    return None
SHELVES = [('first-decks', '/your-own-deck/decks/', ('deck',), 'First decks', 'A First Tarot Deck',
            'Decks that are easy to start with: clear picture on every card, including the numbered ones, and most follow the same layout readers at our tables learned on.'),
           ('starter-kits', '/your-own-deck/kits/', ('kit',), 'Starter kits', 'Tarot Starter Kits',
            'A deck boxed with a real book, so you can keep going at home after your first reading.'),
           ('beginner-books', '/your-own-deck/books/', ('book',), 'Beginner books', 'Tarot Books for Beginners',
            'Short, friendly books that explain what each card means and how to lay a simple spread.'),
           ('cloths-and-pouches', '/your-own-deck/cloths-and-pouches/', ('cloth', 'bag'), 'Cloths & pouches', 'Reading Cloths and Deck Pouches',
            'A cloth to lay your cards on and a pouch to carry the deck in. Nice to have, never required.')]
def p_intro(x):
    if x['kind'] in ('deck', 'kit'): return '<p class="pnote">Not sure yet? Have a reading first and ask the reader which deck they started on. <a href="/book-today/">Explore readers and check availability</a>.</p>'
    if x['kind'] == 'book': return '<p class="pnote">Reads well next to any deck on our <a href="/your-own-deck/decks/">first decks</a> shelf.</p>'
    return '<p class="pnote">Optional. Plenty of readers use a bare table.</p>'
def deck_pages():
    return MS.build(SELECT, COLLECTIONS, STYLES, KINDS, SHELVES, '/your-own-deck/', 'Your First Tarot Deck: Beginner Decks, Kits & Books | NYC Tarot Reader',
                    'After your first reading, take a deck home: beginner-friendly tarot decks, starter kits with a book, short beginner books, and cloths and pouches.',
                    'Your own deck, after your first reading',
                    '<p>Lots of people leave their first reading wanting to try it themselves. This shelf keeps it simple: easy first decks, kits that come with a book, '
                    'and a few short books for the first weeks.</p>', p_intro, rank_cols=('beginner-tarot', 'start-your-tarot-journey', 'most-popular-tarot-decks'),
                    crumb_label='Your own deck', feature_kinds=('deck', 'kit'), feat_h='Good first decks',
                    note='Tap Add on anything you like. When you are ready, one checkout covers it all; Namaste Bookshop takes the payment and posts it to you.',
                    search=('Search first decks and books', 'Try a deck name like Rider-Waite, or a word like beginner or pocket.'))

def reader_card(k, placement):
    r = R[k]
    formats = (['remote'] if r['home'] == 'remote' else ['inperson']) + (['phone'] if r['phone'] else [])
    location = {'bookshop': 'Inside Namaste Bookshop', 'upstairs': 'Upstairs · Suite 1104', 'both': 'Bookshop or upstairs · confirm location', 'remote': 'Remote sessions'}[r['home']]
    return (f'<li data-reader-card data-formats="{" ".join(formats)}" data-price="{r["from"]}">'
            f'<div class="reader-summary"><img src="{E(G.headshot(k, 160))}" alt="" width="64" height="64" loading="lazy"><h3><a href="/readers/{k}/">{E(r["name"])}</a></h3></div>'
            f'<p>{E(dict(FLOOR).get(k) or MORE[k])}</p><p class="sm">{E(location)}' + (' · Phone option' if r['phone'] else '') + '</p>'
            f'<p><b>Guide prices from ${r["from"]}</b></p><div class="reader-actions"><a class="go" href="{E(r["book"])}" data-reader-id="{E(k)}" data-placement="{placement}" rel="nofollow noopener" aria-label="Check times for {E(r["name"])}">Check times on Square</a>'
            f'<a href="/readers/{k}/">Services &amp; prices</a></div></li>')

def shell(pg):
    nav = ''.join(f'<a href="{h}"' + (' class="here"' if pg['path'] == h else '') + f'>{t}</a>' for h, t in NAV)
    next_step = ('<aside class="booking-next"><h2>Ready to choose your reader?</h2><p>Compare listed services and guide prices, then choose an open time on Square.</p><a class="go" href="/book-today/" data-placement="guide_end">Find a reader &amp; check times</a></aside>' if pg['path'] in ('/what-to-ask/', '/at-the-table/', '/find-the-shop/', '/what-it-costs/', '/walk-in-or-book/') else '')
    return (f'<body><a class="skip" href="#main">Skip to content</a><div class="strip">First tarot reading in New York? Start here.</div>'
            f'<header class="hdr"><a class="nm" href="/">NYC<span>Tarot Reader</span></a><span class="hr"><a class="today" href="/book-today/">Find a reading</a>{G.cart_button()}</span></header>'
            f'<nav class="tabs" aria-label="Guide">{nav}</nav><main id="main">{pg["body"]}{next_step}</main>'
            f'<footer class="ftr"><p><b>NYC Tarot Reader</b> &middot; first tarot readings on West 14th Street. Inside <a href="{E(G.namaste_url("/", "footer"))}">Namaste Bookshop</a>, {G.ADDR}. Operated by Wealth Edge Ventures Inc.</p>'
            f'<p><a href="tel:{G.TEL}">{G.PHONE}</a> &middot; <a href="mailto:{G.EMAIL}">{G.EMAIL}</a> &middot; <a href="/privacy/">Privacy</a></p></footer></body></html>')

def pages():
    deck_pages()
    cart = (f'<section class="pg cartpage" data-cart-page><h1>Your cart</h1>'
            f'<p class="cmsg" role="status" aria-live="polite"></p><div class="cbody" data-cart-body></div>'
            f'<noscript><p>JavaScript is needed to show the cart saved in this browser. You can also '
            f'<a href="{E(G.namaste_url("/collections/beginner-tarot", "cart_fallback"))}">shop directly at Namaste Bookshop</a>.</p></noscript></section>')
    G.add('/cart/', 'Your Cart | NYC Tarot Reader', 'Review your items before continuing to Namaste Bookshop checkout.', cart,
          robots='noindex', sitemap=False, crumbs=[('Home', '/'), ('Your cart', '/cart/')])
    home = (f'<section class="ticket"><p class="stub">Admit one &middot; NYC Tarot Reader &middot; 2 W 14th St</p><h1>Plan your first tarot reading in NYC</h1>'
            f'<p class="sub">No experience needed and nothing to prepare except a question. This short guide walks you from "I have never done this" to sitting at the table on 14th Street, a few steps from Fifth Avenue.</p>'
            f'<p><b>Inside Namaste Bookshop · Near Union Square</b><br>15-minute tarot guide prices: $35–$40. Online/card totals may differ.</p><p>Looking for a reading today? Check available times before you come.</p><p class="btns"><a class="go" href="/book-today/?format=inperson" data-placement="home_hero">Find an in-person reader</a><a class="alt" href="tel:{G.TEL}">Call {G.PHONE}</a></p><p>Prefer a call? <a href="/phone-tarot-readings/" data-placement="home_phone">Compare readers offering phone sessions</a>.</p></section>'
            f'<ol class="five">' + ''.join(f'<li id="{s}"><h2>{t}</h2><p>{d}</p></li>' for s, t, d in STEPS) + '</ol>'
            f'<section class="today-box"><h2>Bookshop hours</h2><ul class="hrs">' + ''.join(f'<li><span>{d}</span><b>{h}</b></li>' for d, h in G.HOURS) + '</ul>'
            f'<p>Hours are in New York time; holiday hours may differ. Readers keep their own schedules. Check <a href="{E(G.namaste_url("/pages/calendar", "home_calendar"))}" data-link-type="calendar">Namaste\'s current reader calendar</a> and the reader\'s booking page for open times.</p></section>'
            f'<section class="floor"><h2>Readers at our 14th Street tables</h2><p>Any of them is a fine choice for a first reading. Compare their services or go straight to their Square booking page. Listed guide prices may differ from online/card totals.</p><ul>'
            + ''.join(reader_card(k, 'home_readers') for k, l in FLOOR) + '</ul>'
            f'<p class="sm">More readers work in private rooms upstairs; <a href="/book-today/">see everyone</a>.</p></section>'
            + f'<section class="after"><h2>After the reading: your own deck</h2><p>Want to try it at home? We keep a short shelf of easy first decks, starter kits and beginner books.</p><p><a class="go" href="/your-own-deck/">See first decks</a></p></section>')
    # Put bookable choices before the long first-visit guide.
    start, end = home.index('<section class="floor">'), home.index('<section class="after">')
    choices = home[start:end]
    home = home[:start] + home[end:]
    at = home.index('<ol class="five">')
    home = home[:at] + choices + home[at:]
    G.add('/', 'NYC Tarot Reader | Your First Tarot Reading at Namaste Bookshop',
          'Plan your first tarot reading at Namaste Bookshop near Union Square: explore readers, prices and what to expect. Check availability for a same-day session.', home,
          ld=[G.shop_ld()])
    wf = [('Can I just walk in?', 'You can walk in and ask. Whether someone can read for you right away depends on who is working and whether they have an open slot. Calling ahead on ' + G.PHONE + ' saves a wasted trip.'),
          ('How far ahead should I book?', 'Same-day booking often works. Weekends and evenings fill faster, so book earlier for those.'),
          ('Can I pay with cash?', 'Call Namaste Bookshop on ' + G.PHONE + ' to confirm payment options and availability before visiting.')]
    wb = ('<section class="pg"><h1>Walk in, or book a time?</h1><div class="vs"><div><h2>Booking</h2><ul><li>Choose an available time</li><li>You pick the reader</li><li>Review payment and booking terms on Square</li></ul></div>'
          '<div><h2>Walking in</h2><ul><li>Good if you are already nearby</li><li>Depends on who is free</li><li>Check with staff when you arrive</li></ul></div></div>'
          '<p>If you have your heart set on a reading today, booking is the safer bet. Open <a href="/book-today/">today\'s readers</a>, pick one and choose an open time.</p>'
          '<dl class="qa">' + ''.join(f'<dt>{q}</dt><dd>{a}</dd>' for q, a in wf) + f'</dl><p><a class="go" href="/book-today/">Check today\'s openings</a></p></section>')
    G.add('/walk-in-or-book/', 'Walk-In Tarot Reading in NYC or Book Ahead? | NYC Tarot Reader',
          'Should you walk in or book a first tarot reading with NYC Tarot Reader? What each option means for a first-timer, and how to grab a same-day slot.', wb,
          ld=[G.faq_ld(wf)], crumbs=[('Today', '/'), ('Walk in or book', '/walk-in-or-book/')])
    qs = [('Work', 'What would help me most at work over the next few months?'), ('Love', 'What am I not seeing about this relationship?'),
          ('A decision', 'What should I weigh before I decide on this?'), ('A rough patch', 'What can I lean on while this is hard?'), ('Just curious', 'What do I most need to hear right now?')]
    wa = ('<section class="pg"><h1>What to ask at your first reading</h1><p>You do not have to tell the reader your whole story. One honest question is enough to start.</p>'
          '<h2>Questions that read well</h2><ul class="qs">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in qs) + '</ul>'
          '<h2>Questions that read badly</h2><p>Very narrow yes-or-no questions, and questions about what someone else is secretly thinking, tend to give muddy answers. Try turning them around: instead of "Does he like me?", ask "How can I tell where I stand?"</p>'
          '<h2>Is it okay to say nothing?</h2><p>Yes. Some people like to stay quiet and see what the cards bring up. Tell the reader that is what you want.</p></section>')
    G.add('/what-to-ask/', 'Good Questions for Your First Tarot Reading | NYC Tarot Reader',
          'Simple questions that work well in a first tarot reading, a few that do not, and whether you need to share anything at all.', wa,
          crumbs=[('Today', '/'), ('What to ask', '/what-to-ask/')])
    wc = (f'<section class="pg"><h1>What a tarot reading costs here</h1><table class="cost"><thead><tr><th>Length</th><th>Typical price</th></tr></thead><tbody>'
          f'<tr><td>15 minutes</td><td>$35 to $40</td></tr><tr><td>30 minutes</td><td>$70 to $80</td></tr><tr><td>45 minutes</td><td>$100 to $110</td></tr><tr><td>60 minutes</td><td>$130 to $140</td></tr></tbody></table>'
          f'<p>These ranges come from our readers\' posted guide prices. Online/card totals may differ. A few specialists, mostly astrologers, charge more. Review the current service price and cancellation terms on Square before confirming.</p>'
          f'<h2>Tipping</h2><p>Tipping is up to you. It is never expected.</p><p><a class="go" href="/book-today/">See prices for each reader</a></p></section>')
    G.add('/what-it-costs/', 'How Much Is a Tarot Reading in NYC? Our Prices | NYC Tarot Reader',
          'Typical tarot reading prices at NYC Tarot Reader in Manhattan: about $35 for 15 minutes up to about $140 for an hour, with exact prices before you pay.', wc,
          crumbs=[('Today', '/'), ('Cost', '/what-it-costs/')])
    at = ('<section class="pg"><h1>What happens at the table</h1><ol class="tl"><li><b>Hello.</b> The reader asks your name and whether you have a question.</li>'
          '<li><b>Shuffle.</b> Some readers hand you the deck; some shuffle for you.</li><li><b>The spread.</b> Cards go down in a pattern. Each spot in it means something.</li>'
          '<li><b>The talk.</b> The reader explains the cards and how they connect. This is your time, so interrupt with questions.</li><li><b>Wrap-up.</b> Many readers sum it up in a sentence or two. If you would like a picture of the cards, ask before you snap one.</li></ol>'
          '<h2>A few things first-timers wonder</h2><p><b>Will it be scary?</b> Cards like Death or The Tower usually point to change, not disaster. A good reader explains them calmly.</p>'
          '<p><b>Will they tell me what to do?</b> A reading offers perspective. The decision stays yours, and health, legal or emotional crises need a professional, not a deck.</p></section>')
    G.add('/at-the-table/', 'What Happens During a Tarot Reading: A First-Timer\'s View | NYC Tarot Reader',
          'Step by step through a first tarot reading with NYC Tarot Reader, from shuffle to wrap-up, and answers to the worries first-timers usually have.', at,
          crumbs=[('Today', '/'), ('At the table', '/at-the-table/')])
    fs = (f'<section class="pg"><h1>Finding our tables</h1><p>Our readings happen inside Namaste Bookshop.</p><p class="addr">{G.ADDR}</p><p>Look for it a few doors from the Fifth Avenue corner, on 14th, in the blocks linking Union Square to the Village.</p>'
          f'<h2>By subway</h2><ul><li>Coming on the L, or on the N, Q, R, W, or the 4, 5, 6? Get off at Union Square, then head west along 14th, crossing University Place and then Fifth.</li><li>On the F or M (or the L from the west side), or on PATH, use the Sixth Avenue stop and head east toward Fifth.</li></ul>'
          f'<h2>Upstairs readings</h2><p>Some readers see clients upstairs in Suite 1104, reached through the 80 Fifth Avenue door of the same building with its entrance around the corner. If your reader works upstairs, go there.</p>'
          f'<p><a class="go" href="{G.DIRECTIONS}">Open directions</a> <a class="alt" href="tel:{G.TEL}">{G.PHONE}</a></p></section>')
    G.add('/find-the-shop/', 'Directions to NYC Tarot Reader, 2 W 14th St | NYC Tarot Reader',
          'How to get to your NYC Tarot Reader session inside Namaste Bookshop: subway lines, which corner to look for, and where upstairs readings happen.', fs,
          crumbs=[('Today', '/'), ('Find the shop', '/find-the-shop/')])

    UP = [k for k in R if R[k]['home'] in ('upstairs', 'both')]
    REMOTE = [k for k in R if R[k]['home'] == 'remote']
    for k in R:
        r = R[k]; first = r['name'].split()[0]
        blurb = dict(FLOOR).get(k) or MORE[k]
        spot = {'bookshop': 'At our 14th Street tables inside the shop.', 'upstairs': 'In a private room upstairs at 80 Fifth Avenue, Suite 1104.', 'both': 'Some days at the 14th Street tables, some days upstairs in Suite 1104.', 'remote': 'Remote sessions only right now.'}[r['home']]
        body = (f'<section class="pg"><p class="stub">Reader card</p><div class="card"><img src="{E(G.headshot(k, 300))}" alt="{E(r["name"])}" width="120" height="120"><div><h1>{E(r["name"])}</h1><p>{E(blurb)}</p></div></div>'
                f'<p><b>Where:</b> {spot}' + (' Phone sessions too.' if r['phone'] else '') + '</p>'
                f'<p class="btns"><a class="go" href="{E(r["book"])}" data-reader-id="{E(k)}" data-placement="reader_profile" rel="nofollow noopener">See {E(first)}\'s open times</a><a class="alt" href="tel:{G.TEL}">Call {G.PHONE}</a></p>'
                f'<h2>Lengths and prices</h2>{G.services_list(k, "table")}'
                f'<p class="sm">Listed guide prices; online/card totals may differ. Confirm the current service, price, location and cancellation terms on Square before booking. For a phone session, choose an available phone service on Square.</p>'
                f'<p class="sm">The button opens {E(first)}\'s Square scheduling page. Choose an available time and follow its confirmation steps to book.</p>'
                f'<p><a href="{E(G.namaste_url("/pages/book-a-reading", "reader_" + k))}" data-link-type="readers" data-reader-id="{E(k)}">See Namaste Bookshop\'s current reader list and prices</a>.</p><p><a href="/book-today/">Explore readers</a></p></section>')
        service = {'jennifer-shanteau': 'Hypnotherapy & Energy Work', 'lu-camy': 'Oracle Readings & Hypnosis', 'mychal-a-bryan': 'Remote Tarot & Astrology'}.get(k, 'Tarot Readings')
        place = 'Remote sessions through Namaste Bookshop.' if r['home'] == 'remote' else 'Sessions at Namaste Bookshop in Manhattan.'
        G.add(f'/readers/{k}/', f'{r["name"]}: {service} | NYC Tarot Reader', f'{r["name"]}: {service.lower()}. {place} Listed sessions from ${r["from"]}; check current times and prices before booking.', body,
              ld=[G.person_ld(k, f'/readers/{k}/')], crumbs=[('Today', '/'), ('Readers', '/book-today/'), (r['name'], f'/readers/{k}/')])
    row = lambda k: reader_card(k, 'reader_directory')
    bt = ('<section class="pg floor" data-reader-directory><h1>Find your NYC reading</h1><p>Compare readers and go directly to their booking pages. Choose a service, review the current price and terms, then select an open time and complete Square’s confirmation steps.</p>'
          '<p><b>Same-day sessions depend on availability.</b> These are listed guide prices, not live quotes; online/card totals may differ. A starting price may apply to a different service than the one you choose.</p>'
          f'<p><a href="{E(G.namaste_url("/pages/calendar", "reader_calendar"))}" data-link-type="calendar">See Namaste’s reader calendar</a> · <a href="tel:{G.TEL}">Need help choosing? Call {G.PHONE}</a></p>'
          '<div class="reader-filters" data-reader-filters hidden><label for="reader-format">Session format<select id="reader-format"><option value="">All formats</option><option value="inperson">In person</option><option value="phone">Phone option</option><option value="remote">Remote only</option></select></label>'
          '<label for="reader-budget">Starting guide price<select id="reader-budget"><option value="">Any price</option><option value="40">$40 or less</option><option value="80">$80 or less</option></select></label><button type="button" data-reader-reset>Reset filters</button><p data-reader-count role="status" aria-live="polite"></p></div>'
          '<p data-reader-empty hidden>No readers match these preferences. Reset the filters or call the shop for help.</p>'
          '<section data-reader-group><h2>At the 14th Street tables</h2><ul>' + ''.join(row(k) for k, _ in FLOOR) + '</ul></section>'
          '<section data-reader-group><h2>Upstairs, by appointment</h2><ul>' + ''.join(row(k) for k in UP) + '</ul></section>'
          '<section data-reader-group><h2>Remote sessions</h2><ul>' + ''.join(row(k) for k in REMOTE) + '</ul></section>'
          f'<p><a href="{E(G.namaste_url("/pages/book-a-reading", "reader_directory"))}" data-link-type="readers">View Namaste Bookshop’s current reader list</a>. Your appointment is booked only after you complete the scheduling provider’s confirmation steps.</p></section><script src="/assets/readers.js" defer></script>')
    G.add('/book-today/', 'Find a Tarot Reader in NYC: Services & Booking | NYC Tarot Reader', 'Explore Namaste Bookshop readers, listed service prices and booking links. Check current availability for in-person or remote sessions.', bt,
          crumbs=[('Today', '/'), ('Readers', '/book-today/')])
    phone_faq = [
        ('How do I book a phone reading?', 'Choose one of the readers below, open Square and select a Phone Session service. Review the duration, price, time zone and cancellation terms before confirming. Enter the phone number where your reader can reach you in the booking provider’s form.'),
        ('Do I have to be in New York?', 'You do not need to visit the shop. Namaste offers phone sessions with its New York readers. Check the time zone shown when choosing your appointment and follow the instructions in your confirmation.'),
        ('How much is a phone reading?', 'The starting guide prices below come from the reader list. They are not online phone-session quotes. The exact price depends on your reader, service and duration; review the current total on Square before paying.'),
        ('What if there is no Phone Session available?', 'Do not book an in-person service expecting a phone call. Try another reader or contact Namaste Bookshop for help. Availability varies by reader and day.')]
    phone = ('<section class="pg floor"><p class="stub">Namaste Bookshop · NYC readers, by phone</p><h1>Phone tarot readings with New York readers</h1>'
             '<p>Want a reading without traveling to Union Square? These Namaste Bookshop readers list phone options. Compare their approaches below, then select an available <b>Phone Session</b> on Square.</p>'
             '<p><a class="go" href="#phone-readers">Compare phone readers</a> <a href="/book-today/">Prefer an in-person session?</a></p>'
             '<h2>Before you book</h2><ol><li>Choose a reader and open their booking page.</li><li>Select a phone service, not an in-person appointment. Review the service description, current price and cancellation terms.</li><li>Check the appointment time zone and provide your callback number to Square. Finish the provider’s confirmation steps.</li></ol>'
             '<h2 id="phone-readers">Choose a reader with phone options</h2><p>Guide prices may differ from online/card totals. Open Square to check the exact phone service and availability.</p><ul>'
             + ''.join(reader_card(k, 'phone_landing') for k in R if R[k]['phone']) + '</ul>'
             '<h2>Getting ready for the call</h2><p>Find a quiet place, charge your phone and have your booking confirmation nearby. Write down one focused question or a few topics you want to discuss. Your reader can describe the cards as the session unfolds; you can ask follow-up questions.</p>'
             '<p>For ideas, read <a href="/what-to-ask/">what to ask at your first tarot reading</a>. If you would rather sit across the table from your reader, see <a href="/find-the-shop/">directions to Namaste near Union Square</a>.</p>'
             '<h2>Phone reading questions</h2><dl class="qa">' + ''.join(f'<dt>{E(q)}</dt><dd>{E(a)}</dd>' for q, a in phone_faq) + '</dl>'
             f'<p>For current service instructions, see <a href="{E(G.namaste_url("/pages/phone-tarot-readings", "phone_landing"))}">Namaste’s phone reading guide</a> or call <a href="tel:{G.TEL}">{G.PHONE}</a>.</p></section>')
    G.add('/phone-tarot-readings/', 'Phone Tarot Readings with NYC Readers | Namaste Bookshop',
          'Compare five Namaste Bookshop readers offering phone sessions. Explore their approaches, check current prices and choose an available phone reading on Square.', phone,
          ld=[G.faq_ld(phone_faq)], crumbs=[('Home', '/'), ('Phone readings', '/phone-tarot-readings/')])
    G.add('/privacy/', 'Privacy | NYC Tarot Reader', 'Analytics and booking privacy on nyctarotreader.com.',
          '<section class="pg">' + G.privacy('nyctarotreader.com does not collect names, emails or payments itself; reserving opens your reader\'s scheduling page.', products=True) + '</section>', crumbs=[('Today', '/'), ('Privacy', '/privacy/')])

NOTFOUND_DESC = 'Page not found on nyctarotreader.com.'
NOTFOUND = '<section class="pg"><h1>Wrong turn</h1><p>This page is not part of the guide. <a href="/">Start from step one</a>.</p></section>'

CSS = """.card{display:flex;gap:16px;align-items:center}.card img{width:120px;height:120px;object-fit:cover;border-radius:12px;flex:none}.card h1{margin:0}
table.svc{border-collapse:collapse;width:100%;background:#fff}table.svc td{padding:8px 12px;border-bottom:1px solid var(--sand)}table.svc td+td{text-align:right;font-weight:700;color:var(--clay)}
:root{--clay:#b4532a;--cream:#fdf6ec;--char:#2b2522;--sand:#f1e2cc;--ink:#2b2522;--accent:#b4532a;--onaccent:#fff;--onink:#fff;--paper:#fdf6ec;--soft:#f1e2cc;--body:'Source Serif 4',Georgia,serif;--display:'Bricolage Grotesque',system-ui,sans-serif;--btnr:8px;--r:10px;--line:#e3d2b8;--muted:#6b5f57;--focus:#b4532a}
.hr{display:flex;align-items:center;gap:14px}.cartbtn{position:relative;display:block;color:var(--char);width:28px;height:28px}.cartbtn svg{width:26px;height:26px}.cartn{position:absolute;top:-6px;right:-9px;background:var(--clay);color:#fff;border-radius:99px;font:700 .7rem sans-serif;padding:2px 6px}
.after{background:var(--sand);border-radius:14px;padding:6px 20px 18px;margin:26px 0}
*{box-sizing:border-box}body{margin:0;background:var(--cream);color:var(--char);font:17px/1.6 'Source Serif 4',Georgia,serif}a{color:#9a3f18}
h1,h2{font-family:'Bricolage Grotesque',system-ui,sans-serif;line-height:1.1;letter-spacing:-.01em}h1{font-size:clamp(2.1rem,8vw,3.4rem);font-weight:800;margin:.15em 0 .3em}
.skip{position:absolute;left:-999px}.skip:focus{left:6px;top:6px;background:#fff;padding:6px}
.strip{background:var(--char);color:#f6e7d3;text-align:center;font:600 .8rem 'Bricolage Grotesque',sans-serif;padding:6px}
.hdr{display:flex;justify-content:space-between;align-items:center;padding:14px 16px;max-width:900px;margin:0 auto}
.nm{font:800 1.5rem 'Bricolage Grotesque',sans-serif;text-decoration:none;color:var(--clay);line-height:.95}.nm span{display:block;color:var(--char);font-size:.95rem;font-weight:600}
.today{background:var(--clay);color:#fff;text-decoration:none;padding:10px 14px;border-radius:6px;font:700 .9rem 'Bricolage Grotesque',sans-serif}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:0 16px 10px;max-width:900px;margin:0 auto;scrollbar-width:none}.tabs a{white-space:nowrap;border:1.5px solid var(--char);border-radius:99px;padding:5px 12px;text-decoration:none;color:var(--char);font:600 .85rem 'Bricolage Grotesque',sans-serif}
.tabs a.here{background:var(--char);color:var(--cream)}
main{max-width:900px;margin:0 auto;padding:0 16px 30px}
.ticket{background:#fff;border:2px dashed var(--clay);border-radius:14px;padding:22px 18px;margin-top:8px}.stub{font:700 .75rem 'Bricolage Grotesque',sans-serif;text-transform:uppercase;letter-spacing:.12em;color:var(--clay);margin:0}
.sub{font-size:1.1rem}.btns{display:flex;flex-wrap:wrap;gap:10px}.go{display:inline-block;background:var(--clay);color:#fff;text-decoration:none;padding:13px 18px;border-radius:8px;font:700 1rem 'Bricolage Grotesque',sans-serif}
.alt{display:inline-block;padding:13px 18px;border:2px solid var(--char);border-radius:8px;text-decoration:none;color:var(--char);font:700 1rem 'Bricolage Grotesque',sans-serif}
.five{list-style:none;padding:0;counter-reset:s;margin:26px 0}.five li{counter-increment:s;position:relative;padding:4px 0 10px 62px;border-left:3px solid var(--sand);margin-left:22px}
.five li:before{content:counter(s);position:absolute;left:-24px;top:0;width:44px;height:44px;border-radius:50%;background:var(--clay);color:#fff;display:grid;place-items:center;font:800 1.2rem 'Bricolage Grotesque',sans-serif}
.five h2{margin:.25em 0 .2em;font-size:1.3rem}.five p{margin:0}
.today-box{background:var(--sand);border-radius:14px;padding:6px 18px 14px}.hrs{list-style:none;padding:0}.hrs li{display:flex;justify-content:space-between;border-bottom:1px solid #e3cfb2;padding:6px 0}
.floor ul{list-style:none;padding:0;display:grid;gap:8px}@media(min-width:700px){.floor ul{grid-template-columns:1fr 1fr}}
.floor li>a{display:flex;flex-direction:column;background:#fff;padding:12px 14px;border-radius:10px;text-decoration:none;color:var(--char);border-left:5px solid var(--clay)}.floor b{font-family:'Bricolage Grotesque',sans-serif}.floor em{color:var(--clay);font-style:normal;font-weight:600;font-size:.9rem}
.sm{font-size:.9rem}.pg{max-width:720px;padding-top:10px}.vs{display:grid;gap:12px}@media(min-width:640px){.vs{grid-template-columns:1fr 1fr}}.vs>div{background:#fff;border-radius:12px;padding:4px 16px}
.qa dt{font-weight:600;margin-top:.8em}.qa dd{margin:.2em 0 0}.qs{list-style:none;padding:0}.qs li{background:#fff;margin:8px 0;padding:10px 14px;border-radius:10px}.qs b{display:block;color:var(--clay);font-family:'Bricolage Grotesque',sans-serif}
.cost{width:100%;border-collapse:collapse;background:#fff}.cost td,.cost th{padding:10px;border-bottom:1px solid var(--sand);text-align:left}.tl li{margin:.5em 0}.addr{font:700 1.2rem 'Bricolage Grotesque',sans-serif}
.ftr{background:var(--char);color:#e9dccb;padding:22px 16px;font-size:.9rem}.ftr a{color:#f2b28f}
"""

CSS += """
[hidden]{display:none!important}.floor li[data-reader-card]{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px;display:flex;flex-direction:column}.reader-summary{display:flex;gap:12px;align-items:center}.reader-summary img{border-radius:50%;object-fit:cover;flex:none}.reader-summary h3{font:700 1.15rem var(--display);margin:0}.reader-summary a{color:var(--char)}.floor li[data-reader-card] p{margin:.5em 0}.reader-actions{margin-top:auto;padding-top:12px;display:flex;flex-direction:column;align-items:flex-start;gap:12px}.reader-actions .go{width:100%;text-align:center}.reader-filters{background:var(--sand);padding:16px;border-radius:12px;display:flex;flex-wrap:wrap;gap:12px;align-items:end}.reader-filters label{flex:1;min-width:180px;font-weight:600}.reader-filters select{display:block;width:100%;font:inherit;padding:10px;border:1px solid var(--muted);border-radius:6px;background:white;color:var(--char)}.reader-filters button{font:inherit;padding:10px;background:white;border:1px solid var(--muted);border-radius:6px;cursor:pointer}.reader-filters p{width:100%;margin:0;font-size:.9rem}.booking-next{background:var(--sand);padding:20px;border-radius:12px;margin:24px 0}a:focus-visible,button:focus-visible,select:focus-visible{outline:3px solid var(--char);outline-offset:4px}
"""

CSS += "dl.qa{display:block;background:transparent;color:var(--char);font:inherit;text-align:left;cursor:auto;margin:1em 0;border-radius:0}"
