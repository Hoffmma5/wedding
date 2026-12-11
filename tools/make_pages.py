"""Generate the inner pages from one template (run from the project root).

  python tools/make_pages.py

Content comes from the Tavira invitation. Edit the text here and re-run,
or edit the generated .html files by hand (then stop using this script).
"""

NAV = [
    ("index", "Home"),
    ("program", "Program"),
    ("accommodation", "Accommodation"),
    ("travel", "Travel"),
    ("weather", "Weather"),
    ("location", "Algarve"),
    ("map", "Guests"),
]

# The village's three pigments: azulejo blue, roof terracotta, sage olive.
# One ink per page; its sections use the same ink.
BLUE, TERRACOTTA, OLIVE = "#1f4fa0", "#b66238", "#7b8152"

VENUE = """Hotel Rural Quinta do Marco</strong><span>Sítio do Marco, 632A<br>
          Santa Catarina da Fonte do Bispo 8800-164<br>Tavira &ndash; Algarve, Portugal</span>"""

import re
import icons   # tools/icons.py
import cal_event   # tools/cal_event.py
import make_lang   # tools/make_lang.py

PAGES = {}


def html_attr(url):
    return url.replace("&", "&amp;")

TIPS_HTML = "\n".join(f'        <li>{icons.svg(paths)}<span>{text}</span></li>' for paths, text in icons.TIPS)

PAGES["travel"] = ("Travel", BLUE, f"""
    <div class="inv-grid map-grid">
      <div>
      <header class="inv-head">
        <h1 class="script">Travel</h1>
        <p class="sc">Let us help you plan your trip</p>
      </header>
      <div class="prose">
        <dl class="facts-list">
          <div><dt class="sc">Dates</dt><dd><strong>1st, 2nd &amp; 3rd of October 2027</strong><span>Friday to Sunday</span></dd></div>
          <div><dt class="sc">Wedding venue</dt><dd><strong>{VENUE}</dd></div>
          <div><dt class="sc">Closest airport</dt><dd><strong>FAO &ndash; Faro</strong><span>30 min by car</span></dd></div>
        </dl>
        <p>Flights from <strong>Nuremberg</strong>, <strong>Prague</strong> or <strong>Berlin</strong> are good options.</p>
      </div>
      </div>
      <div class="map-slot">
      <figure class="art map-art">
        <img src="assets/art/iberia-map.webp" alt="Map of Portugal and western Spain: Tavira is on the Algarve coast, just east of Faro airport" width="723" height="922">
        <svg class="map-labels" viewBox="0 0 723 922" aria-hidden="true">
          <path class="route" d="M712 24C650 320 430 560 268 784"/>
          <path class="plane" transform="translate(466 520) rotate(216) scale(2.2) translate(-12 -12)" d="M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z"/>
          <text class="country" transform="translate(316 470) rotate(-84)">Portugal</text>
          <text class="country es" x="598" y="420">España</text>
          <text class="sea" transform="translate(66 500) rotate(-84)">Oceano Atlântico</text>
          <circle class="town" cx="265" cy="788" r="5"/>
          <text class="town-name" x="252" y="830">Faro</text>
          <image href="assets/art/pearl.webp" x="276" y="750" width="68" height="51"/>
          <text class="tavira" x="300" y="868">Tavira</text>
        </svg>
      </figure>
      </div>
    </div>

    <section class="inv-section">
      <img class="vignette" src="assets/art/shrimp.webp" alt="" width="640" height="479">
      <header class="inv-head">
        <h2 class="script">transfer</h2>
        <p class="sc">From the airport to Tavira&hellip;</p>
      </header>
      <div class="prose center">
        <p>Arriving on the 1st or flying home on the 3rd? <strong>We drive you</strong> between Faro and the hotel.</p>
        <p>On other days, please rent or share a car, or take a taxi.</p>
      </div>
    </section>

    <section class="inv-section">
      <header class="inv-head">
        <h2 class="script">good to know</h2>
        <p class="sc">A few little things</p>
      </header>
      <ul class="tips">
{TIPS_HTML}
      </ul>
    </section>""")

