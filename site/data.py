# -*- coding: utf-8 -*-
"""Content model for the SKOT Communications site."""

SITE = {
    "name": "SKOT Communications",
    "tagline": "Find your voice. Speak to your people.",
    "email": "info@skotcomms.com",
    "phone": "+234 902 000 0677",
    "phone_href": "+2349020000677",
    "address": ["4th Floor, NIJ House", "20 Adeyemo Alakija", "Victoria Island, Lagos"],
    "linkedin": "https://www.linkedin.com/company/skot-communications/",
    "instagram": "https://www.instagram.com/skot.comms/",
}

# ── Navigation ──────────────────────────────────────────────────────────────
NAV = [
    {"label": "About", "href": "about.html"},
    {"label": "Expertise", "href": "expertise.html", "key": "expertise"},
    {"label": "Case studies", "href": "case-studies.html"},
    {"label": "Insights", "href": "insights.html"},
    {"label": "Programmes", "href": "programmes.html", "key": "programmes"},
]

# ── Expertise ───────────────────────────────────────────────────────────────
EXPERTISE = [
    {
        "slug": "corporate-brand",
        "cases": ['arla-foods', 'tamrose'],  # related work shown on this page
        "num": "01",
        "title": "Corporate & Brand Communications",
        "title_lines": ('Corporate & Brand', 'Communications'),  # hero h1, always set as these two lines
        "short": "Corporate & Brand",
        "lede": "Reputations are built through what organisations say, how they act, and how consistently they show up. We help businesses shape clear positioning, compelling narratives, and credible stakeholder communications that build trust, strengthen brands, and support long-term growth.",
        "body": "We combine clear positioning, compelling narratives, and corporate, brand, investor, consumer, and internal communications to build trust and drive long-term growth.",  # home What we do panel
        "image": "assets/img/exp-corporate.jpg",
        "home_image": "assets/img/home-xp-corporate.jpg",
        "home_alt": "A team laughs together around a sunlit meeting table",
        "tab_image": "assets/img/home-tab-corporate.jpg",  # home What we do tab and the expertise page banner
        "tab_alt": "Painted illustration of a person speaking through a red megaphone to a colourful crowd, with hearts rising between them",
        "tab_focus": "50% 55%",
        "focus": "50% 30%",
        "alt": "An executive leads a team meeting around a boardroom table in a Lagos office",
        "caps_title": ("How we help organisations", "build trust, influence and reputation"),
        "capabilities": [
            ("Strategic Communications", "Communication strategies, messaging frameworks and stakeholder engagement plans designed to support business priorities, navigate complexity and strengthen organisational reputation."),
            ("Investor Relations", "Investor communications that translate performance into confidence through clear equity stories, credible disclosures and meaningful stakeholder engagement."),
            ("Consumer Campaigns", "Insight-led campaigns that drive awareness, strengthen brand affinity and influence audience behaviour across key moments of decision-making."),
            ("Social Impact", "Purpose and sustainability communications that connect ambition with measurable action, helping organisations build credibility where it matters most."),
            ("Corporate Events & Product Launches", "Strategic launch and event programmes that generate visibility, shape perception and create lasting value beyond the moment itself."),
            ("Internal Communications", "Employee and leadership communications that align teams, support change and strengthen organisational culture."),
        ],
    },
    {
        "slug": "public-affairs",
        "cases": ['aliwa', 'agusto'],  # related work shown on this page
        "num": "02",
        "title": "Public Affairs & Advocacy",
        "title_lines": ('Public Affairs &', 'Advocacy'),  # hero h1, always set as these two lines
        "short": "Public Affairs",
        "lede": "Policy, regulation and public opinion can shape an organisation's ability to operate and grow. We help organisations engage stakeholders, navigate complex environments and build the credibility needed to influence conversations that matter.",
        "body": "We help organisations navigate policy, build credibility, and influence key decisions through stakeholder intelligence, government relations, policy engagement, and strategic communications.",  # home What we do panel
        "image": "assets/img/exp-public.jpg",
        "home_image": "assets/img/home-xp-public.jpg",
        "home_alt": "A speaker addresses colleagues in a boardroom",
        "tab_image": "assets/img/home-tab-public.jpg",  # home What we do tab and the expertise page banner
        "tab_alt": "Illustration of a speaker at a lectern addressing a crowd, with arrows pointing forward",
        "tab_focus": "40% 14%",
        "tab_note": "right",  # the speaker sits top-left, so the note sits right
        "focus": "50% 35%",
        "alt": "Stakeholders in discussion at a business meeting in Kaduna",
        "caps_title": ("How we help organisations", "build influence and navigate complexity"),
        "capabilities": [
            ("Government Relations", "Strategic engagement with government institutions to build credibility, strengthen relationships and navigate policy environments that shape business outcomes."),
            ("Stakeholder Mapping & Engagement", "Identifying key stakeholders, understanding their priorities and developing engagement strategies that build trust, alignment and influence."),
            ("Policy & Regulatory Monitoring", "Providing insight into emerging policy and regulatory developments, helping organisations anticipate change and respond with confidence."),
            ("Policy Communications", "Translating complex policy issues into clear, compelling narratives that inform stakeholders, shape understanding and support decision-making."),
        ],
    },
    {
        "slug": "digital-creative",
        "cases": ['gitex-nigeria', 'tamrose'],  # related work shown on this page
        "num": "03",
        "title": "Digital & Creative Strategy",
        "title_lines": ('Digital & Creative', 'Strategy'),  # hero h1, always set as these two lines
        "short": "Digital & Creative",
        "lede": "Digital channels should do more than generate visibility. We help organisations build relevance, strengthen reputation and create meaningful engagement through insight-led digital and creative strategies aligned with business objectives.",
        "body": "We connect insight-led strategy, creativity, content, and digital channels to build relevance, strengthen reputation, and move audiences to action.",  # home What we do panel
        "image": "assets/img/exp-digital.jpg",
        "home_image": "assets/img/home-xp-digital.jpg",
        "home_alt": "A creative team maps ideas on sticky notes",
        "tab_image": "assets/img/home-tab-digital.jpg",  # home What we do tab and the expertise page banner
        "tab_alt": "Illustration of hands reaching in from above and below with phones, tablets, laptops and a USB stick",
        "tab_focus": "50% 50%",
        "focus": "50% 20%",
        "alt": "Three colleagues gathered around a laptop in a Lagos office",
        "caps_title": ("How we help organisations", "build meaningful digital influence"),
        "capabilities": [
            ("Digital Strategy", "Data-driven digital strategies that align channels, content and audience engagement with measurable business and communications objectives."),
            ("Digital Marketing", "Integrated paid, owned and earned media programmes designed to increase visibility, drive engagement and deliver measurable outcomes."),
            ("Social Media Management", "Strategic social media programmes that build credibility, strengthen audience relationships and maintain a consistent brand voice across platforms."),
            ("Creative Design", "Purposeful visual identities and creative assets that bring brand narratives to life across digital and physical touchpoints."),
            ("Influencer Management", "Identifying, engaging and managing credible voices that align with brand values, resonate with target audiences and deliver authentic advocacy."),
            ("Brand Strategy & Identity", "Developing positioning, messaging and identity systems that differentiate brands, strengthen recognition and support long-term growth."),
        ],
    },
    {
        "slug": "crisis-reputation",
        "cases": ['tamrose', 'agusto'],  # related work shown on this page
        "num": "04",
        "title": "Crisis & Reputation Management",
        "title_lines": ('Crisis & Reputation', 'Management'),  # hero h1, always set as these two lines
        "short": "Crisis & Reputation",
        "lede": "Reputations are built over time and tested in moments of uncertainty. We help organisations anticipate risks, respond with confidence and protect stakeholder trust when it matters most.",
        "body": "With strategic counsel, issues management, and crisis preparedness, we equip organisations to anticipate risk, navigate complexity, and protect trust.",  # home What we do panel
        "image": "assets/img/exp-crisis.jpg",
        "home_image": "assets/img/home-xp-crisis.jpg",
        "home_alt": "Colleagues in a focused discussion over documents",
        "tab_image": "assets/img/home-tab-crisis.jpg",  # home What we do tab and the expertise page banner
        "tab_alt": "A Crisis Communications Plan sketched on yellow paper beside a chart and two profiles",
        "tab_focus": "50% 70%",
        "tab_note": "right",  # the image's heading sits top-left, so the note sits right
        "focus": "50% 30%",
        "alt": "An executive takes the microphone to address a room of professionals",
        "caps_title": ("How we help organisations", "protect and strengthen reputation"),
        "capabilities": [
            ("Crisis Communications Strategy", "Developing crisis response frameworks, messaging protocols and decision-making processes that enable organisations to respond quickly, consistently and with confidence."),
            ("Issues Management", "Identifying and addressing emerging risks before they escalate, helping organisations protect trust, credibility and stakeholder confidence."),
            ("Reputation Management", "Shaping, strengthening and safeguarding organisational reputation through proactive stakeholder engagement, strategic communications and ongoing counsel."),
            ("Training & Simulations", "Preparing leaders and teams for high-pressure situations through media training, crisis simulations and scenario-based response exercises."),
        ],
    },
]

