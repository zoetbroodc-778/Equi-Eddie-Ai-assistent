import re
import streamlit as st

st.set_page_config(page_title="Equidrôme | Slimme zoekassistent", page_icon="🐴", layout="wide")

# DEMO-CATALOGUS: voorbeeldproducten, geen live Equidrôme-productfeed.
PRODUCTS = [
    # Dekens: echte producten en individuele productpagina's van Equidrôme.
    {"name": "Regendeken QHP Isalyn 100gr Unicorn Dream", "type": "outdoordeken", "weight": 100, "waterproof": True, "neck": False, "brand": "QHP", "price": 63.99, "description": "Waterdichte regendeken met 100 gram vulling; speels Unicorn Dream-design.", "color": "Unicorn Dream", "url": "https://www.equidrome.nl/regendeken-qhp-isalyn-100gr-unicorn-dream"},
    {"name": "Regendeken QHP Collection 250gr Linear Motion", "type": "outdoordeken", "weight": 250, "waterproof": True, "neck": False, "brand": "QHP", "price": 114.99, "description": "Warme, waterdichte regendeken met 250 gram vulling.", "color": "Blauw", "url": "https://www.equidrome.nl/regendeken-qhp-collection-250gr-linear-motion"},
    {"name": "Regendeken QHP Turnout Collection 300gr Grey Reflective", "type": "outdoordeken", "weight": 300, "waterproof": True, "neck": False, "brand": "QHP", "price": 91.99, "description": "Waterdichte 1200D regendeken met 300 gram vulling en reflecterende details.", "color": "Grijs", "url": "https://www.equidrome.nl/regendeken-qhp-turnout-collection-300gr-grey-reflective"},
    {"name": "Regendeken QHP Turnout Collection 50gr Mystic Blue", "type": "outdoordeken", "weight": 50, "waterproof": True, "neck": False, "brand": "QHP", "price": 86.39, "description": "Lichte waterdichte regendeken met 50 gram vulling.", "color": "Navy", "url": "https://www.equidrome.nl/regendeken-qhp-turnout-collection-50gr-mystic-blue"},
    {"name": "Turnoutdeken LeMieux Arika Star 100g Navy", "type": "outdoordeken", "weight": 100, "waterproof": True, "neck": True, "brand": "LeMieux", "price": 149.99, "description": "Navy turnoutdeken met 100 gram vulling.", "color": "Navy", "url": "https://www.equidrome.nl/turnoutdeken-lemieux-arika-star-100g-navy-5063240098997"},
    {"name": "Regendeken QHP Collection 150gr Cloud Dancer", "type": "outdoordeken", "weight": 150, "waterproof": True, "neck": False, "brand": "QHP", "price": 115.99, "description": "Waterdichte regendeken met 150 gram vulling.", "color": "Cloud Dancer", "url": "https://www.equidrome.nl/regendeken-qhp-collection-150gr-cloud-dancer"},
    {"name": "Outdoordeken Imperial Riding Limited 100gr met hals Brown", "type": "outdoordeken", "weight": 100, "waterproof": True, "neck": True, "brand": "Imperial Riding", "price": 94.99, "description": "Outdoordeken met 100 gram vulling en halsdeel.", "color": "Bruin"},
    {"name": "Staldeken Harry's Horse Highliner 200gr Navy", "type": "staldeken", "weight": 200, "waterproof": False, "neck": False, "brand": "Harry's Horse", "price": 94.99, "description": "Staldeken met 200 gram vulling, nylon voering en comfortabele halsaansluiting.", "color": "Navy", "url": "https://www.equidrome.nl/staldeken-harry-s-horse-highliner-200gr-navy"},
    {"name": "Fleecedeken Eskadron Heritage Fleece Black", "type": "fleecedeken", "weight": 0, "waterproof": False, "neck": False, "brand": "Eskadron", "price": 69.95, "description": "Zwarte fleecedeken uit de Eskadron Heritage 2026-collectie.", "color": "Zwart", "url": "https://www.equidrome.nl/fleecedeken-eskadron-heritage-fleece-black"},
    {"name": "LeMieux Becca Black rijbroek", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "LeMieux", "price": 89.95, "description": "Zwarte hybride rijbroek met het comfort van een rijlegging en de uitstraling van een klassieke rijbroek.", "color": "Zwart", "grip": "Halve grip", "fit": "Stretchstof; dubbele haak-en-oogsluiting", "details": ["Zeer stretchy, zachte stof", "Halve grip voor extra stabiliteit in het zadel", "Lage zakken aan beide zijden"], "url": "https://www.equidrome.nl/rijbroek-lemieux-becca-black"},
    {"name": "QHP Oakleigh leggrip rijbroek zwart", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "QHP", "price": 109.99, "description": "Zwarte rijbroek met hoge taille en leggrip.", "color": "Zwart", "grip": "Leggrip", "fit": "Hoge taille", "details": ["Leggrip voor extra stabiliteit in het zadel", "Hoge taille", "Strassdetails op de steekzakken"], "url": "https://www.equidrome.nl/rijbroek-qhp-oakleigh-leggrip-black"},
    {"name": "Pikeur Cantira Matrix Griptec Selection Black", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "Pikeur", "price": 189.99, "description": "Zwarte rijbroek uit de Pikeur Selection-collectie met Griptec-grip.", "color": "Zwart", "grip": "Griptec", "fit": "Maatopties op productpagina", "details": ["Griptec voor grip in het zadel", "Onderdeel van de Selection-collectie", "Controleer beschikbare maten op de productpagina"], "url": "https://www.equidrome.nl/rijbroek-pikeur-cantira-matrix-griptec-selection-black"},
    {"name": "Kingsland Khloe fullgrip rijbroek zwart", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "Kingsland", "price": None, "description": "Zwarte rijbroek met fullgrip en Tanatex® anti-stof- en waterafstotende technologie.", "color": "Zwart", "grip": "Fullgrip", "fit": "X-shape ontwerp", "details": ["Fullgrip", "Tanatex® anti-stof en waterafstotende technologie", "X-shape ontwerp voor gedefinieerde taille en bredere heupen"], "url": "https://www.equidrome.nl/rijbroek-kingsland-khloe-fullgrip-black"},
    {"name": "Rijbroek Imperial Riding GlamRide fullgrip Navy", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "Imperial Riding", "price": 99.95, "description": "Navy rijbroek met fullgrip en comfortabele stretchstof.", "color": "Navy", "grip": "Fullgrip", "fit": "4-way stretch", "details": ["Fullgrip zitvlak", "Navy uitvoering", "Hoge taille"], "url": "https://www.equidrome.nl/rijbroek-imperial-riding-glamride-fullgrip-navy"},
    {"name": "Rijbroek HV Polo Femmy fullgrip Navy", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "HV Polo", "price": 119.99, "description": "Navy rijbroek met fullgrip voor training en dagelijks gebruik.", "color": "Navy", "grip": "Fullgrip", "fit": "Comfortabele pasvorm", "details": ["Fullgrip zitvlak", "Navy uitvoering"], "url": "https://www.equidrome.nl/rijbroek-hv-polo-femmy-fullgrip-navy"},
    {"name": "Rijbroek Montar MoBen kniegrip Dark Navy", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "Montar", "price": 149.99, "description": "Herenrijbroek in Dark Navy met siliconen kniegrip.", "color": "Dark Navy", "grip": "Kniegrip", "fit": "4-way stretch; herenmodel", "details": ["Siliconen kniegrip", "Ademende stretchstof", "Elastische beensluiting"], "url": "https://www.equidrome.nl/rijbroek-montar-moben-kniegrip-dark-navy"},
    {"name": "Rijbroek Samshield Cassy Floral fullgrip Navy", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "Samshield", "price": 279.00, "description": "Navy rijbroek met fullgrip en florale details.", "color": "Navy", "grip": "Fullgrip", "fit": "Maatopties op productpagina", "details": ["Fullgrip zitvlak", "Navy uitvoering", "Florale details"], "url": "https://www.equidrome.nl/rijbroek-samshield-cassy-floral-fullgrip-navy"},
    {"name": "EQPRO Eloise lange jas zwart", "type": "lange jas", "weight": 0, "waterproof": False, "neck": False, "brand": "EQPRO", "price": 169.99, "description": "Lange zwarte jas uit de EQPRO-collectie.", "color": "Zwart", "fit": "Lang model", "details": ["Lange pasvorm voor extra bedekking", "Zwarte uitvoering", "Controleer beschikbare maten en actuele prijs op de productpagina"], "url": "https://www.equidrome.nl/jas-eqpro-eloise-lang-zwart"},
    {"name": "Cavalleria Toscana Long Hooded Nylon jas zwart", "type": "lange jas", "weight": 0, "waterproof": False, "neck": False, "brand": "Cavalleria Toscana", "price": 589.99, "description": "Lange zwarte nylon jas met capuchon en tailleceintuur.", "color": "Zwart", "fit": "Lang model met tailleceintuur", "details": ["Twee voorzakken met ritssluiting", "Capuchon met verstelbare trekkoordjes", "Binnenzak met rits en tailleceintuur"], "url": "https://www.equidrome.nl/jas-cavalleria-toscana-long-hooded-nylon-black"},

    {"name": "Jas BR Laila Lang Stratifield Sea", "type": "lange jas", "weight": 0, "waterproof": False, "neck": False, "brand": "BR", "price": 199.95, "description": "Lange BR-jas in Sea, onderdeel van de wintercollectie.", "color": "Sea", "fit": "Lang model", "details": ["Lange jas", "Wintercollectie 2026/2027"], "url": "https://www.equidrome.nl/jas-br-laila-lang-stratifield-sea"},
    {"name": "Jas Samshield Michaela Navy", "type": "lange jas", "weight": 0, "waterproof": True, "neck": False, "brand": "Samshield", "price": 374.24, "description": "Enkellange jas met ceintuur, afneembare capuchon en Dupont Sorona-vulling.", "color": "Navy", "fit": "Enkellang, getailleerd", "details": ["Afneembare capuchon", "Waterdicht en warm", "Dubbele voorzakken met rits"], "url": "https://www.equidrome.nl/jas-samshield-michaela-navy"},
    {"name": "Rijbroek Harry's Horse Equitights Classy fullgrip Coffee-Quartz", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "Harry's Horse", "price": 99.99, "description": "Zomerse softshell rijlegging met hoge taille en siliconenprint op het zitvlak.", "color": "Coffee-Quartz", "grip": "Fullgrip", "fit": "Hoge taille", "details": ["Dunne, ademende softshellstof", "Rondgenaaid zitvlak met siliconenprint", "Elastische inzet rond de enkels"], "url": "https://www.equidrome.nl/rijbroek-harry-s-horse-equitights-classy-fullgrip-coffee-quartz"},
    {"name": "Rijbroek Tommy Hilfiger Hope Black", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "Tommy Hilfiger", "price": 159.99, "description": "Zwarte rijbroek uit de Tommy Hilfiger ruitercollectie.", "color": "Black", "grip": "Controleer zitvlak op productpagina", "fit": "Maatopties op productpagina", "details": ["Zwarte uitvoering", "Controleer gripuitvoering en maten op productpagina"], "url": "https://www.equidrome.nl/"},
    {"name": "Rijbroek Tommy Hilfiger Mia fullgrip Optic White", "type": "rijbroek", "weight": 0, "waterproof": False, "neck": False, "brand": "Tommy Hilfiger", "price": 169.99, "description": "Rijbroek in Optic White met fullgrip.", "color": "Optic White", "grip": "Fullgrip", "fit": "Maatopties op productpagina", "details": ["Fullgrip", "Witte uitvoering"], "url": "https://www.equidrome.nl/rijbroek-tommy-hilfiger-mia-fullgrip-optic-white"},
]