PAGES["weather"] = ("Weather &amp; what to pack", TERRACOTTA, f"""
    <div class="inv-grid flip weather-intro">
      <div>
        <header class="inv-head">
          <h1 class="script">the Weather</h1>
          <p class="sc">A forecast for the festivities</p>
        </header>
        <div class="prose">
          <p>Warm, sunny afternoons and cooler evenings. Pack sunglasses &ndash; and an umbrella, just in case.</p>
        </div>
      </div>
      <figure class="art"><img src="assets/art/sun.webp" alt="" width="520" height="520"></figure>
    </div>
    <div class="wx">
      <div>{icons.svg(icons.WEATHER["sun"])}<b>25&nbsp;&deg;C</b><span>Average daytime high</span></div>
      <div>{icons.svg(icons.WEATHER["moon"])}<b>16&nbsp;&deg;C</b><span>Average nighttime low</span></div>
      <div>{icons.svg(icons.WEATHER["rain"])}<b>6 days</b><span>With measurable rain per month</span></div>
    </div>
    <p class="wx-link"><a href="https://www.yr.no/en/forecast/daily-table/2-2262744/Portugal/Faro/Tavira" target="_blank" rel="noopener">Current weather in Tavira on yr.no &nearr;</a></p>

    <section class="inv-section">
      <header class="inv-head"><h2 class="script">What to Pack</h2></header>
      <div class="inv-grid" style="--side:240px">
        <div class="prose">
          <ul>
            <li>Wedding clothes</li>
            <li>Swimwear &amp; flip-flops</li>
            <li>A jacket for the evening</li>
            <li>1 umbrella</li>
          </ul>
        </div>
        <figure class="art"><img class="crabs" src="assets/art/crabs.webp" alt="Two crabs" tabindex="0" role="button" width="560" height="585" style="--art:240px"></figure>
      </div>
    </section>""")

FACILITIES_HTML = "\n".join(f'        <li>{icons.svg(paths)}{name}</li>' for name, paths in icons.FACILITIES)

