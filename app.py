import streamlit as st
import pandas as pd
import plotly.express as px

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="VoC & Roadmap Intelligence",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.dashboard-title {
    font-size: 34px;
    font-weight: 700;
    margin-bottom: 5px;
}

.dashboard-subtitle {
    font-size: 16px;
    color: #64748b;
    margin-bottom: 25px;
}

.section-title {
    font-size: 22px;
    font-weight: 650;
    margin-top: 20px;
    margin-bottom: 15px;
}

.kpi-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

.kpi-title {
    color: #64748b;
    font-size: 14px;
}

.kpi-value {
    font-size: 28px;
    font-weight: 700;
    margin-top: 5px;
}

.insight-box {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    line-height: 1.8;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# LOAD DATA
# =========================================================

feedback = pd.read_csv("data/customer_feedback.csv")
roadmap = pd.read_csv("data/product_roadmap.csv")

feedback["Feedback Date"] = pd.to_datetime(
    feedback["Feedback Date"]
)

# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="dashboard-title">'
    '🎯 Customer Feedback & Product Roadmap Alignment'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Voice of Customer → Pain Point → Business Impact → '
    'Priority → Product Decision → Roadmap'
    '</div>',
    unsafe_allow_html=True
)

# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.title("🎛️ Dashboard Controls")
st.sidebar.caption("Filter customer insights")

segments = st.sidebar.multiselect(
    "Customer Segment",
    sorted(feedback["Customer Segment"].unique()),
    default=sorted(feedback["Customer Segment"].unique())
)

sources = st.sidebar.multiselect(
    "Feedback Source",
    sorted(feedback["Feedback Source"].unique()),
    default=sorted(feedback["Feedback Source"].unique())
)

areas = st.sidebar.multiselect(
    "Product Area",
    sorted(feedback["Product Area"].unique()),
    default=sorted(feedback["Product Area"].unique())
)

types = st.sidebar.multiselect(
    "Feedback Type",
    sorted(feedback["Feedback Type"].unique()),
    default=sorted(feedback["Feedback Type"].unique())
)

quarters = st.sidebar.multiselect(
    "Roadmap Quarter",
    sorted(feedback["Roadmap Quarter"].unique()),
    default=sorted(feedback["Roadmap Quarter"].unique())
)

# =========================================================
# FILTER DATA
# =========================================================

df = feedback[
    feedback["Customer Segment"].isin(segments)
    & feedback["Feedback Source"].isin(sources)
    & feedback["Product Area"].isin(areas)
    & feedback["Feedback Type"].isin(types)
    & feedback["Roadmap Quarter"].isin(quarters)
].copy()

# =========================================================
# KPI CALCULATIONS
# =========================================================

total_feedback = len(df)

avg_csat = (
    df["Customer Satisfaction Score"].mean()
    if len(df) > 0 else 0
)

promoters = (df["NPS Score"] >= 9).sum()
detractors = (df["NPS Score"] <= 6).sum()

nps = (
    ((promoters / len(df)) * 100)
    - ((detractors / len(df)) * 100)
    if len(df) > 0 else 0
)

high_priority = len(
    df[df["Priority Score"] >= 55]
)

roadmap_aligned = len(
    df[df["Roadmap Decision"] == "Roadmap"]
)

alignment = (
    roadmap_aligned / len(df) * 100
    if len(df) > 0 else 0
)

# =========================================================
# KPI SECTION
# =========================================================