def parse_query(q):
    s = q.lower()
    result = {"weight": None, "waterproof": None, "type": None, "neck": None, "seat_grip": None, "budget": None, "color": None}
    if any(w in s for w in ["rijbroek", "rijlegging", "broek"]):
        result["type"] = "rijbroek"
        if any(w in s for w in ["fullgrip", "full grip", "hele zitvlak", "volledig zitvlak"]):
            result["seat_grip"] = "fullgrip"
        elif any(w in s for w in ["kniegrip", "kneegrip", "grip op de knie", "knieën"]):
            result["seat_grip"] = "kneegrip"
        elif any(w in s for w in ["zonder grip", "geen grip", "glad zitvlak"]):
            result["seat_grip"] = "geen grip"
    elif any(w in s for w in ["lange jas", "lange winterjas", "jas"]):
        result["type"] = "lange jas"
    color_terms = {
        "navy": ["navy", "donkerblauw", "donker blauw", "marineblauw", "marine blauw"],
        "blauw": ["blauw", "blue"],
        "zwart": ["zwart", "zwarte", "black"],
        "wit": ["wit", "witte", "white"],
        "bruin": ["bruin", "bruine", "brown", "chocolate", "coffee"],
        "grijs": ["grijs", "grijze", "grey", "gray", "antraciet", "anthracite"],
        "groen": ["groen", "groene", "green", "forest"]
    }
    for normalized, terms in color_terms.items():
        if any(term in s for term in terms):
            result["color"] = normalized
            break
    m = re.search(r"\b(0|[1-9]\d{1,3})\s*(?:grams?|gr|g)\b", s)
    if m:
        result["weight"] = int(m.group(1))
    # Herken budgetten in gewone zoektaal, zoals "onder de 100 euro",
    # "onder €100", "tot 150 euro" of "maximaal 75".
    budget_patterns = [
        r"(?:onder|beneden|tot|maximaal|max|hoogstens)\s*(?:de\s*)?(?:€\s*)?(\d+(?:[.,]\d{1,2})?)\s*(?:euro|eur|€)?\b",
        r"(?:€\s*)(\d+(?:[.,]\d{1,2})?)\b",
    ]
    for pattern in budget_patterns:
        budget_match = re.search(pattern, s)
        if budget_match:
            result["budget"] = float(budget_match.group(1).replace(",", "."))
            break
    if any(w in s for w in ["waterdicht", "water proof", "waterproof", "regen", "regendicht", "tegen de regen", "buiten"]):
        result["waterproof"] = True
    if "stal" in s:
        result["type"] = "staldeken"
    elif "fleece" in s:
        result["type"] = "fleecedeken"
    elif any(w in s for w in ["outdoor", "buiten", "regendeken", "waterdicht", "water proof", "waterproof", "regen", "regendicht"]):
        result["type"] = "outdoordeken"
    # Een algemene zoekopdracht "deken" is nog te breed: laat de klant kiezen.
    if result["type"] is None and "deken" in s:
        result["type"] = None
    if any(w in s for w in ["met hals", "hals eraan", "halsdeel"]):
        result["neck"] = True
    elif any(w in s for w in ["zonder hals", "geen hals"]):
        result["neck"] = False
    return result