PAGES["accommodation"] = ("The hotel", OLIVE, f"""
    <header class="inv-head">
      <h1 class="script">the Hotel</h1>
      <p class="sc">Your home for the weekend</p>
    </header>
    <figure class="wide-art"><img src="assets/art/hotel-landscape.webp" alt="Watercolour of the countryside near Tavira, with the sea behind" width="1059" height="437"></figure>
    <div class="prose center">
      <p>We all stay at <strong>Hotel Quinta do Marco</strong>, in the hills above Tavira. <strong>Your room for both nights and the main meals are on us</strong> &ndash; we&rsquo;ll tell each of you which room is yours.</p>
    </div>
    <p class="sc stay-name">Hotel Rural Quinta do Marco</p>
    <dl class="times">
      <div><dt class="sc">Check in</dt><dd>Friday, 01.10.2027, 14:00</dd></div>
      <div><dt class="sc">Check out</dt><dd>Sunday, 03.10.2027, 12:00</dd></div>
    </dl>

    <div class="gallery">
      <div class="mosaic" role="group" aria-label="Photos of Hotel Quinta do Marco">
        <button type="button" class="ph" aria-label="Open photo 1 of 17"><img src="assets/gallery/hotel/01.webp" alt="The quinta from above, with the hills and orchards around it" width="1200" height="800"></button>
        <button type="button" class="ph" aria-label="Open photo 2 of 17"><img src="assets/gallery/hotel/03.webp" alt="The salt-water pool at golden hour" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph" aria-label="Open photo 3 of 17"><img src="assets/gallery/rooms/01.webp" alt="Double room with a terracotta-red bedspread and a view to the hills" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph" aria-label="Open photo 4 of 17"><img src="assets/gallery/rooms/05.webp" alt="Balcony with two chairs looking out over the hills" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph" aria-label="Open photo 5 of 17"><img src="assets/gallery/hotel/04.webp" alt="A shaded terrace with a hanging chair and views over the hills" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 6 of 17"><img src="assets/gallery/hotel/02.webp" alt="The main building and the pool lawn with sun loungers" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 7 of 17"><img src="assets/gallery/hotel/05.webp" alt="Inside the Farroba restaurant, with tables by the windows" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 8 of 17"><img src="assets/gallery/hotel/06.webp" alt="The Quinta do Marco swing overlooking the valley" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 9 of 17"><img src="assets/gallery/hotel/07.webp" alt="Three goats looking over the farm fence" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 10 of 17"><img src="assets/gallery/hotel/08.webp" alt="The children&rsquo;s playground with a slide and swings" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 11 of 17"><img src="assets/gallery/hotel/09.webp" alt="The hotel nestled in the green Algarve hills" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 12 of 17"><img src="assets/gallery/rooms/02.webp" alt="Bright double room with a desk and sunflowers" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 13 of 17"><img src="assets/gallery/rooms/03.webp" alt="Superior room with a wooden screen and two extra beds" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 14 of 17"><img src="assets/gallery/rooms/04.webp" alt="Family room with a double bed, two singles and a sofa" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 15 of 17"><img src="assets/gallery/rooms/06.webp" alt="Bathroom with a walk-in shower" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 16 of 17"><img src="assets/gallery/rooms/07.webp" alt="Bathroom with blue-edged tiles and two basins" width="1200" height="800" loading="lazy"></button>
        <button type="button" class="ph more" aria-label="Open photo 17 of 17"><img src="assets/gallery/rooms/08.webp" alt="Dark stone bathroom with a vessel basin" width="1200" height="800" loading="lazy"></button>
      </div>
      <button type="button" class="gallery-all">See all 17 photos</button>
    </div>

    <section class="inv-section">
      <header class="inv-head">
        <h2 class="script">at the Quinta</h2>
        <p class="sc">Something for everyone</p>
      </header>
      <ul class="facilities">
{FACILITIES_HTML}
      </ul>
      <p class="contact"><a href="https://www.hotelquintadomarco.com/en/" target="_blank" rel="noopener">More about the hotel on its website &nearr;</a></p>
    </section>

    <section class="inv-section">
      <header class="inv-head">
        <h2 class="script">on the map</h2>
        <p class="sc">Hotel Rural Quinta do Marco</p>
      </header>
      <div class="prose">
        <dl class="facts-list">
          <div><dt class="sc">Address</dt><dd><strong>{VENUE}</dd></div>
          <div><dt class="sc">From Faro airport</dt><dd><strong>About 30 min by car</strong><span>Transfers on the 1st and 3rd are on us &ndash; see <a href="travel.html">Travel</a>.</span></dd></div>
        </dl>
      </div>
      <div class="venue-map-wrap">
        <div id="venue-map" class="venue-map" role="region" aria-label="Map: Hotel Rural Quinta do Marco, near Tavira"></div>
        <a class="map-btn" href="https://maps.google.com/?q=Hotel%20Rural%20Quinta%20do%20Marco%2C%20Tavira" target="_blank" rel="noopener">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5c-3.9 0-7 3-7 6.8 0 5 7 12.2 7 12.2s7-7.2 7-12.2c0-3.8-3.1-6.8-7-6.8Zm0 9.3a2.6 2.6 0 1 1 0-5.2 2.6 2.6 0 0 1 0 5.2Z"/></svg>
          Open in Google Maps
        </a>
      </div>
      <p class="map-credit">Basemap: <em>Azulejo Complete</em> by Marek Hoffmann &middot; &copy; OpenStreetMap contributors, Natural Earth</p>
    </section>""")