st.markdown(
    '<div class="section-title">'
    'Executive Product Health'
    '</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4, c5 = st.columns(5)

kpis = [
    ("Total Feedback", f"{total_feedback:,}"),
    ("NPS", f"{nps:.1f}"),
    ("Average CSAT", f"{avg_csat:.2f}/5"),
    ("High Priority", f"{high_priority:,}"),
    ("Roadmap Alignment", f"{alignment:.1f}%")
]

for col, (title, value) in zip(
    [c1, c2, c3, c4, c5],
    kpis
):
    with col:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-title">{title}</div>
                <div class="kpi-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.write("")

# =========================================================
# CUSTOMER SENTIMENT
# =========================================================

st.markdown(
    '<div class="section-title">'
    'Customer Voice & Sentiment'
    '</div>',
    unsafe_allow_html=True
)

c1, c2 = st.columns(2)

with c1:

    sentiment = pd.DataFrame({
        "Sentiment": [
            "Positive",
            "Neutral",
            "Negative"
        ],
        "Count": [
            len(df[df["Sentiment Score"] > 0.25]),

            len(
                df[
                    (df["Sentiment Score"] >= -0.25)
                    & (df["Sentiment Score"] <= 0.25)
                ]
            ),

            len(df[df["Sentiment Score"] < -0.25])
        ]
    })

    fig = px.pie(
        sentiment,
        names="Sentiment",
        values="Count",
        hole=0.55,
        title="Customer Sentiment"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with c2:

    feedback_types = (
        df["Feedback Type"]
        .value_counts()
        .reset_index()
    )

    feedback_types.columns = [
        "Feedback Type",
        "Count"
    ]

    fig = px.bar(
        feedback_types,
        x="Count",
        y="Feedback Type",
        orientation="h",
        text="Count",
        title="Feedback Type Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =========================================================
# FEATURE REQUEST RANKING
# =========================================================

st.markdown(
    '<div class="section-title">'
    '🚀 Feature Demand Intelligence'
    '</div>',
    unsafe_allow_html=True
)

feature_df = (
    df.groupby("Feature Requested")
    .agg(
        Requests=("Feedback ID", "count"),
        Customer_Impact=("Customer Impact Score", "mean"),
        Business_Value=("Business Value Score", "mean"),
        Priority=("Priority Score", "mean")
    )
    .reset_index()
    .sort_values(
        "Requests",
        ascending=False
    )
    .head(10)
)

fig = px.bar(
    feature_df,
    x="Requests",
    y="Feature Requested",
    orientation="h",
    text="Requests",
    title="Top Requested Features"
)

fig.update_layout(
    yaxis=dict(
        categoryorder="total ascending"
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================================================
# PRODUCT AREA + CUSTOMER SEGMENT
# =========================================================

c1, c2 = st.columns(2)

with c1:

    area_df = (
        df["Product Area"]
        .value_counts()
        .reset_index()
    )

    area_df.columns = [
        "Product Area",
        "Feedback"
    ]

    fig = px.bar(
        area_df,
        x="Product Area",
        y="Feedback",
        title="Feedback by Product Area"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with c2:

    segment_df = (
        df["Customer Segment"]
        .value_counts()
        .reset_index()
    )

    segment_df.columns = [
        "Customer Segment",
        "Feedback"
    ]

    fig = px.bar(
        segment_df,
        x="Customer Segment",
        y="Feedback",
        text="Feedback",
        title="Customer Segment Analysis"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =========================================================
# IMPACT VS EFFORT
# =========================================================

st.markdown(
    '<div class="section-title">'
    '⚡ Product Prioritization'
    '</div>',
    unsafe_allow_html=True
)

effort_map = {
    "Low": 1,
    "Medium": 2,
    "High": 3
}

impact_df = (
    df.groupby("Feature Requested")
    .agg(
        Customer_Impact=(
            "Customer Impact Score",
            "mean"
        ),
        Business_Value=(
            "Business Value Score",
            "mean"
        ),
        Development_Effort=(
            "Development Effort",
            "first"
        ),
        Requests=(
            "Feedback ID",
            "count"
        )
    )
    .reset_index()
)

impact_df["Effort"] = (
    impact_df["Development_Effort"]
    .map(effort_map)
)

fig = px.scatter(
    impact_df,
    x="Effort",
    y="Customer_Impact",
    size="Requests",
    hover_name="Feature Requested",
    color="Business_Value",
    title="Impact vs Effort Matrix"
)

fig.update_xaxes(
    tickmode="array",
    tickvals=[1, 2, 3],
    ticktext=[
        "Low Effort",
        "Medium Effort",
        "High Effort"
    ]
)

fig.update_yaxes(
    title="Customer Impact"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.info(
    "Quick Wins = High Impact + Low Effort | "
    "Strategic Initiatives = High Impact + High Effort | "
    "Fill-ins = Low Impact + Low Effort | "
    "Avoid/Postpone = Low Impact + High Effort"
)

# =========================================================
# FEEDBACK → ROADMAP FUNNEL
# =========================================================

st.markdown(
    '<div class="section-title">'
    '🔄 Feedback → Roadmap Funnel'
    '</div>',
    unsafe_allow_html=True
)

funnel_data = pd.DataFrame({
    "Stage": [
        "Customer Feedback",
        "Pain Points",
        "High Priority",
        "Roadmap Aligned",
        "Planned"
    ],
    "Count": [
        len(df),

        len(
            df[
                df["Pain Point Category"].notna()
            ]
        ),

        len(
            df[
                df["Priority Score"] >= 55
            ]
        ),

        len(
            df[
                df["Roadmap Decision"]
                == "Roadmap"
            ]
        ),

        len(
            df[
                df["Feedback Status"]
                == "Planned"
            ]
        )
    ]
})

fig = px.funnel(
    funnel_data,
    y="Stage",
    x="Count",
    title="Customer Voice to Product Decision"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================================================
# ROADMAP TIMELINE
# =========================================================

st.markdown(
    '<div class="section-title">'
    '🗺️ Product Roadmap Timeline'
    '</div>',
    unsafe_allow_html=True
)

fig = px.bar(
    roadmap,
    x="Planned Release",
    y="Business Value",
    color="Status",
    text="Feature Name",
    title="Planned Product Initiatives"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================================================
# NOW / NEXT / LATER
# =========================================================

st.markdown(
    '<div class="section-title">'
    '📅 Now / Next / Later'
    '</div>',
    unsafe_allow_html=True
)

now = (
    df[
        df["Roadmap Decision"]
        == "Roadmap"
    ]
    .sort_values(
        "Priority Score",
        ascending=False
    )
    .drop_duplicates(
        "Feature Requested"
    )
    .head(5)
)

next_items = (
    df[
        df["Roadmap Decision"]
        == "Evaluate"
    ]
    .sort_values(
        "Priority Score",
        ascending=False
    )
    .drop_duplicates(
        "Feature Requested"
    )
    .head(5)
)

later = (
    df[
        df["Roadmap Decision"].isin(
            ["Monitor", "Reject"]
        )
    ]
    .sort_values(
        "Priority Score",
        ascending=False
    )
    .drop_duplicates(
        "Feature Requested"
    )
    .head(5)
)

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown("### 🔴 NOW")

    if len(now) > 0:
        for item in now["Feature Requested"]:
            st.write("•", item)
    else:
        st.write("No items")

with c2:

    st.markdown("### 🟡 NEXT")

    if len(next_items) > 0:
        for item in next_items["Feature Requested"]:
            st.write("•", item)
    else:
        st.write("No items")

with c3:

    st.markdown("### 🟢 LATER")

    if len(later) > 0:
        for item in later["Feature Requested"]:
            st.write("•", item)
    else:
        st.write("No items")

# =========================================================
# PRIORITY ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-title">'
    '🔥 Priority Analysis'
    '</div>',
    unsafe_allow_html=True
)

priority_counts = (
    df["Priority Score"]
    .apply(
        lambda x:
        "Critical" if x >= 70
        else "High Priority" if x >= 55
        else "Medium Priority" if x >= 40
        else "Low Priority" if x >= 25
        else "Monitor"
    )
    .value_counts()
    .reset_index()
)

priority_counts.columns = [
    "Priority",
    "Count"
]

fig = px.bar(
    priority_counts,
    x="Priority",
    y="Count",
    text="Count",
    title="Feedback Priority Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================================================
# RETENTION RISK
# =========================================================

st.markdown(
    '<div class="section-title">'
    '⚠️ Customer Retention Risk'
    '</div>',
    unsafe_allow_html=True
)

risk_df = (
    df["Retention Risk"]
    .value_counts()
    .reset_index()
)

risk_df.columns = [
    "Retention Risk",
    "Customers"
]

fig = px.pie(
    risk_df,
    names="Retention Risk",
    values="Customers",
    hole=0.5,
    title="Retention Risk Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================================================
# HIGH-VALUE REQUESTS
# =========================================================

st.markdown(
    '<div class="section-title">'
    '💰 High Business-Value Requests'
    '</div>',
    unsafe_allow_html=True
)

high_value = (
    df[
        (df["Business Value Score"] >= 8)
        & (df["Customer Impact Score"] >= 8)
    ]
    .groupby("Feature Requested")
    .agg(
        Requests=("Feedback ID", "count"),
        Business_Value=(
            "Business Value Score",
            "mean"
        ),
        Customer_Impact=(
            "Customer Impact Score",
            "mean"
        ),
        Priority=(
            "Priority Score",
            "mean"
        )
    )
    .reset_index()
    .sort_values(
        "Priority",
        ascending=False
    )
)

st.dataframe(
    high_value,
    use_container_width=True,
    hide_index=True
)

# =========================================================
# UNALIGNED FEEDBACK
# =========================================================

st.markdown(
    '<div class="section-title">'
    '🚫 Feedback Not Currently Aligned'
    '</div>',
    unsafe_allow_html=True
)

unaligned = df[
    df["Roadmap Decision"].isin(
        ["Monitor", "Reject"]
    )
][
    [
        "Feedback ID",
        "Feature Requested",
        "Pain Point Category",
        "Priority Score",
        "Roadmap Decision"
    ]
].sort_values(
    "Priority Score",
    ascending=False
)

st.dataframe(
    unaligned,
    use_container_width=True,
    hide_index=True
)

# =========================================================
# PRODUCT MANAGER RECOMMENDATIONS
# =========================================================

st.markdown(
    '<div class="section-title">'
    '💡 Product Manager Recommendations'
    '</div>',
    unsafe_allow_html=True
)

top_feature = (
    feature_df.iloc[0]["Feature Requested"]
    if not feature_df.empty
    else "N/A"
)

high_retention_risk = len(
    df[
        df["Retention Risk"]
        == "High"
    ]
)

high_severity = len(
    df[
        df["Severity Level"].isin(
            ["High", "Critical"]
        )
    ]
)

negative_feedback = len(
    df[
        df["Sentiment Score"] < -0.25
    ]
)

st.markdown(
    f"""
    <div class="insight-box">

    **🎯 Highest Customer Demand:** {top_feature}

    **⚠️ High Retention-Risk Feedback:** {high_retention_risk}

    **🚨 High/Critical Severity Issues:** {high_severity}

    **🔴 Negative Sentiment Feedback:** {negative_feedback}

    **📌 Product Recommendation:** Prioritize customer problems
    that combine high customer impact, strong business value,
    strategic alignment and manageable development effort.

    **💡 Product Principle:** Customer feedback informs the roadmap;
    it does not automatically determine the roadmap.

    </div>
    """,
    unsafe_allow_html=True
)

# =========================================================
# PRODUCT MANAGER DECISION TABLE
# =========================================================

st.markdown(
    '<div class="section-title">'
    '📊 Product Manager Decision Table'
    '</div>',
    unsafe_allow_html=True
)

decision_df = (
    df.groupby("Feature Requested")
    .agg(
        Customer_Requests=(
            "Feedback ID",
            "count"
        ),
        Customer_Impact=(
            "Customer Impact Score",
            "mean"
        ),
        Business_Value=(
            "Business Value Score",
            "mean"
        ),
        Strategic_Alignment=(
            "Strategic Alignment Score",
            "mean"
        ),
        Priority_Score=(
            "Priority Score",
            "mean"
        ),
        Roadmap_Decision=(
            "Roadmap Decision",
            "first"
        ),
        Roadmap_Quarter=(
            "Roadmap Quarter",
            "first"
        )
    )
    .reset_index()
    .sort_values(
        "Priority_Score",
        ascending=False
    )
)

st.dataframe(
    decision_df,
    use_container_width=True,
    hide_index=True
)

# =========================================================
# DATA VIEWERS
# =========================================================

with st.expander(
    "📋 View Customer Feedback Dataset"
):

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

with st.expander(
    "🗺️ View Product Roadmap Dataset"
):

    st.dataframe(
        roadmap,
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# DOWNLOAD
# =========================================================

st.markdown(
    '<div class="section-title">'
    '📥 Export Analysis'
    '</div>',
    unsafe_allow_html=True
)

csv_data = df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Feedback CSV",
    data=csv_data,
    file_name="filtered_customer_feedback.csv",
    mime="text/csv"
)

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "Customer Feedback & Product Roadmap Alignment Dashboard | "
    "Product Management Analytics Portfolio Project"
)