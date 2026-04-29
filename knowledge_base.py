

# ═══════════════════════════════════════════════════════════════════════════════
# RESPONSE BUILDER HELPERS
# ═══════════════════════════════════════════════════════════════════════════════

def _section(title: str, content: str) -> str:
    return f"**{title}**\n{content}\n"


def _acts(acts: list) -> str:
    return "\n".join(f"• {a}" for a in acts)


def _steps(steps: list) -> str:
    return "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps))


DISCLAIMER = (
    "\n---\n *This is legal information, not legal advice. "
    "Every case has specific facts that change outcomes. "
    "Consult a practicing advocate before taking action.*"
)


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN: EMPLOYMENT
# ═══════════════════════════════════════════════════════════════════════════════

EMPLOYMENT = {
    "termination_without_notice": {
        "triggers": ["terminat","without notice","fired","dismissal","retrench","layoff","sack"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Under the **Industrial Disputes Act 1947 (Section 25F)**, a workman employed for 1+ year "
                "cannot be retrenched without:\n"
                "• 1 month's written notice OR pay in lieu\n"
                "• Retrenchment compensation @ 15 days' wages per year of service\n"
                "• Government notification (in certain establishments)\n\n"
                "Under **Shops & Establishments Acts** (state-specific), similar protections exist for non-workmen. "
                "Even managerial staff are protected if the employment contract specifies notice requirements."
            ),
            _section(" Relevant Laws",
                "• Industrial Disputes Act 1947 — Sections 25F, 25G, 25H\n"
                "• Payment of Gratuity Act 1972 — if 5+ years of service\n"
                "• Shops & Establishments Act (your state)\n"
                "• Indian Contract Act 1872 — breach of employment contract"
            ),
            _section(" Available Remedies",
                "1. **Labour Court** — file under Section 2A of Industrial Disputes Act (wrongful termination)\n"
                "2. **Civil Court** — if employment contract breach, sue for damages\n"
                "3. **Labour Commissioner** — file a complaint for unpaid dues\n"
                "4. **Payment of Wages Act** — if salary withheld\n\n"
                f"{'Duration detected: ' + e['entities']['durations'][0] + ' — gratuity likely applicable.' if e['entities']['durations'] else ''}"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Collect all documents: appointment letter, salary slips, offer letter, termination letter",
                    "Send a formal legal notice via advocate demanding notice pay + dues within 15 days",
                    "File a complaint with Labour Commissioner / Labour Court in your jurisdiction",
                    "Claim gratuity if you have 5+ years of continuous service (mandatory under law)",
                    "If salary is withheld, file under Payment of Wages Act — fast remedy"
                ])
            ),
        ]) + DISCLAIMER
    },

    "salary_not_paid": {
        "triggers": ["salary","wages","pay","payment","dues","pf","provident fund","gratuity","bonus"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Non-payment of wages is a criminal offence under the **Payment of Wages Act 1936**. "
                "Employers must pay wages by the 7th (small establishments) or 10th of the following month. "
                "PF deduction without deposit is punishable under EPFO law."
            ),
            _section(" Relevant Laws",
                "• Payment of Wages Act 1936 — Sections 3, 15\n"
                "• Minimum Wages Act 1948\n"
                "• EPF & Miscellaneous Provisions Act 1952\n"
                "• Payment of Gratuity Act 1972 (if 5+ years)\n"
                "• Payment of Bonus Act 1965"
            ),
            _section(" Available Remedies",
                "1. **Authority under Payment of Wages Act** — file within 1 year; award up to 10x wages\n"
                "2. **Labour Commissioner** — complaints resolved quickly for wage theft\n"
                "3. **EPFO portal** — file PF grievance online at epfindia.gov.in\n"
                "4. **Criminal complaint** — wage theft under Section 406 IPC (criminal breach of trust)"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Send written demand to employer (email + registered post) — creates legal record",
                    "File online PF grievance at epfindia.gov.in if PF not deposited",
                    "File complaint with Authority under Payment of Wages Act in your district",
                    "Consult advocate for criminal complaint under Section 406 IPC if amount is significant"
                ])
            ),
        ]) + DISCLAIMER
    },

    "workplace_harassment": {
        "triggers": ["harass","sexual harassment","posh","hostile","bully","discriminat","hostile work"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Sexual harassment at workplace is governed by the **POSH Act 2013** (Sexual Harassment of Women "
                "at Workplace Act). Every employer with 10+ employees must constitute an **Internal Committee (IC)**. "
                "Non-sexual harassment/bullying is covered under general employment law and tort law."
            ),
            _section(" Relevant Laws",
                "• POSH Act 2013 (Sexual Harassment of Women at Workplace)\n"
                "• IPC Section 354A (sexual harassment)\n"
                "• IPC Section 509 (word/gesture to insult modesty)\n"
                "• SC & ST (Prevention of Atrocities) Act — if caste-based\n"
                "• Industrial Disputes Act — for workplace victimisation"
            ),
            _section(" Available Remedies",
                "1. **Internal Committee (IC)** — file written complaint within 3 months of incident\n"
                "2. **Local Committee (LC)** — if employer has <10 employees or is unresponsive\n"
                "3. **Police FIR** — for criminal aspects (Section 354A IPC)\n"
                "4. **Labour Court** — if victimised after complaint"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Document every incident: dates, witnesses, messages, emails — preserve evidence now",
                    "File written complaint with IC/HR within 3 months (limitation period)",
                    "If employer has no IC — report to District Officer (Local Committee)",
                    "If in immediate danger, file police complaint under Section 354A IPC",
                    "Request transfer/interim relief during inquiry (IC can recommend)"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fallback": lambda e: "\n\n".join([
        _section(" Employment Law Overview",
            "Indian employment law draws from multiple statutes depending on:\n"
            "• Whether you are a 'workman' under Industrial Disputes Act\n"
            "• Industry type (factory, shop, IT, government)\n"
            "• State-specific Shops & Establishments Act\n"
            "• Terms of your employment contract"
        ),
        _section(" Key Acts",
            _acts(LEGAL_DOMAINS_REF["employment"]["acts"])
        ),
        _section(" Recommended Action",
            "Provide more detail about your specific situation — termination, salary, harassment, PF, or other issue — "
            "for targeted legal guidance."
        ),
    ]) + DISCLAIMER,
}


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN: PROPERTY
# ═══════════════════════════════════════════════════════════════════════════════