# Dishes to try (Algarve page): name and what it is. The photos and their
# credits are still in assets/dishes/ if they are ever wanted back.
DISHES = [
    ("pastel-de-nata", "Pastel de nata", "custard tart",
     "Crisp, flaky pastry with a warm, wobbly custard inside. Best straight from the oven with a dusting of cinnamon &ndash; and never just one."),
    ("bolo-de-berlim", "Bola de Berlim", "the beach doughnut",
     "Not a tourist trap &ndash; the Portuguese love it! A sugary doughnut sold by vendors walking along the sand, <em>com creme</em> (filled with custard) or <em>sem creme</em> (plain)."),
    ("bacalhau-com-natas", "Bacalhau com natas", "salt cod with cream",
     "Salt cod baked with cream and potatoes until golden on top. Portuguese comfort food at its best."),
    ("bacalhau-a-bras", "Bacalhau &agrave; Br&aacute;s", "salt cod with egg &amp; fries",
     "Shredded salt cod tossed with onions, matchstick fries and soft scrambled egg, finished with black olives and parsley."),
    ("polvo", "Polvo &agrave; lagareiro", "roasted octopus",
     "Tender octopus roasted with lots of olive oil and garlic, served with little &lsquo;punched&rsquo; potatoes."),
    ("sardinhas", "Sardinhas &amp; peixe grelhado", "grilled fish",
     "Grilled sardines taste like a Portuguese summer. Also ask for the catch of the day &ndash; <em>dourada</em> (sea bream) or <em>robalo</em> (sea bass), simply grilled."),
    ("camarao", "Camar&atilde;o ao alho", "garlic prawns",
     "Prawns sizzling in olive oil, garlic and a little chilli. Keep some bread for the sauce."),
    ("ameijoas", "Am&ecirc;ijoas &agrave; Bulh&atilde;o Pato", "clams",
     "Clams from the Ria Formosa, steamed with garlic, coriander, olive oil and a squeeze of lemon."),
    ("cataplana", "Cataplana", "the Algarve&rsquo;s own",
     "Named after the copper pan it&rsquo;s cooked in: seafood (or pork and clams) steamed in a rich tomato broth and opened at the table. Made for sharing."),
    ("arroz-de-marisco", "Arroz de marisco &amp; arroz de tomate", "seafood rice &amp; tomato rice",
     "Not a paella: a soupy, tomatoey rice full of prawns, clams and crab. Its simpler sister, <em>arroz de tomate</em>, usually comes with fried fish."),
    ("porco-preto", "Porco preto", "black Iberian pork",
     "From the black Iberian pig. Order <em>secretos</em> or <em>plumas</em> &ndash; juicy grilled cuts with loads of flavour."),
]


def dishes_html():
    # Just the name and what it is; the longer notes stay in DISHES for later
    rows = [f'        <li><b>{name}</b><span>{sub}</span></li>' for slug, name, sub, text in DISHES]
    return "\n".join(rows)


DISHES_HTML = dishes_html()

PAGES["location"] = ("The Algarve", BLUE, f"""
    <header class="inv-head">
      <h1 class="script">the Algarve</h1>
      <p class="sc">The south of Portugal&hellip;</p>
    </header>
    <div class="inv-grid flip algarve-intro">
      <div>
        <div class="prose">
          <p>We come back to the Algarve every summer: beach, pool and long dinners with a full house. The door stays open to let the wind through, and nobody leaves the table for at least three hours.</p>
          <p>Our wedding is near <strong>Tavira</strong>, a little town where life moves at its own pace &ndash; whitewashed houses, terracotta roofs, cobbled streets and a river running through. Just beyond: salt flats, endless sandy beaches and the Atlantic.</p>
          <p>The celebration is up in the hills at <a href="accommodation.html">Hotel Quinta do Marco</a>, 15 minutes from town. If you come early or stay longer, here is the Algarve we love.</p>
        </div>
      </div>
      <figure class="art tile-art">
        <img class="tile" src="assets/art/tile.webp" alt="" width="640" height="644">
        <img class="sardine" src="assets/art/sardine.webp" alt="Sardine" title="Psst, give it a tap" tabindex="0" role="button" width="900" height="319">
      </figure>
    </div>
    <section class="inv-section">
      <header class="inv-head">
        <h2 class="script">our favourites</h2>
        <p class="sc">Beaches, food &amp; things to do</p>
      </header>
      <div class="prose center">
        <p>The Algarve is full of wonderful corners, with crystal-clear blue water and amazing restaurants. Some recommendations are old family traditions we return to almost every summer, some we have collected ourselves &ndash; now we&rsquo;ve put them all together to share them with you.</p>
      </div>
      <div class="places-app">
        <div class="places-side">
          <div class="place-chips" role="group" aria-label="Show on the map">
            <button type="button" data-cat="" aria-pressed="true">All</button>
            <button type="button" data-cat="beach" aria-pressed="false">Beaches</button>
            <button type="button" data-cat="food" aria-pressed="false">Eat &amp; drink</button>
            <button type="button" data-cat="sight" aria-pressed="false">Things to do</button>
          </div>
          <ul id="places-list" class="places-list" aria-label="Places"></ul>
        </div>
        <div class="places-map-wrap">
          <div id="places-map" class="places-map" role="region" aria-label="Map of our favourite places in the Algarve"></div>
        </div>
      </div>
      <p class="map-credit">Basemap: <em>Azulejo Complete</em> by Marek Hoffmann &middot; &copy; OpenStreetMap contributors, Natural Earth</p>
    </section>

    <section class="inv-section">
      <header class="inv-head">
        <h2 class="script">Costa Vicentina</h2>
        <p class="sc">Got a few extra days? Drive down the coast</p>
      </header>
      <div class="prose center">
        <p>From Lagos up to Sines: fishing villages, fresh fish, big cliffs and wild, windy beaches. Our favourites are Castelejo, Bordeira, Amado and Odeceixe.</p>
      </div>
    </section>

    <details class="inv-section more">
      <summary>
        <span class="inv-head">
          <h2 class="script">dishes to try</h2>
          <span class="sc">Eat like a local</span>
        </span>
      </summary>
      <ul class="dishes">
{DISHES_HTML}
      </ul>
    </details>""")

