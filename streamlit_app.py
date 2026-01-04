import streamlit as st
import datetime
import random

# Page config
st.set_page_config(page_title="Startup Money Maker", page_icon="💰", layout="wide")

# Title
st.title("💰 Startup Money Maker")
st.subheader("Build Your Profitable Startup")

# Sidebar navigation
page = st.sidebar.selectbox(
    "Choose Your Tool",
    ["Home", "Idea Generator", "Business Plan", "Revenue Calculator", "Market Analysis"]
)

# HOME PAGE
if page == "Home":
    st.write("## Welcome to Your Startup Success Platform!")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Tools Available", "4", "+4")
    with col2:
        st.metric("Success Rate", "85%", "+12%")
    with col3:
        st.metric("Avg. Revenue Projection", "$250K", "+15%")

    st.write("---")
    st.write("### Get Started:")
    st.write("1. 💡 **Idea Generator** - Find profitable startup ideas")
    st.write("2. 📋 **Business Plan** - Create your comprehensive business plan")
    st.write("3. 💵 **Revenue Calculator** - Project your earnings")
    st.write("4. 📊 **Market Analysis** - Understand your market")

    st.info("👈 Select a tool from the sidebar to begin building your money-making startup!")

# IDEA GENERATOR
elif page == "Idea Generator":
    st.write("## 💡 Startup Idea Generator")
    st.write("Generate profitable startup ideas based on current market trends")

    industry = st.selectbox(
        "Select Industry",
        ["Technology", "E-commerce", "FinTech", "HealthTech", "EdTech", "SaaS", "AI/ML", "Green Energy", "Food & Beverage", "Real Estate"]
    )

    budget = st.select_slider(
        "Starting Budget",
        options=["$0-5K", "$5-20K", "$20-50K", "$50-100K", "$100K+"]
    )

    if st.button("Generate Startup Ideas"):
        ideas = {
            "Technology": [
                "AI-powered productivity tool for remote teams",
                "No-code website builder with AI design assistant",
                "Cybersecurity platform for small businesses"
            ],
            "E-commerce": [
                "Sustainable products marketplace",
                "Subscription box for niche hobby communities",
                "B2B wholesale platform connecting manufacturers to retailers"
            ],
            "FinTech": [
                "Automated investment platform for beginners",
                "Expense tracking app with AI insights",
                "Cryptocurrency education and trading platform"
            ],
            "HealthTech": [
                "Telemedicine platform for mental health",
                "Fitness app with personalized AI coaching",
                "Health data aggregation and insights platform"
            ],
            "EdTech": [
                "Online coding bootcamp with job guarantees",
                "Language learning app with AI conversation partners",
                "Professional certification platform"
            ],
            "SaaS": [
                "Customer support automation platform",
                "Social media management tool for small businesses",
                "Project management software with AI task prioritization"
            ],
            "AI/ML": [
                "AI content generation platform for marketers",
                "Computer vision solution for quality control",
                "Chatbot platform for customer service"
            ],
            "Green Energy": [
                "Solar panel installation marketplace",
                "Energy consumption optimization software",
                "EV charging network for urban areas"
            ],
            "Food & Beverage": [
                "Ghost kitchen focused on healthy meals",
                "Farm-to-table delivery subscription service",
                "Specialty coffee roasting and subscription"
            ],
            "Real Estate": [
                "Property management software for landlords",
                "Virtual home staging service",
                "Real estate investment analysis platform"
            ]
        }

        st.success(f"Here are 3 profitable ideas in {industry}:")
        for i, idea in enumerate(ideas[industry], 1):
            st.write(f"**{i}. {idea}**")
            revenue_potential = random.randint(100, 500)
            difficulty = random.choice(["Easy", "Medium", "Hard"])
            time_to_market = random.randint(2, 8)

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Revenue Potential", f"${revenue_potential}K/year")
            with col2:
                st.metric("Difficulty", difficulty)
            with col3:
                st.metric("Time to Market", f"{time_to_market} months")
            st.write("---")