# ── Method ──────────────────────────────────────────────────────────────────
# (icon key, title, body) — the icon key selects a glyph from METHOD_ICONS in build.py
# The case the home "Selected work" index opens on.
HOME_LEAD = "arla-foods"

METHOD = [
    ("listen", "Listen", "We start with your organisation, your stakeholders and your environment, before we recommend anything."),
    ("speak-up", "Speak up", "Clear, candid advice on what to say, to whom and when, even when it isn't the easy answer."),
    ("amplify", "Amplify", "We deliver across media, digital, events and government channels, so the message lands where it counts."),
]

# ── Home hero reel ──────────────────────────────────────────────────────────
# Short silent films played in turn behind the home hero. Each slug expects
# assets/video/hero-<slug>.mp4 (+ .webm) and the poster assets/img/hero-<slug>.jpg;
# see assets/video/README.md for how to cut them.
# "headline" is the hero headline shown while that film plays: always two lines, split by <br>.
# The first is the page's <h1>, and each also names its film's dot.
HERO_REELS = [   # SKOT's own voice films, in story order: find it, define it, amplify it
    {"slug": "find", "headline": "Find your voice.<br>Speak to your people."},
    {"slug": "define", "headline": "Let us define<br>your voice."},
    {"slug": "amplify", "headline": "This is our voice.<br>Let’s find yours."},
]

