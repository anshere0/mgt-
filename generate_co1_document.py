import os
from docx.shared import Inches, Pt, RGBColor
from docx_builder_helper import (
    create_document, add_header_banner, add_heading_1, add_heading_2, 
    add_heading_3, add_paragraph, add_bullet, add_callout, 
    add_styled_table, add_image_with_caption
)

def build_co1_doc():
    doc = create_document()

    # Document Header Banner
    add_header_banner(
        doc,
        title_text="MODULE 1 (CO1): UNDERSTANDING ENTREPRENEURSHIP",
        subtitle_text="Exhaustive Course Notes, Conceptual Frameworks, Scholarly Foundations & Visual Schematics",
        badge_text="MGT2003: TECHNOLOGY ENTREPRENEURSHIP • UNIT 1 COMPREHENSIVE GUIDE"
    )

    # Section 1: Introduction & Definitions
    add_heading_1(doc, "1. THEORETICAL FOUNDATIONS & DEFINITIONS")
    add_paragraph(doc, "The concept of entrepreneurship has evolved over centuries from simple risk-bearing trade to modern technology-driven, high-impact enterprise building. The word 'entrepreneur' originates from the 14th-century French verb 'entreprendre', meaning 'to undertake' or 'to attempt'. In business literature, it designates an individual who perceives an unfulfilled market need and marshals resources under conditions of risk and uncertainty to fulfill that need for economic and social gain.")

    add_callout(
        doc,
        text="\"The entrepreneur always searches for change, responds to it, and exploits it as an opportunity. Innovation is the specific instrument of entrepreneurship. It is an act that endows resources with a new capacity to create wealth; innovation indeed creates a resource.\"",
        title="PETER F. DRUCKER'S FOUNDATIONAL PERSPECTIVE (1985)"
    )

    add_callout(
        doc,
        text="\"An entrepreneur is an economic agent who buys factors of production at certain/known prices in order to combine them into a product with a view to selling it at uncertain/unknown prices in the future.\"",
        title="RICHARD CANTILLON'S ECONOMIC RISK DEFINITION (1755)"
    )

    add_heading_2(doc, "1.1 Key Scholarly Perspectives on Entrepreneurship")
    add_bullet(doc, "Richard Cantillon (1755): ", "Pioneered the economic view of the entrepreneur as a pure risk-taker facing price uncertainty.")
    add_bullet(doc, "Jean-Baptiste Say (1803): ", "Defined the entrepreneur as an economic catalyst who shifts economic resources out of an area of lower productivity into an area of higher productivity and greater yield.")
    add_bullet(doc, "Joseph A. Schumpeter (1934): ", "Positioned the entrepreneur as the dynamic agent of 'Creative Destruction', driving economic development by introducing novel combinations of productive factors.")
    add_bullet(doc, "David C. McClelland (1961): ", "Characterized the entrepreneur from a psychological viewpoint as an individual driven by a high Need for Achievement (N-Ach), moderate risk propensity, and high desire for personal responsibility.")
    add_bullet(doc, "Frank H. Knight (1921): ", "Distinguished between quantifiable 'Risk' (insurable) and true 'Uncertainty' (non-insurable); the entrepreneur earns profits as a reward for bearing true non-quantifiable uncertainty.")

    # Section 2: Needs and Importance
    add_heading_1(doc, "2. NEEDS AND ECONOMIC IMPORTANCE OF ENTREPRENEURSHIP")
    add_paragraph(doc, "Entrepreneurship serves as the primary growth engine for modern industrial economies. It drives macro-level structural transformation while delivering micro-level welfare enhancements across six critical dimensions:")

    headers_imp = ["Dimension", "Economic & Social Mechanism", "Industrial / Practical Impact"]
    data_imp = [
        ["1. Employment Generation", "Absorbs surplus workforce, creates entry-level to advanced engineering jobs, and provides essential vocational training.", "Reduces national unemployment; enables youth upward mobility; creates direct and indirect ancillary jobs."],
        ["2. Capital Formation & Wealth", "Mobilizes idle domestic savings and institutional venture capital into productive industrial assets and equity.", "Increases Gross Domestic Product (GDP), expands municipal and national tax revenues."],
        ["3. Balanced Regional Growth", "Establishes factories, distribution hubs, and tech clusters in Tier-2/Tier-3 cities and backward regions.", "Reduces rural-to-urban migration, promotes decentralized infrastructure and road/energy networks."],
        ["4. Standard of Living Elevation", "Produces superior quality, technologically advanced, and cost-effective goods and services for consumers.", "Increases purchasing power, improves healthcare, housing, consumer mobility, and digital access."],
        ["5. R&D & Commercialization", "Acts as the bridge between laboratory discoveries/academic inventions and real-world market adoption.", "Finances applied research, patents, and tech commercialization in biotechnology, AI, and robotics."],
        ["6. Export Promotion & Forex", "Scales indigenous manufacturing to global markets, earning foreign exchange reserves and brand prestige.", "Reduces import dependency, strengthens national trade balance and international competitiveness."]
    ]
    add_styled_table(doc, headers_imp, data_imp, col_widths=[1.5, 3.2, 2.3])

    # Section 3: Functions of an Entrepreneur
    add_heading_1(doc, "3. FUNCTIONS OF AN ENTREPRENEUR (10-MARK CORE TOPIC)")
    add_paragraph(doc, "An entrepreneur executes multifaceted roles spanning strategic, operational, financial, and organizational leadership. In university examinations, structuring your answer around the following 6-Pillar Framework is essential:")

    add_image_with_caption(
        doc,
        "diagram_co1_functions.png",
        "The 6 Core Strategic and Operational Functions of an Entrepreneur",
        width_inches=6.2
    )

    add_heading_2(doc, "Detailed Analysis of the 6 Core Functions")
    add_bullet(doc, "1. Schumpeterian Innovation & Product Creation: ", "The fundamental duty to introduce novel product designs, discover virgin market segments, engineer cheaper production techniques, or discover alternative raw material supplies. Case: Tata Nano (frugal automotive engineering) and Apple (integrated touch software-hardware ecosystem).")
    add_bullet(doc, "2. Risk Assumption & Uncertainty Absorption: ", "Unlike salaried managers who operate under safety nets, the founder assumes total legal, financial, and reputational risk. They invest capital without guarantees, bearing market shifts, inflation, demand volatility, and technological obsolescence.")
    add_bullet(doc, "3. Factor Mobilization & Assembly: ", "Assembling the classical factors of production: Land (physical plant/virtual infrastructure), Labour (cross-functional technical talent), Capital (equity, venture debt, working capital), and Enterprise (legal incorporation and governance).")
    add_bullet(doc, "4. Strategic Business Decision-Making: ", "Setting venture vectors under extreme ambiguity—product line selection, plant capacity, pricing models, intellectual property acquisition, and distribution channel partnerships.")
    add_bullet(doc, "5. Managerial & Leadership Functions (POSDCORB): ", "Operationalizing corporate vision through Planning, Organizing, Staffing, Directing, Coordinating, Reporting, and Budgeting. Building psychological safety and performance culture.")
    add_bullet(doc, "6. Problem Framing & Stakeholder Alignment: ", "Deconstructing complex, ambiguous market friction into structured engineering milestones, maintaining team morale during cash-crunch crises, and securing continuous investor trust.")

    # Section 4: Entrepreneurial Competencies & Characteristics
    add_heading_1(doc, "4. ENTREPRENEURIAL COMPETENCIES & CHARACTERISTICS")
    add_paragraph(doc, "An Entrepreneurial Competency is defined as an underlying characteristic of an individual (a combination of specialized Knowledge, practical Skills, Behavioral Traits, and Attitudes) that results in effective or superior performance in venture creation and operation.")

    add_image_with_caption(
        doc,
        "diagram_co1_competencies.png",
        "Integrated Entrepreneurial Competency Model (McClelland & Modern Startups)",
        width_inches=6.0
    )

    add_heading_2(doc, "The 8 Essential Behavioral Competencies")
    add_bullet(doc, "1. Insatiable Curiosity & Alertness: ", "Continuous scanning of market anomalies, consumer complaints, and technological breakthroughs. Always asking 'Why does this friction exist?'")
    add_bullet(doc, "2. Structured Experimentation: ", "Applying scientific inquiry to business ideas—building Minimum Viable Products (MVPs), conducting rapid A/B tests, and validating assumptions with real users prior to heavy capital commitment.")
    add_bullet(doc, "3. Cognitive Flexibility & Adaptability: ", "The willingness to rapidly pivot product features, monetization models, or go-to-market channels when market data disproves initial hypotheses.")
    add_bullet(doc, "4. Fact-Based, Decisive Judgment: ", "Synthesizing ambiguous, incomplete data and making crisp, timely decisions under high situational pressure without succumbing to analysis paralysis.")
    add_bullet(doc, "5. Calculated Risk Mitigation: ", "Refusing reckless gambling; systematically identifying downside failure modes and engineering risk hedges, staged investments, and safety margins.")
    add_bullet(doc, "6. Comfort with Ambiguity & Tenacity (The 'Overcomer'): ", "Startups invariably face 3 to 4 near-death cash or operational crises. The founder treats failure as iterative learning rather than personal defeat, persevering through adversity.")
    add_bullet(doc, "7. Cross-Functional Team Building: ", "Recognizing personal technical and commercial blind spots and recruiting complementary talent across engineering, product, sales, and finance.")
    add_bullet(doc, "8. Long-Term Strategic Vision & Goal Setting: ", "Maintaining endurance, focus, and alignment over a 5–10 year horizon beyond the initial euphoria of venture launch.")

    # Section 5: Entrepreneurial Values
    add_heading_1(doc, "5. ENTREPRENEURIAL VALUES & ETHICAL STANDARDS")
    add_paragraph(doc, "Entrepreneurial Values are deep-seated normative standards, beliefs, and internal priorities that govern an entrepreneur's decision-making integrity, corporate governance, and leadership culture.")

    add_image_with_caption(
        doc,
        "diagram_co1_values.png",
        "The 4 Core Foundational Values Governing Entrepreneurial Behavior",
        width_inches=6.0
    )

    add_heading_2(doc, "The 4 Core Values Explained")
    add_bullet(doc, "1. Innovativeness & Creative Distinction: ", "A philosophical commitment to creating unique, differentiated value rather than settling for uninspired, parasitic imitation. Believing that continuous innovation is the only sustainable competitive moat.")
    add_bullet(doc, "2. Independence & Autonomy (Internal Locus of Control): ", "A fierce desire for self-determination and personal accountability. Believing that one's destiny is shaped by one's own actions and grit rather than external luck, fate, or corporate bureaucracy.")
    add_bullet(doc, "3. Quest for Outstanding Achievement (David McClelland's N-Ach): ", "Setting challenging personal and corporate benchmarks, taking calculated risks, deriving immense internal satisfaction from mastery, and constantly striving to outdo past performance.")
    add_bullet(doc, "4. Work Ethics, Dignity of Labour & Social Responsibility: ", "Uncompromising integrity, transparency with investors, truthfulness in product claims, fair compensation to employees, and dedication to environmental sustainability and societal enrichment.")

    # Section 6: Classification & Types of Entrepreneurs
    add_heading_1(doc, "6. CLASSIFICATION AND TYPES OF ENTREPRENEURS")
    add_paragraph(doc, "Entrepreneurs are classified across multiple dimensions including risk attitude, economic sector, scale of operations, and ownership structure.")

    add_heading_2(doc, "6.1 Clarence Danhof Classification (Must-Memorize Exam Framework)")
    add_paragraph(doc, "Economist Clarence Danhof classified entrepreneurs based on their behavioral response to innovation and environmental change into four distinct categories:")

    add_image_with_caption(
        doc,
        "diagram_co1_types_danhof.png",
        "Clarence Danhof Classification: Behavioral Typology of Entrepreneurs",
        width_inches=5.8
    )

    add_bullet(doc, "1. Innovative Entrepreneurs: ", "Pioneering visionaries who aggressively assemble novel factor combinations, commercialize cutting-edge technologies, open new markets, and disrupt monopolies (e.g., Steve Jobs, Elon Musk, Narayana Murthy).")
    add_bullet(doc, "2. Imitative (Adoptive) Entrepreneurs: ", "Pragmatic operators who observe proven innovations created elsewhere and replicate them in local markets, adapting them to local purchasing power, distribution realities, and customer nuances (e.g., Flipkart adapting Amazon model for India).")
    add_bullet(doc, "3. Fabian Entrepreneurs: ", "Extremely cautious, skeptical, and tradition-bound founders. They introduce changes only when non-adoption poses an existential threat to business survival.")
    add_bullet(doc, "4. Drone Entrepreneurs: ", "Rigid traditionalists who stubbornly refuse to alter their manufacturing techniques, processes, or business models despite incurring persistent losses. They are eventually driven out of the market by competitive forces.")

    add_heading_2(doc, "6.2 Additional Classifications")
    add_bullet(doc, "By Business Sector: ", "Agricultural (crop tech, drip irrigation, agri-logistics), Manufacturing (machinery, consumer electronics, chemical synthesis), Trading (wholesaling, retailing, import-export), Service (IT, fintech, hospitality).")
    add_bullet(doc, "By Ownership: ", "Private Enterprise (individual ownership), State/Public Enterprise (government-run), Joint Venture (public-private partnership).")
    add_bullet(doc, "By MSME Act 2020 Scale (India): ", "Micro (Investment < ₹1 Cr & Turnover < ₹5 Cr), Small (Investment < ₹10 Cr & Turnover < ₹50 Cr), Medium (Investment < ₹50 Cr & Turnover < ₹250 Cr).")

    # Section 7: Triad Comparison: Entrepreneur vs Intrapreneur vs Employee
    add_heading_1(doc, "7. COMPARATIVE ANALYSIS: ENTREPRENEUR vs INTRAPRENEUR vs EMPLOYEE")
    add_paragraph(doc, "Understanding the structural differences between independent founders, corporate intrapreneurs, and salaried employees is one of the most frequently tested 10-mark topics.")

    add_callout(
        doc,
        text="The term 'Intrapreneur' was coined by Gifford Pinchot III and Elizabeth S. Pinchot in 1978 in their seminal white paper 'Intra-Corporate Entrepreneurship'. An Intrapreneur is an employee within an established corporation who is given dedicated capital, administrative autonomy, and corporate assets to create novel products or ventures without navigating standard corporate red tape.",
        title="ORIGIN & DEFINITION OF INTRAPRENEURSHIP (GIFFORD PINCHOT III)"
    )

    add_image_with_caption(
        doc,
        "diagram_co1_entrepreneur_vs_intrapreneur.png",
        "Triad Comparison: Traditional Employee vs Corporate Intrapreneur vs Independent Entrepreneur",
        width_inches=6.2
    )

    add_heading_2(doc, "Master 10-Dimension Comparative Matrix")
    headers_triad = ["Dimension", "Traditional Employee", "Corporate Intrapreneur", "Independent Entrepreneur"]
    data_triad = [
        ["1. Primary Objective", "Job security, steady income, routine career promotion", "Internal innovation, launching new business lines for parent firm", "Building an independent, scalable, viable commercial enterprise"],
        ["2. Capital Investment", "Zero personal financial investment", "Zero personal investment; funded via corporate R&D budgets", "Personal savings, founder debt, angel & venture capital"],
        ["3. Financial Risk", "No personal financial liability", "Zero personal capital loss; job security usually maintained", "Total personal liability; potential equity wipeout/bankruptcy"],
        ["4. Degree of Autonomy", "Operates strictly within assigned hierarchy & SOPs", "Substantial operational autonomy within corporate guardrails", "Complete sovereign authority over all tactical & strategic vectors"],
        ["5. Resource Access", "Pre-allocated departmental assets", "Leverages parent corporation's massive labs, brand, channels & cash", "Must personally prospect, negotiate, and mobilize all resources"],
        ["6. Compensation Model", "Fixed monthly salary + routine overtime/bonuses", "Base salary + performance bonuses + intra-equity / venture upside", "Residual equity appreciation, enterprise dividends & capital gains"],
        ["7. Cost of Failure", "Adverse performance review or potential job change", "Project cancellation; financial loss absorbed as corporate R&D write-off", "Personal debt, loss of personal wealth, reputational fallout"],
        ["8. Job Role Scope", "Rigid, specialized, and predefined job description", "Proactively redefines and expands own project scope", "Wears every hat: from visionary CEO to operational janitor"],
        ["9. Decision Speed", "Slow; bound by administrative approval layers", "Moderate; subject to corporate steering committees", "Rapid; immediate execution based on founder intuition/data"],
        ["10. Success Examples", "Senior corporate executives, functional heads", "Ken Kutaragi (Sony PlayStation), Spencer Silver (3M Post-It)", "Steve Jobs (Apple), Elon Musk (Tesla), Jeff Bezos (Amazon)"]
    ]
    add_styled_table(doc, headers_triad, data_triad, col_widths=[1.2, 1.8, 2.0, 2.0])

    # Section 8: Startup Management & Business Model Canvas
    add_heading_1(doc, "8. STARTUP MANAGEMENT & THE BUSINESS MODEL CANVAS (BMC)")
    add_paragraph(doc, "The Business Model Canvas, designed by Swiss theorist Alexander Osterwalder, is a strategic management template for developing new and documenting existing business models. It translates abstract business concepts into 9 interconnected operational building blocks:")

    add_image_with_caption(
        doc,
        "diagram_co1_bmc.png",
        "Alexander Osterwalder's 9-Block Business Model Canvas Architecture",
        width_inches=6.2
    )

    add_heading_2(doc, "The 9 Building Blocks Detailed")
    add_bullet(doc, "1. Value Propositions: ", "The unique bundle of products and services creating value for a specific customer segment by solving pains or delivering gains (e.g., lower price, speed, convenience, status).")
    add_bullet(doc, "2. Customer Segments: ", "The distinct target groups of people or enterprises the venture seeks to serve (Mass market, Niche, Segmented, Diversified, Multi-sided platforms).")
    add_bullet(doc, "3. Channels: ", "The communication, distribution, and sales pathways used to reach customers throughout the 5 phases: Awareness, Evaluation, Purchase, Delivery, After-sales.")
    add_bullet(doc, "4. Customer Relationships: ", "The specific interaction types established with customer segments (Personal assistance, Dedicated rep, Self-service, Automated AI service, Communities, Co-creation).")
    add_bullet(doc, "5. Revenue Streams: ", "The cash generated from each customer segment (Asset sales, Usage fees, Subscription fees, Lending/Renting, Licensing, Brokerage fees, Advertising).")
    add_bullet(doc, "6. Key Resources: ", "The most vital physical, financial, intellectual (patents, copyrights, data), and human assets required to make the business model work.")
    add_bullet(doc, "7. Key Activities: ", "The critical actions a company must execute to operate successfully (Production/Manufacturing, Software Problem Solving, Platform/Network maintenance).")
    add_bullet(doc, "8. Key Partnerships: ", "The network of suppliers and partners that optimize business models, reduce risk, or acquire resources (Strategic alliances, Coopetition, Joint ventures, Buyer-supplier relationships).")
    add_bullet(doc, "9. Cost Structure: ", "All major costs incurred while operating the business model (Fixed costs, Variable costs, Economies of scale, Economies of scope; Cost-driven vs Value-driven).")

    # Section 9: Pros and Cons of Entrepreneurship
    add_heading_1(doc, "9. PROS AND CONS OF ENTREPRENEURSHIP")
    headers_pc = ["Advantages (Pros)", "Disadvantages & Risks (Cons)"]
    data_pc = [
        ["Total Autonomy & Independence: Complete control over vision, decisions, and working environment.", "Severe Financial Uncertainty: No guaranteed paycheck; personal capital is constantly at risk."],
        ["Unlimited Financial Upside: Direct ownership of equity and net residual enterprise profits.", "High Stress & Long Hours: 70-80 hour work weeks; extreme mental burden of sole responsibility."],
        ["Personal Fulfillment & Mastery: Deep self-actualization through building novel solutions from scratch.", "High Risk of Failure: Over 70-80% of tech startups fail within the first 3 to 5 years."],
        ["Societal & Economic Impact: Creating jobs, solving community problems, and advancing technology.", "Resource Scarcity: Constant struggle to secure working capital, hire talent, and manage cash flow."]
    ]
    add_styled_table(doc, headers_pc, data_pc, col_widths=[3.5, 3.5])

    # Save document
    filename = "MGT2003_CO1_Notes_Understanding_Entrepreneurship.docx"
    doc.save(filename)
    print(f"Generated {filename} successfully!")

if __name__ == '__main__':
    build_co1_doc()
