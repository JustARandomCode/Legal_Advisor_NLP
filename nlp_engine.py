

import re
import spacy
from spacy.matcher import PhraseMatcher
from nltk.stem import PorterStemmer
from nltk.tokenize import RegexpTokenizer
from collections import Counter
from typing import Optional


# ── Initialise NLP tools ──────────────────────────────────────────────────────

nlp = spacy.blank("en")
nlp.add_pipe("sentencizer")

stemmer    = PorterStemmer()
tokenizer  = RegexpTokenizer(r"[a-zA-Z]{2,}")


# ── Stopwords (no corpus download needed) ────────────────────────────────────

STOPWORDS = {
    "a","an","the","is","it","in","on","at","to","for","of","and","or","but",
    "this","that","with","have","has","was","are","be","been","being","do",
    "does","did","will","would","could","should","may","might","shall","i",
    "me","my","we","our","you","your","he","she","they","them","their","what",
    "how","when","where","who","which","please","help","need","want","just",
    "also","get","got","can","cannot","dont","im","ive","id","its","said",
    "say","tell","know","think","want","like","make","go","going","come",
    "came","take","taken","give","given","been","any","all","some","no",
    "not","so","if","then","than","very","more","most","about","after",
    "before","between","into","through","during","since","without","within"
}


# ── Legal domain definitions ──────────────────────────────────────────────────

LEGAL_DOMAINS = {
    "criminal": {
        "keywords": [
            "arrest","bail","charge","crime","criminal","felony","misdemeanor",
            "police","prison","jail","sentence","verdict","accused","defendant",
            "prosecution","fir","custody","parole","probation","conviction",
            "murder","theft","robbery","assault","cheating","fraud","ipc",
            "crpc","sessions","magistrate","cognizable","warrant","remand"
        ],
        "acts": ["IPC (Indian Penal Code)", "CrPC (Code of Criminal Procedure)",
                 "POCSO Act", "Prevention of Corruption Act"],
        "stems": []
    },
    "civil": {
        "keywords": [
            "lawsuit","suit","damages","plaintiff","defendant","court","judge",
            "injunction","civil","compensation","negligence","liability","tort",
            "dispute","claim","settlement","mediation","arbitration","decree",
            "execution","appeal","stay","cpc","pleading","summons","plaint"
        ],
        "acts": ["CPC (Code of Civil Procedure)", "Limitation Act",
                 "Specific Relief Act", "Indian Contract Act"],
        "stems": []
    },
    "family": {
        "keywords": [
            "divorce","marriage","custody","alimony","maintenance","adoption",
            "guardian","child","spouse","matrimonial","separation","dowry",
            "domestic","violence","protection","restraining","hma","cruelty",
            "restitution","conjugal","annulment","dower","iddat","talaq"
        ],
        "acts": ["Hindu Marriage Act 1955", "Protection of Women from Domestic Violence Act 2005",
                 "Dowry Prohibition Act", "Guardian and Wards Act",
                 "Special Marriage Act 1954", "Muslim Personal Law"],
        "stems": []
    },
    "property": {
        "keywords": [
            "property","land","real estate","rent","tenant","landlord","lease",
            "title","deed","mortgage","eviction","possession","registry",
            "mutation","encroachment","boundary","ownership","tpa","easement",
            "adverse","partition","inheritance","succession","will","gift",
            "sale deed","stamp duty","registration","freehold","leasehold"
        ],
        "acts": ["Transfer of Property Act 1882", "Registration Act 1908",
                 "Rent Control Act", "Land Acquisition Act",
                 "Indian Succession Act 1925"],
        "stems": []
    },
    "employment": {
        "keywords": [
            "employment","job","salary","termination","firing","workplace",
            "harassment","discrimination","labor","worker","employee","employer",
            "contract","notice","pf","gratuity","esi","minimum wage","retrenchment",
            "layoff","overtime","bonus","leave","maternity","workmen","industrial",
            "trade union","strike","lockout","appointment letter","relieving"
        ],
        "acts": ["Industrial Disputes Act 1947", "Payment of Gratuity Act 1972",
                 "Shops and Establishments Act", "Minimum Wages Act 1948",
                 "Maternity Benefit Act 1961", "POSH Act 2013",
                 "Employees PF & Miscellaneous Provisions Act 1952"],
        "stems": []
    },
    "consumer": {
        "keywords": [
            "consumer","product","defective","refund","complaint","cheating",
            "online","ecommerce","warranty","guarantee","service","deficiency",
            "unfair trade","misleading","advertisement","amazon","flipkart",
            "forum","district","state","national","cdrc","overcharging"
        ],
        "acts": ["Consumer Protection Act 2019", "Consumer Protection (E-Commerce) Rules 2020"],
        "stems": []
    },
    "corporate": {
        "keywords": [
            "company","corporation","business","startup","mou","agreement",
            "contract","intellectual","patent","trademark","copyright","nda",
            "partnership","incorporation","gst","tax","compliance","mca",
            "roc","director","shareholder","board","llp","pvt ltd","sebi",
            "ipo","shares","debenture","insolvency","ibc","nclt"
        ],
        "acts": ["Companies Act 2013", "LLP Act 2008", "Patents Act 1970",
                 "Trade Marks Act 1999", "Copyright Act 1957",
                 "Insolvency and Bankruptcy Code 2016", "GST Act"],
        "stems": []
    },
    "constitutional": {
        "keywords": [
            "fundamental","rights","constitution","article","amendment","writ",
            "habeas corpus","mandamus","certiorari","government","state","policy",
            "discrimination","equality","freedom","liberty","directive","pil",
            "high court","supreme court","article 32","article 226","petition",
            "violation","arbitrary","natural justice","due process"
        ],
        "acts": ["Constitution of India", "Article 32 (SC Writ Jurisdiction)",
                 "Article 226 (HC Writ Jurisdiction)"],
        "stems": []
    },
}