def score_product(p, criteria):
    score = 0
    reasons = []
    if criteria["weight"] is not None:
        if p["weight"] == criteria["weight"]:
            score += 100
            reasons.append(f"{p['weight']} gram: exacte overeenkomst")
        else:
            score -= min(abs(p["weight"] - criteria["weight"]) * 0.35, 45)
    if criteria["waterproof"] is True:
        if p["waterproof"]:
            score += 35
            reasons.append("waterdicht")
        else:
            score -= 80
    if criteria["type"]:
        if p["type"] == criteria["type"]:
            score += 30
            reasons.append("juiste soort deken")
        else:
            score -= 45
    if criteria["neck"] is not None:
        if p["neck"] == criteria["neck"]:
            score += 12
            reasons.append("halsvoorkeur passend")
        else:
            score -= 8
    if criteria["type"] in ["rijbroek", "lange jas"]:
        if p["type"] == criteria["type"]:
            score += 100
            reasons.append("juiste kledingcategorie")
        else:
            score -= 100
    if criteria.get("seat_grip") and p["type"] == "rijbroek":
        grip = (p.get("grip") or "").lower()
        wanted = criteria["seat_grip"]
        if wanted == "fullgrip" and "full" in grip:
            score += 80
        elif wanted == "kneegrip" and ("knie" in grip or "knee" in grip):
            score += 80
        elif wanted == "geen grip" and not grip:
            score += 80
        else:
            score -= 20
    return score, reasons