CAL_ICON = icons.svg('<rect class="f" x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/>'
                     '<path d="m9.2 14.6 2 2 3.8-4"/>')
ADD_TO_CALENDAR = f"""    <div class="add-cal">
      <span class="add-cal-label">{CAL_ICON}<span class="sc">Add to your calendar</span></span>
      <span class="add-cal-links">
        <a href="{html_attr(cal_event.google_url())}" target="_blank" rel="noopener">Google</a>
        <a href="{cal_event.ICS_PATH}" download>Apple</a>
        <a href="{html_attr(cal_event.outlook_url())}" target="_blank" rel="noopener">Outlook</a>
      </span>
    </div>"""

PAGES["program"] = ("Program", TERRACOTTA, f"""
    <header class="inv-head">
      <h1 class="script">the Program</h1>
      <p class="sc">Three days in Tavira</p>
    </header>
{ADD_TO_CALENDAR}

    <article class="day">
      <div class="prose">
        <h2 class="script">friday</h2>
        <p class="sc">Welcome party &middot; 01.10.2027</p>
        <dl class="timetable">
          <div><dt>14:00</dt><dd>Hotel check-in</dd></div>
          <div><dt>15:00</dt><dd>Pool time</dd></div>
          <div><dt>18:00</dt><dd>Welcome party</dd></div>
          <div><dt>19:00</dt><dd>Reception dinner</dd></div>
        </dl>
      </div>
      <img class="day-art disco" src="assets/art/disco-ball.webp" alt="Disco ball" title="Give it a spin" tabindex="0" role="button" width="337" height="436" style="--art:170px">
    </article>

    <article class="day full">
      <div class="prose">
        <h2 class="script">the Wedding Day</h2>
        <p class="sc">Saturday &middot; 02.10.2027</p>
        <dl class="timetable">
          <div><dt>08:00</dt><dd>Morning yoga</dd></div>
          <div><dt>09:00</dt><dd>Breakfast</dd></div>
          <div><dt>10:00</dt><dd>Pool Zumba</dd></div>
          <div><dt>12:00</dt><dd>Light lunch</dd></div>
          <div><dt>15:30</dt><dd>Ceremony</dd></div>
          <div><dt>16:00</dt><dd>Cocktail party</dd></div>
          <div><dt>18:00</dt><dd>Wedding dinner</dd></div>
          <div><dt>21:00</dt><dd>Disco party</dd></div>
        </dl>
      </div>
      <img src="assets/art/long-table.webp" alt="Watercolour of guests at a long dinner table" width="1061" height="194" style="width:100%;height:auto">
    </article>

    <article class="day flip">
      <div class="prose">
        <h2 class="script">sunday</h2>
        <p class="sc">Farewell &middot; 03.10.2027</p>
        <dl class="timetable">
          <div><dt>10:00</dt><dd>Brunch</dd></div>
          <div><dt>10:15</dt><dd>Wedding favours</dd></div>
          <div><dt>12:00</dt><dd>Hotel check-out</dd></div>
        </dl>
        <p class="day-note">If you&rsquo;re planning to stay a little longer, feel free to enjoy the hotel&rsquo;s pool and other facilities until it&rsquo;s time for you to leave!</p>
      </div>
      <img class="day-art" src="assets/art/oysters.webp" alt="" width="520" height="522" style="--art:200px">
    </article>""")