# Pre-compute stems for all domain keywords
for domain_data in LEGAL_DOMAINS.values():
    domain_data["stems"] = [stemmer.stem(k.split()[0]) for k in domain_data["keywords"]]


# ── Urgency signals ───────────────────────────────────────────────────────────

URGENCY_KEYWORDS = [
    "urgent","emergency","immediate","today","tonight","arrested","arrest",
    "threat","threatened","violence","court tomorrow","deadline","eviction notice",
    "right now","asap","critical","dying","death","suicide","abuse","beaten",
    "hearing tomorrow","notice received","bail","custody","locked","detained"
]

URGENCY_STEMS = [stemmer.stem(w.split()[0]) for w in URGENCY_KEYWORDS]


# ── Indian states ─────────────────────────────────────────────────────────────

INDIAN_STATES = [
    "maharashtra","delhi","karnataka","gujarat","rajasthan","punjab",
    "uttar pradesh","tamil nadu","west bengal","kerala","andhra pradesh",
    "telangana","haryana","bihar","odisha","assam","jharkhand",
    "chhattisgarh","goa","himachal pradesh","uttarakhand","tripura",
    "meghalaya","manipur","nagaland","mizoram","sikkim","arunachal pradesh",
    "jammu","kashmir","ladakh","chandigarh","mumbai","bangalore","bengaluru",
    "chennai","hyderabad","kolkata","pune","ahmedabad","surat","jaipur"
]

STATE_COURTS = {
    "maharashtra": "Bombay High Court",
    "delhi":       "Delhi High Court",
    "karnataka":   "Karnataka High Court",
    "gujarat":     "Gujarat High Court",
    "rajasthan":   "Rajasthan High Court",
    "punjab":      "Punjab and Haryana High Court",
    "haryana":     "Punjab and Haryana High Court",
    "uttar pradesh": "Allahabad High Court",
    "tamil nadu":  "Madras High Court",
    "west bengal": "Calcutta High Court",
    "kerala":      "Kerala High Court",
    "andhra pradesh": "Andhra Pradesh High Court",
    "telangana":   "Telangana High Court",
    "bihar":       "Patna High Court",
    "odisha":      "Orissa High Court",
    "assam":       "Gauhati High Court",
}

STATE_NORM = {
    "mumbai": "maharashtra", "pune": "maharashtra",
    "bengaluru": "karnataka", "bangalore": "karnataka",
    "chennai": "tamil nadu", "hyderabad": "telangana",
    "kolkata": "west bengal", "ahmedabad": "gujarat",
    "surat": "gujarat", "jaipur": "rajasthan",
    "chandigarh": "punjab",
}


# ── PhraseMatcher for entity extraction ──────────────────────────────────────

phrase_matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

# Duration phrases
duration_patterns = [
    nlp.make_doc(p) for p in [
        "years", "months", "weeks", "days", "year", "month", "week", "day"
    ]
]
phrase_matcher.add("DURATION", duration_patterns)

# Monetary indicators
money_patterns = [nlp.make_doc(p) for p in ["lakh", "lakhs", "crore", "crores", "rupees", "rs"]]
phrase_matcher.add("MONEY", money_patterns)


# ── Core NLP functions ────────────────────────────────────────────────────────

def get_tokens(text: str) -> list:
    """Clean tokens via RegexpTokenizer."""
    return [t.lower() for t in tokenizer.tokenize(text)]


def get_stems(tokens: list) -> list:
    return [stemmer.stem(t) for t in tokens]


def get_keywords(text: str, top_n: int = 10) -> list:
    """Extract top-N non-stopword keywords by frequency."""
    tokens = get_tokens(text)
    filtered = [t for t in tokens if t not in STOPWORDS and len(t) > 2]
    freq = Counter(filtered)
    return [w for w, _ in freq.most_common(top_n)]