def normalize_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return text.strip()
    
def recommend(q):
    criteria = parse_query(q)

    # Woorden die niet belangrijk zijn bij het zoeken op productnaam
    stopwords = {
        "ik", "zoek", "naar", "een", "de", "het",
        "voor", "met", "van", "graag", "heb",
        "wil", "ik", "mijn", "is"
    }

    query_words = [
        word for word in normalize_text(q).split()
        if word not in stopwords
    ]

    ranked = []

    for p in PRODUCTS:
        score, reasons = score_product(p, criteria)

        # Zoek in productnaam, merk en omschrijving
        searchable_text = normalize_text(
            p.get("name", "") + " " +
            p.get("brand", "") + " " +
            p.get("description", "")
        )

        product_words = searchable_text.split()

        # Hoeveel zoekwoorden komen overeen?
        matches = sum(
            1 for word in query_words
            if word in product_words
        )

        if query_words:
            match_percentage = matches / len(query_words)

            # Productnaam direct naar boven halen
            if match_percentage >= 0.5:
                score += 500
                reasons.append("productnaam komt overeen")

        ranked.append((score, p, reasons))

    ranked.sort(key=lambda x: x[0], reverse=True)

    return criteria, ranked

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hoi! Ik ben Eddie, de digitale winkelhulp van Equidrôme. 🐴 Waar kan ik je mee helpen? Vertel maar wat je zoekt, bijvoorbeeld: ‘Ik zoek een deken van 200 gram die tegen de regen kan.’"}
    ]
