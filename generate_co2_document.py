import os
from docx.shared import Inches, Pt, RGBColor
from docx_builder_helper import (
    create_document, add_header_banner, add_heading_1, add_heading_2, 
    add_heading_3, add_paragraph, add_bullet, add_callout, 
    add_styled_table, add_image_with_caption
)

def build_co2_doc():
    doc = create_document()

    # Document Header Banner
    add_header_banner(
        doc,
        title_text="MODULE 2 (CO2): THE ENTREPRENEURSHIP JOURNEY",
        subtitle_text="Opportunity Engineering, Structured Ideation, Customer Discovery, Feasibility & Business Planning",
        badge_text="MGT2003: TECHNOLOGY ENTREPRENEURSHIP • UNIT 2 COMPREHENSIVE GUIDE"
    )

    # Section 1: The Entrepreneurial Journey & Process
    add_heading_1(doc, "1. THE ENTREPRENEURSHIP JOURNEY & PROCESS")
    add_paragraph(doc, "The entrepreneurial journey is an iterative, non-linear, and disciplined progression that navigates extreme market ambiguity to create a commercially scalable venture. Rather than an overnight leap, successful founders move through structured stages of ideation, screening, scientific customer discovery, feasibility modeling, and execution.")

    add_image_with_caption(
        doc,
        "diagram_co2_process_journey.png",
        "The 7 Sequential Stages of the Entrepreneurial Journey and Venture Creation Process",
        width_inches=6.2
    )

    add_heading_2(doc, "The 7 Stages of Venture Development")
    add_bullet(doc, "Stage 1: Environmental Scanning & Idea Generation: ", "Uncovering market friction, unmet consumer needs, technological shifts, and regulatory changes across diverse ideation channels.")
    add_bullet(doc, "Stage 2: Opportunity Identification & Screening: ", "Filtering raw ideas to extract true commercial opportunities with paying customer willingness, market defensibility, and strong unit economics.")
    add_bullet(doc, "Stage 3: Comprehensive Feasibility Analysis (TEOS): ", "Conducting rigorous objective evaluations across Technical, Economic/Financial, Operational, and Schedule dimensions to answer: 'Will this venture work?'")
    add_bullet(doc, "Stage 4: Business Model Formulation & Formal Business Plan: ", "Constructing the 9-block Business Model Canvas and authoring the 10-section formal investor Business Plan.")
    add_bullet(doc, "Stage 5: Customer Discovery & Validation (Steve Blank): ", "Testing foundational problem-solution and pricing hypotheses in the field with 'Earlyvangelists' before manufacturing final product versions.")
    add_bullet(doc, "Stage 6: Resource Mobilization & Team Assembly: ", "Securing seed capital (Angel/VC/Debt), filing intellectual property (patents/trademarks), and recruiting co-founders and core engineering/sales leads.")
    add_bullet(doc, "Stage 7: Venture Launch, Customer Creation & Scaling: ", "Executing formal go-to-market marketing, optimizing sales funnels, managing working capital, and scaling operational capacity.")

    # Section 2: Innovation & 16 Sources of New Business Ideas
    add_heading_1(doc, "2. INNOVATIVE IDEAS & THE 16 SOURCES OF NEW BUSINESS IDEAS")
    add_paragraph(doc, "High-potential business ideas do not arise randomly; they stem from systematic environmental observation and structured creative ideation methodologies. Academic entrepreneurship recognizes 16 foundational sources, categorized into 7 External Market Sources and 9 Structured Ideation Techniques:")

    add_image_with_caption(
        doc,
        "diagram_co2_16_sources.png",
        "The 16 Recognized Sources of New Business Ideas (External vs Structured Ideation)",
        width_inches=6.2
    )

    add_heading_2(doc, "2.1 External / Market Sources (7 Sources)")
    add_bullet(doc, "1. Prospective & Existing Customers: ", "Listening to daily friction, unfulfilled desires, product return reasons, and warranty feedback. Customers are the ultimate source of demand-driven product enhancements.")
    add_bullet(doc, "2. Existing Organizations & Competitor Gaps: ", "Analyzing competitor shortcomings, 1-star product reviews, high break-even pricing, or neglected geographic/demographic sub-markets.")
    add_bullet(doc, "3. Distribution Channel Members: ", "Dealers, distributors, and retailers who interact directly with retail buyers daily and understand purchasing resistance and missing category options.")
    add_bullet(doc, "4. Government & Patent Gazettes: ", "Monitoring Patent Office disclosures (uncommercialized patents), national Five-Year development plans, renewable energy mandates, and industrial subsidies.")
    add_bullet(doc, "5. Financial & Industrial Development Agencies: ", "State financial corporations and chamber of commerce feasibility reports highlighting capital-starved, high-growth industrial sectors.")
    add_bullet(doc, "6. Formal & Informal R&D: ", "Breakthroughs emerging from formal university/corporate laboratories or grassroots informal tinkering in private workshops.")
    add_bullet(doc, "7. Trade Shows, Industrial Fairs & Expos: ", "International trade expos displaying advanced machinery, novel materials, and automated production processes suitable for local adaptation.")

    add_heading_2(doc, "2.2 Structured Creative Ideation Techniques (9 Methods)")
    add_bullet(doc, "8. Focus Group Discussions (FGD): ", "A trained moderator facilitates an open, interactive session with 8 to 14 participants to probe deeply into unmet lifestyle and functional product needs.")
    add_bullet(doc, "9. Brainstorming (Alex Osborn's 4 Rules): ", "Group ideation governed by strict psychological safety: (a) Zero criticism/judgment allowed, (b) Freewheeling & wild ideas encouraged, (c) High quantity of ideas demanded, (d) Combination and piggybacking on others' ideas.")
    add_bullet(doc, "10. Collective Notebook Method: ", "Participants carry a pocket notebook, recording 1 to 3 spontaneous ideas daily for 30 days, followed by a consolidated synthesis session.")
    add_bullet(doc, "11. Heuristic Ideation Technique (HIT): ", "Matrix-based mapping that lists all relevant attributes of two distinct product classes and systematically generates every possible combination to create novel offerings.")
    add_bullet(doc, "12. Value Analysis Method: ", "Systematic evaluation of every component within an existing product to determine whether identical performance can be engineered at significantly lower cost.")
    add_bullet(doc, "13. Checklist Method (SCAMPER): ", "A 7-prompt creative trigger framework designed to generate product variations and process innovations.")
    add_bullet(doc, "14. Synectics Method (William J.J. Gordon): ", "Creative problem solving through analogy across two stages: Stage 1: Make the strange familiar (simplify through models); Stage 2: Make the familiar strange (use personal, symbolic, direct, and fantasy analogies).")
    add_bullet(doc, "15. Market Gap Analysis: ", "Quantitative analytical scanning to identify industrial niches where aggregate customer demand significantly exceeds existing market supply.")
    add_bullet(doc, "16. Lifestyle / Psychographic Analysis: ", "Tracking macro shifts in consumer Activities, Interests, and Opinions (AIO), such as health consciousness, remote work, or eco-sustainability.")

    add_image_with_caption(
        doc,
        "diagram_co2_scamper.png",
        "The SCAMPER Creative Ideation Framework (Substitute, Combine, Adapt, Modify, Put to other uses, Eliminate, Reverse)",
        width_inches=6.0
    )

    # Section 3: Innovation Theories & Typology
    add_heading_1(doc, "3. INNOVATION THEORIES & TYPOLOGY")
    add_paragraph(doc, "Innovation is the specific commercial engine of entrepreneurship. It converts theoretical knowledge and technological inventions into commercially viable, market-adopted products.")

    add_callout(
        doc,
        text="Joseph Schumpeter defined innovation as 'Creative Destruction'—the process of industrial mutation that incessantly revolutionizes the economic structure from within, incessantly destroying the old one, incessantly creating a new one. Schumpeter identified 5 distinct forms: (1) Introduction of a new good, (2) Introduction of a new method of production, (3) Opening of a new market, (4) Conquering a new source of raw material supply, and (5) Creating a new organization/monopoly.",
        title="JOSEPH SCHUMPETER'S THEORY OF ECONOMIC INNOVATION (1934)"
    )

    add_image_with_caption(
        doc,
        "diagram_innovation_matrix.png",
        "Innovation Typology Matrix: Technology Novelty vs Market / Business Model Novelty",
        width_inches=5.8
    )

    add_heading_2(doc, "The 4 Types of Innovation")
    add_bullet(doc, "1. Incremental Innovation: ", "Existing Technology in Existing Market. Small, continuous improvements to existing products (e.g., iPhone 14 to iPhone 15, Gillette adding extra blades).")
    add_bullet(doc, "2. Radical / Breakthrough Innovation: ", "New Technology creating a Completely New Market. Transformational inventions that create entirely new industrial verticals (e.g., Commercial Airplane, The Internet, mRNA Vaccines).")
    add_bullet(doc, "3. Disruptive Innovation (Clayton Christensen): ", "New Technology entering the bottom of an Existing Market with a simpler, more affordable offering, eventually displacing incumbent market leaders (e.g., Netflix displacing Blockbuster, Digital Photography displacing Kodak).")
    add_bullet(doc, "4. Architectural Innovation: ", "Existing Technology applied to a New Market/Architecture. Reconfiguring established components in a novel way (e.g., Desktop Copiers vs mainframe copiers, Smartwatches combining microprocessors with horology).")

    # Section 4: Opportunity Identification & Assessment
    add_heading_1(doc, "4. BUSINESS OPPORTUNITY: IDENTIFICATION & ASSESSMENT")
    add_paragraph(doc, "An 'Idea' is merely a creative mental thought; an 'Opportunity' is an attractive, durable, timely business proposition with proven commercial viability and paying customer demand.")

    add_heading_2(doc, "4.1 The 4 Pathways to Opportunity Discovery")
    add_bullet(doc, "1. Listening to Potential Leads & Lost Prospects: ", "Identifying why prospective clients refused existing competitor products—uncovering missing features or overpriced tiers.")
    add_bullet(doc, "2. Deep Listening to Current Customers: ", "Understanding secondary friction points, workflow bottlenecks, and integration struggles experienced with current products.")
    add_bullet(doc, "3. Rigorous Competitor Landscape Auditing: ", "Mapping competitor feature matrices to exploit customer service voids, negative online reviews, and rigid contracts.")
    add_bullet(doc, "4. Tracking Macro Industry Trends: ", "Capitalizing on PESTLE shifts (Political regulations, Economic cycles, Social demographics, Tech advances, Legal updates, Environmental standards).")

    add_heading_2(doc, "4.2 Critical Factors in Evaluating Business Opportunities")
    headers_factors = ["Evaluation Factor", "Analytical Questions for Founders", "Strategic Risk Checked"]
    data_factors = [
        ["1. Internal Demand Analysis", "What is the per capita income, addressable population, disposable income, and 5-year CAGR?", "Prevents launching in stagnant or shrinking demand markets."],
        ["2. Raw Material Security", "Are critical components, chips, or materials available locally at stable pricing year-round?", "Prevents catastrophic supply chain disruptions and margin collapses."],
        ["3. External Govt Support", "Are there state capital subsidies, tax holidays (e.g., SEZ/Startup India), or regulatory waivers?", "Maximizes capital runway and minimizes regulatory compliance hurdles."],
        ["4. Internal Competence", "Does the founding team possess deep domain, engineering, and sales capability in this space?", "Prevents 'founder-opportunity mismatch' and costly outsourcing."],
        ["5. Risk-Reward Profile", "What is the capital expenditure, break-even period, gross margin, and downside liquidation value?", "Ensures acceptable return on investment (ROI) relative to risk."]
    ]
    add_styled_table(doc, headers_factors, data_factors, col_widths=[1.8, 3.2, 2.0])

    # Section 5: The Opportunity Assessment Plan (Thunderbird Model)
    add_heading_1(doc, "5. THE OPPORTUNITY ASSESSMENT PLAN (THUNDERBIRD 4-PART MODEL)")
    add_paragraph(doc, "Unlike a formal 40-page Business Plan, an Opportunity Assessment Plan is a lean, 4-part screening document designed to evaluate opportunity viability before expending resources on extensive business planning.")

    add_image_with_caption(
        doc,
        "diagram_co2_opportunity_assessment.png",
        "The Thunderbird 4-Part Opportunity Assessment Plan Architecture",
        width_inches=6.2
    )

    add_heading_2(doc, "Detailed Breakdown of the 4 Sections")
    add_bullet(doc, "Section 1: Product / Service Description: ", "Clear definition of the value proposition; precise customer pain points eliminated; proprietary intellectual property (patents, trade secrets); competitive matrix highlighting unique differentiators.")
    add_bullet(doc, "Section 2: Assessment of the Opportunity: ", "Quantitative market sizing (TAM, SAM, SOM); 5-year historical and projected industry CAGR; target buyer persona psychographics; identification of value chain margins.")
    add_bullet(doc, "Section 3: Entrepreneurial Self & Team Assessment: ", "Honest evaluation of founder motivation, domain expertise, stamina, network access, and identification of critical skill gaps requiring immediate hiring.")
    add_bullet(doc, "Section 4: Venture Translation Roadmap: ", "Sequential milestone execution schedule; capital requirement per milestone; financing strategy (Bootstrapping vs Angel/VC vs Debt).")

    add_image_with_caption(
        doc,
        "diagram_co2_tam_sam_som.png",
        "Concentric Market Sizing Framework: TAM (Total Addressable) vs SAM (Serviceable) vs SOM (Obtainable)",
        width_inches=5.0
    )

    # Section 6: Customer Discovery & Validation (Steve Blank)
    add_heading_1(doc, "6. CUSTOMER DISCOVERY & VALIDATION (STEVE BLANK FRAMEWORK)")
    add_paragraph(doc, "Silicon Valley pioneer Steve Blank revolutionized entrepreneurship through the Customer Development Model, emphasizing that startups fail not from a lack of product development, but from a lack of customers.")

    add_image_with_caption(
        doc,
        "diagram_co2_customer_discovery_validation.png",
        "Steve Blank's 4-Stage Customer Development Model (Discovery, Validation, Creation, Company Building)",
        width_inches=6.2
    )

    add_heading_2(doc, "6.1 Customer Discovery: Testing Hypotheses")
    add_paragraph(doc, "Founders formulate 4 core hypotheses and 'Get Out of the Building' to conduct qualitative user interviews without attempting to pitch:")
    add_bullet(doc, "• Problem Hypothesis: ", "Is this an urgent, high-friction problem that customers actively care about?")
    add_bullet(doc, "• Solution Hypothesis: ", "Does our proposed feature set adequately solve the problem in the customer's eyes?")
    add_bullet(doc, "• Price/Value Hypothesis: ", "Are customers willing and able to pay the proposed price point to resolve the pain?")
    add_bullet(doc, "• Go-To-Market Hypothesis: ", "How do customers discover, evaluate, purchase, and receive products in this space?")

    add_heading_2(doc, "6.2 Customer Validation: Selling to Earlyvangelists")
    add_paragraph(doc, "Customer Validation proves whether the business model is repeatable and scalable across 4 stages: (1) Get Ready to Sell, (2) Sell to Earlyvangelists using an MVP, (3) Develop Positioning, and (4) Verify/Pivot.")

    add_callout(
        doc,
        text="An 'Earlyvangelist' is a visionary customer possessing 5 distinct traits: (1) Has a severe, painful problem, (2) Is fully aware of having the problem, (3) Is actively searching for a solution with a defined timetable, (4) Has cobbled together an interim patchwork fix, and (5) Has dedicated budget authority to buy a novel solution immediately.",
        title="STEVE BLANK'S 5 CHARACTERISTICS OF AN EARLYVANGELIST"
    )

    # Section 7: Feasibility Study vs Business Plan
    add_heading_1(doc, "7. FEASIBILITY STUDY (4 PILLARS) vs BUSINESS PLAN")
    add_paragraph(doc, "A Feasibility Study evaluates the objective viability of a venture concept ('Will it work?'), whereas a Business Plan outlines the execution strategy ('How will we make it work?').")

    add_image_with_caption(
        doc,
        "diagram_co2_feasibility_pillars.png",
        "The 4 Core Pillars of a Feasibility Study (Technical, Economic, Operational, Schedule - TEOS)",
        width_inches=6.0
    )

    add_heading_2(doc, "The 4 Pillars of Feasibility (TEOS)")
    add_bullet(doc, "1. Technical Feasibility: ", "Evaluates engineering doability, hardware availability, software architecture, manufacturing capabilities, and IP freedom to operate.")
    add_bullet(doc, "2. Economic / Financial Feasibility: ", "Detailed cost-benefit analysis evaluating tangible costs (machinery, rent), intangible costs (turnover, brand risk), ROI, NPV, IRR, and Break-Even Point (BEP).")
    add_bullet(doc, "3. Operational Feasibility: ", "Assesses organizational fit, user adoption friction, change management hurdles, labor relations, and regulatory compliance.")
    add_bullet(doc, "4. Schedule Feasibility: ", "Determines whether the product can be built and launched within the competitive market window before incumbent preemption.")

    add_heading_2(doc, "Head-to-Head Comparison: Feasibility Study vs Business Plan")
    headers_feas = ["Feature / Dimension", "Feasibility Study", "Formal Business Plan"]
    data_feas = [
        ["Core Question Answered", "'Will this venture concept work?' (Doability & Viability)", "'How will we make this business work?' (Execution Roadmap)"],
        ["Chronological Stage", "Conducted BEFORE the business plan is drafted", "Prepared AFTER feasibility is objectively proven positive"],
        ["Target Audience", "Founders, advisory board, early angel investors", "Commercial banks, VC firms, executive leadership team"],
        ["Nature of Content", "Scenario testing, objective investigation, Go/No-Go filter", "Operational blueprint, marketing strategy, pro-forma financials"],
        ["Primary Outcome", "Decision to Proceed, Pivot, or Abandon", "Strategic operational roadmap to deploy capital and achieve scale"]
    ]
    add_styled_table(doc, headers_feas, data_feas, col_widths=[1.8, 2.6, 2.6])

    # Section 8: Business Plan Preparation & Execution Challenges
    add_heading_1(doc, "8. BUSINESS PLAN PREPARATION & EXECUTION CHALLENGES")
    add_paragraph(doc, "A formal Business Plan is a written document detailing a company's operational, marketing, organizational, and financial strategy to achieve short- and long-term milestones.")

    add_image_with_caption(
        doc,
        "diagram_co2_business_plan_sections.png",
        "The 10 Standard Core Sections of a Comprehensive Business Plan",
        width_inches=6.2
    )

    add_heading_2(doc, "The 10 Standard Sections Explained")
    add_bullet(doc, "1. Title Page & NDA: ", "Company name, registered address, founder contacts, corporate logo, date, and confidentiality notice.")
    add_bullet(doc, "2. Executive Summary (Written Last, Max 2 Pages): ", "High-level summary of company vision, unique value proposition, target market, financial ask, and founder credentials.")
    add_bullet(doc, "3. Industry Overview: ", "Macro-environmental trends, industry CAGR, regulatory constraints, and competitor landscape.")
    add_bullet(doc, "4. Market Analysis: ", "TAM, SAM, SOM sizing, customer demand drivers, market share distribution, and buyer persona.")
    add_bullet(doc, "5. Sales & Marketing Plan: ", "Pricing architecture, 4Ps (Product, Price, Place, Promotion), sales funnels, and distribution agreements.")
    add_bullet(doc, "6. Management & Organization Plan: ", "Organizational chart, founder bios, advisory board, staffing projections, and equity compensation tables.")
    add_bullet(doc, "7. Operating & Technical Plan: ", "Physical facilities, manufacturing processes, supply chain logistics, inventory management, and IT tech stack.")
    add_bullet(doc, "8. Customer Segmentation: ", "Demographic, geographic, psychographic, and behavioral criteria of targeted customer segments.")
    add_bullet(doc, "9. Financial Plan: ", "3 to 5-year pro-forma Income Statements, Balance Sheets, Cash Flow statements, Break-Even Analysis, and Capital Payback period.")
    add_bullet(doc, "10. Appendices & Exhibits: ", "Product blueprints, Letters of Intent (LOIs), patent filings, promoter credit histories, and survey data.")

    add_heading_2(doc, "11 Major Challenges in Preparing and Executing a Business Plan")
    challenges = [
        "1. Overcoming Blank Page Syndrome: Starting friction, analysis paralysis, and fear of failure.",
        "2. Financial Forecasting Uncertainty: Projecting multi-year revenues/costs for an unproven business model.",
        "3. Defining Precise Demographics: Pinpointing exact target persona boundaries rather than broad market assumptions.",
        "4. Technological Disruptions: Rapid shifts in tech (AI, cloud, mobile) rendering business models obsolete.",
        "5. Maintaining Conciseness: Keeping documents crisp, executive-ready, and readable.",
        "6. Compelling Storytelling: Weaving dry financial data with visionary emotional appeal for investors.",
        "7. Setting Realistic Goals: Formulating grounded, achievable Key Performance Indicators (KPIs).",
        "8. Overcoming Confirmation Bias: Objectively challenging founder assumptions regarding pricing and demand.",
        "9. Balancing Structure and Agility: Making plans rigid enough for discipline yet flexible for agile pivots.",
        "10. Proving Sustainable Monetization: Demonstrating that customer enthusiasm translates into paying cash margins.",
        "11. Closing the Execution Gap: Preventing the completed plan from becoming an ignored paperweight."
    ]
    for ch in challenges:
        parts = ch.split(": ")
        add_bullet(doc, parts[0] + ": ", parts[1])

    # Save document
    filename = "MGT2003_CO2_Notes_Entrepreneurship_Journey.docx"
    doc.save(filename)
    print(f"Generated {filename} successfully!")

if __name__ == '__main__':
    build_co2_doc()
