import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

customer_names = [
    "Aarav Sharma", "Priya Mehta", "Rahul Verma", "Ananya Rao",
    "Vikram Singh", "Neha Patel", "Rohan Kapoor", "Sneha Iyer",
    "Arjun Nair", "Kavya Reddy", "Aditya Shah", "Meera Joshi",
    "Karan Malhotra", "Ishita Das", "Nikhil Gupta"
]

segments = ["Enterprise", "Mid-Market", "SMB", "Startup"]
industries = [
    "SaaS", "FinTech", "Healthcare", "Education",
    "Retail", "IT Services", "E-commerce"
]
plans = ["Enterprise", "Business", "Professional", "Starter"]

sources = [
    "Customer Interview", "Survey", "NPS Survey",
    "Support Ticket", "Product Review", "Sales Feedback",
    "Customer Success", "Community Forum", "Social Media"
]

feedback_types = [
    "Feature Request", "Bug", "Usability Issue",
    "Performance Issue", "Pricing Feedback",
    "Integration Request", "Customer Experience Issue",
    "Product Enhancement", "Complaint", "Positive Feedback"
]

product_areas = [
    "Dashboard", "Reporting", "Analytics", "Mobile App",
    "Integrations", "Authentication", "Notifications",
    "Search", "Billing", "User Management"
]

features = [
    "Advanced Analytics",
    "Custom Reports",
    "Mobile Application",
    "Salesforce Integration",
    "Slack Integration",
    "SSO Authentication",
    "Real-Time Notifications",
    "Advanced Search",
    "Flexible Billing",
    "Role-Based Access",
    "AI-Powered Insights",
    "Dashboard Customization",
    "API Improvements",
    "Performance Optimization",
    "Workflow Automation"
]

pain_points = [
    "Slow performance",
    "Limited reporting",
    "Poor usability",
    "Missing integration",
    "Complex navigation",
    "Limited customization",
    "Notification delays",
    "Authentication difficulty",
    "Billing complexity",
    "Insufficient analytics"
]

feedback_templates = [
    "We need better {feature} because the current experience is limiting our workflow.",
    "The {area} is difficult to use and takes too much time.",
    "Please improve {feature}; our team uses this functionality every day.",
    "We are experiencing performance issues in {area}.",
    "The lack of {feature} is becoming a major problem for our team.",
    "It would be helpful to have {feature} available.",
    "Our users are frustrated with the current {area} experience.",
    "We would like better customization in {area}.",
    "The current process for {area} is too complicated.",
    "We are happy with the product but would like improvements to {feature}."
]

rows = []

start_date = datetime(2026, 1, 1)