if "last_query" not in st.session_state:
    st.session_state.last_query = ""

st.markdown("""
<style>
.block-container {padding-top: 1.8rem; max-width: 1150px;}
.mascot {background: #f2ece3; border: 1px solid #dfd2c2; border-radius: 18px; padding: 18px;}
.small-note {color: #827568; font-size: .85rem;}
</style>
""", unsafe_allow_html=True)

left, right = st.columns([1.25, 2.2], gap="large")
with left:
    st.markdown('<div class="mascot">', unsafe_allow_html=True)
    st.markdown("## 🐴 Hoi, ik ben Eddie!")
    st.write("Jouw digitale winkelhulp. Vertel wat je nodig hebt; ik help je de juiste richting op.")
    st.markdown("**Je kunt bijvoorbeeld vragen:**")
    examples = [
        "Ik zoek een deken",
        "Ik zoek een outdoordeken onder de 100 euro",
        "Een waterdichte outdoordeken met hals",
        "Ik zoek een staldeken van 300 gram",
        "Ik zoek een zwarte rijbroek",
        "Ik zoek een donkerblauwe rijbroek",
        "Ik zoek een lange jas",
    ]
    for example_index, example in enumerate(examples):
        if st.button(example, use_container_width=True, key=f"example_{example_index}"):
            st.session_state.pending_prompt = example
    st.markdown("</div>", unsafe_allow_html=True)
    st.write("")
    st.caption("Demo met geselecteerde Equidrôme-producten. Prijs en voorraad kunnen wijzigen; controleer altijd de productpagina.")
    st.markdown("[Bekijk alle damesrijbroeken en rijleggings op Equidrôme](https://www.equidrome.nl/ruiter/dames-ruiterkleding/dames-rijlegging) · [Bekijk de volledige webshop](https://www.equidrome.nl/ruiter)")

with right:
    st.title("Waar kan ik je vandaag mee helpen?")
    st.write("Een klant hoeft niet precies de juiste filters of productnaam te kennen.")
    chat_area = st.container(height=330)
    with chat_area:
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"], avatar="🐴" if msg["role"] == "assistant" else "🙂"):
                st.write(msg["content"])

    prompt = st.chat_input("Vertel Eddie wat je zoekt…")
    if "pending_prompt" in st.session_state:
        prompt = st.session_state.pop("pending_prompt")

    if prompt:
        # Korte vervolginvoer zoals "100 gram", "met hals" of "onder 100 euro"
        # wordt gecombineerd met de laatst gekozen productcategorie.
        raw_prompt = prompt.strip()
        followup_pattern = r"^(?:0|[1-9]\\d{1,3})\\s*(?:gram|gr|g)$|^(?:onder|tot|maximaal|max)\\s*(?:de\\s*)?(?:€\\s*)?\\d+(?:[.,]\\d{1,2})?\\s*(?:euro|eur|€)?$|^(?:met hals|zonder hals|waterdicht)$"
        if st.session_state.last_query and re.match(followup_pattern, raw_prompt.lower()):
            effective_prompt = st.session_state.last_query + " " + raw_prompt
        else:
            effective_prompt = raw_prompt
        st.session_state.messages.append({"role": "user", "content": raw_prompt})
        criteria, ranked = recommend(effective_prompt)
        lower_prompt = effective_prompt.lower()
        # Alleen bij een echt algemene zoekopdracht "deken" om verduidelijking vragen.
        # Als de klant al outdoor, waterdicht, regen of fleece noemt, is het type duidelijk.
        generic_blanket = ("deken" in lower_prompt and criteria.get("type") is None)
        if generic_blanket:
            st.session_state.pending_blanket_question = True
        if criteria["type"] == "rijbroek" and criteria.get("seat_grip") is None:
            st.session_state.pending_grip_question = True
        found = []
        if criteria["weight"] is not None:
            found.append(f"{criteria['weight']} gram")
        if criteria["waterproof"]:
            found.append("waterdicht / geschikt voor regen")
        if criteria["type"]:
            found.append(criteria["type"])
        if criteria["neck"] is True:
            found.append("met hals")
        elif criteria["neck"] is False:
            found.append("zonder hals")
        summary = ", ".join(found) if found else "nog geen specifieke producteigenschappen"
        response = f"Ik begrijp dat je zoekt naar: **{summary}**. Ik heb de voorbeeldproducten daarop gerangschikt. Kijk vooral even of de eigenschappen passen."
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.session_state.last_query = effective_prompt
        st.rerun()