PAGES["rsvp"] = ("RSVP", OLIVE, """
    <header class="inv-head">
      <h1 class="script">RSVP</h1>
      <p class="sc">Let us know if you can join us</p>
    </header>
    <div class="prose center">
      <p>We&rsquo;d love to celebrate with you in Tavira on <strong>1st, 2nd &amp; 3rd of October 2027</strong>.</p>
    </div>

    <div class="rsvp" id="rsvp-app">
      <!-- Step 1: which part of the family -->
      <section class="rsvp-step" data-step="group">
        <p class="rsvp-q">Which part of our big family are you?</p>
        <div class="rsvp-choices">
          <button type="button" class="rsvp-choice" data-group="cz" lang="cs"><svg class="flag" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="10" fill="#fff"/><rect y="10" width="30" height="10" fill="#d7141a"/><path d="M0 0l15 10L0 20z" fill="#11457e"/></svg>&#268;esk&aacute; rodina</button>
          <button type="button" class="rsvp-choice" data-group="pt" lang="pt"><svg class="flag" viewBox="0 0 30 20" aria-hidden="true"><rect width="12" height="20" fill="#046a38"/><rect x="12" width="18" height="20" fill="#da291c"/><circle cx="12" cy="10" r="4.2" fill="#ffe900"/></svg>Fam&iacute;lia portuguesa</button>
          <button type="button" class="rsvp-choice" data-group="friends"><svg class="flag heart" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.5 2.9 4.5 6.6 4.5c2.2 0 3.6 1.2 5.4 3.2 1.8-2 3.2-3.2 5.4-3.2 3.7 0 5.7 4 4.2 7.3C19.5 16.4 12 21 12 21z"/></svg>Friends who are basically family</button>
        </div>
      </section>

      <!-- Step 2: find your name -->
      <section class="rsvp-step" data-step="name" hidden>
        <p class="rsvp-q">Find your name</p>
        <input type="search" id="rsvp-filter" class="rsvp-filter" placeholder="Search for your name" aria-label="Search for your name" autocomplete="off" hidden>
        <ul class="rsvp-guests" id="rsvp-guests"></ul>
        <p class="rsvp-status" id="rsvp-guest-status" role="status"></p>
        <button type="button" class="rsvp-link" data-back="group">&larr; Back</button>
      </section>

      <!-- Step 3: yes or no, and a note -->
      <form class="rsvp-step" id="rsvp-form" data-step="answer" hidden novalidate>
        <p class="rsvp-who"><strong id="rsvp-who-name"></strong> <button type="button" class="rsvp-link" data-back="name">Not you?</button></p>
        <fieldset class="rsvp-answer">
          <legend class="rsvp-q">Will you join us?</legend>
          <label><input type="radio" name="coming" value="yes"><span>Yes &ndash; see you in Tavira!</span></label>
          <label><input type="radio" name="coming" value="no"><span>Sorry, we can&rsquo;t make it</span></label>
        </fieldset>
        <div class="rsvp-field">
          <label for="rsvp-note">Anything you&rsquo;d like to tell us? <span class="optional">(optional)</span></label>
          <textarea id="rsvp-note" name="note" rows="3" maxlength="500"></textarea>
        </div>
        <!-- Spam trap: people never see or fill this field -->
        <div class="rsvp-trap" aria-hidden="true">
          <label for="rsvp-website">Website</label>
          <input id="rsvp-website" name="website" type="text" tabindex="-1" autocomplete="off">
        </div>
        <p class="rsvp-status" id="rsvp-status" role="status" aria-live="polite"></p>
        <button type="submit" class="rsvp-submit" id="rsvp-submit">Send</button>
        <button type="button" class="rsvp-link" data-back="name">&larr; Back</button>
      </form>

      <!-- Thanks -->
      <section class="rsvp-step rsvp-thanks" data-step="thanks" hidden>
        <p class="rsvp-q script">thank you!</p>
        <p id="rsvp-thanks-text"></p>
        <button type="button" class="rsvp-link" id="rsvp-again">Answer for someone else</button>
      </section>
    </div>""")