PROPERTY = {
    "eviction_deposit": {
        "triggers": ["evict","deposit","security deposit","refund","vacate","rent","landlord","tenant","lease"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Landlord-tenant disputes are primarily governed by **State Rent Control Acts**. "
                "Security deposit refund is a legal obligation — wrongful withholding is actionable. "
                "Eviction without due process (court order) is illegal in most states."
            ),
            _section(" Relevant Laws",
                "• State Rent Control Act (Maharashtra Rent Control Act / Delhi Rent Act etc.)\n"
                "• Transfer of Property Act 1882 — Sections 106, 108\n"
                "• Indian Contract Act 1872 — lease agreement enforcement\n"
                "• Specific Relief Act 1963 — recovery of possession"
            ),
            _section(" Available Remedies",
                "1. **Rent Controller / Rent Court** — primary forum for tenancy disputes\n"
                "2. **Civil Court** — money suit for deposit recovery\n"
                "3. **Consumer Forum** — if a builder/developer is involved\n"
                "4. **Police complaint** — if landlord forcefully evicts (illegal eviction = criminal trespass)"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Serve legal notice on landlord via advocate demanding deposit return within 15 days",
                    "Preserve rent receipts, lease agreement, bank transfer records, move-out photos",
                    "If landlord refuses, file suit in Rent Court / Civil Court (Small Causes Court in metro cities)",
                    "If forced eviction — call police immediately; illegal eviction is cognizable",
                    "Check your state's Rent Control Act — some states cap deposit amounts"
                ])
            ),
        ]) + DISCLAIMER
    },

    "property_dispute": {
        "triggers": ["encroach","boundary","title","ownership","partition","inherit","succession","will","deed","registry"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Property ownership disputes involve title verification, chain of documents, and "
                "registration records. Partition suits among co-owners/heirs are filed in Civil Court. "
                "Adverse possession (12 years continuous occupation) can be claimed under Limitation Act."
            ),
            _section(" Relevant Laws",
                "• Transfer of Property Act 1882\n"
                "• Registration Act 1908 — compulsory registration of sale deeds\n"
                "• Indian Succession Act 1925\n"
                "• Hindu Succession Act 1956\n"
                "• Limitation Act 1963 (12-year rule for adverse possession)\n"
                "• Specific Relief Act 1963"
            ),
            _section(" Available Remedies",
                "1. **Civil Court** — title suit, partition suit, injunction\n"
                "2. **Revenue Court** — mutation, land records correction\n"
                "3. **Sub-Registrar Office** — document-based disputes\n"
                "4. **Lok Adalat / Mediation** — faster resolution for family property"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Gather all documents: sale deed, gift deed, will, property tax receipts, mutation records",
                    "Get property record (7/12 extract, Jamabandi) from revenue office",
                    "Obtain title search report from advocate covering last 30 years",
                    "File for interim injunction if someone is trying to alienate the property",
                    "Do NOT make alterations to disputed property — it weakens your position"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fallback": lambda e: "\n\n".join([
        _section(" Property Law Overview",
            "Property disputes in India are governed by a combination of central acts (Transfer of Property Act, "
            "Registration Act) and state-level laws (Rent Control Acts, State Revenue Codes)."
        ),
        _section(" Key Acts", _acts(LEGAL_DOMAINS_REF["property"]["acts"])),
        _section(" Action", "Describe your specific situation for targeted guidance."),
    ]) + DISCLAIMER,
}


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN: CRIMINAL
# ═══════════════════════════════════════════════════════════════════════════════