# BUSINESS PLAN
elif page == "Business Plan":
    st.write("## 📋 Business Plan Creator")
    st.write("Create a comprehensive business plan for your startup")

    with st.form("business_plan_form"):
        st.write("### Basic Information")
        company_name = st.text_input("Company Name")
        tagline = st.text_input("Tagline/One-liner")

        st.write("### Business Model")
        business_model = st.selectbox(
            "Revenue Model",
            ["Subscription (SaaS)", "Marketplace Commission", "E-commerce", "Advertising", "Freemium", "Enterprise Licensing", "Transaction Fees"]
        )

        target_market = st.text_area("Target Market Description")
        problem = st.text_area("What problem are you solving?")
        solution = st.text_area("Your solution")

        st.write("### Financial Projections")
        initial_investment = st.number_input("Initial Investment ($)", min_value=0, value=10000, step=1000)
        monthly_revenue_goal = st.number_input("Month 12 Revenue Goal ($)", min_value=0, value=10000, step=1000)

        submit = st.form_submit_button("Generate Business Plan")

        if submit and company_name:
            st.success("✅ Business Plan Generated!")
            st.write("---")

            st.write(f"## {company_name}")
            st.write(f"*{tagline}*")

            st.write("### Executive Summary")
            st.write(f"{company_name} addresses the following problem: {problem}")
            st.write(f"Our solution: {solution}")

            st.write("### Market Opportunity")
            st.write(f"Target Market: {target_market}")
            st.write(f"We will operate using a {business_model} model.")

            st.write("### Financial Overview")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Initial Investment", f"${initial_investment:,}")
            with col2:
                st.metric("Year 1 Revenue Target", f"${monthly_revenue_goal:,}")
            with col3:
                projected_profit = int(monthly_revenue_goal * 0.3)
                st.metric("Projected Profit Margin", "30%", f"${projected_profit:,}")

            st.write("### Next Steps")
            st.write("1. Validate your market with customer interviews")
            st.write("2. Build a minimum viable product (MVP)")
            st.write("3. Launch beta and gather feedback")
            st.write("4. Iterate and scale")

            if st.button("Download Business Plan (Coming Soon)"):
                st.info("PDF download feature coming soon!")

# REVENUE CALCULATOR
elif page == "Revenue Calculator":
    st.write("## 💵 Revenue Projection Calculator")
    st.write("Calculate your startup's potential revenue and profitability")

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Input Parameters")
        pricing_model = st.radio(
            "Pricing Model",
            ["Per Unit", "Subscription", "Commission-based"]
        )

        if pricing_model == "Per Unit":
            price_per_unit = st.number_input("Price per Unit ($)", min_value=0.0, value=50.0, step=1.0)
            units_per_month = st.number_input("Units Sold per Month", min_value=0, value=100, step=10)
            monthly_revenue = price_per_unit * units_per_month

        elif pricing_model == "Subscription":
            monthly_price = st.number_input("Monthly Subscription Price ($)", min_value=0.0, value=29.0, step=1.0)
            subscribers = st.number_input("Number of Subscribers", min_value=0, value=100, step=10)
            churn_rate = st.slider("Monthly Churn Rate (%)", 0, 50, 5)
            monthly_revenue = monthly_price * subscribers

        else:  # Commission-based
            transaction_value = st.number_input("Average Transaction Value ($)", min_value=0.0, value=100.0, step=10.0)
            transactions_per_month = st.number_input("Transactions per Month", min_value=0, value=200, step=10)
            commission_rate = st.slider("Commission Rate (%)", 0, 100, 10)
            monthly_revenue = transaction_value * transactions_per_month * (commission_rate / 100)

        st.write("### Costs")
        fixed_costs = st.number_input("Fixed Monthly Costs ($)", min_value=0, value=5000, step=500)
        variable_cost_percent = st.slider("Variable Costs (% of revenue)", 0, 100, 30)

        growth_rate = st.slider("Monthly Growth Rate (%)", 0, 50, 10)

    with col2:
        st.write("### Projections")

        # Calculate metrics
        variable_costs = monthly_revenue * (variable_cost_percent / 100)
        total_costs = fixed_costs + variable_costs
        monthly_profit = monthly_revenue - total_costs
        profit_margin = (monthly_profit / monthly_revenue * 100) if monthly_revenue > 0 else 0

        st.metric("Monthly Revenue", f"${monthly_revenue:,.2f}")
        st.metric("Monthly Profit", f"${monthly_profit:,.2f}", f"{profit_margin:.1f}% margin")
        st.metric("Break-even Point", f"${fixed_costs / (1 - variable_cost_percent/100):,.2f} revenue needed")

        # 12-month projection
        st.write("### 12-Month Forecast")

        projections = []
        current_revenue = monthly_revenue

        for month in range(1, 13):
            current_variable_costs = current_revenue * (variable_cost_percent / 100)
            current_total_costs = fixed_costs + current_variable_costs
            current_profit = current_revenue - current_total_costs

            projections.append({
                "Month": month,
                "Revenue": current_revenue,
                "Costs": current_total_costs,
                "Profit": current_profit
            })

            current_revenue *= (1 + growth_rate / 100)

        # Display summary
        year_revenue = sum(p["Revenue"] for p in projections)
        year_profit = sum(p["Profit"] for p in projections)

        st.write(f"**Year 1 Total Revenue:** ${year_revenue:,.2f}")
        st.write(f"**Year 1 Total Profit:** ${year_profit:,.2f}")

        if year_profit > 0:
            st.success(f"💰 Your startup could be profitable within 12 months!")
        else:
            months_to_profit = next((i for i, p in enumerate(projections, 1) if p["Profit"] > 0), None)
            if months_to_profit:
                st.warning(f"⏰ Estimated time to profitability: {months_to_profit} months")
            else:
                st.error("⚠️ Not profitable in first 12 months. Consider adjusting your model.")