HEAD = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · Marek &amp; Paulo</title>
{share}
  <link rel="icon" href="favicon.ico" sizes="48x48">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="icon" href="assets/icon-192.png" type="image/png" sizes="192x192">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Beth+Ellen&family=Cormorant+SC:wght@700&family=Lora:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css?v=126">
  <script>
    // Language: a visitor landing on the English site from outside goes to their
    // language – the one they picked before (localStorage 'lang'), else their
    // browser's (cs/sk, pt, de). A link straight to /cs/, /pt/ or /de/ is kept.
    (function () {{
      var here = document.documentElement.lang, want = null;
      if (here !== 'en' || document.referrer.indexOf(location.origin + '/') === 0) return;
      try {{ want = localStorage.getItem('lang'); }} catch (e) {{}}
      if (!want) {{
        var list = navigator.languages || [navigator.language || ''];
        for (var i = 0; i < list.length && !want; i++) {{
          var c = String(list[i]).slice(0, 2).toLowerCase();
          if (c === 'sk') c = 'cs';
          if (['en', 'cs', 'pt', 'de'].indexOf(c) > -1) want = c;
        }}
      }}
      if (!want || want === here || ['en', 'cs', 'pt', 'de'].indexOf(want) < 0) return;
      var file = location.pathname.replace(/^\/(cs|pt|de)(\/|$)/, '/').split('/').pop();
      location.replace('/' + (want === 'en' ? '' : want + '/') + file + location.hash);
    }})();
  </script>
  <script>
    (function () {{
      var saved = null;
      try {{ saved = localStorage.getItem('theme'); }} catch (e) {{}}
      var night = saved ? saved === 'night'
        : window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches;
      document.documentElement.dataset.theme = night ? 'night' : 'day';
    }})();
  </script>
</head>
<body{body_class}>
  {defs}
  <header class="nav">
    <a class="brand" href="index.html"><span class="mark" aria-hidden="true"></span>Marek &amp; Paulo</a>
    <nav class="nav-links" id="nav-links" aria-label="Pages">
{nav}
      <a class="nav-cta" href="rsvp.html">RSVP</a>
      <div class="lang" role="group" aria-label="Language">
        <button type="button" data-lang="en" lang="en" aria-label="English" aria-pressed="true">EN</button>
        <button type="button" data-lang="cs" lang="cs" aria-label="Čeština" aria-pressed="false">CZ</button>
        <button type="button" data-lang="de" lang="de" aria-label="Deutsch" aria-pressed="false">DE</button>
        <button type="button" data-lang="pt" lang="pt" aria-label="Português" aria-pressed="false">PT</button>
      </div>
    </nav>
    <button class="icon-btn theme-toggle" type="button" aria-pressed="false" aria-label="Switch to night">
      <svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/></svg>
      <svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>
    </button>
    <button class="icon-btn menu-toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Menu">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg>
    </button>
  </header>
"""

FOOT = """  <script src="js/site.js?v=16"></script>
  <script src="js/eggs.js?v=12"></script>
</body>
</html>
"""



# Link preview: what WhatsApp, Messenger, email… show when a page is shared.
# The picture is assets/og-image.jpg (tools/make_og.py); the URLs must be the
# live site's, so previews only work once it is published.
SITE = "https://marekandpaulo.com/"
SHARE_DESC = "We&rsquo;re getting married in Tavira, Algarve, on 1&ndash;3 October 2027 &ndash; and we&rsquo;d love you to be there."


def share(title, slug):
    rows = [
        f'<meta name="description" content="{SHARE_DESC}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Marek &amp; Paulo">',
        f'<meta property="og:title" content="{title} &middot; Marek &amp; Paulo">',
        f'<meta property="og:description" content="{SHARE_DESC}">',
        f'<meta property="og:url" content="{SITE}{slug}.html">',
        f'<meta property="og:image" content="{SITE}assets/og-image.jpg">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="Marek &amp; Paulo, 1 &ndash; 3 October 2027, over a watercolour of three whitewashed Algarve houses">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    return "\n".join("  " + r for r in rows)


def nav():
    return "\n".join(f'      <a href="{slug}.html">{label}</a>' for slug, label in NAV)


# The walk through the site, in menu order. The footer links every page to
# the one before and after it, and the logo orange leads home.
WALK = [
    ("index", "Home"),
    ("program", "Program"),
    ("accommodation", "Accommodation"),
    ("travel", "Travel"),
    ("weather", "Weather"),
    ("location", "Algarve"),
    ("map", "Guests"),
    ("rsvp", "RSVP"),
]

CHEVRON_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 6-6 6 6 6"/></svg>'
CHEVRON_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6 6 6-6 6"/></svg>'

# The orange from the logo, in white on the terracotta footer, leads home
HOME_MARK = '<span class="mark foot-mark" aria-hidden="true"></span>'


def street(slug):
    i = [w[0] for w in WALK].index(slug)
    (p_slug, p_name), (n_slug, n_name) = WALK[i - 1], WALK[(i + 1) % len(WALK)]
    return f"""  <footer class="street">
    <nav class="pager" aria-label="Previous and next page">
      <a class="prev" href="{p_slug}.html">{CHEVRON_L}{p_name}</a>
      <a class="street-view" href="index.html" title="Back to the village" aria-label="Back to the village">
      {HOME_MARK}
      </a>
      <a class="next" href="{n_slug}.html">{n_name}{CHEVRON_R}</a>
    </nav>
    <p class="foot">Marek &amp; Paulo &middot; 1 &ndash; 3 October 2027 &middot; Algarve</p>
  </footer>