def get_sentences(text: str) -> list:
    """Sentence segmentation via spaCy sentencizer."""
    doc = nlp(text)
    return [s.text.strip() for s in doc.sents if s.text.strip()]


def classify_domain(text: str) -> tuple:
    """
    Domain classification using:
    1. Direct keyword hit scoring
    2. Stem-overlap scoring (catches morphological variants)
    Returns (domain, confidence_0_to_1)
    """
    text_lower = text.lower()
    tokens     = get_tokens(text)
    token_stems = set(get_stems(tokens))

    scores = {}
    for domain, data in LEGAL_DOMAINS.items():
        # Direct hits
        direct = sum(1 for kw in data["keywords"] if kw in text_lower)
        # Stem hits (catches "terminated" → "termin" matching "termination" → "termin")
        stem_hits = sum(1 for s in data["stems"] if s in token_stems)
        scores[domain] = direct * 2 + stem_hits  # weight direct hits more

    if not any(scores.values()):
        return "general", 0.0

    best  = max(scores, key=scores.get)
    total = sum(scores.values())
    conf  = round(scores[best] / total, 2) if total > 0 else 0.0
    return best, min(conf, 0.99)


def detect_urgency(text: str) -> bool:
    text_lower  = text.lower()
    token_stems = set(get_stems(get_tokens(text)))
    direct = any(kw in text_lower for kw in URGENCY_KEYWORDS)
    stem   = any(s in token_stems for s in URGENCY_STEMS)
    return direct or stem


def detect_jurisdiction(text: str) -> tuple:
    """Returns (jurisdiction_display, state_key, high_court)."""
    text_lower = text.lower()

    # Check city aliases first
    for city, state in STATE_NORM.items():
        if city in text_lower:
            hc = STATE_COURTS.get(state, "High Court")
            return state.title(), state, hc

    for state in INDIAN_STATES:
        if state in text_lower:
            norm  = STATE_NORM.get(state, state)
            hc    = STATE_COURTS.get(norm, STATE_COURTS.get(state, "High Court"))
            return state.title(), state, hc

    if any(w in text_lower for w in ["india","indian","ipc","crpc","cpc","sc","hc","supreme court","high court"]):
        return "India (General)", "india", "Supreme Court of India"

    return "Not Specified", "unknown", "Jurisdictional High Court"


def extract_entities(text: str) -> dict:
    """
    Extract structured entities using spaCy PhraseMatcher + regex:
    - Numbers (years of service, amounts)
    - Durations
    - Monetary values
    - Dates
    """
    doc     = nlp(text)
    matches = phrase_matcher(doc)
    entities = {"durations": [], "money": [], "numbers": [], "dates": []}

    # Numbers before duration markers
    num_pattern = re.compile(r'(\d+(?:\.\d+)?)\s*(years?|months?|weeks?|days?)', re.I)
    for m in num_pattern.finditer(text):
        entities["durations"].append(f"{m.group(1)} {m.group(2)}")

    # Monetary amounts
    money_pattern = re.compile(
        r'(?:rs\.?\s*|inr\s*|₹\s*)(\d+(?:,\d+)*(?:\.\d+)?)'
        r'|(\d+(?:,\d+)*(?:\.\d+)?)\s*(?:lakh|lakhs|crore|crores|rupees)',
        re.I
    )
    for m in money_pattern.finditer(text):
        val = m.group(1) or m.group(2)
        entities["money"].append(val.strip() if val else m.group(0))

    # Standalone numbers
    nums = re.findall(r'\b(\d+)\b', text)
    entities["numbers"] = [n for n in nums if int(n) < 1000]

    # Date patterns
    date_pattern = re.compile(
        r'\b(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}|'
        r'january|february|march|april|may|june|july|august|september|october|november|december)\b',
        re.I
    )
    entities["dates"] = list(set(date_pattern.findall(text.lower())))

    return entities


def analyse(text: str) -> dict:
    """Full NLP analysis pipeline. Returns structured report."""
    domain, confidence     = classify_domain(text)
    juris, state, hc       = detect_jurisdiction(text)
    entities               = extract_entities(text)
    keywords               = get_keywords(text, top_n=8)
    sentences              = get_sentences(text)
    urgent                 = detect_urgency(text)
    tokens                 = get_tokens(text)
    relevant_acts          = LEGAL_DOMAINS.get(domain, {}).get("acts", [])

    return {
        "domain":         domain,
        "confidence":     confidence,
        "urgent":         urgent,
        "jurisdiction":   juris,
        "state":          state,
        "high_court":     hc,
        "keywords":       keywords,
        "sentences":      sentences,
        "entities":       entities,
        "relevant_acts":  relevant_acts,
        "token_count":    len(tokens),
        "word_count":     len(text.split()),
        "query":          text,
    }