# ── Clients ─────────────────────────────────────────────────────────────────
# (name, logo slug in assets/img/clients/). Order follows SKOT's client slide, then
# the case-study clients that are not on it. A client whose slug matches a case study
# links to it from the home rail.
CLIENTS = [
    ("ARM", "arm"), ("Visa", "visa"), ("Netflix", "netflix"), ("Sunbeth Global Concepts", "sunbeth"),
    ("FBN Holdings", "fbn-holdings"), ("Gates Foundation", "gates-foundation"), ("Norfund", "norfund"),
    ("Canon", "canon"), ("Aradel Holdings", "aradel"), ("Agusto & Co.", "agusto"),
    ("Standard Chartered", "standard-chartered"), ("Arla Foods", "arla-foods"), ("GITEX Nigeria", "gitex-nigeria"),
    ("Presco PLC", "presco"), ("P&G", "pg"), ("Dow", "dow"), ("Genesis Energy", "genesis-energy"),
    ("Nigerian Exchange Group", "ngx"), ("GE Vernova", "ge-vernova"), ("NNPC", "nnpc"),
    ("Nigeria Sovereign Investment Authority", "nsia"), ("Bolt", "bolt"), ("FBNQuest", "fbnquest"),
    ("GE HealthCare", "ge-healthcare"), ("Family Homes Funds Limited", "family-homes"), ("IHS", "ihs"),
    ("Informa Markets", "informa-markets"), ("FMN", "fmn"), ("Hogan Lovells", "hogan-lovells"),
    ("GB Foods Africa", "gb-foods"), ("Tamrose Limited", "tamrose"),
    ("Africa Leadership Initiative West Africa", "aliwa"), ("E1 Series", "e1-lagos"),
]

# ── Case studies ────────────────────────────────────────────────────────────
# Copy drawn from the client-supplied case study document. Metrics are as
# supplied; the document's internal evidence checklist is deliberately excluded.
# Only the cases listed here show their figures anywhere on the site: their full details are in.
# The others keep their figures below, unpublished, until they are confirmed.
METRICS_SHOWN = {"gitex-nigeria"}

