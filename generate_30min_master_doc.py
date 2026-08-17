import os
from docx.shared import Inches, Pt, RGBColor
from docx_builder_helper import (
    create_document, add_header_banner, add_heading_1, add_heading_2, 
    add_heading_3, add_paragraph, add_bullet, add_callout, 
    add_styled_table, add_image_with_caption
)

def build_30min_master_doc():
    doc = create_document()

    # Document Header Banner
    add_header_banner(
        doc,
        title_text="30-MINUTE PRE-EXAM MEGA REVISION & 10-MARK MASTER ANSWERS",
        subtitle_text="The Ultimate Last-Minute Revision Engine: Scholar Quotes, Mnemonics, Diagrams & Complete 10-Mark Model Blueprints",
        badge_text="MGT2003: TECHNOLOGY ENTREPRENEURSHIP • 30-MIN RAPID PRE-EXAM COMPENDIUM"
    )

    # ==========================================
    # SECTION 1: 5-MINUTE HIGH-SPEED MEMORY RECALL
    # ==========================================
    add_heading_1(doc, "SECTION 1: 5-MINUTE RAPID RECALL & FORMULA CHEATSHEET")
    add_paragraph(doc, "Read this section 10–15 minutes before the exam starts to lock in names, definitions, acronyms, and frameworks.")

    add_heading_2(doc, "1.1 Mandatory Scholar Quote Matrix (Quote Verbatim for +2 Marks)")
    headers_scholars = ["Theorist / Author", "Year", "Exact Academic Definition / Theoretical Anchor"]
    data_scholars = [
        ["Peter F. Drucker", "1985", "\"Innovation is the specific instrument of entrepreneurship; it is an act that endows resources with a new capacity to create wealth; innovation indeed creates a resource.\""],
        ["Richard Cantillon", "1755", "\"An entrepreneur is an economic agent who buys factors of production at certain (known) prices in order to combine them and sell at uncertain (unknown) prices in the future.\""],
        ["Joseph A. Schumpeter", "1934", "\"Dynamic innovation is the engine of Creative Destruction—incessantly revolutionizing economic structures from within by introducing novel factor combinations.\""],
        ["Gifford Pinchot III", "1978", "Coined 'Intrapreneur' in 'Intra-Corporate Entrepreneurship'—an employee given capital, labs, and autonomy to build new ventures inside a firm without personal financial risk."],
        ["David C. McClelland", "1961", "Identified the Psychological 'Need for Achievement' (N-Ach) as the primary driving motive; founders seek calculated risks, personal responsibility, and concrete feedback."],
        ["Alexander Osterwalder", "2010", "Architect of the 9-Building Block Business Model Canvas (BMC) for visual design, validation, and pivoting of business models."],
        ["Steve Blank", "2006", "Pioneer of Customer Development (Discovery -> Validation -> Creation -> Building) & defined the 5 traits of 'Earlyvangelists'."],
        ["Clarence Danhof", "1949", "Classified 4 entrepreneurial behavioral types based on risk/innovation: Innovative -> Imitative -> Fabian -> Drone."]
    ]
    add_styled_table(doc, headers_scholars, data_scholars, col_widths=[1.5, 0.7, 4.8])

    add_heading_2(doc, "1.2 High-Yield Exam Memory Mnemonics & Formulas")
    add_bullet(doc, "• 6 Functions of an Entrepreneur (I-R-O-D-M-F): ", "Innovation, Risk Assumption, Organizing Factors, Decision Making, Management (POSDCORB), Framing Challenges.")
    add_bullet(doc, "• 4 Pillars of Feasibility (T-E-O-S): ", "Technical Feasibility, Economic Feasibility, Operational Feasibility, Schedule Feasibility.")
    add_bullet(doc, "• 7 SCAMPER Ideation Prompts: ", "Substitute, Combine, Adapt, Modify/Magnify, Put to other uses, Eliminate/Minify, Reverse/Rearrange.")
    add_bullet(doc, "• 4 Rules of Alex Osborn's Brainstorming: ", "1. Zero criticism/judgment, 2. Freewheeling wild ideas welcomed, 3. Maximum quantity sought, 4. Combinations & improvements (piggybacking).")
    add_bullet(doc, "• 5 Traits of an Earlyvangelist: ", "Has painful problem -> Aware of it -> Actively searching -> Cobbled interim hack -> Has budget authority.")
    add_bullet(doc, "• 9 BMC Blocks: ", "Key Partners, Key Activities, Key Resources, Value Propositions, Customer Relationships, Channels, Customer Segments, Cost Structure, Revenue Streams.")
    add_bullet(doc, "• Synectics 2-Step Process (William Gordon): ", "Step 1: Make the strange familiar (models/analogies) -> Step 2: Make the familiar strange (personal, direct, symbolic, fantasy analogies).")

    # ==========================================
    # SECTION 2: COMPLETE 10-MARK EXAM BLUEPRINTS
    # ==========================================
    add_heading_1(doc, "SECTION 2: COMPLETE 10-MARK MODEL ANSWER BLUEPRINTS")
    add_paragraph(doc, "Every answer below is structured according to the universal 10-Mark Scoring Blueprint: (1) Exact Scholar Definition, (2) Visual Schematic / Flowchart, (3) 6–8 Numbered Core Points with Bold Subheadings, and (4) Real-World Corporate Case Study.")

    # ----------------------------------------------------
    # QUESTION 1: FUNCTIONS & ECONOMIC IMPORTANCE
    # ----------------------------------------------------
    add_heading_1(doc, "10-MARK ANSWER 1: FUNCTIONS & ECONOMIC IMPORTANCE OF ENTREPRENEURSHIP")
    add_paragraph(doc, "Exam Question: 'Define Entrepreneurship. Detail the 6 core functions of an entrepreneur and discuss the economic importance of entrepreneurship in a developing nation.' [10 Marks]")

    add_callout(
        doc,
        text="\"Entrepreneurship is the economic process where an opportunity is identified, evaluated, and exploited through creative factor combination, operating under uncertainty to realize sustainable profit and social value.\" — Peter Drucker & Richard Cantillon",
        title="1. SCHOLARLY DEFINITION & THEORETICAL ANCHOR"
    )

    add_image_with_caption(
        doc,
        "diagram_co1_functions.png",
        "Schematic: The 6 Core Strategic & Operational Functions of an Entrepreneur",
        width_inches=6.0
    )

    add_heading_2(doc, "2. The 6 Core Functions of an Entrepreneur")
    add_bullet(doc, "1. Schumpeterian Innovation: ", "Introducing novel goods, pioneering low-cost production techniques, tapping virgin market segments, or discovering alternative raw material inputs. Displaces obsolete market equilibria.")
    add_bullet(doc, "2. Risk Assumption & Uncertainty Absorption: ", "Acting as the shock absorber of economic turbulence. Unlike salaried managers, the founder invests equity and time without guaranteed wages, absorbing market volatility, inflation, and tech disruptions.")
    add_bullet(doc, "3. Factor Mobilization & Resource Combination: ", "Assembling and harmonizing the 4 classical production factors: Land (infrastructure/cloud), Labour (cross-functional technical talent), Capital (seed/VC/debt), and Enterprise (legal incorporation & governance).")
    add_bullet(doc, "4. High-Stakes Strategic Decision-Making: ", "Setting venture vectors under ambiguity—product-market fit, plant location, automation levels, pricing tiers, and capital dilution.")
    add_bullet(doc, "5. Managerial & Leadership Functions (POSDCORB): ", "Operationalizing strategy via Planning, Organizing, Staffing, Directing, Coordinating, Reporting, and Budgeting. Building high-performance, psychologically safe culture.")
    add_bullet(doc, "6. Problem Framing & Stakeholder Commitment: ", "Translating chaotic market friction into structured sprint milestones and maintaining team morale and investor trust during early cash crunches.")

    add_heading_2(doc, "3. Macroeconomic Importance of Entrepreneurship")
    add_bullet(doc, "• Large-Scale Employment Generation: ", "Directly creates jobs across skilled and unskilled labor, absorbing surplus workforce.")
    add_bullet(doc, "• Capital Formation & GDP Growth: ", "Mobilizes dormant domestic savings into productive industrial assets.")
    add_bullet(doc, "• Balanced Regional Development: ", "Establishes industrial hubs in Tier-2/Tier-3 cities, mitigating rural-to-urban migration.")
    add_bullet(doc, "• Catalyst for R&D: ", "Translates laboratory discoveries and academic patents into commercial consumer solutions.")

    add_callout(
        doc,
        text="Case Example: Ratan Tata's Tata Nano project re-engineered automotive supply chains and frugal manufacturing processes to create the world's most accessible personal passenger car, illustrating factor combination, social vision, and Schumpeterian innovation.",
        title="4. REAL-WORLD CORPORATE CASE STUDY"
    )

    # ----------------------------------------------------
    # QUESTION 2: COMPETENCIES & VALUES
    # ----------------------------------------------------
    add_heading_1(doc, "10-MARK ANSWER 2: ENTREPRENEURIAL COMPETENCIES & CORE VALUES")
    add_paragraph(doc, "Exam Question: 'What is an Entrepreneurial Competency? Detail the 8 core behavioral competencies, explain the 4 foundational values, and elaborate on the concept of an Overcomer.' [10 Marks]")

    add_callout(
        doc,
        text="An Entrepreneurial Competency is an underlying set of specialized Knowledge, practical Skills, Behavioral Traits, and Attitudes (KSAO) that enables a founder to navigate startup ambiguity and achieve superior venture performance (David McClelland Framework).",
        title="1. DEFINITIONS: COMPETENCY & VALUES"
    )

    add_image_with_caption(
        doc,
        "diagram_co1_competencies.png",
        "Schematic: Integrated Entrepreneurial Competency Model",
        width_inches=5.8
    )

    add_heading_2(doc, "2. The 8 Core Behavioral Competencies")
    add_bullet(doc, "1. Insatiable Curiosity: ", "Constantly scanning environments for friction, inefficiencies, and unmet customer desires.")
    add_bullet(doc, "2. Structured Experimentation: ", "Deploying Minimum Viable Products (MVPs) and scientific A/B tests to validate assumptions before capital deployment.")
    add_bullet(doc, "3. Cognitive Flexibility: ", "The agility to pivot product features or business models when empirical user data contradicts initial beliefs.")
    add_bullet(doc, "4. Fact-Based Decisive Judgment: ", "Synthesizing incomplete data and making crisp, courageous decisions without falling into analysis paralysis.")
    add_bullet(doc, "5. Calculated Risk Mitigation: ", "Refusing reckless gambling; systematically hedging downside risks and structuring staged milestone financing.")
    add_bullet(doc, "6. Comfort with Failure & Ambiguity (The 'Overcomer'): ", "Startups invariably face 3 to 4 existential crises. The founder treats failure as iterative learning data and perseveres relentlessly.")
    add_bullet(doc, "7. Cross-Functional Team Building: ", "Identifying personal knowledge gaps and assembling a high-performing founding team across engineering, product design, marketing, and finance.")
    add_bullet(doc, "8. Long-Term Strategic Vision: ", "Setting challenging stretch goals (David McClelland's N-Ach) and maintaining focus over a 5–10 year horizon.")

    add_image_with_caption(
        doc,
        "diagram_co1_values.png",
        "Schematic: The 4 Foundational Values Governing Entrepreneurial Behavior",
        width_inches=5.8
    )

    add_heading_2(doc, "3. The 4 Foundational Values")
    add_bullet(doc, "1. Innovativeness & Creative Distinction: ", "A philosophical commitment to creating differentiated value rather than settling for uninspired copying.")
    add_bullet(doc, "2. Independence & Autonomy (Internal Locus of Control): ", "Believing that one's destiny is shaped by one's own grit and actions rather than external luck or corporate bureaucracy.")
    add_bullet(doc, "3. Quest for Outstanding Achievement (N-Ach): ", "Deriving immense intrinsic satisfaction from mastery, competing against personal benchmarks, and relentless self-improvement.")
    add_bullet(doc, "4. Work Ethics, Dignity of Labour & Social Integrity: ", "Uncompromised transparency with investors and customers, fair worker compensation, and environmental sustainability.")

    # ----------------------------------------------------
    # QUESTION 3: ENTREPRENEUR vs INTRAPRENEUR vs EMPLOYEE
    # ----------------------------------------------------
    add_heading_1(doc, "10-MARK ANSWER 3: COMPARATIVE ANALYSIS: EMPLOYEE vs INTRAPRENEUR vs ENTREPRENEUR")
    add_paragraph(doc, "Exam Question: 'Compare and contrast an Entrepreneur, an Intrapreneur, and an Employee across 10 structural dimensions. Explain the origin and corporate significance of Intrapreneurship.' [10 Marks]")

    add_callout(
        doc,
        text="The term 'Intrapreneur' was coined by Gifford Pinchot III in 1978 in his seminal white paper 'Intra-Corporate Entrepreneurship'. An Intrapreneur is an employee within an established corporation who is given administrative freedom, dedicated capital, and corporate labs to develop new products or divisions without following conventional corporate red tape.",
        title="1. ORIGIN & DEFINITION OF INTRAPRENEURSHIP (GIFFORD PINCHOT III)"
    )

    add_image_with_caption(
        doc,
        "diagram_co1_entrepreneur_vs_intrapreneur.png",
        "Schematic: Triad Comparison Model (Employee vs Intrapreneur vs Entrepreneur)",
        width_inches=6.0
    )

    add_heading_2(doc, "2. Master 10-Dimension Comparative Matrix")
    headers_comp = ["Dimension", "Traditional Employee", "Corporate Intrapreneur", "Independent Entrepreneur"]
    data_comp = [
        ["1. Primary Objective", "Job security, steady income, routine career promotion", "Internal innovation, launching new business lines for parent firm", "Building an independent, scalable, viable commercial enterprise"],
        ["2. Capital Sourced", "Zero capital required", "Funded via corporate R&D budget", "Personal equity, founder debt, Angel & VC capital"],
        ["3. Financial Risk", "Zero personal financial liability", "Zero personal capital loss; job security usually maintained", "Total personal liability; potential equity wipeout & bankruptcy"],
        ["4. Degree of Autonomy", "Operates strictly within assigned hierarchy & SOPs", "Substantial operational autonomy within corporate guardrails", "Complete sovereign authority over all tactical & strategic vectors"],
        ["5. Resource Access", "Pre-allocated departmental assets", "Leverages parent corporation's massive labs, brand, channels & cash", "Must personally prospect, negotiate, and mobilize all resources"],
        ["6. Compensation Model", "Fixed monthly salary + routine overtime/bonuses", "Base salary + performance bonuses + intra-equity / venture upside", "Residual equity appreciation, enterprise dividends & capital gains"],
        ["7. Cost of Failure", "Adverse performance review or potential job change", "Project cancellation; financial loss absorbed as corporate R&D write-off", "Personal debt, loss of personal wealth, reputational fallout"],
        ["8. Job Role Scope", "Rigid, specialized, and predefined job description", "Proactively redefines and expands own project scope", "Wears every hat: from visionary CEO to operational janitor"],
        ["9. Decision Speed", "Slow; bound by administrative approval layers", "Moderate; subject to corporate steering committees", "Rapid; immediate execution based on founder intuition/data"],
        ["10. Classic Cases", "Corporate Managers, functional leads", "Ken Kutaragi (Sony PlayStation), Spencer Silver (3M Post-It)", "Steve Jobs (Apple), Elon Musk (Tesla), Jeff Bezos (Amazon)"]
    ]
    add_styled_table(doc, headers_comp, data_comp, col_widths=[1.2, 1.8, 2.0, 2.0])

    add_callout(
        doc,
        text="Classic Case: Ken Kutaragi developed the proprietary sound chip and PlayStation console inside Sony despite severe executive pushback. Sony backed him with corporate capital, resulting in Sony's most profitable business division.",
        title="3. REAL-WORLD CORPORATE CASE STUDY"
    )

    # ----------------------------------------------------
    # QUESTION 4: THE 7-STAGE ENTREPRENEURSHIP PROCESS
    # ----------------------------------------------------
    add_heading_1(doc, "10-MARK ANSWER 4: THE ENTREPRENEURSHIP PROCESS & JOURNEY")
    add_paragraph(doc, "Exam Question: 'Explain the 7 sequential stages of the entrepreneurial process from ideation to scaling with a detailed lifecycle flowchart.' [10 Marks]")

    add_image_with_caption(
        doc,
        "diagram_co2_process_journey.png",
        "Process Flowchart: The 7 Sequential Stages of Venture Creation",
        width_inches=6.0
    )

    add_heading_2(doc, "The 7 Sequential Stages of Venture Development")
    add_bullet(doc, "Stage 1: Environmental Scanning & Idea Generation: ", "Screening market anomalies, technological advances, and lifestyle shifts across 16 ideation sources.")
    add_bullet(doc, "Stage 2: Opportunity Identification & Screening: ", "Filtering raw ideas using economic demand analysis, raw material access, and competitive gap assessments.")
    add_bullet(doc, "Stage 3: Comprehensive Feasibility Analysis (TEOS): ", "Evaluating the 4 Pillars (Technical, Economic, Operational, and Schedule - TEOS) to determine viability.")
    add_bullet(doc, "Stage 4: Business Model & Formal Business Plan: ", "Drafting the 9-block Business Model Canvas and authoring the 10-section comprehensive Business Plan.")
    add_bullet(doc, "Stage 5: Customer Discovery & Validation (Steve Blank): ", "Testing problem, solution, and pricing hypotheses with Earlyvangelists using Minimum Viable Products (MVPs).")
    add_bullet(doc, "Stage 6: Resource Mobilization & Team Assembly: ", "Securing seed capital (Angel/VC), filing intellectual property, and hiring core co-founders and engineering talent.")
    add_bullet(doc, "Stage 7: Venture Launch, Customer Creation & Scaling: ", "Executing aggressive go-to-market strategies, optimizing customer acquisition costs (CAC), and expanding capacity.")

    # ----------------------------------------------------
    # QUESTION 5: 16 SOURCES OF IDEAS & SCAMPER
    # ----------------------------------------------------
    add_heading_1(doc, "10-MARK ANSWER 5: 16 SOURCES OF IDEAS & STRUCTURED IDEATION TECHNIQUES")
    add_paragraph(doc, "Exam Question: 'Discuss the 16 recognized sources of new business ideas. Detail the 4 rules of Brainstorming and the SCAMPER creative ideation checklist.' [10 Marks]")

    add_image_with_caption(
        doc,
        "diagram_co2_16_sources.png",
        "Schematic: 16 Sources of New Business Ideas (External vs Structured Ideation)",
        width_inches=6.0
    )

    add_heading_2(doc, "1. The 16 Recognized Sources of Business Ideas")
    add_bullet(doc, "• 7 External Market Sources: ", "(1) Prospective/Current Customers, (2) Existing Competitor Gaps, (3) Distribution Channels, (4) Government/Patent Gazettes, (5) Industrial Financial Agencies, (6) R&D Laboratories, (7) Trade Shows & Expos.")
    add_bullet(doc, "• 9 Structured Ideation Techniques: ", "(8) Focus Groups (FGD), (9) Brainstorming (Alex Osborn), (10) Collective Notebook Method, (11) Heuristic Ideation (HIT), (12) Value Analysis, (13) Checklist (SCAMPER), (14) Synectics (William Gordon), (15) Market Gap Analysis, (16) Lifestyle/Psychographic Analysis (AIO).")

    add_heading_2(doc, "2. Alex Osborn's 4 Mandatory Rules of Brainstorming")
    add_bullet(doc, "1. Strict Ban on Criticism: ", "Zero negative comments or evaluation during ideation to ensure psychological safety.")
    add_bullet(doc, "2. Freewheeling Welcomed: ", "Wild, unconventional ideas are actively encouraged; it is easier to tame a wild idea than invent a new one.")
    add_bullet(doc, "3. Maximum Quantity Sought: ", "The greater the volume of ideas generated, the higher the mathematical probability of high-yield breakthroughs.")
    add_bullet(doc, "4. Combination & Piggybacking: ", "Participants build upon, combine, and improve the ideas proposed by other group members.")

    add_image_with_caption(
        doc,
        "diagram_co2_scamper.png",
        "Schematic: The SCAMPER Creative Ideation Checklist Framework",
        width_inches=5.8
    )

    add_heading_2(doc, "3. SCAMPER Framework Detailed")
    add_bullet(doc, "• S (Substitute): ", "Swap materials, components, processes, or suppliers (e.g., plastic for metal in automobiles).")
    add_bullet(doc, "• C (Combine): ", "Merge distinct features, functions, or dual services (e.g., smartphone combining camera, GPS, and phone).")
    add_bullet(doc, "• A (Adapt): ", "Borrow solutions from adjacent industries or nature (e.g., Velcro inspired by plant burrs).")
    add_bullet(doc, "• M (Modify / Magnify): ", "Add extra features, increase scale, thicken, or exaggerate (e.g., double-decker buses, extra warranty).")
    add_bullet(doc, "• P (Put to Other Uses): ", "Repurpose byproduct or target completely new user group (e.g., Arm & Hammer baking soda as deodorizer).")
    add_bullet(doc, "• E (Eliminate / Minify): ", "Streamline, remove non-essential parts, simplify (e.g., wireless earphones removing cables).")
    add_bullet(doc, "• R (Reverse / Rearrange): ", "Invert sequence, reverse cause-effect, flip layout (e.g., fast food pay-before-eating model).")

    # ----------------------------------------------------
    # QUESTION 6: BUSINESS OPPORTUNITY & THUNDERBIRD PLAN
    # ----------------------------------------------------
    add_heading_1(doc, "10-MARK ANSWER 6: BUSINESS OPPORTUNITY IDENTIFICATION & ASSESSMENT")
    add_paragraph(doc, "Exam Question: 'Differentiate between an Idea and an Opportunity. Explain the 5 evaluation factors and detail the Thunderbird 4-Part Opportunity Assessment Plan with TAM/SAM/SOM market sizing.' [10 Marks]")

    add_callout(
        doc,
        text="A Business Opportunity is an attractive, durable, timely, and anchored proposition that creates value for buyers by eliminating painful friction at a price that yields sustainable commercial profit.",
        title="1. CORE DEFINITION"
    )

    add_heading_2(doc, "2. Idea vs. Opportunity Distinction")
    add_paragraph(doc, "An Idea is an unproven mental thought with unknown market demand. An Opportunity is a validated proposition backed by customer willingness to pay, attractive market size, high margins, and defensible competitive barriers.")

    add_image_with_caption(
        doc,
        "diagram_co2_opportunity_assessment.png",
        "Schematic: The Thunderbird 4-Part Opportunity Assessment Plan",
        width_inches=6.0
    )

    add_heading_2(doc, "3. The 4 Sections of the Thunderbird Plan")
    add_bullet(doc, "Section 1: Product / Service Description: ", "Precise customer pain points eliminated; proprietary intellectual property (patents, trade secrets); competitive matrix highlighting unique differentiators.")
    add_bullet(doc, "Section 2: Assessment of the Opportunity: ", "Quantitative market sizing (TAM, SAM, SOM); 5-year historical and projected CAGR; target buyer persona psychographics.")
    add_bullet(doc, "Section 3: Entrepreneurial Self & Team Assessment: ", "Founder motivation, technical domain expertise, leadership stamina, and critical talent gaps.")
    add_bullet(doc, "Section 4: Venture Translation Roadmap: ", "Chronological milestone execution schedule; capital required per milestone; financing strategy.")

    add_image_with_caption(
        doc,
        "diagram_co2_tam_sam_som.png",
        "Concentric Market Sizing Framework: TAM (Total Addressable) vs SAM (Serviceable) vs SOM (Obtainable)",
        width_inches=4.8
    )

    # ----------------------------------------------------
    # QUESTION 7: CUSTOMER DISCOVERY & VALIDATION
    # ----------------------------------------------------
    add_heading_1(doc, "10-MARK ANSWER 7: STEVE BLANK'S CUSTOMER DEVELOPMENT MODEL")
    add_paragraph(doc, "Exam Question: 'Explain Steve Blank's Customer Development Model with emphasis on Customer Discovery and Customer Validation. Detail the 5 traits of an Earlyvangelist.' [10 Marks]")

    add_image_with_caption(
        doc,
        "diagram_co2_customer_discovery_validation.png",
        "Process Flowchart: Steve Blank 4-Stage Customer Development Model",
        width_inches=6.0
    )

    add_heading_2(doc, "1. The 4 Stages of Customer Development")
    add_bullet(doc, "Phase 1: Customer Discovery: ", "Testing founder assumptions about customer problems before building products. Formulate 4 hypotheses (Problem, Solution, Price, GTM) and 'Get Out of the Building' for qualitative interviews.")
    add_bullet(doc, "Phase 2: Customer Validation: ", "Proving that the business model is repeatable and scalable by securing actual paying orders for the Minimum Viable Product (MVP) from Earlyvangelists.")
    add_bullet(doc, "Phase 3: Customer Creation: ", "Scaling user acquisition by pouring marketing capital into validated sales funnels to create end-user demand.")
    add_bullet(doc, "Phase 4: Company Building: ", "Transitioning from informal agile project teams to structured, formalized executive departments (Operations, Sales, HR).")

    add_callout(
        doc,
        text="Steve Blank defines an 'Earlyvangelist' through 5 essential traits: (1) Has a painful problem, (2) Is fully aware of having the problem, (3) Is actively searching for a solution with a defined timetable, (4) Has cobbled together an interim patchwork fix, and (5) Has dedicated budget authority to buy a novel solution immediately.",
        title="2. STEVE BLANK'S 5 CHARACTERISTICS OF AN EARLYVANGELIST"
    )

    # ----------------------------------------------------
    # QUESTION 8: FEASIBILITY STUDY vs BUSINESS PLAN
    # ----------------------------------------------------
    add_heading_1(doc, "10-MARK ANSWER 8: FEASIBILITY STUDY (4 PILLARS) vs BUSINESS PLAN")
    add_paragraph(doc, "Exam Question: 'Explain the 4 pillars of a Feasibility Study (TEOS). Compare a Feasibility Study with a formal Business Plan and outline the 10 core sections of a Business Plan.' [10 Marks]")

    add_image_with_caption(
        doc,
        "diagram_co2_feasibility_pillars.png",
        "Schematic: The 4 Core Pillars of a Feasibility Study (TEOS)",
        width_inches=5.8
    )

    add_heading_2(doc, "1. The 4 Pillars of Feasibility (TEOS)")
    add_bullet(doc, "1. Technical Feasibility: ", "Evaluates engineering doability, hardware availability, software architecture, manufacturing capabilities, and IP freedom to operate.")
    add_bullet(doc, "2. Economic / Financial Feasibility: ", "Detailed cost-benefit analysis evaluating tangible costs (machinery, rent), intangible costs (turnover, brand risk), ROI, NPV, IRR, and Break-Even Point (BEP).")
    add_bullet(doc, "3. Operational Feasibility: ", "Assesses organizational fit, user adoption friction, change management hurdles, labor relations, and regulatory compliance.")
    add_bullet(doc, "4. Schedule Feasibility: ", "Determines whether the product can be built and launched within the competitive market window before incumbent preemption.")

    add_heading_2(doc, "2. Head-to-Head Comparison: Feasibility Study vs Business Plan")
    headers_feas = ["Feature / Dimension", "Feasibility Study", "Formal Business Plan"]
    data_feas = [
        ["Core Question Answered", "'Will this venture concept work?' (Doability & Viability)", "'How will we make this business work?' (Execution Roadmap)"],
        ["Chronological Stage", "Conducted BEFORE the business plan is drafted", "Prepared AFTER feasibility is objectively proven positive"],
        ["Target Audience", "Founders, advisory board, early angel investors", "Commercial banks, VC firms, executive leadership team"],
        ["Nature of Content", "Scenario testing, objective investigation, Go/No-Go filter", "Operational blueprint, marketing strategy, pro-forma financials"],
        ["Primary Outcome", "Decision to Proceed, Pivot, or Abandon", "Strategic operational roadmap to deploy capital and achieve scale"]
    ]
    add_styled_table(doc, headers_feas, data_feas, col_widths=[1.8, 2.6, 2.6])

    add_image_with_caption(
        doc,
        "diagram_co2_business_plan_sections.png",
        "Schematic: 10 Core Building Blocks of a Business Plan",
        width_inches=6.0
    )

    # Save document
    filename = "MGT2003_30Min_PreExam_Revision_and_10Mark_Master.docx"
    doc.save(filename)
    print(f"Generated {filename} successfully!")

if __name__ == '__main__':
    build_30min_master_doc()