CRIMINAL = {
    "arrest_bail": {
        "triggers": ["arrest","bail","custody","detained","fir","police","remand","lockup"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Under **Article 22 of the Constitution**, every arrested person has the right to:\n"
                "• Be informed of grounds of arrest\n"
                "• Consult and be defended by a lawyer\n"
                "• Be produced before Magistrate within 24 hours\n\n"
                "Bail rights depend on whether the offence is **bailable** (right to bail — Section 436 CrPC) "
                "or **non-bailable** (discretionary — Section 437/439 CrPC)."
            ),
            _section(" Relevant Laws",
                "• CrPC Sections 41, 41A, 46 — arrest procedures\n"
                "• CrPC Sections 436, 437, 439 — bail provisions\n"
                "• CrPC Section 167 — remand and judicial custody\n"
                "• Article 22, Constitution of India — fundamental rights on arrest\n"
                "• Arnesh Kumar Guidelines (SC 2014) — police must justify arrest"
            ),
            _section(" Available Remedies",
                "1. **Bail application** — Sessions Court or High Court under Section 439\n"
                "2. **Habeas Corpus** — writ petition in High Court if detention is illegal\n"
                "3. **Anticipatory bail** — Section 438 CrPC, if arrest is apprehended\n"
                "4. **Complaint to Magistrate** — against illegal arrest under Section 156(3)"
            ),
            _section(" IMMEDIATE STEPS",
                _steps([
                    "Contact a lawyer IMMEDIATELY — do not make statements to police without lawyer present",
                    "Police must produce the arrested person before Magistrate within 24 hours — enforce this",
                    "Demand to know the specific FIR sections charged",
                    "File bail application in Sessions Court for non-bailable offences",
                    "If bail denied, move High Court under Section 439 CrPC",
                    "If detention is illegal — file Habeas Corpus in High Court immediately"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fir_complaint": {
        "triggers": ["fir","complaint","file case","police station","report","victim","cheated","fraud","theft","robbery"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Police are **obligated** to register FIR for cognizable offences (Section 154 CrPC). "
                "Refusal to register FIR is illegal and actionable. For non-cognizable offences, "
                "a complaint to Magistrate under Section 190 CrPC is the route."
            ),
            _section(" Relevant Laws",
                "• CrPC Section 154 — FIR registration (cognizable offences)\n"
                "• CrPC Section 155 — non-cognizable offences\n"
                "• CrPC Section 156(3) — Magistrate directing police to investigate\n"
                "• CrPC Section 190 — Magistrate taking cognizance\n"
                "• Lalita Kumari v. Govt of UP (SC 2013) — mandatory FIR registration"
            ),
            _section(" If Police Refuse to Register FIR",
                "1. Approach **Superintendent of Police (SP)** — written complaint\n"
                "2. File complaint before **Judicial Magistrate** under Section 156(3)\n"
                "3. File **online FIR** via state police portal (available in most states)\n"
                "4. Approach **State Human Rights Commission** if police inaction continues"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Write your complaint clearly — who, what, when, where, how — specific facts",
                    "Go to the police station in whose jurisdiction the offence occurred",
                    "Demand a copy of FIR — you are legally entitled to a free copy",
                    "If refused, send complaint by registered post to SP/SSP",
                    "Preserve all evidence: messages, emails, call recordings, witnesses"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fallback": lambda e: "\n\n".join([
        _section(" Criminal Law Overview",
            "Indian criminal law is governed by IPC (offences), CrPC (procedure), and Indian Evidence Act. "
            "Criminal matters require immediate legal representation — delays can be costly."
        ),
        _section(" Key Acts", _acts(LEGAL_DOMAINS_REF["criminal"]["acts"])),
        _section(" Critical Note",
            "In criminal matters — especially arrest, bail, or FIR — consult a criminal lawyer immediately. "
            "Time-sensitive rights can be waived if not exercised promptly."
        ),
    ]) + DISCLAIMER,
}


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN: FAMILY
# ═══════════════════════════════════════════════════════════════════════════════

FAMILY = {
    "divorce": {
        "triggers": ["divorc","separat","matrimoni","mutual consent","judicial separation","annul"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Divorce in India is religion-specific:\n"
                "• **Hindus / Sikhs / Buddhists / Jains** — Hindu Marriage Act 1955\n"
                "• **Muslims** — Muslim Personal Law / Dissolution of Muslim Marriages Act\n"
                "• **Christians** — Indian Divorce Act 1869\n"
                "• **All religions** — Special Marriage Act 1954 (civil marriage)\n\n"
                "Two types: **Mutual Consent** (Section 13B HMA — 6 months, faster) "
                "and **Contested** (Section 13 HMA — grounds required, longer)."
            ),
            _section(" Grounds for Divorce (HMA)",
                "• Adultery\n• Cruelty (physical or mental)\n• Desertion (2+ years)\n"
                "• Conversion to another religion\n• Incurable mental disorder\n"
                "• Leprosy / venereal disease\n• Renunciation of world\n• Presumed death (7 years)"
            ),
            _section(" Process",
                "**Mutual Consent:** Joint petition → 6-month cooling period (can be waived by HC) "
                "→ second motion → decree. Approx 6–18 months.\n\n"
                "**Contested:** Petition → notice to spouse → trial → decree. Approx 2–5 years."
            ),
            _section(" Immediate Steps",
                _steps([
                    "Determine which personal law applies to your marriage",
                    "Identify grounds — gather evidence (for contested divorce)",
                    "File in Family Court of jurisdiction where parties last resided together",
                    "Simultaneously address alimony, child custody, property division",
                    "Consider mediation — Family Courts mandate mediation before trial"
                ])
            ),
        ]) + DISCLAIMER
    },

    "domestic_violence": {
        "triggers": ["domestic violence","dv act","cruelty","abuse","beaten","threatened","husband","wife","protection order"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "The **Protection of Women from Domestic Violence Act 2005** provides civil remedies. "
                "**Section 498A IPC** provides criminal remedy for cruelty by husband/relatives. "
                "Both can be used simultaneously."
            ),
            _section(" Relevant Laws",
                "• DV Act 2005 — Protection orders, Residence orders, Monetary relief, Custody orders\n"
                "• IPC Section 498A — Cruelty (cognizable, non-bailable)\n"
                "• IPC Section 304B — Dowry death\n"
                "• Dowry Prohibition Act 1961"
            ),
            _section(" Available Remedies",
                "1. **Protection Order** — restrains abuser from contact\n"
                "2. **Residence Order** — right to live in matrimonial home\n"
                "3. **Monetary Relief** — compensation for losses\n"
                "4. **Custody Order** — temporary custody of children\n"
                "5. **FIR under 498A** — criminal prosecution of husband and in-laws"
            ),
            _section(" IMMEDIATE STEPS",
                _steps([
                    "If in immediate danger — call 100 (police) or 181 (women's helpline)",
                    "Go to nearest police station or file complaint with Magistrate under DV Act",
                    "Contact a Protection Officer (available in every district)",
                    "Document injuries — photographs, medical reports",
                    "Reach out to NGOs: iCall, Shakti Shalini, Snehi for immediate support",
                    "Apply for emergency protection order — can be obtained same-day"
                ])
            ),
        ]) + DISCLAIMER
    },

    "custody_maintenance": {
        "triggers": ["custody","child","maintenance","alimony","support","guardian","visitation","access"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Child custody courts apply the **'best interests of the child'** standard — not automatic preference "
                "for either parent. Maintenance for wife/children is available under multiple statutes."
            ),
            _section(" Relevant Laws",
                "• Guardian and Wards Act 1890 — custody framework\n"
                "• HMA Section 26 — custody during/after divorce\n"
                "• CrPC Section 125 — maintenance (applies to all religions)\n"
                "• DV Act Section 20 — monetary relief\n"
                "• Hindu Adoption and Maintenance Act 1956"
            ),
            _section(" Maintenance Entitlement",
                "CrPC Section 125 maintenance is available to:\n"
                "• Wife (even during marriage if husband deserts/neglects)\n"
                "• Minor children (legitimate and illegitimate)\n"
                "• Parents unable to maintain themselves\n\n"
                "Courts consider both parties' income, assets, lifestyle, and child's needs."
            ),
            _section(" Immediate Steps",
                _steps([
                    "File for interim maintenance — can be granted within weeks",
                    "File for interim custody if child is at risk",
                    "Apply in Family Court of jurisdiction where child ordinarily resides",
                    "Compile financial documents of both parties for maintenance calculation",
                    "If child is taken away without consent — file for custody and Habeas Corpus"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fallback": lambda e: "\n\n".join([
        _section(" Family Law Overview",
            "Family law in India is primarily religion-specific. Key areas: marriage, divorce, "
            "maintenance, custody, adoption, succession. Family Courts handle most matrimonial disputes."
        ),
        _section(" Key Acts", _acts(LEGAL_DOMAINS_REF["family"]["acts"])),
        _section(" Action",
            "Specify your situation — divorce, domestic violence, custody, or maintenance — for detailed guidance."
        ),
    ]) + DISCLAIMER,
}


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN: CONSUMER
# ═══════════════════════════════════════════════════════════════════════════════

CONSUMER = {
    "refund_defective": {
        "triggers": ["refund","defective","product","deficiency","service","warranty","guarantee","replace","repair"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "The **Consumer Protection Act 2019** protects consumers against defective goods, "
                "deficiency in services, unfair trade practices, and misleading advertisements. "
                "Consumer Forums operate at District, State, and National levels."
            ),
            _section(" Jurisdiction by Claim Amount",
                "• **District Consumer Disputes Redressal Commission (DCDRC)** — up to ₹50 lakh\n"
                "• **State Commission** — ₹50 lakh to ₹2 crore\n"
                "• **National Commission (NCDRC)** — above ₹2 crore\n\n"
                f"{'Detected amount context: ' + str(e['entities']['money']) if e['entities']['money'] else ''}"
            ),
            _section(" Process",
                "1. Send legal notice to company — 30 days to respond\n"
                "2. File complaint at appropriate Consumer Commission (no court fees up to ₹5 lakh)\n"
                "3. Online filing available at **edaakhil.nic.in**\n"
                "4. Limitation: 2 years from date of cause of action"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Preserve all evidence: bills, warranty cards, order confirmations, screenshots",
                    "File complaint with company's grievance portal (mandatory first step for e-commerce)",
                    "Send legal notice by registered post — document the complaint",
                    "File on edaakhil.nic.in — simple online process, no lawyer required for small claims",
                    "Claim: refund + compensation + cost of litigation"
                ])
            ),
        ]) + DISCLAIMER
    },

    "online_fraud": {
        "triggers": ["online fraud","scam","cheated","phishing","cyber","upi","bank fraud","otp","internet"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Online fraud is covered under **IT Act 2000** (Sections 65, 66, 66C, 66D) "
                "and **IPC** (Sections 415, 420 — cheating). "
                "Banks have RBI-mandated liability framework for unauthorized transactions."
            ),
            _section(" Relevant Laws",
                "• IT Act 2000 — Section 66D (cheating by personation using computer)\n"
                "• IPC Section 420 — cheating and dishonestly inducing delivery of property\n"
                "• RBI Circular on Customer Liability — limits liability for unauthorized transactions\n"
                "• Consumer Protection Act 2019 — for deficiency by banks/payment apps"
            ),
            _section(" Available Remedies",
                "1. **Cyber Crime Portal** — cybercrime.gov.in (file online)\n"
                "2. **National Cyber Crime Helpline** — 1930\n"
                "3. **Bank complaint** — within 3 days for zero liability (RBI rules)\n"
                "4. **FIR at Cyber Cell** — for significant fraud\n"
                "5. **Consumer Forum** — against bank if they fail to act"
            ),
            _section(" IMMEDIATE STEPS",
                _steps([
                    "Call 1930 (National Cyber Crime Helpline) — IMMEDIATELY report the fraud",
                    "Report on cybercrime.gov.in — preserves timestamp",
                    "Contact your bank within 3 days — demand freeze/chargeback",
                    "File FIR at nearest Cyber Cell with all transaction details",
                    "Preserve: screenshots, transaction IDs, chat logs, bank statements"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fallback": lambda e: "\n\n".join([
        _section(" Consumer Law Overview",
            "Consumer Protection Act 2019 provides strong remedies for defective goods, service deficiency, "
            "unfair trade practices. Three-tier forum system handles claims efficiently."
        ),
        _section(" Key Acts", _acts(LEGAL_DOMAINS_REF["consumer"]["acts"])),
        _section(" Action",
            "Describe the product/service issue, seller, and amount involved for specific guidance."
        ),
    ]) + DISCLAIMER,
}


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN: CORPORATE
# ═══════════════════════════════════════════════════════════════════════════════

CORPORATE = {
    "contract_dispute": {
        "triggers": ["contract","agreement","breach","nda","mou","enforce","clause","penalty","default"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "A contract is enforceable if it has: offer, acceptance, consideration, capacity, "
                "and lawful object (Section 10, Indian Contract Act 1872). "
                "Breach entitles the aggrieved party to damages and/or specific performance."
            ),
            _section(" Relevant Laws",
                "• Indian Contract Act 1872 — formation, breach, remedies\n"
                "• Specific Relief Act 1963 — specific performance, injunction\n"
                "• Arbitration & Conciliation Act 1996 — if arbitration clause exists\n"
                "• Limitation Act 1963 — 3 years for contract suits"
            ),
            _section(" Available Remedies",
                "1. **Arbitration** — if agreement has arbitration clause (faster, confidential)\n"
                "2. **Civil Court** — suit for damages / specific performance\n"
                "3. **Injunction** — emergency court order to stop breach\n"
                "4. **Mediation** — voluntary, faster than court"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Review the contract carefully — identify specific breached clauses",
                    "Send a formal legal notice specifying the breach and demanding remedy",
                    "Check if arbitration clause exists — invoke arbitration if so",
                    "Preserve all communications, invoices, deliverables as evidence",
                    "Do not continue performance if the other party has repudiated — mitigate losses"
                ])
            ),
        ]) + DISCLAIMER
    },

    "ip_trademark": {
        "triggers": ["patent","trademark","copyright","ip","intellectual property","infring","plagiar","brand","logo"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Intellectual property rights in India: **Patents** (20 years — Patents Act 1970), "
                "**Trademarks** (10 years renewable — Trade Marks Act 1999), "
                "**Copyright** (lifetime + 60 years — Copyright Act 1957)."
            ),
            _section(" Relevant Laws",
                "• Patents Act 1970 (amended 2005)\n"
                "• Trade Marks Act 1999\n"
                "• Copyright Act 1957\n"
                "• Designs Act 2000\n"
                "• Geographical Indications Act 1999"
            ),
            _section(" Infringement Remedies",
                "1. **Civil suit** — injunction + damages in District/High Court\n"
                "2. **Criminal complaint** — Section 63 Copyright Act, Section 103 TM Act\n"
                "3. **Customs recordal** — prevent import of infringing goods\n"
                "4. **Online takedown** — DMCA/platform-specific notices"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Document the infringement — screenshots, purchase records, dates",
                    "File for interim injunction — can stop infringer immediately",
                    "Send cease and desist notice via lawyer",
                    "Register your IP if not done — registration strengthens enforcement",
                    "File complaint with Trademark Registry / Copyright Office as applicable"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fallback": lambda e: "\n\n".join([
        _section(" Corporate / Business Law Overview",
            "Indian corporate law spans company formation, contracts, IP, insolvency, and compliance. "
            "Key regulators: MCA (companies), SEBI (securities), RBI (banking), CGPDTM (IP)."
        ),
        _section(" Key Acts", _acts(LEGAL_DOMAINS_REF["corporate"]["acts"])),
        _section(" Action", "Describe the specific business/legal issue for targeted advice."),
    ]) + DISCLAIMER,
}


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN: CIVIL
# ═══════════════════════════════════════════════════════════════════════════════