"""


def main():
    for slug, (title, topic, body) in PAGES.items():
        html = HEAD.format(title=title, body_class="", nav=nav(), defs=icons.FILTERS, share=share(title, slug))
        foot = FOOT
        if 'id="rsvp-app"' in body:
            foot = foot.replace('</body>', '  <script src="js/rsvp-config.js?v=2"></script>\n  <script src="js/rsvp.js?v=3"></script>\n</body>')
        if 'class="gallery"' in body:
            foot = foot.replace('</body>', '  <script src="js/gallery.js?v=6"></script>\n</body>')
        if 'id="places-map"' in body or 'id="venue-map"' in body:
            foot = foot.replace('</body>', '  <script src="js/arcgis-common.js?v=3"></script>\n</body>')
        if 'id="places-map"' in body:
            foot = foot.replace('</body>', '  <script src="js/places-map.js?v=20"></script>\n</body>')
        if 'id="venue-map"' in body:
            foot = foot.replace('</body>', '  <script src="js/venue-map.js?v=5"></script>\n</body>')
        html += f'  <main class="page inv" style="--topic:{topic}">{body}\n  </main>\n' + street(slug) + foot
        open(f"{slug}.html", "w", encoding="utf-8").write(html)

    html = HEAD.format(title="Guest map", body_class=' class="map-page"', nav=nav(), defs=icons.FILTERS, share=share("Guest map", "map"))
    html += f"""  <main>
    <div class="map-head inv" style="--topic:{BLUE}">
      <h1 class="script">the guests</h1>
      <p class="sc">Everyone&rsquo;s coming to the Algarve</p>
    </div>
    <div class="guests-intro prose" style="--topic:{BLUE}">
      <p>Where you&rsquo;re all coming from &ndash; thank you for making the trip. It means the world to us. <svg class="heart" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.5 2.9 4.5 6.6 4.5c2.2 0 3.6 1.2 5.4 3.2 1.8-2 3.2-3.2 5.4-3.2 3.7 0 5.7 4 4.2 7.3C19.5 16.4 12 21 12 21z"/></svg></p>
    </div>
    <div class="map-embed">
      <iframe src="https://hoffmma5.github.io/wedding-map/" title="Map of where our wedding guests come from" loading="lazy" allow="fullscreen"></iframe>
    </div>
  </main>
""" + street("map") + FOOT
    open("map.html", "w", encoding="utf-8").write(html)
    # Home is hand-written; only its strip (at a glance + page icons) comes from icons.py
    home = open("index.html", encoding="utf-8").read()
    strip = ('    <section class="strip" aria-labelledby="glance-title">\n'
             '      ' + icons.FILTERS + '\n'
             '      <h2 class="sc strip-title" id="glance-title">The weekend at a glance</h2>\n'
             '      <ul class="strip-glance">\n' + icons.glance_html() + '\n      </ul>\n'
             '      <nav class="strip-nav" aria-labelledby="pages-title">\n'
             '        <h2 class="sc strip-title strip-nav-title" id="pages-title">Find your way around</h2>\n'
             '        <ul>\n' + icons.strip_html() + '\n        </ul>\n'
             '      </nav>\n'
             '    </section>')
    home = re.sub(r'<!-- strip -->[\s\S]*?<!-- /strip -->',
                  lambda m: '<!-- strip -->\n' + strip + '\n    <!-- /strip -->', home, count=1)
    open("index.html", "w", encoding="utf-8", newline="").write(home)
    cal_event.write()
    print("pages written")
    make_lang.main()                 # the Czech, Portuguese and German copies


if __name__ == "__main__":
    main()
