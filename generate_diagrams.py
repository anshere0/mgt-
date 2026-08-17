import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

os.makedirs('docx_assets', exist_ok=True)
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

def save_fig(filename):
    path = os.path.join('docx_assets', filename)
    plt.tight_layout()
    plt.savefig(path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Generated {filename}")

# 1. Functions of an Entrepreneur (6 Pillars)
def gen_co1_functions():
    fig, ax = plt.subplots(figsize=(10, 5.5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    # Main header box
    header = patches.FancyBboxPatch((1.5, 4.8), 7.0, 0.9, boxstyle="round,pad=0.1", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.25, 'CORE FUNCTIONS OF AN ENTREPRENEUR', ha='center', va='center', 
            color='white', fontsize=13, fontweight='bold')

    # 6 functional boxes
    boxes = [
        ("1. Schumpeterian\nInnovation", "Introducing novel products, technologies, new markets & disruption", "#2B6CB0"),
        ("2. Risk & Uncertainty\nAbsorption", "Bearing financial, market & operational liabilities without guarantee", "#C53030"),
        ("3. Factor\nMobilization", "Assembling Land, Labour, Capital, and Enterprise resources", "#2C7A7B"),
        ("4. Strategic\nDecision-Making", "Product selection, scaling, capital sourcing & technology choices", "#D69E2E"),
        ("5. Managerial &\nLeadership", "Planning, organizing, staffing, directing & controlling (POSDCORB)", "#6B46C1"),
        ("6. Problem Framing\n& Commitment", "Breaking ambiguity into milestones & inspiring stakeholder trust", "#319795")
    ]

    coords = [
        (0.2, 2.5), (3.5, 2.5), (6.8, 2.5),
        (0.2, 0.4), (3.5, 0.4), (6.8, 0.4)
    ]

    for (title, desc, color), (x, y) in zip(boxes, coords):
        box = patches.FancyBboxPatch((x, y), 3.0, 1.8, boxstyle="round,pad=0.1", 
                                     fc=color, ec='#2D3748', lw=1.5, alpha=0.9)
        ax.add_patch(box)
        ax.text(x + 1.5, y + 1.35, title, ha='center', va='center', color='white', 
                fontsize=10, fontweight='bold')
        ax.plot([x + 0.2, x + 2.8], [y + 0.95, y + 0.95], color='white', lw=1, alpha=0.7)
        ax.text(x + 1.5, y + 0.5, desc, ha='center', va='center', color='white', 
                fontsize=8, wrap=True)

    save_fig('diagram_co1_functions.png')

# 2. Competencies & Characteristics
def gen_co1_competencies():
    fig, ax = plt.subplots(figsize=(10, 5.5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    # Center Hub
    center_hub = patches.FancyBboxPatch((3.7, 2.2), 2.6, 1.6, boxstyle="circle,pad=0.1", 
                                       fc='#1A365D', ec='#0F2942', lw=2.5)
    ax.add_patch(center_hub)
    ax.text(5.0, 3.0, 'KEY\nENTREPRENEURIAL\nCOMPETENCIES', ha='center', va='center', 
            color='white', fontsize=10, fontweight='bold')

    # 8 Surrounding Petals/Nodes
    competencies = [
        ("Insatiable\nCuriosity", "#3182CE", (1.2, 4.3)),
        ("Structured\nExperimentation", "#38A169", (4.0, 4.6)),
        ("High\nAdaptability", "#DD6B20", (6.8, 4.3)),
        ("Fact-Based\nDecisiveness", "#805AD5", (7.4, 2.3)),
        ("Calculated\nRisk Mitigation", "#E53E3E", (6.8, 0.4)),
        ("Comfort with\nAmbiguity/Failure", "#319795", (4.0, 0.1)),
        ("Cross-Functional\nTeam Building", "#D69E2E", (1.2, 0.4)),
        ("Long-Term\nStrategic Vision", "#4A5568", (0.4, 2.3)),
    ]

    for title, col, (x, y) in competencies:
        node = patches.FancyBboxPatch((x, y), 2.0, 1.1, boxstyle="round,pad=0.1", 
                                      fc=col, ec='#2D3748', lw=1.5)
        ax.add_patch(node)
        ax.text(x + 1.0, y + 0.55, title, ha='center', va='center', color='white', 
                fontsize=8.5, fontweight='bold')
        # Connector line to center
        ax.annotate('', xy=(5.0, 3.0), xytext=(x + 1.0, y + 0.55),
                    arrowprops=dict(arrowstyle='-', color='#CBD5E0', lw=1.5, ls='--'))

    save_fig('diagram_co1_competencies.png')

# 3. Core Entrepreneurial Values
def gen_co1_values():
    fig, ax = plt.subplots(figsize=(10, 5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis('off')

    header = patches.FancyBboxPatch((2.0, 4.4), 6.0, 0.8, boxstyle="round,pad=0.1", 
                                    fc='#2B6CB0', ec='#1A365D', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 4.8, 'THE 4 FOUNDATIONAL ENTREPRENEURIAL VALUES', ha='center', va='center', 
            color='white', fontsize=12, fontweight='bold')

    values = [
        ("1. Innovativeness &\nCreativity", "Philosophical drive to create differentiated value, break monopolies, and solve friction rather than copy.", "#2C7A7B"),
        ("2. Independence &\nAutonomy", "Strong Internal Locus of Control; burning desire for self-direction, personal sovereignty, and ultimate accountability.", "#C53030"),
        ("3. Quest for Achievement\n(David McClelland N-Ach)", "High standard of personal excellence, internal drive to outcompete past milestones, calculated risk-taking.", "#D69E2E"),
        ("4. Work Ethics, Dignity\n& Social Responsibility", "Uncompromised integrity, transparency with investors/customers, respect for labour, and long-term societal value.", "#6B46C1")
    ]

    coords = [(0.3, 0.4), (2.7, 0.4), (5.1, 0.4), (7.5, 0.4)]
    for (title, desc, color), (x, y) in zip(values, coords):
        box = patches.FancyBboxPatch((x, y), 2.2, 3.6, boxstyle="round,pad=0.1", 
                                     fc=color, ec='#1A202C', lw=1.5, alpha=0.95)
        ax.add_patch(box)
        ax.text(x + 1.1, y + 3.1, title, ha='center', va='center', color='white', 
                fontsize=9.5, fontweight='bold')
        ax.plot([x + 0.2, x + 2.0], [y + 2.5, y + 2.5], color='white', lw=1.2)
        ax.text(x + 1.1, y + 1.3, desc, ha='center', va='center', color='white', 
                fontsize=8, wrap=True)

    save_fig('diagram_co1_values.png')

# 4. Clarence Danhof 4 Types of Entrepreneurs
def gen_co1_types_danhof():
    fig, ax = plt.subplots(figsize=(9, 5.5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 5.0), 7.0, 0.8, boxstyle="round,pad=0.1", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.4, 'CLARENCE DANHOF ENTREPRENEUR CLASSIFICATION', ha='center', va='center', 
            color='white', fontsize=12, fontweight='bold')

    types = [
        ("1. INNOVATIVE ENTREPRENEUR", "• Aggressive drive to assemble factors\n• Introduces novel products/tech\n• Creates/disrupts market monopolies\n• Examples: Steve Jobs, Elon Musk", "#2B6CB0", (0.5, 2.7)),
        ("2. IMITATIVE (ADOPTIVE)", "• Replicates proven successful ideas\n• Adapts tech to local markets\n• Lower R&D risk; high execution\n• Examples: Localized e-commerce/retail", "#38A169", (5.2, 2.7)),
        ("3. FABIAN ENTREPRENEUR", "• Extremely cautious, skeptical & shy\n• Adopts change ONLY when survival is threatened\n• Bound by custom, religion & past practice\n• Risk-averse traditionalists", "#DD6B20", (0.5, 0.3)),
        ("4. DRONE ENTREPRENEUR", "• Rigid refusal to alter methods\n• Incur recurring losses rather than change\n• Clings to obsolete technologies\n• Eventually eliminated by market forces", "#E53E3E", (5.2, 0.3))
    ]

    for title, desc, color, (x, y) in types:
        box = patches.FancyBboxPatch((x, y), 4.3, 2.1, boxstyle="round,pad=0.1", 
                                     fc=color, ec='#1A202C', lw=1.5)
        ax.add_patch(box)
        ax.text(x + 2.15, y + 1.75, title, ha='center', va='center', color='white', 
                fontsize=9.5, fontweight='bold')
        ax.plot([x + 0.2, x + 4.1], [y + 1.5, y + 1.5], color='white', lw=1)
        ax.text(x + 0.3, y + 0.75, desc, ha='left', va='center', color='white', 
                fontsize=8, linespacing=1.3)

    save_fig('diagram_co1_types_danhof.png')

# 5. Triad Comparison: Entrepreneur vs Intrapreneur vs Employee
def gen_co1_triad_comparison():
    fig, ax = plt.subplots(figsize=(10, 5.2), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 4.6), 7.0, 0.7, boxstyle="round,pad=0.1", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 4.95, 'TRIAD COMPARISON: EMPLOYEE vs INTRAPRENEUR vs ENTREPRENEUR', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    cards = [
        ("TRADITIONAL EMPLOYEE", "• Primary Goal: Job stability & career growth\n• Capital: Zero financial investment\n• Risk: No financial liability\n• Autonomy: Restricted by SOPs & hierarchy\n• Resources: Pre-assigned departmental tools\n• Reward: Fixed recurring salary & bonuses\n• Failure Cost: Reprimand or appraisal hit", "#4A5568", 0.3),
        ("CORPORATE INTRAPRENEUR", "• Primary Goal: Drive innovation inside firm\n• Capital: Funded by corporate R&D budget\n• Risk: Minimal/No personal capital loss\n• Autonomy: High operational freedom\n• Resources: Huge corporate brand, labs, capital\n• Reward: Salary + performance equity/bonus\n• Failure Cost: R&D write-off; job retained", "#2B6CB0", 3.6),
        ("INDEPENDENT ENTREPRENEUR", "• Primary Goal: Build viable scalable venture\n• Capital: Personal savings, debt, venture equity\n• Risk: Total personal financial liability\n• Autonomy: Complete sovereign authority\n• Resources: Must mobilize every resource\n• Reward: Unlimited residual equity & profits\n• Failure Cost: Personal bankruptcy & capital loss", "#C53030", 6.9)
    ]

    for title, content, col, x in cards:
        box = patches.FancyBboxPatch((x, 0.2), 2.8, 4.1, boxstyle="round,pad=0.1", 
                                     fc=col, ec='#1A202C', lw=1.5)
        ax.add_patch(box)
        ax.text(x + 1.4, y := 3.9, title, ha='center', va='center', color='white', 
                fontsize=9, fontweight='bold')
        ax.plot([x + 0.2, x + 2.6], [3.65, 3.65], color='white', lw=1)
        ax.text(x + 0.2, 1.8, content, ha='left', va='center', color='white', 
                fontsize=7.8, linespacing=1.4)

    save_fig('diagram_co1_entrepreneur_vs_intrapreneur.png')

# 6. Osterwalder's Business Model Canvas (9 Blocks)
def gen_co1_bmc():
    fig, ax = plt.subplots(figsize=(10, 5.5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 4.8), 7.0, 0.6, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.1, 'ALEXANDER OSTERWALDER BUSINESS MODEL CANVAS (9 BLOCKS)', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    # Top blocks
    # Key Partners
    p1 = patches.FancyBboxPatch((0.2, 1.5), 1.8, 3.1, boxstyle="square,pad=0.05", fc='#EBF8FF', ec='#2B6CB0', lw=1.5)
    ax.add_patch(p1)
    ax.text(1.1, 4.3, 'Key Partners', ha='center', va='center', fontweight='bold', fontsize=8.5, color='#2B6CB0')
    ax.text(1.1, 2.8, '• Strategic Alliances\n• Joint Ventures\n• Key Suppliers\n• Economies of Scale', ha='center', va='center', fontsize=7, color='#2D3748')

    # Key Activities
    p2 = patches.FancyBboxPatch((2.1, 3.1), 1.8, 1.5, boxstyle="square,pad=0.05", fc='#EDFDFD', ec='#319795', lw=1.5)
    ax.add_patch(p2)
    ax.text(3.0, 4.3, 'Key Activities', ha='center', va='center', fontweight='bold', fontsize=8.5, color='#319795')
    ax.text(3.0, 3.65, '• Production\n• Problem Solving\n• Platform Mgt', ha='center', va='center', fontsize=7, color='#2D3748')

    # Key Resources
    p3 = patches.FancyBboxPatch((2.1, 1.5), 1.8, 1.5, boxstyle="square,pad=0.05", fc='#EDFDFD', ec='#319795', lw=1.5)
    ax.add_patch(p3)
    ax.text(3.0, 2.7, 'Key Resources', ha='center', va='center', fontweight='bold', fontsize=8.5, color='#319795')
    ax.text(3.0, 2.05, '• Physical & IP\n• Human Capital\n• Financial Assets', ha='center', va='center', fontsize=7, color='#2D3748')

    # Value Propositions (Center)
    p4 = patches.FancyBboxPatch((4.0, 1.5), 2.0, 3.1, boxstyle="square,pad=0.05", fc='#FEFCBF', ec='#D69E2E', lw=2)
    ax.add_patch(p4)
    ax.text(5.0, 4.3, 'Value Propositions', ha='center', va='center', fontweight='bold', fontsize=9, color='#B7791F')
    ax.text(5.0, 2.8, '• Bundle of Products\n• Problem Solved\n• USPs & Innovation\n• Price / Performance\n• Customization', ha='center', va='center', fontsize=7.5, color='#2D3748')

    # Customer Relationships
    p5 = patches.FancyBboxPatch((6.1, 3.1), 1.8, 1.5, boxstyle="square,pad=0.05", fc='#FAF5FF', ec='#805AD5', lw=1.5)
    ax.add_patch(p5)
    ax.text(7.0, 4.3, 'Customer Rel.', ha='center', va='center', fontweight='bold', fontsize=8.5, color='#805AD5')
    ax.text(7.0, 3.65, '• Personal Assist\n• Automated Service\n• Communities/Co-creation', ha='center', va='center', fontsize=7, color='#2D3748')

    # Channels
    p6 = patches.FancyBboxPatch((6.1, 1.5), 1.8, 1.5, boxstyle="square,pad=0.05", fc='#FAF5FF', ec='#805AD5', lw=1.5)
    ax.add_patch(p6)
    ax.text(7.0, 2.7, 'Channels', ha='center', va='center', fontweight='bold', fontsize=8.5, color='#805AD5')
    ax.text(7.0, 2.05, '• Direct / Web\n• Retail Stores\n• Wholesale Partners', ha='center', va='center', fontsize=7, color='#2D3748')

    # Customer Segments
    p7 = patches.FancyBboxPatch((8.0, 1.5), 1.8, 3.1, boxstyle="square,pad=0.05", fc='#F0FFF4', ec='#38A169', lw=1.5)
    ax.add_patch(p7)
    ax.text(8.9, 4.3, 'Customer Segments', ha='center', va='center', fontweight='bold', fontsize=8.5, color='#38A169')
    ax.text(8.9, 2.8, '• Mass Market\n• Niche Market\n• Segmented Users\n• Multi-sided Platforms', ha='center', va='center', fontsize=7, color='#2D3748')

    # Bottom Blocks: Cost Structure & Revenue Streams
    p8 = patches.FancyBboxPatch((0.2, 0.2), 4.7, 1.2, boxstyle="square,pad=0.05", fc='#FFF5F5', ec='#E53E3E', lw=1.5)
    ax.add_patch(p8)
    ax.text(2.55, 1.1, 'Cost Structure', ha='center', va='center', fontweight='bold', fontsize=8.5, color='#E53E3E')
    ax.text(2.55, 0.6, '• Fixed Costs (Rent, Salaries)  • Variable Costs (Materials)\n• Economies of Scale & Scope  • Cost vs Value-driven', ha='center', va='center', fontsize=7, color='#2D3748')

    p9 = patches.FancyBboxPatch((5.1, 0.2), 4.7, 1.2, boxstyle="square,pad=0.05", fc='#F0FFF4', ec='#2F855A', lw=1.5)
    ax.add_patch(p9)
    ax.text(7.45, 1.1, 'Revenue Streams', ha='center', va='center', fontweight='bold', fontsize=8.5, color='#2F855A')
    ax.text(7.45, 0.6, '• Asset Sales & Usage Fees  • Subscription Models\n• Licensing & Franchising  • Dynamic vs Fixed Pricing', ha='center', va='center', fontsize=7, color='#2D3748')

    save_fig('diagram_co1_bmc.png')

# 7. Entrepreneurial Journey Process Flowchart (CO2)
def gen_co2_process_journey():
    fig, ax = plt.subplots(figsize=(10, 5.5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 5.2), 7.0, 0.6, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.5, 'THE 7-STEP ENTREPRENEURSHIP JOURNEY & PROCESS', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    steps = [
        ("Step 1", "Environmental\nScanning & Idea Gen", "#3182CE", (0.2, 3.2)),
        ("Step 2", "Opportunity ID &\nScreening Filter", "#38A169", (2.7, 3.2)),
        ("Step 3", "Feasibility Analysis\n(4 Pillars: TEOS)", "#DD6B20", (5.2, 3.2)),
        ("Step 4", "Business Model &\nFormal Business Plan", "#805AD5", (7.7, 3.2)),
        ("Step 5", "Customer Discovery\n& Validation (Steve Blank)", "#C53030", (6.5, 1.0)),
        ("Step 6", "Resource Mobilization\n(Capital, IP & Team)", "#2C7A7B", (3.7, 1.0)),
        ("Step 7", "Venture Launch,\nCreation & Scaling", "#2B6CB0", (0.9, 1.0))
    ]

    for step_num, step_name, col, (x, y) in steps:
        box = patches.FancyBboxPatch((x, y), 2.1, 1.5, boxstyle="round,pad=0.1", 
                                     fc=col, ec='#1A202C', lw=1.5)
        ax.add_patch(box)
        ax.text(x + 1.05, y + 1.2, step_num, ha='center', va='center', color='#FEFCBF', 
                fontsize=8.5, fontweight='bold')
        ax.plot([x + 0.2, x + 1.9], [y + 0.95, y + 0.95], color='white', lw=1)
        ax.text(x + 1.05, y + 0.5, step_name, ha='center', va='center', color='white', 
                fontsize=7.5, fontweight='bold')

    # Forward Arrows
    ax.annotate('', xy=(2.65, 3.95), xytext=(2.35, 3.95), arrowprops=dict(facecolor='#2D3748', shrink=0.05, width=2, headwidth=6))
    ax.annotate('', xy=(5.15, 3.95), xytext=(4.85, 3.95), arrowprops=dict(facecolor='#2D3748', shrink=0.05, width=2, headwidth=6))
    ax.annotate('', xy=(7.65, 3.95), xytext=(7.35, 3.95), arrowprops=dict(facecolor='#2D3748', shrink=0.05, width=2, headwidth=6))
    ax.annotate('', xy=(7.55, 2.55), xytext=(8.75, 3.15), arrowprops=dict(facecolor='#2D3748', shrink=0.05, width=2, headwidth=6))
    ax.annotate('', xy=(5.85, 1.75), xytext=(6.45, 1.75), arrowprops=dict(facecolor='#2D3748', shrink=0.05, width=2, headwidth=6))
    ax.annotate('', xy=(3.05, 1.75), xytext=(3.65, 1.75), arrowprops=dict(facecolor='#2D3748', shrink=0.05, width=2, headwidth=6))

    save_fig('diagram_co2_process_journey.png')

# 8. 16 Sources of New Business Ideas
def gen_co2_16_sources():
    fig, ax = plt.subplots(figsize=(10, 5.8), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 5.2), 7.0, 0.6, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.5, '16 RECOGNIZED SOURCES OF NEW BUSINESS IDEAS', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    # Left: External Sources (7)
    left_box = patches.FancyBboxPatch((0.3, 0.4), 4.5, 4.6, boxstyle="round,pad=0.1", 
                                      fc='#2B6CB0', ec='#1A365D', lw=1.5, alpha=0.95)
    ax.add_patch(left_box)
    ax.text(2.55, 4.7, 'EXTERNAL / MARKET SOURCES (7)', ha='center', va='center', color='#FEFCBF', 
            fontsize=9.5, fontweight='bold')
    ax.plot([0.5, 4.6], [4.4, 4.4], color='white', lw=1.2)

    ext_sources = (
        "1. Prospective Customers (Pain points & unmet needs)\n"
        "2. Existing Organizations / Competitor Gaps\n"
        "3. Distribution Channels (Dealers & Wholesalers)\n"
        "4. Government (Patent Office disclosures & policies)\n"
        "5. Financial & Industrial Development Agencies\n"
        "6. Formal / Informal R&D (Lab innovations)\n"
        "7. Trade Shows, Fairs, Exhibitions & Expos"
    )
    ax.text(0.5, 2.3, ext_sources, ha='left', va='center', color='white', fontsize=8, linespacing=1.7)

    # Right: Structured Ideation Techniques (9)
    right_box = patches.FancyBboxPatch((5.2, 0.4), 4.5, 4.6, boxstyle="round,pad=0.1", 
                                       fc='#2C7A7B', ec='#1A365D', lw=1.5, alpha=0.95)
    ax.add_patch(right_box)
    ax.text(7.45, 4.7, 'STRUCTURED IDEATION METHODS (9)', ha='center', va='center', color='#FEFCBF', 
            fontsize=9.5, fontweight='bold')
    ax.plot([5.4, 9.5], [4.4, 4.4], color='white', lw=1.2)

    ideation_sources = (
        "8. Focus Group Discussions (FGD: 8-14 participants)\n"
        "9. Brainstorming (4 Rules of Alex Osborn)\n"
        "10. Collective Notebook Method (Daily 3x logs)\n"
        "11. Heuristic Ideation Technique (HIT Matrix)\n"
        "12. Value Analysis Method (Cost-worth ratio)\n"
        "13. Checklist Method (SCAMPER Framework)\n"
        "14. Synectics Method (Analogy: Make strange familiar)\n"
        "15. Market Gap Analysis (Supply vs Demand voids)\n"
        "16. Lifestyle / Psychographic Analysis (AIO)"
    )
    ax.text(5.4, 2.3, ideation_sources, ha='left', va='center', color='white', fontsize=8, linespacing=1.6)

    save_fig('diagram_co2_16_sources.png')

# 9. SCAMPER Framework
def gen_co2_scamper():
    fig, ax = plt.subplots(figsize=(10, 5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 4.3), 7.0, 0.6, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 4.6, 'SCAMPER CREATIVE IDEATION CHECKLIST METHOD', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    items = [
        ("S", "Substitute", "Swap materials, components, processes or suppliers", "#E53E3E"),
        ("C", "Combine", "Merge distinct features, functions or dual services", "#DD6B20"),
        ("A", "Adapt", "Borrow solutions from adjacent industries or nature", "#D69E2E"),
        ("M", "Modify / Magnify", "Add extra features, increase scale, thicken, exaggerate", "#38A169"),
        ("P", "Put to Other Uses", "Repurpose byproduct or target completely new user group", "#319795"),
        ("E", "Eliminate / Minify", "Streamline, remove non-essential parts, simplify", "#3182CE"),
        ("R", "Reverse / Rearrange", "Invert sequence, reverse cause-effect, flip layout", "#805AD5")
    ]

    coords = [0.2, 1.6, 3.0, 4.4, 5.8, 7.2, 8.6]
    for (letter, word, desc, col), x in zip(items, coords):
        box = patches.FancyBboxPatch((x, 0.3), 1.25, 3.7, boxstyle="round,pad=0.08", 
                                     fc=col, ec='#1A202C', lw=1.5)
        ax.add_patch(box)
        ax.text(x + 0.625, 3.4, letter, ha='center', va='center', color='white', 
                fontsize=20, fontweight='bold')
        ax.plot([x + 0.1, x + 1.15], [2.8, 2.8], color='white', lw=1)
        ax.text(x + 0.625, 2.3, word, ha='center', va='center', color='#FEFCBF', 
                fontsize=8.5, fontweight='bold', rotation=90)
        ax.text(x + 0.625, 1.0, desc, ha='center', va='center', color='white', 
                fontsize=6.5, wrap=True)

    save_fig('diagram_co2_scamper.png')

# 10. Thunderbird Opportunity Assessment Plan (4 Sections)
def gen_co2_opportunity_assessment():
    fig, ax = plt.subplots(figsize=(10, 5.5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.8)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 5.0), 7.0, 0.65, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.32, 'THUNDERBIRD 4-PART OPPORTUNITY ASSESSMENT PLAN', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    sections = [
        ("SECTION 1: PRODUCT / SERVICE", "• Detailed Problem Statement & Pain Solved\n• Proprietary Features & Intellectual Property\n• Incumbent Competitor Matrix & USPs", "#2B6CB0", (0.3, 2.6)),
        ("SECTION 2: MARKET & OPPORTUNITY", "• Market Size (TAM, SAM, SOM) & 5-Yr CAGR\n• Target Persona Demographics & Psychographics\n• Monetization & Value Chain Dynamics", "#38A169", (5.2, 2.6)),
        ("SECTION 3: SELF & TEAM FIT", "• Founder Motivation & Domain Expertise\n• Critical Talent Gaps & Hiring Strategy\n• Unfair Strategic & Execution Advantages", "#DD6B20", (0.3, 0.3)),
        ("SECTION 4: VENTURE ROADMAP", "• Chronological Sequential Milestones\n• Time & Capital Budget per Milestone\n• Financing Strategy (Bootstrapping vs VC/Debt)", "#805AD5", (5.2, 0.3))
    ]

    for title, desc, col, (x, y) in sections:
        box = patches.FancyBboxPatch((x, y), 4.5, 2.1, boxstyle="round,pad=0.1", 
                                     fc=col, ec='#1A202C', lw=1.5)
        ax.add_patch(box)
        ax.text(x + 2.25, y + 1.75, title, ha='center', va='center', color='#FEFCBF', 
                fontsize=9, fontweight='bold')
        ax.plot([x + 0.2, x + 4.3], [y + 1.45, y + 1.45], color='white', lw=1)
        ax.text(x + 0.3, y + 0.7, desc, ha='left', va='center', color='white', 
                fontsize=8, linespacing=1.4)

    save_fig('diagram_co2_opportunity_assessment.png')

# 11. Steve Blank Customer Development Model
def gen_co2_customer_discovery_validation():
    fig, ax = plt.subplots(figsize=(10, 5.5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.8)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 5.0), 7.0, 0.65, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.32, "STEVE BLANK'S CUSTOMER DEVELOPMENT MODEL", ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    stages = [
        ("PHASE 1:\nCUSTOMER DISCOVERY", "• Formulate 4 Hypotheses\n• 'Get Out of Building'\n• Test Problem-Solution Fit\n• Iterate / Pivot Assumptions", "#2B6CB0", 0.3),
        ("PHASE 2:\nCUSTOMER VALIDATION", "• Build Sales Roadmap\n• Sell MVP to Earlyvangelists\n• Prove Repeatable Model\n• Verify or Pivot Back", "#C53030", 2.7),
        ("PHASE 3:\nCUSTOMER CREATION", "• Build End-User Demand\n• Heavy Marketing Spend\n• Scale Sales Funnels\n• Enter Target Market", "#38A169", 5.1),
        ("PHASE 4:\nCOMPANY BUILDING", "• Transition to Departments\n• Formal Exec Management\n• Operational Excellence\n• Corporate Governance", "#6B46C1", 7.5)
    ]

    for title, desc, col, x in stages:
        box = patches.FancyBboxPatch((x, 1.2), 2.2, 3.4, boxstyle="round,pad=0.1", 
                                     fc=col, ec='#1A202C', lw=1.5)
        ax.add_patch(box)
        ax.text(x + 1.1, 4.0, title, ha='center', va='center', color='#FEFCBF', 
                fontsize=8.5, fontweight='bold')
        ax.plot([x + 0.2, x + 2.0], [3.2, 3.2], color='white', lw=1)
        ax.text(x + 0.15, 2.1, desc, ha='left', va='center', color='white', 
                fontsize=7.5, linespacing=1.4)

    # Search vs Execution bracket
    ax.text(2.55, 0.6, '◀─── SEARCH PHASE (Iterative Pivot Loop) ───▶', ha='center', va='center', 
            fontsize=8.5, fontweight='bold', color='#C53030')
    ax.text(7.45, 0.6, '◀─── EXECUTION PHASE (Scaling) ───▶', ha='center', va='center', 
            fontsize=8.5, fontweight='bold', color='#2F855A')

    save_fig('diagram_co2_customer_discovery_validation.png')

# 12. TAM SAM SOM Market Sizing Concentric Diagram
def gen_co2_tam_sam_som():
    fig, ax = plt.subplots(figsize=(8, 6), facecolor='white')
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5.5)
    ax.axis('off')

    header = patches.FancyBboxPatch((-3.5, 4.5), 7.0, 0.7, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(0, 4.85, 'MARKET SIZING: TAM vs SAM vs SOM', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    # Concentric Circles
    c1 = plt.Circle((0, -0.3), 3.8, color='#3182CE', alpha=0.35, ec='#1A365D', lw=2)
    c2 = plt.Circle((0, -0.8), 2.6, color='#38A169', alpha=0.5, ec='#22543D', lw=2)
    c3 = plt.Circle((0, -1.3), 1.4, color='#DD6B20', alpha=0.75, ec='#7B341E', lw=2)

    ax.add_patch(c1)
    ax.add_patch(c2)
    ax.add_patch(c3)

    ax.text(0, 2.6, 'TAM: Total Addressable Market\n(Total global/macro demand for product category)', 
            ha='center', va='center', fontweight='bold', fontsize=8.5, color='#1A365D')
    ax.text(0, 0.8, 'SAM: Serviceable Available Market\n(Segment targeted within geographic & channel reach)', 
            ha='center', va='center', fontweight='bold', fontsize=8, color='#1C4532')
    ax.text(0, -1.3, 'SOM: Serviceable\nObtainable Market\n(Realistic target capture\nin 1-3 years)', 
            ha='center', va='center', fontweight='bold', fontsize=7.5, color='white')

    save_fig('diagram_co2_tam_sam_som.png')

# 13. Feasibility Study 4 Pillars
def gen_co2_feasibility_pillars():
    fig, ax = plt.subplots(figsize=(10, 5.2), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 4.6), 7.0, 0.7, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 4.95, 'THE 4 PILLARS OF A FEASIBILITY STUDY (TEOS)', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    pillars = [
        ("1. TECHNICAL\nFEASIBILITY", "• Can we build it?\n• Engineering & software stack\n• Hardware, manufacturing & IP\n• Scalability & technical risk", "#2B6CB0", 0.3),
        ("2. ECONOMIC\nFEASIBILITY", "• Is it financially viable?\n• Tangible & intangible costs\n• ROI, NPV, IRR analysis\n• Break-Even Point (BEP)", "#38A169", 2.7),
        ("3. OPERATIONAL\nFEASIBILITY", "• Will it work in practice?\n• User adoption & culture fit\n• Organizational workflow\n• Regulatory compliance", "#DD6B20", 5.1),
        ("4. SCHEDULE\nFEASIBILITY", "• Can we launch in time?\n• Time-to-market window\n• Critical path milestones\n• Competitor preemption", "#805AD5", 7.5)
    ]

    for title, desc, col, x in pillars:
        box = patches.FancyBboxPatch((x, 0.3), 2.2, 4.0, boxstyle="round,pad=0.1", 
                                     fc=col, ec='#1A202C', lw=1.5)
        ax.add_patch(box)
        ax.text(x + 1.1, 3.7, title, ha='center', va='center', color='#FEFCBF', 
                fontsize=9, fontweight='bold')
        ax.plot([x + 0.2, x + 2.0], [3.0, 3.0], color='white', lw=1)
        ax.text(x + 0.15, 1.8, desc, ha='left', va='center', color='white', 
                fontsize=7.8, linespacing=1.5)

    save_fig('diagram_co2_feasibility_pillars.png')

# 14. 10 Sections of a Business Plan
def gen_co2_business_plan_sections():
    fig, ax = plt.subplots(figsize=(10, 5.8), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 5.2), 7.0, 0.6, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.5, '10 CORE SECTIONS OF A FORMAL BUSINESS PLAN', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    sections = [
        ("1. Title Page & NDA", "Legal identity, contacts, IP protection disclaimer", "#2B6CB0", (0.3, 3.8)),
        ("2. Executive Summary", "Written last (max 2 pages); high-level snapshot & ask", "#C53030", (5.2, 3.8)),
        ("3. Industry Overview", "Macro trends, CAGR, PESTLE analysis, regulations", "#38A169", (0.3, 2.6)),
        ("4. Market Analysis", "TAM/SAM/SOM, customer friction & competitive matrix", "#DD6B20", (5.2, 2.6)),
        ("5. Sales & Marketing", "Pricing architecture, 4Ps, distribution channels & funnels", "#805AD5", (0.3, 1.4)),
        ("6. Management Plan", "Founder bios, organizational chart, advisors & equity", "#2C7A7B", (5.2, 1.4)),
        ("7. Operating Plan", "Manufacturing facilities, IT stack, supply chain logistics", "#D69E2E", (0.3, 0.2)),
        ("8. Customer Segments", "Buyer personas, psychographics & purchasing criteria", "#4A5568", (3.6, 0.2)),
        ("9. Financial Plan", "Pro-forma P&L, Cash Flow, Balance Sheet (3-5 Yr), BEP", "#2F855A", (6.9, 0.2)),
    ]

    for title, desc, col, (x, y) in sections:
        box = patches.FancyBboxPatch((x, y), 3.0 if x == 3.6 or x == 6.9 or x == 0.3 and y == 0.2 else 4.5, 1.0, 
                                     boxstyle="round,pad=0.08", fc=col, ec='#1A202C', lw=1.2)
        ax.add_patch(box)
        w = 3.0 if x == 3.6 or x == 6.9 or x == 0.3 and y == 0.2 else 4.5
        ax.text(x + w/2, y + 0.68, title, ha='center', va='center', color='#FEFCBF', 
                fontsize=8.5, fontweight='bold')
        ax.text(x + w/2, y + 0.3, desc, ha='center', va='center', color='white', 
                fontsize=6.8)

    save_fig('diagram_co2_business_plan_sections.png')

# 15. Innovation Types Matrix (Incremental vs Radical vs Disruptive vs Architectural)
def gen_innovation_matrix():
    fig, ax = plt.subplots(figsize=(9, 5.5), facecolor='white')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    header = patches.FancyBboxPatch((1.5, 5.2), 7.0, 0.6, boxstyle="round,pad=0.08", 
                                    fc='#1A365D', ec='#0F2942', lw=2)
    ax.add_patch(header)
    ax.text(5.0, 5.5, 'INNOVATION MATRIX: TECHNOLOGY vs MARKET NOVELTY', ha='center', va='center', 
            color='white', fontsize=11, fontweight='bold')

    # Quadrants
    # Top Left: Architectural Innovation
    b1 = patches.FancyBboxPatch((0.8, 2.7), 4.0, 2.2, boxstyle="round,pad=0.08", fc='#805AD5', ec='#1A202C', lw=1.5)
    ax.add_patch(b1)
    ax.text(2.8, 4.4, 'ARCHITECTURAL INNOVATION', ha='center', va='center', color='#FEFCBF', fontweight='bold', fontsize=9)
    ax.text(2.8, 3.4, '• Existing Technology in New Market\n• Reconfiguring established systems\n• Example: Desktop copier, Smartwatch', ha='center', va='center', color='white', fontsize=7.5)

    # Top Right: Radical Innovation
    b2 = patches.FancyBboxPatch((5.2, 2.7), 4.0, 2.2, boxstyle="round,pad=0.08", fc='#C53030', ec='#1A202C', lw=1.5)
    ax.add_patch(b2)
    ax.text(7.2, 4.4, 'RADICAL INNOVATION', ha='center', va='center', color='#FEFCBF', fontweight='bold', fontsize=9)
    ax.text(7.2, 3.4, '• New Technology in New Market\n• Transformational paradigm shifts\n• Example: Airplane, Internet, mRNA Vaccines', ha='center', va='center', color='white', fontsize=7.5)

    # Bottom Left: Incremental Innovation
    b3 = patches.FancyBboxPatch((0.8, 0.3), 4.0, 2.2, boxstyle="round,pad=0.08", fc='#3182CE', ec='#1A202C', lw=1.5)
    ax.add_patch(b3)
    ax.text(2.8, 2.0, 'INCREMENTAL INNOVATION', ha='center', va='center', color='#FEFCBF', fontweight='bold', fontsize=9)
    ax.text(2.8, 1.0, '• Existing Technology in Existing Market\n• Small, continuous improvements\n• Example: iPhone 14 to 15, Gillette razor blades', ha='center', va='center', color='white', fontsize=7.5)

    # Bottom Right: Disruptive Innovation
    b4 = patches.FancyBboxPatch((5.2, 0.3), 4.0, 2.2, boxstyle="round,pad=0.08", fc='#DD6B20', ec='#1A202C', lw=1.5)
    ax.add_patch(b4)
    ax.text(7.2, 2.0, 'DISRUPTIVE INNOVATION', ha='center', va='center', color='#FEFCBF', fontweight='bold', fontsize=9)
    ax.text(7.2, 1.0, '• New Technology in Existing Market\n• Simpler, cheaper, overtakes incumbents\n• Example: Netflix vs Blockbuster, Digital Camera', ha='center', va='center', color='white', fontsize=7.5)

    save_fig('diagram_innovation_matrix.png')

if __name__ == '__main__':
    gen_co1_functions()
    gen_co1_competencies()
    gen_co1_values()
    gen_co1_types_danhof()
    gen_co1_triad_comparison()
    gen_co1_bmc()
    gen_co2_process_journey()
    gen_co2_16_sources()
    gen_co2_scamper()
    gen_co2_opportunity_assessment()
    gen_co2_customer_discovery_validation()
    gen_co2_tam_sam_som()
    gen_co2_feasibility_pillars()
    gen_co2_business_plan_sections()
    gen_innovation_matrix()
    print("All 15 diagrams generated successfully!")