if st.session_state.get("pending_blanket_question"):
    st.info("🐴 Eddie: Bedoel je een staldeken of een outdoordeken? Een staldeken is bedoeld voor binnen/stal; een outdoordeken is bedoeld voor buiten en is doorgaans waterafstotend of waterdicht.")
    blanket_cols = st.columns(2)
    for col, label, value in zip(blanket_cols, ["Staldeken", "Outdoordeken"], ["staldeken", "outdoordeken"]):
        with col:
            if st.button(label, use_container_width=True):
                st.session_state.last_query += " " + value
                st.session_state.messages.append({"role": "assistant", "content": f"Helemaal goed! Ik zoek naar een {value}."})
                st.session_state.pending_blanket_question = False
                st.rerun()

if st.session_state.get("pending_grip_question"):
    st.info("🐴 Eddie: Wat voor zitvlak zoek je bij je rijbroek?")
    grip_cols = st.columns(3)
    for col, label, value in zip(grip_cols, ["Kniegrip", "Fullgrip", "Geen grip"], ["kniegrip", "fullgrip", "geen grip"]):
        with col:
            if st.button(label, use_container_width=True):
                st.session_state.last_query += " " + value
                st.session_state.messages.append({"role": "assistant", "content": f"Top! Ik zoek rijbroeken met {label.lower()}."})
                st.session_state.pending_grip_question = False
                st.rerun()