CASES = [
    {
        "slug": "gitex-nigeria",
        "client": "GITEX Nigeria",
        "discipline": "Digital Communications",
        "sector": "Technology",
        "title": "Building digital momentum, driving participation and amplifying Africa's technology platform",
        "summary": "An integrated social and paid media campaign across Abuja and Lagos that drove registrations, sustained momentum through live coverage and carried GITEX Nigeria to wider audiences.",
        "image": "assets/img/case-gitex.jpg",
        "alt": "A technology conference audience watching a keynote presentation",
        "metrics": [("4.34M", "Reach"), ("21.87M", "Impressions"), ("790.6K", "Clicks"), ("3.62%", "Click-through rate")],
        "challenge": [
            "GITEX Nigeria is a major technology and innovation platform connecting governments, start-ups, investors, technology companies and innovators to shape the future of Africa's digital economy. Following its inaugural edition in 2025, the 2026 programme expanded across Abuja and Lagos, bringing together government leaders, technology companies, investors, start-ups and innovators across multiple programmes.",
            "The scale of the programme created a complex communications challenge: sustain visibility across a two-month pre-event window, communicate the distinct value of each programme, drive ticket sales and registrations, and maintain momentum through live event coverage. SKOT Communications was engaged to lead the digital campaign across organic social and paid media.",
        ],
        "approach": [
            "SKOT developed an integrated digital campaign spanning Instagram, Facebook and LinkedIn, supported by paid media across Meta, LinkedIn and Google. The strategy combined high-volume content production, programme and speaker storytelling, promotional and sponsor content, targeted advertising and real-time event coverage across Abuja and Lagos.",
            "During the event, dedicated production teams captured key conversations, speakers, sponsor moments and attendee experiences across the Government Leadership &amp; AI Summit, GITEX Tech Expo, Startup Festival, Future Economy Conference and FDX by GITEX.",
            "Paid campaigns were continuously monitored and optimised to reach relevant audiences and support ticket sales and registrations.",
        ],
        "impact": [
            "The campaign extended GITEX Nigeria's visibility beyond the physical event, creating a digital platform through which the different programmes, participating brands, sponsors, speakers and emerging start-ups could reach wider audiences. Across the campaign, content generated 4.34M reach, 21.87M impressions and 790.6K clicks, with a 3.62% click-through rate, demonstrating the role of digital in sustaining attention and driving audiences towards the GITEX experience.",
            "Digital coverage also created visibility across the distinct shows and experiences within the wider programme. The Government Leadership &amp; AI Summit brought policy and technology conversations to online audiences, while the GITEX Tech Expo and Startup Festival provided a platform to spotlight exhibitors, start-ups and competition winners. The Future Economy Conference and FDX by GITEX extended conversations around technology, investment and the future economy beyond the event floor.",
        ],
        "contribution": None,  # hidden until the revised contribution copy arrives
    },
    {
        "slug": "tamrose",
        "client": "Tamrose Limited",
        "discipline": "Corporate Reputation",
        "sector": "Energy",
        "title": "Turning an indigenous growth milestone into an industry story",
        "summary": "A fleet expansion and a fully repaid USD 10 million facility, reframed from corporate announcement into a proof point for Nigerian local content.",
        "image": "assets/img/case-tamrose.jpg",
        "alt": "Marine support vessels at an offshore logistics terminal",
        "metrics": [("105", "Media mentions")],
        "challenge": "Between 2019 and 2025, Tamrose Limited expanded its marine logistics fleet from four vessels to fifteen and fully repaid a USD 10 million Nigerian Content Intervention Fund facility obtained through NCDMB. The communications opportunity was to move this achievement beyond a corporate announcement and show what it represented for indigenous capacity, governance and local content development in Nigeria's offshore oil and gas sector.",
        "approach": [
            "SKOT developed a strategic event and media campaign that positioned the repayment milestone as an industry proof point, rather than simply a corporate celebration.",
            "The campaign brought regulators, government stakeholders, investors, partners and media together around the achievement. Narrative development, executive positioning and spokesperson preparation connected Tamrose's growth to governance, accountability and the potential impact of local content funding.",
            "National media outreach, broadcast engagement, front-page placements, documentary storytelling and visual content extended the story beyond the event and into wider industry coverage.",
        ],
        "impact": "Coverage across national print, online and broadcast platforms increased visibility for Tamrose's milestone. Front-page placements across major business and national newspapers strengthened the profile of the story, while the campaign contributed to wider media discussion about local content effectiveness, indigenous participation and long-term value-chain development.",
        "contribution": "SKOT turned a corporate repayment milestone into a broader story about indigenous capability, governance and local content in Nigeria's offshore sector.",
    },
    {
        "slug": "aliwa",
        "client": "Africa Leadership Initiative West Africa",
        "panel_name": "Africa Leadership Initiative",
        "discipline": "Public Affairs",
        "sector": "Leadership Communications",
        "title": "Establishing a new voice in Nigeria's leadership conversation",
        "summary": "Launching the inaugural Nigeria Leadership Dialogue from a standing start — no established press relationships, a crowded conference landscape.",
        "image": "assets/img/case-aliwa.jpg",
        "alt": "Senior delegates in discussion at a leadership convening",
        "metrics": [("29", "Press mentions"), ("1M+", "Estimated reach")],
        "challenge": "As Africa Leadership Initiative West Africa (ALIWA) prepared to launch the inaugural Nigeria Leadership Dialogue, it needed to establish credibility, build media visibility and introduce the Dialogue as a serious platform for governance and institutional discourse. Despite its affiliation with the Aspen Global Leadership Network, ALIWA had limited existing media visibility and few established press relationships. The task was to differentiate the Dialogue in a crowded conference landscape and reach the stakeholders who shape national leadership conversations.",
        "approach": [
            "SKOT developed an integrated communications and stakeholder engagement strategy to introduce ALIWA to Nigeria's governance, policy and corporate media ecosystem.",
            "The Dialogue was positioned as a cross-sector leadership intervention focused on governance, systems thinking and institutional integrity, rather than a conventional advocacy event. Structured press engagement and journalist introductions helped establish foundational media relationships.",
            "Stakeholder experience, event curation and visual identity were designed to reflect the seniority of the audience, while executive profiling, post-event editorial content and media amplification extended the conversations beyond the convening.",
        ],
        "impact": "The inaugural Nigeria Leadership Dialogue secured coverage across Tier 1, Tier 2 and Tier 3 digital and traditional media platforms. The campaign also established new relationships with journalists and editors and convened public- and private-sector leaders around values-based leadership, institutional accountability and governance reform.",
        "contribution": "SKOT helped ALIWA introduce the Nigeria Leadership Dialogue as a credible platform for cross-sector leadership and governance conversations.",
    },
    {
        "slug": "e1-lagos",
        "client": "E1 Series — Lagos Grand Prix",
        "panel_name": "E1 Series",
        "discipline": "Experiential Communications",
        "sector": "Sport & Entertainment",
        "title": "Bringing E1's global brand experience to the Lagos waterfront",
        "summary": "The Oriental Hotel waterfront transformed into a flagship hospitality destination for the inaugural African edition of the E1 Grand Prix.",
        "image": "assets/img/case-e1.jpg",
        "alt": "An evening waterfront hospitality setting on the Lagos lagoon",
        "metrics": [],
        "challenge": "When Lagos hosted the inaugural African edition of the E1 Grand Prix, the Oriental Hotel served as one of the race's flagship hospitality destinations. The environment needed to reflect the energy and prestige of the global E1 property while creating a distinctive waterfront experience for guests, government representatives and international stakeholders. The task extended beyond venue branding: the physical setting and guest journey had to work as one coherent brand experience.",
        "approach": [
            "SKOT developed and executed a premium experiential environment that transformed the Oriental Hotel waterfront into a hospitality and brand destination for the E1 Lagos GP weekend.",
            "Large-format waterfront branding, viewing deck installations, hospitality lounges and environmental graphics brought E1's visual identity into the space. Guest arrival, seating, movement and hospitality touchpoints were coordinated to support a seamless experience.",
            "Hospitality operations, curated guest gifting and vendor coordination were integrated into the activation, with physical elements aligned to E1's international visual identity standards.",
        ],
        "impact": "The Oriental Hotel activation hosted senior government officials, international stakeholders, media representatives and VIP guests during race weekend. The venue provided an immersive waterfront setting aligned with E1's global brand identity, bringing spatial design, guest experience and hospitality coordination together within the wider Lagos Grand Prix programme.",
        "contribution": "SKOT translated E1's international brand identity into a premium Lagos waterfront hospitality environment.",
    },
    {
        "slug": "arla-foods",
        "client": "Arla Foods Nigeria",
        "discipline": "Corporate Communications",
        "sector": "Agriculture",
        "title": "Turning local dairy investment into a national conversation",
        "summary": "A decade of operations, a new yoghurt factory and a Dairy Centre of Excellence, connected to national questions of food security.",
        "image": "assets/img/case-arla.jpg",
        "alt": "Dairy cattle at a managed farm in northern Nigeria",
        "metrics": [("526M+", "Estimated reach"), ("51", "Media mentions"), ("20", "Tier 1 placements"), ("100%", "Positive sentiment")],
        "challenge": "As Arla Foods Nigeria marked a decade of operations in the country, the company needed to demonstrate its contribution to Nigeria's dairy sector beyond an anniversary message. The 2025 Damau Open Day centred on the commissioning of a Cool Cow Yoghurt factory producing yoghurt entirely from fresh local milk and the launch of a Dairy Centre of Excellence focused on technical training and skills development. The communications challenge was to connect these developments to wider priorities around local production, food security and the future of dairy in Nigeria.",
        "approach": [
            "Building on the first Arla-Damau Open Day in 2024, SKOT developed a three-phase communications campaign to build visibility before the event, maintain narrative focus during execution and sustain coverage afterwards.",
            "The campaign framed the Open Day as evidence of investment in local production and dairy ecosystem development. Targeted media outreach engaged agricultural, business and mainstream media across print, digital and broadcast.",
            "Government participation, executive visibility and partnership storytelling connected the company's developments to national conversations around food security and agricultural development. Post-event syndication, broadcast pickups and executive-led thought leadership extended the story beyond the event.",
        ],
        "impact": "Coverage across Punch, Vanguard, ThisDay, BusinessDay, TheCable, Nairametrics, Arise News, NTA and Daily Trust extended the campaign's visibility across national media. Government participation and coverage of the factory and training-centre developments brought Arla's local investment story into wider conversations about dairy production, agricultural development and food security.",
        "contribution": "SKOT connected Arla's investment in local dairy production to a wider national conversation about the sector's future.",
    },
    {
        "slug": "agusto",
        "client": "Agusto & Co.",
        "discipline": "Financial Communications",
        "sector": "Financial Services",
        "title": "Making banking recapitalisation matter beyond the financial sector",
        "summary": "A technical banking transition reframed as a public economic question, with sustained thought leadership behind it.",
        "image": "assets/img/case-agusto.jpg",
        "alt": "A financial analyst reviewing market data on screen",
        "metrics": [("45.8M+", "Estimated reach"), ("40", "Media mentions"), ("6", "Thought leadership assets")],
        "challenge": "As Nigeria's banking recapitalisation exercise approached a defining milestone, Agusto &amp; Co. had an opportunity to help businesses, investors and wider audiences understand what the changes could mean for the economy. Financial coverage was often technical and fragmented. The communications challenge was to make the subject more accessible while strengthening Agusto &amp; Co.'s visibility as a source of financial analysis and economic research.",
        "approach": [
            "SKOT developed an integrated communications strategy that connected event visibility with sustained thought leadership and positioned Agusto &amp; Co. within the national recapitalisation conversation.",
            "A question-led narrative gave the campaign a clear public-facing frame: what does Nigeria's bank recapitalisation mean for the economy? Targeted engagement brought regulators, investors, financial institutions and media stakeholders into the conversation.",
            "Media relations, live event communications and executive visibility were aligned under one narrative. Interviews, articles and editorial content extended the discussion beyond the event.",
        ],
        "impact": "The campaign extended Agusto &amp; Co.'s visibility across financial, business and mainstream media audiences. The event convened regulators, financial institutions, investors and media stakeholders around one of Nigeria's defining economic transitions, while the six thought leadership assets provided additional material for the recapitalisation discussion.",
        "contribution": "SKOT helped Agusto &amp; Co. turn a technical banking development into a more accessible and visible economic conversation.",
    },
]

