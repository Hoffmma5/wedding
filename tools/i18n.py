"""Translations of the site's page texts: Czech (cs), Portuguese (pt), German (de).

tools/make_lang.py builds /cs/, /pt/ and /de/ from the English pages with these:

  TEXT    – a whole text (a text node or an alt / title / aria-label /
            placeholder / meta text) -> (cs, pt, de). Keys are the English
            text as it reads, with real characters (’ – …), spaces collapsed.
  BLOCKS  – sentences with bold words or a link inside, replaced as HTML
            source: (english source, cs, pt, de).

Tone: Czech "vy", Portuguese (European) "vocês", German "ihr" – like the
save-the-date. The handwritten font (Beth Ellen) has no č ř ě š ž ů, so the
tools/make_lang.py draws those
accents over the plain letter in Czech script headings (Počasí, neděle).
"""

TEXT = {
    # ---------- shared: head, menu, footer ----------
    "Marek & Paulo · 1 – 3 October 2027 · Algarve": (
        "Marek & Paulo · 1.–3. října 2027 · Algarve",
        "Marek & Paulo · 1 a 3 de outubro de 2027 · Algarve",
        "Marek & Paulo · 1.–3. Oktober 2027 · Algarve"),
    "Marek & Paulo · 1–3 October 2027 · Algarve": (
        "Marek & Paulo · 1.–3. října 2027 · Algarve",
        "Marek & Paulo · 1 a 3 de outubro de 2027 · Algarve",
        "Marek & Paulo · 1.–3. Oktober 2027 · Algarve"),
    "We’re getting married in Tavira, Algarve, on 1–3 October 2027 – and we’d love you to be there.": (
        "Bereme se 1.–3. října 2027 v Taviře v Algarve a moc rádi bychom vás tam měli.",
        "Vamos casar em Tavira, no Algarve, de 1 a 3 de outubro de 2027 – e adorávamos que estivessem lá.",
        "Wir heiraten vom 1. bis 3. Oktober 2027 in Tavira an der Algarve – und würden uns riesig freuen, wenn ihr dabei seid."),
    "Marek & Paulo · 1 – 3 October 2027": (
        "Marek & Paulo · 1.–3. října 2027",
        "Marek & Paulo · 1 a 3 de outubro de 2027",
        "Marek & Paulo · 1.–3. Oktober 2027"),
    "Marek & Paulo, 1 – 3 October 2027, over a watercolour of three whitewashed Algarve houses": (
        "Marek & Paulo, 1.–3. října 2027, nad akvarelem tří bílých domků v Algarve",
        "Marek & Paulo, 1 a 3 de outubro de 2027, sobre uma aguarela de três casas caiadas do Algarve",
        "Marek & Paulo, 1.–3. Oktober 2027, über einem Aquarell mit drei weiß getünchten Häusern an der Algarve"),
    "Pages": ("Stránky", "Páginas", "Seiten"),
    "Home": ("Domů", "Início", "Start"),
    "Program": ("Program", "Programa", "Programm"),
    "Accommodation": ("Ubytování", "Alojamento", "Unterkunft"),
    "Travel": ("Cesta", "Viagem", "Anreise"),
    "Weather": ("Počasí", "Tempo", "Wetter"),
    "Guests": ("Hosté", "Convidados", "Gäste"),
    "Language": ("Jazyk", "Idioma", "Sprache"),
    "Switch to night": ("Přepnout na noc", "Mudar para a noite", "Zur Nacht wechseln"),
    "Menu": ("Menu", "Menu", "Menü"),
    "Previous and next page": ("Předchozí a další stránka", "Página anterior e seguinte", "Vorherige und nächste Seite"),
    "Back to the village": ("Zpět do vesničky", "Voltar à aldeia", "Zurück ins Dorf"),

    # ---------- home ----------
    "Our village": ("Naše vesnička", "A nossa aldeia", "Unser Dorf"),
    "To this and every summer": ("Na tohle i každé další léto", "A este e a todos os verões", "Auf diesen und jeden Sommer"),
    "Our sky has some special stars": (
        "Na našem nebi svítí pár výjimečných hvězd",
        "O nosso céu tem algumas estrelas especiais",
        "An unserem Himmel leuchten ein paar besondere Sterne"),
    "Three whitewashed Portuguese houses with blue, yellow and coral trim, an orange tree and bougainvillea": (
        "Tři bílé portugalské domky s modrými, žlutými a korálovými lemy, pomerančovník a bugenvileje",
        "Três casas portuguesas caiadas com barras azuis, amarelas e coral, uma laranjeira e buganvílias",
        "Drei weiß getünchte portugiesische Häuser mit blauen, gelben und korallenroten Rändern, ein Orangenbaum und Bougainvillea"),
    "W": ("Z", "O", "W"),
    "E": ("V", "E", "O"),
    "N": ("S", "N", "N"),
    "S": ("J", "S", "S"),
    "Weather & what to pack": ("Počasí a co si zabalit", "O tempo e o que levar", "Wetter & was ihr einpackt"),
    "The Algarve": ("Algarve", "O Algarve", "Die Algarve"),
    "Turn the street lamp on": ("Rozsvítit lampu", "Acender o candeeiro", "Die Laterne anmachen"),
    "Airport": ("Aeroporto", "Aeroporto", "Aeroporto"),
    "Portuguese guitar: play fado": ("Portugalská kytara: zahrát fado", "Guitarra portuguesa: tocar fado", "Portugiesische Gitarre: Fado spielen"),
    "Play some fado": ("Zahrát fado", "Tocar um fado", "Fado spielen"),
    "Marek’s father": ("Markův tatínek", "Pai do Marek", "Mareks Vater"),
    "Marek’s maternal grandma": ("Markova babička z maminčiny strany", "Avó materna do Marek", "Mareks Oma mütterlicherseits"),
    "Paulo’s maternal grandma": ("Paulova babička z maminčiny strany", "Avó materna do Paulo", "Paulos Oma mütterlicherseits"),
    "Paulo’s paternal grandpa": ("Paulův dědeček z tatínkovy strany", "Avô paterno do Paulo", "Paulos Opa väterlicherseits"),
    "Shake the orange tree": ("Zatřást pomerančovníkem", "Abanar a laranjeira", "Den Orangenbaum schütteln"),
    "Swipe to see the whole street": ("Posuňte prstem a uvidíte celou ulici", "Deslizem para ver a rua toda", "Wischt, um die ganze Straße zu sehen"),
    "Our village is interactive – open the doors, switch on the lamp, shake the orange tree… play around.": (
        "Naše vesnička je interaktivní: otevírejte dveře, rozsviťte lampu, zatřeste pomerančovníkem… a zkoumejte.",
        "A nossa aldeia é interativa – abram as portas, acendam o candeeiro, abanem a laranjeira… e divirtam-se.",
        "Unser Dorf ist interaktiv – öffnet die Türen, macht die Laterne an, schüttelt den Orangenbaum… spielt einfach herum."),
    "The weekend at a glance": ("Víkend v kostce", "O fim de semana num relance", "Das Wochenende auf einen Blick"),
    "When": ("Kdy", "Quando", "Wann"),
    "Where": ("Kde", "Onde", "Wo"),
    "Getting there": ("Doprava", "Como chegar", "Anreise"),
    "1 – 3 October 2027": ("1.–3. října 2027", "1 a 3 de outubro de 2027", "1.–3. Oktober 2027"),
    "Tavira, Faro, Portugal": ("Tavira, Faro, Portugalsko", "Tavira, Faro, Portugal", "Tavira, Faro, Portugal"),
    "Fly to Faro": ("Letadlem do Fara", "Voar para Faro", "Flug nach Faro"),
    "Find your way around": ("Kam dál", "Por onde começar", "Hier geht’s lang"),
    "how we got here": ("jak to celé bylo", "como aqui chegámos", "wie alles begann"),
    "From the first hello to the Algarve": ("Od prvního ahoj až do Algarve", "Do primeiro olá até ao Algarve", "Vom ersten Hallo bis an die Algarve"),

    # ---------- program ----------
    "Program · Marek & Paulo": ("Program · Marek & Paulo", "Programa · Marek & Paulo", "Programm · Marek & Paulo"),
    "the Program": ("Program", "o Programa", "das Programm"),
    "Three days in Tavira": ("Tři dny v Taviře", "Três dias em Tavira", "Drei Tage in Tavira"),
    "Add to your calendar": ("Přidat do kalendáře", "Adicionar ao calendário", "Im Kalender eintragen"),
    "friday": ("pátek", "sexta-feira", "Freitag"),
    "Welcome party · 01.10.2027": ("Uvítací párty · 01.10.2027", "Festa de boas-vindas · 01.10.2027", "Willkommensparty · 01.10.2027"),
    "Hotel check-in": ("Check-in v hotelu", "Check-in no hotel", "Check-in im Hotel"),
    "Pool time": ("Koupačka", "Tempo de piscina", "Zeit am Pool"),
    "Welcome party": ("Uvítací párty", "Festa de boas-vindas", "Willkommensparty"),
    "Reception dinner": ("Společná večeře", "Jantar de boas-vindas", "Willkommensdinner"),
    "Give it a spin": ("Roztočte ji", "Ponham-na a girar", "Dreht sie mal"),
    "Disco ball": ("Disco koule", "Bola de espelhos", "Discokugel"),
    "the Wedding Day": ("Svatební den", "o Dia do Casamento", "der Hochzeitstag"),
    "Saturday · 02.10.2027": ("Sobota · 02.10.2027", "Sábado · 02.10.2027", "Samstag · 02.10.2027"),
    "Morning yoga": ("Ranní jóga", "Ioga de manhã", "Morgen-Yoga"),
    "Breakfast": ("Snídaně", "Pequeno-almoço", "Frühstück"),
    "Pool Zumba": ("Zumba v bazénu", "Zumba na piscina", "Pool-Zumba"),
    "Light lunch": ("Lehký oběd", "Almoço leve", "Leichtes Mittagessen"),
    "Ceremony": ("Obřad", "Cerimónia", "Trauung"),
    "Cocktail party": ("Koktejlová párty", "Cocktail", "Cocktailempfang"),
    "Wedding dinner": ("Svatební večeře", "Jantar do casamento", "Hochzeitsdinner"),
    "Disco party": ("Disco párty", "Festa disco", "Discoparty"),
    "Watercolour of guests at a long dinner table": (
        "Akvarel hostů u dlouhého stolu",
        "Aguarela de convidados numa longa mesa de jantar",
        "Aquarell von Gästen an einer langen Tafel"),
    "sunday": ("neděle", "domingo", "Sonntag"),
    "Farewell · 03.10.2027": ("Rozloučení · 03.10.2027", "Despedida · 03.10.2027", "Abschied · 03.10.2027"),
    "Wedding favours": ("Výslužka", "Lembranças do casamento", "Gastgeschenke"),
    "Hotel check-out": ("Check-out z hotelu", "Check-out do hotel", "Check-out im Hotel"),
    "If you’re planning to stay a little longer, feel free to enjoy the hotel’s pool and other facilities until it’s time for you to leave!": (
        "Pokud se chystáte zůstat o něco déle, klidně si až do odjezdu užívejte bazén i další vybavení hotelu!",
        "Se pensam ficar mais um bocadinho, aproveitem à vontade a piscina e as outras instalações do hotel até à hora de partir!",
        "Wenn ihr noch etwas länger bleiben möchtet, genießt gern den Pool und alles andere im Hotel, bis es für euch Zeit zum Aufbruch ist!"),

    # ---------- accommodation ----------
    "The hotel · Marek & Paulo": ("Hotel · Marek & Paulo", "O hotel · Marek & Paulo", "Das Hotel · Marek & Paulo"),
    "the Hotel": ("Hotel", "o Hotel", "das Hotel"),
    "Your home for the weekend": ("Váš domov na celý víkend", "A vossa casa no fim de semana", "Euer Zuhause für das Wochenende"),
    "Watercolour of the countryside near Tavira, with the sea behind": (
        "Akvarel krajiny u Taviry s mořem v pozadí",
        "Aguarela do campo perto de Tavira, com o mar ao fundo",
        "Aquarell der Landschaft bei Tavira mit dem Meer im Hintergrund"),
    "Check in": ("Příjezd", "Entrada", "Anreise"),
    "Friday, 01.10.2027, 14:00": ("Pátek 01.10.2027, 14:00", "Sexta-feira, 01.10.2027, 14:00", "Freitag, 01.10.2027, 14:00 Uhr"),
    "Check out": ("Odjezd", "Saída", "Abreise"),
    "Sunday, 03.10.2027, 12:00": ("Neděle 03.10.2027, 12:00", "Domingo, 03.10.2027, 12:00", "Sonntag, 03.10.2027, 12:00 Uhr"),
    "Photos of Hotel Quinta do Marco": ("Fotky hotelu Quinta do Marco", "Fotografias do Hotel Quinta do Marco", "Fotos vom Hotel Quinta do Marco"),
    "The quinta from above, with the hills and orchards around it": (
        "Quinta z výšky, obklopená kopci a sady",
        "A quinta vista de cima, com as colinas e os pomares à volta",
        "Die Quinta von oben, umgeben von Hügeln und Obstgärten"),
    "The salt-water pool at golden hour": (
        "Slaný bazén ve světle zapadajícího slunce",
        "A piscina de água salgada ao fim da tarde",
        "Der Salzwasserpool im goldenen Abendlicht"),
    "Double room with a terracotta-red bedspread and a view to the hills": (
        "Dvoulůžkový pokoj s cihlově červeným přehozem a výhledem do kopců",
        "Quarto duplo com colcha cor de terracota e vista para as colinas",
        "Doppelzimmer mit terrakottaroter Tagesdecke und Blick auf die Hügel"),
    "Balcony with two chairs looking out over the hills": (
        "Balkon se dvěma židlemi a výhledem do kopců",
        "Varanda com duas cadeiras virada para as colinas",
        "Balkon mit zwei Stühlen und Blick über die Hügel"),
    "A shaded terrace with a hanging chair and views over the hills": (
        "Stinná terasa se závěsným křeslem a výhledem do kopců",
        "Um terraço à sombra com uma cadeira suspensa e vista para as colinas",
        "Eine schattige Terrasse mit Hängesessel und Blick über die Hügel"),
    "The main building and the pool lawn with sun loungers": (
        "Hlavní budova a trávník u bazénu s lehátky",
        "O edifício principal e o relvado da piscina com espreguiçadeiras",
        "Das Hauptgebäude und die Liegewiese am Pool"),
    "Inside the Farroba restaurant, with tables by the windows": (
        "Restaurace Farroba se stoly u oken",
        "O interior do restaurante Farroba, com mesas junto às janelas",
        "Im Restaurant Farroba, mit Tischen an den Fenstern"),
    "The Quinta do Marco swing overlooking the valley": (
        "Houpačka v Quinta do Marco s výhledem do údolí",
        "O baloiço da Quinta do Marco com vista para o vale",
        "Die Schaukel der Quinta do Marco mit Blick ins Tal"),
    "Three goats looking over the farm fence": (
        "Tři kozy koukají přes plot",
        "Três cabras a espreitar por cima da cerca",
        "Drei Ziegen schauen über den Zaun"),
    "The children’s playground with a slide and swings": (
        "Dětské hřiště se skluzavkou a houpačkami",
        "O parque infantil com escorrega e baloiços",
        "Der Spielplatz mit Rutsche und Schaukeln"),
    "The hotel nestled in the green Algarve hills": (
        "Hotel uprostřed zelených kopců Algarve",
        "O hotel aninhado nas colinas verdes do Algarve",
        "Das Hotel inmitten der grünen Hügel der Algarve"),
    "Bright double room with a desk and sunflowers": (
        "Světlý dvoulůžkový pokoj se stolem a slunečnicemi",
        "Quarto duplo luminoso com secretária e girassóis",
        "Helles Doppelzimmer mit Schreibtisch und Sonnenblumen"),
    "Superior room with a wooden screen and two extra beds": (
        "Pokoj superior s dřevěnou zástěnou a dvěma přistýlkami",
        "Quarto superior com biombo de madeira e duas camas extra",
        "Superior-Zimmer mit Holzparavent und zwei Zusatzbetten"),
    "Family room with a double bed, two singles and a sofa": (
        "Rodinný pokoj s manželskou postelí, dvěma lůžky a pohovkou",
        "Quarto familiar com cama de casal, duas camas individuais e um sofá",
        "Familienzimmer mit Doppelbett, zwei Einzelbetten und Sofa"),
    "Bathroom with a walk-in shower": ("Koupelna se sprchovým koutem", "Casa de banho com duche de nível", "Bad mit begehbarer Dusche"),
    "Bathroom with blue-edged tiles and two basins": (
        "Koupelna s modře lemovanými obklady a dvěma umyvadly",
        "Casa de banho com azulejos de rebordo azul e dois lavatórios",
        "Bad mit blau umrandeten Fliesen und zwei Waschbecken"),
    "Dark stone bathroom with a vessel basin": (
        "Koupelna z tmavého kamene s umyvadlem na desce",
        "Casa de banho em pedra escura com lavatório de pousar",
        "Bad aus dunklem Stein mit Aufsatzwaschbecken"),
    "See all 17 photos": ("Zobrazit všech 17 fotek", "Ver as 17 fotografias", "Alle 17 Fotos ansehen"),
    "at the Quinta": ("v hotelu", "na Quinta", "auf der Quinta"),
    "Something for everyone": ("Pro každého něco", "Algo para todos", "Für jeden etwas"),
    "Heated outside pool": ("Venkovní vyhřívaný bazén", "Piscina exterior aquecida", "Beheizter Außenpool"),
    "Pool bar": ("Bar u bazénu", "Bar da piscina", "Poolbar"),
    "Restaurant": ("Restaurace", "Restaurante", "Restaurant"),
    "Spa & sauna": ("Spa a sauna", "Spa e sauna", "Spa & Sauna"),
    "Gym": ("Posilovna", "Ginásio", "Fitnessraum"),
    "Playground": ("Dětské hřiště", "Parque infantil", "Spielplatz"),
    "Animal farm for the little ones": ("Zvířátka pro nejmenší", "Quinta com animais para os mais pequenos", "Tierfarm für die Kleinen"),
    "Views to the sea": ("Výhled na moře", "Vista para o mar", "Blick aufs Meer"),
    "More about the hotel on its website ↗": ("Více o hotelu na jeho webu ↗", "Mais sobre o hotel no site do hotel ↗", "Mehr über das Hotel auf seiner Website ↗"),
    "on the map": ("kde nás najdete", "no mapa", "auf der Karte"),
    "Address": ("Adresa", "Morada", "Adresse"),
    "Tavira – Algarve, Portugal": ("Tavira, Algarve, Portugalsko", "Tavira – Algarve, Portugal", "Tavira – Algarve, Portugal"),
    "From Faro airport": ("Z letiště ve Faru", "Do aeroporto de Faro", "Vom Flughafen Faro"),
    "About 30 min by car": ("Asi 30 minut autem", "Cerca de 30 min de carro", "Etwa 30 Min. mit dem Auto"),
    "Map: Hotel Rural Quinta do Marco, near Tavira": (
        "Mapa: Hotel Rural Quinta do Marco u Taviry",
        "Mapa: Hotel Rural Quinta do Marco, perto de Tavira",
        "Karte: Hotel Rural Quinta do Marco bei Tavira"),
    "Open in Google Maps": ("Otevřít v Google Mapách", "Abrir no Google Maps", "In Google Maps öffnen"),

    # ---------- travel ----------
    "Travel · Marek & Paulo": ("Cesta · Marek & Paulo", "Viagem · Marek & Paulo", "Anreise · Marek & Paulo"),
    "Let us help you plan your trip": ("Pomůžeme vám naplánovat cestu", "Deixem-nos ajudar a planear a viagem", "Wir helfen euch, die Reise zu planen"),
    "Dates": ("Termín", "Datas", "Datum"),
    "1st, 2nd & 3rd of October 2027": ("1., 2. a 3. října 2027", "1, 2 e 3 de outubro de 2027", "1., 2. & 3. Oktober 2027"),
    "Friday to Sunday": ("Od pátku do neděle", "De sexta a domingo", "Freitag bis Sonntag"),
    "Wedding venue": ("Místo svatby", "Local do casamento", "Hochzeitslocation"),
    "Closest airport": ("Nejbližší letiště", "Aeroporto mais próximo", "Nächster Flughafen"),
    "30 min by car": ("30 minut autem", "30 min de carro", "30 Min. mit dem Auto"),
    "Map of Portugal and western Spain: Tavira is on the Algarve coast, just east of Faro airport": (
        "Mapa Portugalska a západního Španělska: Tavira leží na pobřeží Algarve, kousek na východ od letiště ve Faru",
        "Mapa de Portugal e do oeste de Espanha: Tavira fica na costa do Algarve, a leste do aeroporto de Faro",
        "Karte von Portugal und Westspanien: Tavira liegt an der Algarveküste, östlich vom Flughafen Faro"),
    "transfer": ("doprava", "transfer", "Transfer"),
    "From the airport to Tavira…": ("Z letiště do Taviry…", "Do aeroporto até Tavira…", "Vom Flughafen nach Tavira…"),
    "On other days, please rent or share a car, or take a taxi.": (
        "V jiné dny si prosím půjčte auto, domluvte se na společné jízdě, nebo si vezměte taxi.",
        "Noutros dias, aluguem ou partilhem um carro, ou apanhem um táxi.",
        "An anderen Tagen mietet bitte ein Auto, teilt euch eins oder nehmt ein Taxi."),
    "good to know": ("může se hodit", "bom saber", "gut zu wissen"),
    "A few little things": ("Pár drobností", "Algumas pequenas coisas", "Ein paar Kleinigkeiten"),

    # ---------- weather ----------
    "Weather & what to pack · Marek & Paulo": (
        "Počasí a co si zabalit · Marek & Paulo",
        "O tempo e o que levar · Marek & Paulo",
        "Wetter & was ihr einpackt · Marek & Paulo"),
    "the Weather": ("Počasí", "o Tempo", "das Wetter"),
    "A forecast for the festivities": ("Předpověď na oslavy", "A previsão para a festa", "Die Vorhersage fürs Fest"),
    "Warm, sunny afternoons and cooler evenings. Pack sunglasses – and an umbrella, just in case.": (
        "V říjnu bývají v Algarve teplá, slunečná odpoledne a chladnější večery. Počasí však umí překvapit, takže si vezměte sluneční brýle, ale přibalte i deštník, kdyby nebe mělo jiné plány!",
        "Tardes quentes e soalheiras e noites mais frescas. Tragam óculos de sol – e um guarda-chuva, por via das dúvidas.",
        "Warme, sonnige Nachmittage und kühlere Abende. Packt eine Sonnenbrille ein – und für alle Fälle einen Regenschirm."),
    "Average daytime high": ("Průměrné denní maximum", "Máxima média de dia", "Tageshöchstwert im Schnitt"),
    "Average nighttime low": ("Průměrné noční minimum", "Mínima média à noite", "Nachttiefstwert im Schnitt"),
    "6 days": ("6 dní", "6 dias", "6 Tage"),
    "With measurable rain per month": ("S měřitelným deštěm za měsíc", "Com alguma chuva, por mês", "Mit messbarem Regen pro Monat"),
    "Current weather in Tavira on yr.no ↗": ("Aktuální počasí v Taviře na yr.no ↗", "O tempo agora em Tavira, no yr.no ↗", "Aktuelles Wetter in Tavira auf yr.no ↗"),
    "What to Pack": ("Co si zabalit", "O que levar", "Was einpacken"),
    "Wedding clothes": ("Svatební oblečení", "Roupa para o casamento", "Hochzeitsoutfit"),
    "Swimwear & flip-flops": ("Plavky a žabky", "Fato de banho e chinelos", "Badesachen & Flip-Flops"),
    "A jacket for the evening": ("Bundu na večer", "Um casaco para a noite", "Eine Jacke für den Abend"),
    "1 umbrella": ("1 deštník", "1 guarda-chuva", "1 Regenschirm"),
    "Two crabs": ("Dva krabi", "Dois caranguejos", "Zwei Krabben"),

    # ---------- the Algarve ----------
    "The Algarve · Marek & Paulo": ("Algarve · Marek & Paulo", "O Algarve · Marek & Paulo", "Die Algarve · Marek & Paulo"),
    "the Algarve": ("Algarve", "o Algarve", "die Algarve"),
    "The south of Portugal…": ("Jih Portugalska…", "O sul de Portugal…", "Der Süden Portugals…"),
    "We come back to the Algarve every summer: beach, pool and long dinners with a full house. The door stays open to let the wind through, and nobody leaves the table for at least three hours.": (
        "Algarve je nejjižnější region Portugalska. Pro mnoho lidí je to prázdninová destinace, pro nás je to ale především domov. Portugalská část naší rodiny má z tátovy strany kořeny v Azinhalu. Je to malá vesnička, kde žije sotva 200 lidí, a přesto má co nabídnout: čerstvý kozí sýr, sladký pomerančový džus a krásnou krajinu kousek od Atlantiku i od Španělska. A hlavně je to místo, kam se každé léto vracíme.",
        "Voltamos ao Algarve todos os verões: praia, piscina e jantares longos com a casa cheia. A porta fica aberta para deixar passar o vento, e ninguém se levanta da mesa antes de três horas.",
        "Wir kommen jeden Sommer an die Algarve zurück: Strand, Pool und lange Abendessen mit vollem Haus. Die Tür bleibt offen, damit der Wind durchzieht, und vor drei Stunden steht niemand vom Tisch auf."),
    "Psst, give it a tap": ("Psst, ťukněte na ni", "Psst, toquem-lhe", "Psst, tippt mal drauf"),
    "Sardine": ("Sardinka", "Sardinha", "Sardine"),
    "our favourites": ("Co máme rádi", "os nossos favoritos", "unsere Lieblinge"),
    "Beaches, food & things to do": ("Pláže, jídlo a co podniknout", "Praias, comida e o que fazer", "Strände, Essen & Ausflüge"),
    "The Algarve is full of wonderful corners, with crystal-clear blue water and amazing restaurants. Some recommendations are old family traditions we return to almost every summer, some we have collected ourselves – now we’ve put them all together to share them with you.": (
        "Algarve je plné nádherných koutů s křišťálově modrou vodou a skvělými restauracemi. Některá doporučení jsou staré rodinné tradice, ke kterým se vracíme skoro každé léto, jiná jsme objevili sami. Teď jsme je dali dohromady, abychom se o ně s vámi podělili.",
        "O Algarve está cheio de recantos maravilhosos, com água azul cristalina e restaurantes incríveis. Algumas recomendações são velhas tradições de família a que voltamos quase todos os verões, outras fomos nós que descobrimos – agora juntámo-las todas para as partilhar convosco.",
        "Die Algarve ist voller wunderschöner Ecken, mit kristallklarem, blauem Wasser und tollen Restaurants. Manche Tipps sind alte Familientraditionen, zu denen wir fast jeden Sommer zurückkehren, andere haben wir selbst entdeckt – jetzt haben wir sie alle zusammengetragen, um sie mit euch zu teilen."),
    "Show on the map": ("Zobrazit na mapě", "Mostrar no mapa", "Auf der Karte zeigen"),
    "All": ("Vše", "Tudo", "Alle"),
    "Beaches": ("Pláže", "Praias", "Strände"),
    "Eat & drink": ("Jídlo a pití", "Comer e beber", "Essen & Trinken"),
    "Things to do": ("Co podniknout", "O que fazer", "Unternehmungen"),
    "Places": ("Místa", "Lugares", "Orte"),
    "Map of our favourite places in the Algarve": (
        "Mapa našich oblíbených míst v Algarve",
        "Mapa dos nossos lugares favoritos no Algarve",
        "Karte unserer Lieblingsorte an der Algarve"),
    "Got a few extra days? Drive down the coast": (
        "Máte pár dní navíc? Projeďte se podél pobřeží",
        "Têm uns dias a mais? Façam a costa de carro",
        "Ein paar Tage übrig? Fahrt die Küste entlang"),
    "From Lagos up to Sines: fishing villages, fresh fish, big cliffs and wild, windy beaches. Our favourites are Castelejo, Bordeira, Amado and Odeceixe.": (
        "Od Lagosu až po Sines: rybářské vesnice, čerstvé ryby, mohutné útesy a divoké, větrné pláže. Nejradši máme Castelejo, Bordeiru, Amado a Odeceixe.",
        "De Lagos até Sines: aldeias de pescadores, peixe fresco, falésias enormes e praias selvagens e ventosas. As nossas favoritas são Castelejo, Bordeira, Amado e Odeceixe.",
        "Von Lagos hinauf bis Sines: Fischerdörfer, frischer Fisch, hohe Klippen und wilde, windige Strände. Unsere Lieblinge sind Castelejo, Bordeira, Amado und Odeceixe."),
    "Costa Vicentina": ("Rota Vicentina", "Costa Vicentina", "Costa Vicentina"),
    "dishes to try": ("Co ochutnat", "pratos a provar", "zum Probieren"),
    "Eat like a local": ("Jezte jako místní", "Comam como os locais", "Esst wie die Einheimischen"),
    "custard tart": ("košíček s vanilkovým krémem", "o clássico de sempre", "Puddingtörtchen"),
    "the beach doughnut": ("plážová kobliha", "a rainha da praia", "der Strand-Krapfen"),
    "salt cod with cream": ("treska se smetanou", "no forno, bem cremoso", "Stockfisch mit Sahne"),
    "salt cod with egg & fries": ("treska s vejci a hranolky", "com ovo e batata palha", "Stockfisch mit Ei & Pommes"),
    "roasted octopus": ("pečená chobotnice", "polvo assado no forno", "gebratener Oktopus"),
    "grilled fish": ("grilované ryby", "na brasa", "gegrillter Fisch"),
    "garlic prawns": ("krevety na česneku", "com muito alho", "Knoblauchgarnelen"),
    "clams": ("mušle na víně a česneku", "com alho e coentros", "Venusmuscheln"),
    "the Algarve’s own": ("algarvská specialita", "o prato do Algarve", "die Spezialität der Algarve"),
    "seafood rice & tomato rice": ("rýže s mořskými plody a rajčatová rýže", "dois arrozes de conforto", "Meeresfrüchte- & Tomatenreis"),
    "black Iberian pork": ("iberské vepřové", "porco alentejano", "iberisches Schwein"),

    # ---------- guests ----------
    "Guest map · Marek & Paulo": ("Mapa hostů · Marek & Paulo", "Mapa dos convidados · Marek & Paulo", "Gästekarte · Marek & Paulo"),
    "the guests": ("Hosté", "os convidados", "die Gäste"),
    "Everyone’s coming to the Algarve": ("Všichni jedou do Algarve", "Vêm todos ao Algarve", "Alle kommen an die Algarve"),
    "Where you’re all coming from – thank you for making the trip. It means the world to us.": (
        "Odkud vás k nám cesty vedou. Děkujeme, že za námi přijedete, moc si toho vážíme.",
        "De onde vêm todos – obrigado por fazerem a viagem. Significa muito para nós.",
        "Woher ihr alle kommt – danke, dass ihr die Reise auf euch nehmt. Das bedeutet uns die Welt."),
    "Map of where our wedding guests come from": (
        "Mapa, odkud přijedou naši svatební hosté",
        "Mapa de onde vêm os nossos convidados",
        "Karte, woher unsere Hochzeitsgäste kommen"),

    # ---------- RSVP ----------
    "Let us know if you can join us": ("Dejte nám vědět, jestli přijedete", "Digam-nos se podem vir", "Sagt uns, ob ihr kommen könnt"),
    "Which part of our big family are you?": (
        "Do které části naší velké rodiny patříte?",
        "De que parte da nossa grande família são?",
        "Zu welchem Teil unserer großen Familie gehört ihr?"),
    "Friends who are basically family": ("Přátelé, kteří jsou vlastně rodina", "Amigos que são praticamente família", "Freunde, die eigentlich Familie sind"),
    "Find your name": ("Najděte své jméno", "Procurem o vosso nome", "Sucht euren Namen"),
    "Search for your name": ("Hledejte své jméno", "Procurem o vosso nome", "Nach eurem Namen suchen"),
    "← Back": ("← Zpět", "← Voltar", "← Zurück"),
    "Not you?": ("Nejste to vy?", "Não são vocês?", "Nicht ihr?"),
    "Will you join us?": ("Přijedete?", "Vêm?", "Seid ihr dabei?"),
    "Yes – see you in Tavira!": ("Ano, uvidíme se v Taviře!", "Sim – vemo-nos em Tavira!", "Ja – wir sehen uns in Tavira!"),
    "Sorry, we can’t make it": ("Bohužel nemůžeme", "Infelizmente não podemos", "Leider können wir nicht"),
    "Anything you’d like to tell us?": ("Chcete nám něco vzkázat?", "Querem dizer-nos alguma coisa?", "Möchtet ihr uns noch etwas sagen?"),
    "(optional)": ("(nepovinné)", "(opcional)", "(optional)"),
    "Send": ("Odeslat", "Enviar", "Senden"),
    "thank you!": ("díky!", "obrigado!", "danke!"),
    "Answer for someone else": ("Odpovědět za někoho dalšího", "Responder por outra pessoa", "Für jemand anderen antworten"),
}

