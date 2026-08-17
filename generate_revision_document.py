import os
from docx.shared import Inches, Pt, RGBColor
from docx_builder_helper import (
    create_document, add_header_banner, add_heading_1, add_heading_2, 
    add_heading_3, add_paragraph, add_bullet, add_callout, 
    add_styled_table, add_image_with_caption
)

def build_revision_doc():
    doc = create_document()

    # Document Header Banner
    add_header_banner(
        doc,
        title_text="EXAM REVISION SHEET & 8 CORE PRIORITIZED TOPICS",
        subtitle_text="Rapid Recall Mnemonics, Scholar Maps & Exhaustive 10-Mark Model Answers for the 8 Exam Topics",
        badge_text="MGT2003: TECHNOLOGY ENTREPRENEURSHIP • ULTIMATE EXAM CHEATSHEET & MASTER ANSWERS"
    )

    # ==========================================
    # PART 1: 1-PAGE RAPID REVISION CHEATSHEET
    # ==========================================
    add_heading_1(doc, "PART 1: RAPID REVISION CHEATSHEET & FORMULA BOOSTER")
    add_paragraph(doc, "Review these key academic scholar quotes, memory mnemonics, and high-yield comparison tables right before entering the examination hall.")

    add_heading_2(doc, "1.1 Scholar Attribution & Core Quotation Map")
    headers_scholars = ["Scholar / Theorist", "Year", "Core Theoretical Attribution / Famous Quote"]
    data_scholars = [
        ["Peter F. Drucker", "1985", "\"Innovation is the specific instrument of entrepreneurship; it endows resources with a new capacity to create wealth.\""],
        ["Richard Cantillon", "1755", "\"An entrepreneur buys factors of production at certain prices in order to combine and sell them at uncertain prices.\""],
        ["Joseph A. Schumpeter", "1934", "Pioneered 'Creative Destruction' and 5 forms of dynamic innovation as the core engine of economic growth."],
        ["Gifford Pinchot III", "1978", "Coined 'Intrapreneur' (Intra-Corporate Entrepreneurship) – innovating with company resources and zero personal risk."],
        ["David C. McClelland", "1961", "Identified the Psychological 'Need for Achievement' (N-Ach) as the driving motive behind entrepreneurial success."],
        ["Alexander Osterwalder", "2010", "Designed the 9-Building Block Business Model Canvas (BMC) for visual business model design and pivoting."],
        ["Steve Blank", "2006", "Pioneered Customer Development: 4 Phases (Discovery -> Validation -> Creation -> Building) & defined Earlyvangelists."],
        ["Clarence Danhof", "1949", "Classified 4 entrepreneurial behavioral types: Innovative -> Imitative -> Fabian -> Drone."]
    ]
    add_styled_table(doc, headers_scholars, data_scholars, col_widths=[1.5, 0.8, 4.7])

    add_heading_2(doc, "1.2 Essential Exam Mnemonics & Quick Formulas")
    add_bullet(doc, "• 6 Functions of an Entrepreneur (I-R-O-D-M-F): ", "Innovation, Risk & Uncertainty, Organizing Factors, Decision Making, Management (POSDCORB), Framing Challenges.")
    add_bullet(doc, "• 4 Pillars of Feasibility (T-E-O-S): ", "Technical Feasibility, Economic Feasibility, Operational Feasibility, Schedule Feasibility.")
    add_bullet(doc, "• 7 SCAMPER Ideation Prompts: ", "Substitute, Combine, Adapt, Modify/Magnify, Put to other uses, Eliminate/Minify, Reverse/Rearrange.")
    add_bullet(doc, "• 4 Rules of Brainstorming: ", "1. No criticism allowed, 2. Freewheeling welcomed, 3. Maximum quantity desired, 4. Combine & improve ideas.")
    add_bullet(doc, "• 5 Traits of an Earlyvangelist: ", "Has problem -> Aware of it -> Actively searching -> Has interim hack -> Has budget authority.")
    add_bullet(doc, "• 9 BMC Blocks: ", "Key Partners, Key Activities, Key Resources, Value Propositions, Customer Relationships, Channels, Customer Segments, Cost Structure, Revenue Streams.")
    add_bullet(doc, "• Synectics 2-Step Process: ", "Step 1: Make the strange familiar -> Step 2: Make the familiar strange (via direct, personal, symbolic, fantasy analogies).")

    # ==========================================
    # PART 2: THE 8 CORE PRIORITIZED TOPICS
    # ==========================================
    add_heading_1(doc, "PART 2: THE 8 CORE PRIORITIZED TOPICS & 10-MARK MODEL ANSWERS")
    add_paragraph(doc, "The following 8 topics represent the highest-probability questions identified from the core course syllabus and handwritten lecture priorities. Each topic is answered in complete, 10-mark examination structure (Scholar definitions, Visual schematic, Numbered points with bold subheadings, and Real-world corporate case examples).")

    # --------------------------------------------------
    # TOPIC 1: FUNCTIONS OF ENTREPRENEURSHIP
    # --------------------------------------------------
    add_heading_1(doc, "TOPIC 1: FUNCTIONS OF ENTREPRENEURSHIP & THE ENTREPRENEUR")
    add_paragraph(doc, "[Standard Exam Prompt: 'Define Entrepreneurship. Detail the functions of an entrepreneur with a neat schematic diagram and real-world examples.' | Marks: 10]")

    add_callout(
        doc,
        text="\"Entrepreneurship is an economic process where an opportunity is identified, evaluated, and exploited through creative resource combination, operating under conditions of uncertainty to achieve profitable and sustainable value creation.\" — Peter Drucker & Richard Cantillon",
        title="ACADEMIC DEFINITION & SCHOLAR ANCHOR"
    )

    add_image_with_caption(
        doc,
        "diagram_co1_functions.png",
        "Schematic: 6 Core Functions of an Entrepreneur",
        width_inches=6.0
    )

    add_heading_2(doc, "Model 10-Mark Answer Breakdown (6 Core Pillars)")
    add_bullet(doc, "1. Schumpeterian Innovation & Product Creation: ", "The continuous introduction of novel goods, pioneering manufacturing methods, tapping unexploited markets, or discovering alternative raw material inputs. Case Example: Tata Nano engineered frugal assembly lines to introduce the world's most affordable car.")
    add_bullet(doc, "2. Risk Assumption & Uncertainty Absorption: ", "Unlike salaried managers, the entrepreneur operates as the shock absorber for total business uncertainty—bearing financial liabilities, consumer demand shifts, inflation, and tech obsolescence without any guaranteed wage.")
    add_bullet(doc, "3. Factor Mobilization & Resource Coordination: ", "Assembling and harmonizing the 4 classical factors of production: Land (physical facilities/cloud servers), Labour (specialized technical talent), Capital (seed equity, venture debt), and Enterprise (legal incorporation and governance).")
    add_bullet(doc, "4. High-Stakes Strategic Decision-Making: ", "Setting the corporate vector under extreme ambiguity—product-market positioning, plant capacity, software tech stack, pricing strategies, and equity dilution.")
    add_bullet(doc, "5. Managerial & Leadership Functions (POSDCORB): ", "Operationalizing corporate strategy through Planning, Organizing, Staffing, Directing, Coordinating, Reporting, and Budgeting. Fostering a high-performance, psychologically safe corporate culture.")
    add_bullet(doc, "6. Problem Framing & Stakeholder Alignment: ", "Deconstructing ambiguous market problems into achievable engineering sprints while inspiring employees, investors, and suppliers to remain committed through early cash crunches.")

    # --------------------------------------------------
    # TOPIC 2: ENTREPRENEURIAL COMPETENCIES
    # --------------------------------------------------
    add_heading_1(doc, "TOPIC 2: ENTREPRENEURIAL COMPETENCIES & CHARACTERISTICS")
    add_paragraph(doc, "[Standard Exam Prompt: 'What is an Entrepreneurial Competency? Detail the core behavioral competencies and explain the concept of an Overcomer.' | Marks: 10]")

    add_callout(
        doc,
        text="An Entrepreneurial Competency is an underlying set of specialized Knowledge, practical Skills, Behavioral Traits, and Attitudes (KSAO) that enables a founder to successfully navigate startup uncertainty and achieve superior venture performance.",
        title="COMPETENCY DEFINITION (DAVID McCLELLAND & McBER FRAMEWORK)"
    )

    add_image_with_caption(
        doc,
        "diagram_co1_competencies.png",
        "Schematic: Integrated Entrepreneurial Competency Model",
        width_inches=5.8
    )

    add_heading_2(doc, "Model 10-Mark Answer Breakdown (8 Key Competencies)")
    add_bullet(doc, "1. Insatiable Curiosity & Market Alertness: ", "Constantly scanning environments for inefficiencies, observing consumer friction, and questioning existing industrial assumptions.")
    add_bullet(doc, "2. Structured Experimentation: ", "Formulating scientific hypotheses, deploying Minimum Viable Products (MVPs), and gathering empirical user data before committing capital.")
    add_bullet(doc, "3. Cognitive Flexibility & Adaptability: ", "The mental agility to pivot product features, business models, or marketing channels when initial assumptions are disproven by market data.")
    add_bullet(doc, "4. Fact-Based Decisive Judgment: ", "Synthesizing incomplete data and making rapid, courageous decisions under pressure without succumbing to analysis paralysis.")
    add_bullet(doc, "5. Calculated Risk Mitigation: ", "Refusing reckless speculation; systematically analyzing worst-case downside scenarios and implementing risk hedges, insurance, and staged capital investments.")
    add_bullet(doc, "6. Comfort with Failure & Tenacity (The 'Overcomer'): ", "Startups invariably face 3 to 4 near-death cash crises. The entrepreneur reframes failure as iterative feedback, persisting relentlessly until achieving product-market fit.")
    add_bullet(doc, "7. Cross-Functional Team Building: ", "Recognizing personal knowledge gaps and assembling a high-performing founding team across engineering, product design, marketing, and finance.")
    add_bullet(doc, "8. Long-Term Strategic Vision & Goal Orientation: ", "Setting challenging stretch goals (David McClelland's N-Ach) and maintaining grit over a multi-year horizon.")

    # --------------------------------------------------
    # TOPIC 3: ENTREPRENEURIAL VALUES
    # --------------------------------------------------
    add_heading_1(doc, "TOPIC 3: ENTREPRENEURIAL VALUES & ETHICS")
    add_paragraph(doc, "[Standard Exam Prompt: 'Explain the core values that govern entrepreneurial behavior and differentiate wealth creation from value extraction.' | Marks: 10]")

    add_callout(
        doc,
        text="Entrepreneurial Values are deep-seated normative standards, beliefs, and internal priorities that govern an entrepreneur's decision-making integrity, leadership conduct, and corporate culture.",
        title="DEFINITION OF ENTREPRENEURIAL VALUES"
    )

    add_image_with_caption(
        doc,
        "diagram_co1_values.png",
        "Schematic: The 4 Foundational Values Governing Entrepreneurial Behavior",
        width_inches=5.8
    )

    add_heading_2(doc, "Model 10-Mark Answer Breakdown (4 Core Values)")
    add_bullet(doc, "1. Innovativeness & Creative Distinction: ", "A foundational commitment to creating unique, differentiated value for society rather than engaging in uninspired, parasitic copying. Believing that continuous innovation is the only sustainable competitive advantage.")
    add_bullet(doc, "2. Independence & Autonomy (Internal Locus of Control): ", "A fierce burning desire for self-determination and personal accountability. Believing that one's fate is governed by one's own decisions and effort rather than external luck, fate, or corporate politics.")
    add_bullet(doc, "3. Quest for Outstanding Achievement (David McClelland's N-Ach): ", "Pursuing challenging benchmarks, deriving deep intrinsic satisfaction from mastering complex problems, and constantly competing against past personal milestones.")
    add_bullet(doc, "4. Dignity of Labour, Integrity & Social Responsibility: ", "Uncompromising truthfulness with investors and customers, deep respect for worker safety, ethical tax compliance, and building sustainable, environmentally conscious business practices.")

    # --------------------------------------------------
    # TOPIC 4: ENTREPRENEURSHIP PROCESS & JOURNEY
    # --------------------------------------------------
    add_heading_1(doc, "TOPIC 4: THE ENTREPRENEURSHIP PROCESS & JOURNEY")
    add_paragraph(doc, "[Standard Exam Prompt: 'Describe the 7 sequential stages of the entrepreneurial process from ideation to scaling with a detailed lifecycle flowchart.' | Marks: 10]")

    add_image_with_caption(
        doc,
        "diagram_co2_process_journey.png",
        "Process Flowchart: The 7 Stages of Venture Development",
        width_inches=6.0
    )

    add_heading_2(doc, "Model 10-Mark Answer Breakdown (7 Sequential Stages)")
    add_bullet(doc, "Stage 1: Environmental Scanning & Idea Generation: ", "Screening market anomalies, technological advances, and lifestyle shifts across 16 ideation sources.")
    add_bullet(doc, "Stage 2: Opportunity Identification & Screening: ", "Filtering raw ideas using economic demand analysis, raw material access, and competitive gap assessments.")
    add_bullet(doc, "Stage 3: Comprehensive Feasibility Analysis: ", "Evaluating the 4 Pillars (Technical, Economic, Operational, and Schedule - TEOS) to determine viability.")
    add_bullet(doc, "Stage 4: Business Model & Formal Business Plan: ", "Drafting the 9-block Business Model Canvas and authoring the 10-section comprehensive Business Plan.")
    add_bullet(doc, "Stage 5: Customer Discovery & Validation (Steve Blank): ", "Testing problem, solution, and pricing hypotheses with Earlyvangelists using Minimum Viable Products (MVPs).")
    add_bullet(doc, "Stage 6: Resource Mobilization & Team Assembly: ", "Securing seed capital (Angel/VC), filing intellectual property, and hiring core co-founders and engineering talent.")
    add_bullet(doc, "Stage 7: Venture Launch, Customer Creation & Scaling: ", "Executing aggressive go-to-market strategies, optimizing customer acquisition costs (CAC), and expanding capacity.")

    # --------------------------------------------------
    # TOPIC 5: ENTREPRENEUR vs INTRAPRENEUR vs EMPLOYEE
    # --------------------------------------------------
    add_heading_1(doc, "TOPIC 5: ENTREPRENEUR vs INTRAPRENEUR vs EMPLOYEE COMPARISON")
    add_paragraph(doc, "[Standard Exam Prompt: 'Compare and contrast an Entrepreneur, an Intrapreneur, and an Employee. Explain the origin of Intrapreneurship with real corporate examples.' | Marks: 10]")

    add_callout(
        doc,
        text="Coined by Gifford Pinchot III in 1978, an Intrapreneur is an inside-the-corporation entrepreneur who uses corporate resources, capital, and labs to develop new products or divisions without personal financial liability. Classic Examples: Ken Kutaragi creating the Sony PlayStation; Spencer Silver and Art Fry creating 3M Post-It Notes; Google's 20% innovation time creating Gmail.",
        title="GIFFORD PINCHOT III & THE CONCEPT OF INTRAPRENEURSHIP (1978)"
    )

    add_image_with_caption(
        doc,
        "diagram_co1_entrepreneur_vs_intrapreneur.png",
        "Triad Comparison: Employee vs Intrapreneur vs Independent Entrepreneur",
        width_inches=6.0
    )

    headers_comp = ["Dimension", "Traditional Employee", "Corporate Intrapreneur", "Independent Entrepreneur"]
    data_comp = [
        ["1. Capital Source", "Zero capital required", "Funded via corporate R&D budget", "Personal equity, debt, VC/Angel capital"],
        ["2. Financial Risk", "Zero financial risk", "Zero personal capital loss", "Total personal liability / bankruptcy risk"],
        ["3. Autonomy Level", "Strictly follows hierarchy & SOPs", "High operational autonomy inside firm", "Complete sovereign strategic authority"],
        ["4. Resource Access", "Departmental budget only", "Leverages parent firm's labs & brand", "Must personally find and secure all assets"],
        ["5. Compensation", "Fixed salary + routine bonus", "Salary + bonus + venture upside", "Residual enterprise profits & equity gains"],
        ["6. Cost of Failure", "Performance review reprimand", "R&D write-off; job usually retained", "Loss of personal savings & insolvency"],
        ["7. Decision Speed", "Slow; multiple management layers", "Moderate; corporate committee reviews", "Rapid; immediate execution by founder"]
    ]
    add_styled_table(doc, headers_comp, data_comp, col_widths=[1.3, 1.8, 1.9, 2.0])

    # --------------------------------------------------
    # TOPIC 6: BUSINESS OPPORTUNITY (CONCEPT & DISCOVERY)
    # --------------------------------------------------
    add_heading_1(doc, "TOPIC 6: BUSINESS OPPORTUNITY (CONCEPT, CHARACTERISTICS & DISCOVERY)")
    add_paragraph(doc, "[Standard Exam Prompt: 'What is a Business Opportunity? Differentiate between an Idea and an Opportunity and explain the pathways to opportunity discovery.' | Marks: 10]")

    add_callout(
        doc,
        text="A Business Opportunity is an attractive, durable, timely, and anchored business proposition that creates value for buyers and end-users by solving severe friction at a price that yields sustainable commercial profit.",
        title="CORE DEFINITION OF BUSINESS OPPORTUNITY"
    )

    add_heading_2(doc, "Model 10-Mark Answer Breakdown")
    add_bullet(doc, "1. Idea vs. Opportunity Distinction: ", "An Idea is an unproven mental thought with unknown market demand. An Opportunity is a validated proposition backed by customer willingness to pay, attractive market size, high margins, and defensible competitive barriers.")
    add_bullet(doc, "2. Listening to Lost Leads & Industry Friction: ", "Engaging with customers who rejected competitor offerings to uncover pricing mismatches, missing features, and poor customer support.")
    add_bullet(doc, "3. Deep Listening to Current Customers: ", "Discovering secondary friction points, complex workarounds, and integration bottlenecks experienced with existing products.")
    add_bullet(doc, "4. Competitor Landscape Auditing: ", "Systematically reading 1-star reviews of market leaders to identify persistent product flaws and unserved niche segments.")
    add_bullet(doc, "5. Macro Environmental Trend Tracking (PESTLE): ", "Capitalizing on shifts in Political regulations (clean energy mandates), Economic cycles, Social lifestyles (remote work), and Technological breakthroughs (Generative AI).")

    # --------------------------------------------------
    # TOPIC 7: OPPORTUNITY IDENTIFICATION AND ASSESSMENT
    # --------------------------------------------------
    add_heading_1(doc, "TOPIC 7: OPPORTUNITY IDENTIFICATION AND ASSESSMENT")
    add_paragraph(doc, "[Standard Exam Prompt: 'Explain the factors considered in Opportunity Identification and detail the Thunderbird 4-Part Opportunity Assessment Plan.' | Marks: 10]")

    add_image_with_caption(
        doc,
        "diagram_co2_opportunity_assessment.png",
        "Schematic: The Thunderbird 4-Part Opportunity Assessment Plan",
        width_inches=6.0
    )

    add_heading_2(doc, "Model 10-Mark Answer Breakdown (4 Core Sections)")
    add_bullet(doc, "Section 1: Product / Service Description: ", "Detailed problem definition; unique value proposition; proprietary features and intellectual property (patents, copyrights); competitor matrix and unique selling propositions (USPs).")
    add_bullet(doc, "Section 2: Assessment of the Opportunity: ", "Quantitative market sizing using the Concentric TAM / SAM / SOM model; 5-year historical and projected CAGR; target buyer persona demographics and psychographics; value chain profit margins.")
    add_bullet(doc, "Section 3: Entrepreneurial Self & Team Assessment: ", "Honest evaluation of founder motivation, technical domain expertise, leadership stamina, and identification of critical talent gaps requiring immediate recruitment.")
    add_bullet(doc, "Section 4: Venture Translation Roadmap: ", "Chronological milestone schedule; capital budget required per milestone; financing strategy (Bootstrapping vs Angel/VC vs Venture Debt).")

    add_image_with_caption(
        doc,
        "diagram_co2_tam_sam_som.png",
        "Concentric Market Sizing Model: TAM vs SAM vs SOM",
        width_inches=4.8
    )

    # --------------------------------------------------
    # TOPIC 8: INNOVATION IN ENTREPRENEURSHIP
    # --------------------------------------------------
    add_heading_1(doc, "TOPIC 8: INNOVATION IN ENTREPRENEURSHIP & IDEATION TECHNIQUES")
    add_paragraph(doc, "[Standard Exam Prompt: 'Discuss the role of Innovation in Entrepreneurship. Explain the 4 types of innovation and structured ideation techniques (SCAMPER & Synectics).' | Marks: 10]")

    add_callout(
        doc,
        text="Joseph Schumpeter established that Innovation is the engine of 'Creative Destruction'—incessantly revolutionizing economic structures from within. Schumpeter outlined 5 forms: (1) New product, (2) New production method, (3) New market, (4) New supply source, and (5) New industrial organization/monopoly.",
        title="SCHUMPETERIAN INNOVATION THEORY"
    )

    add_image_with_caption(
        doc,
        "diagram_innovation_matrix.png",
        "Innovation Typology Matrix: Technology Novelty vs Market Novelty",
        width_inches=5.6
    )

    add_heading_2(doc, "Model 10-Mark Answer Breakdown")
    add_bullet(doc, "1. The 4 Innovation Quadrants: ", "Incremental (iPhone 15), Radical (Commercial Aviation, mRNA), Disruptive (Netflix displacing Blockbuster), and Architectural (Desktop Copiers, Smartwatches).")
    add_bullet(doc, "2. Brainstorming (Alex Osborn's 4 Rules): ", "Strict ban on criticism; freewheeling wild ideas welcomed; large quantity sought; combinations and improvements encouraged.")
    add_bullet(doc, "3. SCAMPER Checklist Method: ", "Substitute materials, Combine functions, Adapt external ideas, Modify/Magnify scale, Put to other uses, Eliminate non-essentials, Reverse/Rearrange sequences.")
    add_bullet(doc, "4. Synectics Analogy Method: ", "Two-phase creative problem solving: Phase 1: Make the strange familiar (models); Phase 2: Make the familiar strange (personal, direct, symbolic, fantasy analogies).")
    add_bullet(doc, "5. Focus Groups & Heuristics (HIT): ", "8 to 14 participants led by a moderator to discover hidden needs; HIT matrix mapping intersecting product attributes to discover novel offerings.")

    # Save document
    filename = "MGT2003_Revision_Sheet_and_8_Important_Topics.docx"
    doc.save(filename)
    print(f"Generated {filename} successfully!")

if __name__ == '__main__':
    build_revision_doc()