if st.session_state.last_query and not st.session_state.get("pending_blanket_question"):
    criteria, ranked = recommend(st.session_state.last_query)
    st.divider()
    st.subheader("Bijpassende voorbeeldproducten")
    st.caption("Eddie toont alleen producten uit de gevraagde categorie en rangschikt ze op overeenkomende kenmerken. Bij rijbroeken kun je kiezen voor kniegrip, fullgrip of geen grip. Dit is een demonstratiecatalogus, geen volledige live productfeed.")

    # Strikte categoriefilter: als de klant een productsoort noemt, toon uitsluitend
    # producten uit die categorie. Zo verschijnen dekens nooit bij een rijbroekzoekopdracht.
    requested_type = criteria.get("type")
    if requested_type:
        category_ranked = [item for item in ranked if item[1].get("type") == requested_type]
    else:
        category_ranked = ranked

    # Als de klant een exact vulgewicht noemt (bijv. "100 gram"), toon dan
    # uitsluitend dekens met exact dat gewicht.
    requested_weight = criteria.get("weight")
    if requested_weight is not None and requested_type in ["staldeken", "outdoordeken", "fleecedeken"]:
        category_ranked = [item for item in category_ranked if item[1].get("weight") == requested_weight]

    # Halsvoorkeur is een harde eis: toon geen dekens die niet aan de
    # gevraagde halsuitvoering voldoen.
    requested_neck = criteria.get("neck")
    if requested_neck is not None and requested_type in ["staldeken", "outdoordeken", "fleecedeken"]:
        category_ranked = [item for item in category_ranked if item[1].get("neck") is requested_neck]

    requested_color = criteria.get("color")
    if requested_color:
        color_aliases = {
            "navy": ["navy", "dark navy", "donkerblauw", "marineblauw", "blue", "cosmic blue", "galactic blue"],
            "blauw": ["blue", "navy", "dark navy", "donkerblauw", "marineblauw", "cosmic blue", "galactic blue"],
            "zwart": ["zwart", "black"], "wit": ["wit", "white", "optic white"],
            "bruin": ["bruin", "brown", "chocolate", "coffee", "bracken"],
            "grijs": ["grijs", "grey", "gray", "anthracite", "shadow steel"],
            "groen": ["groen", "green", "forest"]
        }
        aliases = color_aliases.get(requested_color, [requested_color])
        category_ranked = [item for item in category_ranked if any(a in (item[1].get("color", "") + " " + item[1].get("name", "")).lower() for a in aliases)]
    # Alleen producten met een individuele productpagina en bekende prijs opnemen.
    # Zo verschijnen geen algemene homepage-links of prijsloze voorbeelden in de resultaten.
    valid_products = [
        item for item in category_ranked
        if item[1].get("price") is not None
        and item[1].get("url")
        and "equidrome.nl/" in item[1]["url"]
        and item[1]["url"].rstrip("/") != "https://www.equidrome.nl"
    ]
    priced = valid_products
    budget = criteria.get("budget")
    uplift = 25  # Toon automatisch ook suggesties tot 25% boven het genoemde budget.

    if budget is not None:
        within_budget = [(score, product, reasons) for score, product, reasons in priced if product["price"] <= budget]
        upper_limit = budget * (1 + uplift / 100)
        just_above = [(score, product, reasons) for score, product, reasons in priced if budget < product["price"] <= upper_limit]
    else:
        within_budget = priced
        just_above = []
        upper_limit = None

    def show_product_cards(items, section_key):
        if not items:
            st.info("Ik heb in deze demo geen producten met een bekende prijs in deze prijsklasse gevonden.")
            return
        cols = st.columns(2)
        for i, (score, product, reasons) in enumerate(items[:6]):
            with cols[i % 2]:
                with st.container(border=True):
                    st.markdown(f"**{product['name']}**")
                    st.write(product["description"])
                    if product["type"] in ["rijbroek", "lange jas"]:
                        apparel_tags = [product.get("brand", ""), product.get("color", "")]
                        if product.get("grip"):
                            apparel_tags.append(product["grip"])
                        if product.get("fit"):
                            apparel_tags.append(product["fit"])
                        st.caption(" · ".join(x for x in apparel_tags if x))
                        for detail in product.get("details", []):
                            st.markdown(f"- {detail}")
                    else:
                        tags = [f"{product['weight']} gram", product["type"], "waterdicht" if product["waterproof"] else "niet waterdicht", "met hals" if product["neck"] else "zonder hals"]
                        st.caption(" · ".join(tags))
                    if product.get("price") is not None:
                        st.write(f"€ {product['price']:.2f}")
                    else:
                        st.write("Prijs: bekijk de actuele prijs op de productpagina")
                    if product.get("url"):
                        st.link_button("Bekijk product bij Equidrôme", product["url"], use_container_width=True)
                    if reasons:
                        st.caption("Waarom getoond: " + ", ".join(reasons))

    if budget is not None:
        st.markdown(f"### Binnen jouw budget · tot € {budget:.2f}")
        show_product_cards(within_budget, "within")
        st.markdown(f"### Misschien is dit ook interessant voor je? ✨ · tot € {upper_limit:.2f}")
        st.write(f"Ik heb ook opties gevonden die maximaal {uplift}% boven je budget liggen. Misschien zit jouw perfecte match ertussen!")
        show_product_cards(just_above, "above")
    else:
        st.markdown("### Bijpassende voorbeeldproducten")
        show_product_cards(within_budget, "matches")
    unknown_prices = [p for p in PRODUCTS if p.get("price") is None and (not requested_type or p.get("type") == requested_type)]
    if unknown_prices and budget is not None:
        st.caption("Een aantal passende voorbeeldproducten heeft geen ingevoerde prijs en is daarom niet meegenomen in de budgetselectie.")

st.divider()
with st.expander("Wat gebeurt er achter de schermen?"):
    st.write("Dit prototype haalt kenmerken uit gewone taal, zoals gewicht, type deken, waterdichtheid, hals, kleur en een genoemd budget (bijvoorbeeld 'rijbroek onder de 100 euro'). Daarna berekent Python per product een relevantiescore. In een echte webshop komen de productgegevens uit de productdatabase of een export; beschikbaarheid en prijzen moeten altijd uit de actuele webshopbron komen.")
    st.write("De demo gebruikt vaste voorbeeldregels en is dus nog geen volwaardige AI-chatbot. Een volgende stap kan een taalmodel zijn dat ook vrijere klantvragen begrijpt en verduidelijkende vragen stelt.")