DISCIPLINES = ["All", "Corporate Communications", "Corporate Reputation", "Public Affairs",
               "Digital Communications", "Financial Communications", "Experiential Communications"]

# ── Programmes ──────────────────────────────────────────────────────────────
PROGRAMMES = [
    {
        "slug": "impact-academy",
        "name": "SKOT Impact Academy",
        "badge": "Free six-week PR Foundation Course",
        "lede": "Build a strong foundation in PR and communications.",
        "body": "SKOT Impact Academy is SKOT Communications’ social impact initiative, created to nurture the next generation of storytellers. We invest in people with the passion and potential to make a difference through communications.",
        "image": "assets/img/academy/classroom-hero.jpg",
        "alt": "A full cohort of early-career communications professionals in the SKOT Impact Academy classroom",
        "cta": "Apply for the next cohort",
        "facts": [("6 weeks", "Duration"), ("In-person & virtual", "Format"), ("Free", "Based on eligibility"), ("Certificate", "Of participation on completion")],
    },
    {
        "slug": "elevate",
        "name": "SKOT Elevate",
        "badge": "Training for professionals and teams",
        "lede": "Executive capability building for professionals, entrepreneurs and teams.",
        "body": "SKOT Elevate is the dedicated training arm of SKOT Communications, created to equip professionals, entrepreneurs and teams across Nigeria with the practical skills and strategic insight required to advance their careers, strengthen organisations and achieve measurable business outcomes. Organisations can access tailored workshops, virtual sessions, hybrid programmes, executive coaching, organisational training and retainer-based capacity development.",
        "image": "assets/img/elevate-training-3.jpg",
        "focus": "50% 40%",
        "alt": "A facilitator with a microphone takes a room through her slides",
        "cta": "Find your next step",
        "facts": [("Workshops", "tailored workshops and organisational training"), ("Hybrid", "virtual sessions and hybrid programmes"), ("Coaching", "executive coaching and retainer-based capacity development")],
    },
]