# MARKET ANALYSIS
elif page == "Market Analysis":
    st.write("## 📊 Market Analysis Tool")
    st.write("Analyze your target market and competition")

    market_name = st.text_input("Market/Industry Name", "SaaS Productivity Tools")

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Market Size")
        total_addressable_market = st.number_input(
            "Total Addressable Market (TAM) - $M",
            min_value=0,
            value=1000,
            step=50,
            help="Total market demand for your product"
        )

        serviceable_market = st.number_input(
            "Serviceable Available Market (SAM) - $M",
            min_value=0,
            value=200,
            step=10,
            help="Portion of TAM you can realistically serve"
        )

        target_market = st.number_input(
            "Serviceable Obtainable Market (SOM) - $M",
            min_value=0,
            value=20,
            step=1,
            help="Portion you can realistically capture"
        )

    with col2:
        st.write("### Competition Analysis")
        num_competitors = st.slider("Number of Main Competitors", 0, 20, 5)
        market_leader_share = st.slider("Market Leader's Share (%)", 0, 100, 30)

        your_differentiation = st.text_area(
            "Your Key Differentiators",
            "Better UX, Lower price, Faster onboarding"
        )

    if st.button("Analyze Market"):
        st.write("---")
        st.write("### Market Analysis Results")

        # Market size visualization
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("TAM", f"${total_addressable_market}M", "Total Opportunity")
        with col2:
            st.metric("SAM", f"${serviceable_market}M", f"{serviceable_market/total_addressable_market*100:.0f}% of TAM")
        with col3:
            st.metric("SOM", f"${target_market}M", f"{target_market/serviceable_market*100:.0f}% of SAM")

        st.write("### Competitive Landscape")
        st.write(f"**Number of Competitors:** {num_competitors}")
        st.write(f"**Market Leader Share:** {market_leader_share}%")
        st.write(f"**Remaining Market Share:** {100-market_leader_share}% (distributed among {num_competitors-1} competitors)")

        average_competitor_share = (100 - market_leader_share) / max(num_competitors - 1, 1)
        st.write(f"**Average Competitor Share:** {average_competitor_share:.1f}%")

        st.write("### Your Differentiators")
        st.info(your_differentiation)

        st.write("### Recommendations")
        if num_competitors < 5:
            st.success("✅ Low competition - Great opportunity to establish market presence")
        elif num_competitors < 10:
            st.warning("⚠️ Moderate competition - Focus on differentiation")
        else:
            st.error("⚠️ High competition - Strong differentiation required")

        if target_market < serviceable_market * 0.05:
            st.warning("💡 Your SOM is very conservative. Consider if you can capture more market share.")

        potential_revenue_y1 = target_market * 1_000_000 * 0.1  # 10% of SOM in year 1
        st.write(f"### Revenue Potential")
        st.write(f"If you capture 10% of your SOM in Year 1: **${potential_revenue_y1:,.0f}**")

# Footer
st.write("---")
st.caption("💰 Startup Money Maker - Built to help you build profitable businesses")