for i in range(1, 121):

    segment = random.choice(segments)
    feedback_type = random.choice(feedback_types)
    area = random.choice(product_areas)
    feature = random.choice(features)
    pain = random.choice(pain_points)

    if feedback_type == "Bug":
        severity = random.choice(["High", "Critical"])
    elif feedback_type in ["Complaint", "Performance Issue"]:
        severity = random.choice(["Medium", "High"])
    else:
        severity = random.choice(["Low", "Medium", "High"])

    sentiment = round(random.uniform(-1, 1), 2)

    if sentiment > 0.25:
        csat = random.randint(4, 5)
    elif sentiment < -0.25:
        csat = random.randint(1, 2)
    else:
        csat = random.randint(2, 4)

    nps = random.randint(-100, 100)

    frequency = random.randint(1, 35)

    revenue = random.choice(["Low", "Medium", "High"])
    retention = random.choice(["Low", "Medium", "High"])

    business_value = random.randint(1, 10)
    customer_impact = random.randint(1, 10)
    strategic_alignment = random.randint(1, 10)

    effort = random.choice(["Low", "Medium", "High"])

    priority_score = round(
        (
            frequency / 35 * 25
            + business_value / 10 * 20
            + customer_impact / 10 * 20
            + strategic_alignment / 10 * 20
            + (10 if retention == "High" else 5 if retention == "Medium" else 2)
            + (10 if severity == "Critical" else 7 if severity == "High" else 4)
        ),
        2
    )

    if priority_score >= 70:
        priority = "Critical"
    elif priority_score >= 55:
        priority = "High Priority"
    elif priority_score >= 40:
        priority = "Medium Priority"
    elif priority_score >= 25:
        priority = "Low Priority"
    else:
        priority = "Monitor"

    if priority in ["Critical", "High Priority"]:
        roadmap_decision = "Roadmap"
        roadmap_quarter = random.choice(["Q3 2026", "Q4 2026"])
    elif priority == "Medium Priority":
        roadmap_decision = "Evaluate"
        roadmap_quarter = random.choice(["Q4 2026", "Q1 2027"])
    else:
        roadmap_decision = random.choice(["Monitor", "Reject"])
        roadmap_quarter = "Later"

    feedback_status = random.choice([
        "New", "Under Review", "Prioritized", "Planned", "In Progress", "Resolved"
    ])

    feedback_text = random.choice(feedback_templates).format(
        feature=feature,
        area=area
    )

    rows.append({
        "Feedback ID": f"FB-{i:04d}",
        "Customer ID": f"CUST-{random.randint(1001, 1150)}",
        "Customer Name": random.choice(customer_names),
        "Customer Segment": segment,
        "Industry": random.choice(industries),
        "Subscription Plan": random.choice(plans),
        "Feedback Date": (
            start_date + timedelta(days=random.randint(0, 220))
        ).strftime("%Y-%m-%d"),
        "Feedback Source": random.choice(sources),
        "Feedback Type": feedback_type,
        "Feedback Text": feedback_text,
        "Product Area": area,
        "Feature Requested": feature,
        "Pain Point Category": pain,
        "Severity Level": severity,
        "Sentiment Score": sentiment,
        "Customer Satisfaction Score": csat,
        "NPS Score": nps,
        "Frequency of Similar Requests": frequency,
        "Revenue Impact": revenue,
        "Retention Risk": retention,
        "Business Value Score": business_value,
        "Customer Impact Score": customer_impact,
        "Strategic Alignment Score": strategic_alignment,
        "Development Effort": effort,
        "Priority Score": priority_score,
        "Roadmap Decision": roadmap_decision,
        "Roadmap Quarter": roadmap_quarter,
        "Feedback Status": feedback_status
    })

feedback_df = pd.DataFrame(rows)

roadmap_features = [
    ["FEAT-001", "Advanced Analytics", "Q3 2026", 9, "Planned"],
    ["FEAT-002", "Custom Reports", "Q3 2026", 8, "In Progress"],
    ["FEAT-003", "Mobile Application", "Q4 2026", 8, "Planned"],
    ["FEAT-004", "Salesforce Integration", "Q3 2026", 10, "In Progress"],
    ["FEAT-005", "Slack Integration", "Q4 2026", 7, "Planned"],
    ["FEAT-006", "SSO Authentication", "Q3 2026", 10, "Planned"],
    ["FEAT-007", "Real-Time Notifications", "Q4 2026", 8, "Planned"],
    ["FEAT-008", "Advanced Search", "Q1 2027", 7, "Planned"],
    ["FEAT-009", "Flexible Billing", "Q1 2027", 8, "Planned"],
    ["FEAT-010", "Role-Based Access", "Q3 2026", 9, "Released"],
    ["FEAT-011", "AI-Powered Insights", "Q4 2026", 10, "Planned"],
    ["FEAT-012", "Dashboard Customization", "Q4 2026", 8, "In Progress"],
    ["FEAT-013", "API Improvements", "Q1 2027", 9, "Planned"],
    ["FEAT-014", "Performance Optimization", "Q3 2026", 10, "In Progress"],
    ["FEAT-015", "Workflow Automation", "Q1 2027", 9, "Planned"]
]

roadmap_df = pd.DataFrame(
    roadmap_features,
    columns=[
        "Feature ID",
        "Feature Name",
        "Planned Release",
        "Business Value",
        "Status"
    ]
)

feedback_df.to_csv("data/customer_feedback.csv", index=False)
roadmap_df.to_csv("data/product_roadmap.csv", index=False)

print("Data generation completed successfully.")
print(f"Customer feedback records: {len(feedback_df)}")
print(f"Roadmap features: {len(roadmap_df)}")