# "Open photo 1 of 17" … "Open photo 17 of 17" (the Stay mosaic and gallery)
for _n in range(1, 18):
    TEXT[f"Open photo {_n} of 17"] = (f"Otevřít fotku {_n} ze 17", f"Abrir a foto {_n} de 17", f"Foto {_n} von 17 öffnen")


# Sentences with markup inside: the English HTML source exactly as the pages have it.
BLOCKS = [
    ('<p>We all stay at <strong>Hotel Quinta do Marco</strong>, in the hills above Tavira. <strong>Your room for both nights and the main meals are on us</strong> &ndash; we&rsquo;ll tell each of you which room is yours.</p>',
     '<p>Všichni budeme bydlet v <strong>Hotelu Quinta do Marco</strong> v kopcích nad Tavirou. <strong>Všem zajistíme ubytování na dvě noci a hlavní jídla během všech tří dnů.</strong> Každému z vás dáme vědět, který pokoj je jeho.</p>',
     '<p>Vamos ficar todos no <strong>Hotel Quinta do Marco</strong>, nas colinas acima de Tavira. <strong>O quarto para as duas noites e as refeições principais ficam por nossa conta</strong> &ndash; vamos dizer a cada um qual é o seu quarto.</p>',
     '<p>Wir wohnen alle im <strong>Hotel Quinta do Marco</strong> in den Hügeln oberhalb von Tavira. <strong>Euer Zimmer für beide Nächte und die Hauptmahlzeiten übernehmen wir</strong> &ndash; wir sagen jedem von euch, welches Zimmer seins ist.</p>'),
    ('<span>Transfers on the 1st and 3rd are on us &ndash; see <a href="travel.html">Travel</a>.</span>',
     '<span>Odvoz 1. a 3. října zajistíme my, více v sekci <a href="travel.html">Cesta</a>.</span>',
     '<span>Os transferes nos dias 1 e 3 ficam por nossa conta &ndash; vejam <a href="travel.html">Viagem</a>.</span>',
     '<span>Die Transfers am 1. und 3. übernehmen wir &ndash; siehe <a href="travel.html">Anreise</a>.</span>'),
    ('<p class="map-credit">Basemap: <em>Azulejo Complete</em> by Marek Hoffmann &middot; &copy; OpenStreetMap contributors, Natural Earth</p>',
     '<p class="map-credit">Podkladová mapa: <em>Azulejo Complete</em>, Marek Hoffmann &middot; &copy; přispěvatelé OpenStreetMap, Natural Earth</p>',
     '<p class="map-credit">Mapa base: <em>Azulejo Complete</em>, de Marek Hoffmann &middot; &copy; colaboradores do OpenStreetMap, Natural Earth</p>',
     '<p class="map-credit">Basiskarte: <em>Azulejo Complete</em> von Marek Hoffmann &middot; &copy; OpenStreetMap-Mitwirkende, Natural Earth</p>'),
    ('<p>Flights from <strong>Nuremberg</strong>, <strong>Prague</strong> or <strong>Berlin</strong> are good options.</p>',
     '<p>Dobře se hodí lety z <strong>Norimberku</strong>, <strong>Prahy</strong> nebo <strong>Berlína</strong>.</p>',
     '<p>Voos de <strong>Nuremberga</strong>, <strong>Praga</strong> ou <strong>Berlim</strong> são boas opções.</p>',
     '<p>Flüge ab <strong>Nürnberg</strong>, <strong>Prag</strong> oder <strong>Berlin</strong> sind gute Optionen.</p>'),
    ('<p>Arriving on the 1st or flying home on the 3rd? <strong>We drive you</strong> between Faro and the hotel.</p>',
     '<p>Přiletíte 1. října nebo odlétáte domů 3.? <strong>Odvezeme vás</strong> mezi Farem a hotelem.</p>',
     '<p>Chegam no dia 1 ou voltam para casa no dia 3? <strong>Nós levamo-vos</strong> entre Faro e o hotel.</p>',
     '<p>Ihr kommt am 1. an oder fliegt am 3. nach Hause? <strong>Wir fahren euch</strong> zwischen Faro und dem Hotel.</p>'),
    ('<span><b>1 hour</b> behind Prague: 12:00 there is 11:00 here</span>',
     '<span><b>O hodinu</b> méně než v Praze? Je třeba si posunout ručičky nazpátek.</span>',
     '<span><b>1 hora</b> a menos do que em Praga: 12:00 lá são 11:00 cá</span>',
     '<span><b>1 Stunde</b> früher als in Prag: 12:00 dort ist 11:00 hier</span>'),
    ('<span>Cards are mostly accepted &ndash; bring <b>some euros</b>, just in case</span>',
     '<span>Karty se berou skoro všude, ale pro strýčka příhodu si vezměte <b>pár eur</b></span>',
     '<span>Os cartões são aceites quase em todo o lado &ndash; tragam <b>alguns euros</b>, por via das dúvidas</span>',
     '<span>Karten gehen fast überall &ndash; nehmt trotzdem <b>ein paar Euro</b> mit, nur für den Fall</span>'),
    ('<span>Calls and <b>data like at home</b> &ndash; no roaming in the EU</span>',
     '<span>Volání a <b>data jako doma</b>, v EU žádný roaming</span>',
     '<span>Chamadas e <b>dados como em casa</b> &ndash; sem roaming na UE</span>',
     '<span>Telefonieren und <b>Daten wie zu Hause</b> &ndash; kein Roaming in der EU</span>'),
    ('<span>From the EU: <b>ID card</b> &ndash; from elsewhere: <b>passport</b></span>',
     '<span>Z EU stačí <b>občanka</b>, odjinud <b>pas</b></span>',
     '<span>Da UE: <b>cartão de cidadão</b> &ndash; de outros países: <b>passaporte</b></span>',
     '<span>Aus der EU: <b>Personalausweis</b> &ndash; sonst: <b>Reisepass</b></span>'),
    ('<span>Driving: max <b>0.5&nbsp;&permil;</b> &ndash; about 2&ndash;3 small beers</span>',
     '<span>Za volantem max. <b>0,5&nbsp;&permil;</b>, zhruba 2 až 3 malá piva</span>',
     '<span>Ao volante: máx. <b>0,5&nbsp;g/l</b> &ndash; cerca de 2&ndash;3 imperiais</span>',
     '<span>Autofahren: max. <b>0,5&nbsp;&permil;</b> &ndash; etwa 2&ndash;3 kleine Bier</span>'),
    ('<span>Emergency number: <b>112</b></span>',
     '<span>Tísňová linka: <b>112</b></span>',
     '<span>Número de emergência: <b>112</b></span>',
     '<span>Notruf: <b>112</b></span>'),
    ('<p>Our wedding is near <strong>Tavira</strong>, a little town where life moves at its own pace &ndash; whitewashed houses, terracotta roofs, cobbled streets and a river running through. Just beyond: salt flats, endless sandy beaches and the Atlantic.</p>',
     '<p>Nedaleko odtud leží malebná <strong>Tavira</strong> a právě v jejím okolí se bude konat náš velký den. Je to malé městečko, kde život plyne vlastním tempem. Představte si bílé domky, terakotové střechy, dlážděné uličky a řeku, která protéká středem města. Kousek za ním najdete solná pole, nekonečné písčité pláže a Atlantský oceán.</p>',
     '<p>O nosso casamento é perto de <strong>Tavira</strong>, uma pequena cidade onde a vida tem o seu próprio ritmo &ndash; casas caiadas, telhados de terracota, ruas calcetadas e um rio a atravessá-la. Logo ali ao lado: salinas, praias de areia sem fim e o Atlântico.</p>',
     '<p>Unsere Hochzeit ist bei <strong>Tavira</strong>, einem kleinen Städtchen, in dem das Leben sein eigenes Tempo hat &ndash; weiß getünchte Häuser, Terrakottadächer, Kopfsteinpflaster und ein Fluss mitten hindurch. Gleich dahinter: Salinen, endlose Sandstrände und der Atlantik.</p>'),
    ('<p>The celebration is up in the hills at <a href="accommodation.html">Hotel Quinta do Marco</a>, 15 minutes from town. If you come early or stay longer, here is the Algarve we love.</p>',
     '<p>Slavit budeme v <a href="accommodation.html">Hotelu Quinta do Marco</a>. Leží v klidných kopcích nad Tavirou a nabízí vyhřívaný venkovní bazén, posilovnu, malou farmu se zvířátky a krásné výhledy. A možná, až budete plánovat cestu, zvážíte, že zůstanete o pár dní déle, prozkoumáte okolí a uděláte si z toho krásnou pozdně letní dovolenou. Slibujeme, že se s vámi podělíme o všechny naše tipy!</p>',
     '<p>A festa é lá em cima, nas colinas, no <a href="accommodation.html">Hotel Quinta do Marco</a>, a 15 minutos da cidade. Se vierem mais cedo ou ficarem mais tempo, aqui está o Algarve de que tanto gostamos.</p>',
     '<p>Gefeiert wird oben in den Hügeln im <a href="accommodation.html">Hotel Quinta do Marco</a>, 15 Minuten von der Stadt. Wenn ihr früher kommt oder länger bleibt: Hier ist die Algarve, wie wir sie lieben.</p>'),
    ('<p>We&rsquo;d love to celebrate with you in Tavira on <strong>1st, 2nd &amp; 3rd of October 2027</strong>.</p>',
     '<p>Moc rádi bychom s vámi slavili v Taviře <strong>1., 2. a 3. října 2027</strong>.</p>',
     '<p>Adorávamos celebrar convosco em Tavira a <strong>1, 2 e 3 de outubro de 2027</strong>.</p>',
     '<p>Wir würden so gern mit euch in Tavira feiern, am <strong>1., 2. &amp; 3. Oktober 2027</strong>.</p>'),
]