# Impact Academy PR Foundation Course, "What you'll learn" (source: SKOT Impact Academy.docx).
ACADEMY_LEARN = [
    "Introduction to marketing, advertising, PR, digital media and branding",
    "PR strategy, messaging and stakeholder management",
    "Storytelling and content for different audiences",
    "Media relations and digital media",
    "PR campaigns and crisis management",
    "Reputation management, personal branding and presentation skills",
    "Group exercise and team presentation",
]
ACADEMY_WHO = ("Early-career communications professionals with 1–2 years of experience in business, communications "
               "or a related field, in-house or agency (NYSC completion).")
ACADEMY_COURSE = ("Tailored for early-career professionals (1–2 years’ experience) seeking foundational and industry-relevant "
                  "skills. This flagship free 6-week course demonstrates our dedication to nurturing talent from the ground up "
                  "and fostering a more inclusive industry, providing practical, real-world training expertise.")

MASTERCLASS = {
    "name": "Masterclass",
    "body": "Masterclass sits under SKOT Elevate as a focused learning experience for mid-level and senior communications professionals who want to refine their strategic communication capabilities and master modern public relations practice. Delivered as a quarterly deep dive, it explores contemporary PR, advanced media relations, digital PR, content creation, leadership communication and strategic influence.",
    "topics": ["Contemporary PR practice", "Advanced media relations", "Digital PR", "Content creation",
               "Leadership communication", "Strategic influence"],
}

# ── About ───────────────────────────────────────────────────────────────────
ABOUT = {
    "intro": [
        "SKOT Communications is a strategic communications and reputation management consultancy with a strong Sub-Saharan Africa focus. We work with organisations, brands and leaders to shape how they are understood, build meaningful connections with their stakeholders, and navigate the issues that matter most to their reputation and success.",
        "From shaping corporate and brand narratives to navigating public affairs, building digital influence and managing reputation through moments of change and uncertainty, we provide strategic counsel and communications solutions aligned with our clients' ambitions.",
    ],
    "vision": "To transform the communication landscape by empowering authentic voices to challenge stereotypes, spark innovation and drive sustainable growth.",
    "mission": "To connect brands, organisations and individuals with authentic voices that inspire change and deliver impactful stories.",
    "stats": [("6", "sectors represented in recent work"), ("105", "media mentions on a single mandate"), ("526M+", "estimated reach on a single campaign")],
}