CIVIL = {
    "money_recovery": {
        "triggers": ["loan","money","recover","debt","borrow","lend","promissory","cheque bounce","dishonour"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Money recovery suits are filed in Civil Court. "
                "**Cheque bounce** (Section 138 NI Act) is both civil and criminal. "
                "Loan recovery through SARFAESI Act applies for bank loans with security."
            ),
            _section(" Relevant Laws",
                "• Negotiable Instruments Act 1881 — Section 138 (cheque bounce)\n"
                "• CPC Order 37 — summary suit for recovery (faster)\n"
                "• Limitation Act 1963 — 3 years for money recovery\n"
                "• SARFAESI Act 2002 — bank/NBFC loan recovery"
            ),
            _section(" Cheque Bounce Process",
                "1. Cheque returned → bank memo\n"
                "2. Send legal demand notice within **30 days** of dishonour\n"
                "3. If unpaid within 15 days → file complaint under Section 138 NI Act\n"
                "4. Time limit: **30 days** from expiry of 15-day notice period"
            ),
            _section(" Immediate Steps",
                _steps([
                    "For cheque bounce: send demand notice WITHIN 30 DAYS of dishonour — limitation is strict",
                    "Collect: original cheque, bank return memo, all loan documentation",
                    "File Section 138 complaint in Magistrate court of drawee bank's jurisdiction",
                    "Simultaneously file civil suit for money recovery to claim interest",
                    "Consider Order 37 CPC (summary suit) — faster than regular suit"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fallback": lambda e: "\n\n".join([
        _section(" Civil Law Overview",
            "Civil disputes cover contracts, torts, property, money recovery. "
            "Governed by CPC, Indian Contract Act, Specific Relief Act. "
            "Limitation periods are strict — act promptly."
        ),
        _section(" Key Acts", _acts(LEGAL_DOMAINS_REF["civil"]["acts"])),
        _section(" Action", "Describe the nature of your civil dispute for specific guidance."),
    ]) + DISCLAIMER,
}


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN: CONSTITUTIONAL
# ═══════════════════════════════════════════════════════════════════════════════

CONSTITUTIONAL = {
    "writ_fundamental_rights": {
        "triggers": ["writ","fundamental rights","article","habeas corpus","mandamus","certiorari","pil","petition","violation"],
        "response": lambda e: "\n\n".join([
            _section(" Legal Position",
                "Fundamental Rights (Part III, Constitution) are enforceable against the State. "
                "**Article 32** (Supreme Court) and **Article 226** (High Courts) provide writ jurisdiction "
                "for enforcement. No limitation period for fundamental rights violations."
            ),
            _section(" Five Writs",
                "• **Habeas Corpus** — produce detained person; test legality of detention\n"
                "• **Mandamus** — compel public authority to perform legal duty\n"
                "• **Certiorari** — quash inferior court/tribunal order\n"
                "• **Prohibition** — prevent inferior court from exceeding jurisdiction\n"
                "• **Quo Warranto** — question authority of person holding public office"
            ),
            _section(" Filing Options",
                "1. **High Court (Article 226)** — broader jurisdiction, covers non-State actors too\n"
                "2. **Supreme Court (Article 32)** — only for fundamental rights violations\n"
                "3. **PIL** — any citizen can file for public interest\n"
                "4. **Human Rights Commission** — NHRC / SHRC for rights violations"
            ),
            _section(" Immediate Steps",
                _steps([
                    "Identify the specific fundamental right violated (Article 14, 19, 21, 22 etc.)",
                    "Determine the state/public authority responsible",
                    "File writ petition in respective High Court (faster than Supreme Court)",
                    "For illegal detention — file Habeas Corpus immediately, no delay",
                    "Compile all orders, notices, communications from the authority"
                ])
            ),
        ]) + DISCLAIMER
    },

    "fallback": lambda e: "\n\n".join([
        _section(" Constitutional Law Overview",
            "Constitutional remedies are available against State action violating fundamental rights. "
            "PIL (Public Interest Litigation) allows courts to act on matters of public importance."
        ),
        _section(" Key Provisions", _acts(LEGAL_DOMAINS_REF["constitutional"]["acts"])),
        _section(" Action", "Describe the government action or rights violation for specific guidance."),
    ]) + DISCLAIMER,
}


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN REFERENCE (used by knowledge base itself)
# ═══════════════════════════════════════════════════════════════════════════════

LEGAL_DOMAINS_REF = {
    "criminal":      {"acts": ["IPC (Indian Penal Code)", "CrPC", "Indian Evidence Act", "POCSO Act"]},
    "civil":         {"acts": ["CPC (Code of Civil Procedure)", "Limitation Act", "Specific Relief Act", "Indian Contract Act"]},
    "family":        {"acts": ["Hindu Marriage Act 1955", "DV Act 2005", "Dowry Prohibition Act", "Guardian and Wards Act", "Special Marriage Act 1954"]},
    "property":      {"acts": ["Transfer of Property Act 1882", "Registration Act 1908", "Rent Control Act", "Indian Succession Act 1925"]},
    "employment":    {"acts": ["Industrial Disputes Act 1947", "Payment of Gratuity Act 1972", "Shops & Establishments Act", "POSH Act 2013", "EPF Act 1952"]},
    "consumer":      {"acts": ["Consumer Protection Act 2019", "IT Act 2000"]},
    "corporate":     {"acts": ["Companies Act 2013", "Indian Contract Act 1872", "Patents Act 1970", "Trade Marks Act 1999", "IBC 2016"]},
    "constitutional":{"acts": ["Constitution of India — Articles 14, 19, 21, 22, 32, 226"]},
    "general":       {"acts": ["Depends on domain — please describe your legal issue"]},
}


# ═══════════════════════════════════════════════════════════════════════════════
# MASTER DISPATCH
# ═══════════════════════════════════════════════════════════════════════════════

DOMAIN_MAP = {
    "employment":    EMPLOYMENT,
    "property":      PROPERTY,
    "criminal":      CRIMINAL,
    "family":        FAMILY,
    "consumer":      CONSUMER,
    "corporate":     CORPORATE,
    "civil":         CIVIL,
    "constitutional":CONSTITUTIONAL,
}


def get_response(analysis: dict) -> str:
    """
    Match NLP analysis to best intent, return structured legal response.
    Uses stem-aware trigger matching across all intents in the detected domain.
    """
    from nltk.stem import PorterStemmer
    from nltk.tokenize import RegexpTokenizer
    stemmer_   = PorterStemmer()
    tokenizer_ = RegexpTokenizer(r"[a-zA-Z]{2,}")

    domain     = analysis["domain"]
    query      = analysis["query"].lower()
    tokens     = tokenizer_.tokenize(query)
    token_stems = set(stemmer_.stem(t) for t in tokens)

    domain_kb = DOMAIN_MAP.get(domain)

    if domain_kb is None:
        # General fallback
        return (
            "** Legal Query Received**\n\n"
            "Your query doesn't clearly match a specific legal domain. "
            "Please provide more details about:\n"
            "• What happened (facts)\n• Who is the other party\n"
            "• What remedy you are seeking\n\n"
            "Common legal issues: employment, property, criminal, family, consumer, corporate, constitutional."
            + DISCLAIMER
        )

    # Score each intent by trigger matches
    best_intent = None
    best_score  = 0

    for intent_name, intent_data in domain_kb.items():
        if intent_name == "fallback":
            continue
        triggers     = intent_data.get("triggers", [])
        trig_stems   = [stemmer_.stem(t.split()[0]) for t in triggers]
        direct_hits  = sum(1 for t in triggers if t in query)
        stem_hits    = sum(1 for s in trig_stems if s in token_stems)
        score        = direct_hits * 2 + stem_hits
        if score > best_score:
            best_score  = score
            best_intent = intent_name

    # Use matched intent or fallback
    if best_intent and best_score > 0:
        return domain_kb[best_intent]["response"](analysis)
    else:
        return domain_kb["fallback"](analysis)