# Texts that stay as they are in every language (names, numbers, places, codes)
KEEP = {
    "Marek & Paulo", "Marek", "Paulo", "RSVP", "EN", "CZ", "DE", "PT", "English", "Čeština", "Deutsch", "Português",
    "Algarve", "Hotel", "Google", "Apple", "Outlook", "Brunch", "Hotel Quinta do Marco", "Hotel Rural Quinta do Marco",
    "Pavel Hoffmann", "Jindřiška Kolovratníková", "Mariana Sousa", "Manuel Palma", "Sítio do Marco, 632A",
    "Santa Catarina da Fonte do Bispo 8800-164", "FAO – Faro", "Faro", "Tavira", "Portugal", "España", "Oceano Atlântico",
    "25 °C", "16 °C", "Česká rodina", "Família portuguesa", "Website", "Azulejo Complete",
    "by Marek Hoffmann · © OpenStreetMap contributors, Natural Earth", "RSVP · Marek & Paulo", "website",
    "Pastel de nata", "Bola de Berlim", "Bacalhau com natas", "Bacalhau à Brás", "Polvo à lagareiro",
    "Sardinhas & peixe grelhado", "Camarão ao alho", "Amêijoas à Bulhão Pato", "Cataplana",
    "Arroz de marisco & arroz de tomate", "Porco preto",
}
