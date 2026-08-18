# 🎯 Customer Feedback & Product Roadmap Alignment Dashboard

> **A Product Management analytics dashboard that transforms Voice of Customer (VoC) data into customer insights, feature prioritization, business impact analysis, and product roadmap decisions.**

---

## 📌 Project Overview

The **Customer Feedback & Product Roadmap Alignment Dashboard** is an industry-oriented Product Management project designed to help Product Managers understand customer needs, identify recurring pain points, prioritize product opportunities, and align customer feedback with the product roadmap.

The project demonstrates an end-to-end Product Management workflow:

**Customer Voice → Pain Point → Customer Impact → Business Value → Priority → Product Decision → Roadmap**

The dashboard is built using **Python, Streamlit, Pandas, and Plotly** and provides an interactive interface for analyzing customer feedback and making data-driven product decisions.

---

## 🎯 Project Objective

The primary objective of this project is to build a practical Voice of Customer analytics platform that enables Product Managers to:

* Analyze customer feedback
* Identify recurring customer pain points
* Understand customer sentiment
* Measure CSAT and NPS
* Identify frequently requested features
* Evaluate customer impact
* Evaluate business value
* Analyze retention risk
* Assess strategic alignment
* Compare development effort
* Prioritize product opportunities
* Identify roadmap-aligned requests
* Build a Now / Next / Later roadmap
* Generate actionable Product Manager recommendations

---

## 💼 Business Problem

Modern SaaS and technology companies receive large volumes of customer feedback through:

* Surveys
* NPS responses
* Customer interviews
* Support tickets
* Product reviews
* Sales teams
* Customer Success teams
* Community forums
* Social media

However, raw customer feedback does not automatically translate into good product decisions.

Product teams need to determine:

> **Which customer problems should actually influence the roadmap?**

Building every requested feature can result in wasted engineering resources, increased product complexity, and poor strategic alignment.

This project addresses the problem by combining customer demand with:

**Customer Impact + Business Value + Strategic Alignment + Retention Risk + Development Effort**

---

# 🧠 Product Management Framework

The project follows a structured product decision framework:

```text
CUSTOMER FEEDBACK
        ↓
PAIN POINT
        ↓
CUSTOMER IMPACT
        ↓
BUSINESS VALUE
        ↓
STRATEGIC ALIGNMENT
        ↓
PRIORITY
        ↓
PRODUCT DECISION
        ↓
PRODUCT ROADMAP
```

This approach ensures that customer feedback **informs** product strategy without automatically determining the roadmap.

---

# 📊 Dataset

The project contains a realistic sample dataset containing:

### Customer Feedback Dataset

**120 customer feedback records**

Key fields include:

* Feedback ID
* Customer ID
* Customer Name
* Customer Segment
* Industry
* Subscription Plan
* Feedback Date
* Feedback Source
* Feedback Type
* Feedback Text
* Product Area
* Feature Requested
* Pain Point Category
* Severity Level
* Sentiment Score
* Customer Satisfaction Score
* NPS Score
* Frequency of Similar Requests
* Revenue Impact
* Retention Risk
* Business Value Score
* Customer Impact Score
* Strategic Alignment Score
* Development Effort
* Priority Score
* Roadmap Decision
* Roadmap Quarter
* Feedback Status

### Product Roadmap Dataset

The project also contains **15 roadmap initiatives** including:

* Feature ID
* Feature Name
* Planned Release
* Business Value
* Status

---

# 🔎 Feedback Sources

The project considers multiple Voice of Customer sources:

| Feedback Source     | Purpose                                  |
| ------------------- | ---------------------------------------- |
| Customer Interviews | Deep qualitative insights                |
| Surveys             | Structured customer feedback             |
| NPS Surveys         | Customer loyalty measurement             |
| Support Tickets     | Identification of real product problems  |
| Product Reviews     | Public customer perception               |
| Sales Feedback      | Customer objections and feature requests |
| Customer Success    | Retention and account insights           |
| Community Forums    | Emerging customer themes                 |
| Social Media        | Public sentiment and trends              |

---

# 🏷️ Feedback Classification

Customer feedback is categorized into:

* Feature Request
* Bug
* Usability Issue
* Performance Issue
* Pricing Feedback
* Integration Request
* Customer Experience Issue
* Product Enhancement
* Complaint
* Positive Feedback

This classification allows Product Managers to distinguish between **customer problems, feature requests, and product opportunities**.

---

# ⭐ Feature Prioritization

The project evaluates opportunities using multiple dimensions:

* Customer request frequency
* Customer segment importance
* Pain severity
* Customer impact
* Revenue impact
* Retention risk
* Business value
* Strategic alignment
* Development effort

The resulting priority score supports structured Product Management decisions.

---

# ⚡ Impact vs Effort Framework

The dashboard uses an Impact vs Effort matrix.

### 🟢 Quick Wins

**High Impact + Low Effort**

Features that can provide significant customer value with relatively low development effort.

### 🔵 Strategic Initiatives

**High Impact + High Effort**

Major product opportunities requiring significant investment and planning.

### 🟡 Fill-ins

**Low Impact + Low Effort**

Smaller improvements that can be completed when capacity is available.

### 🔴 Avoid / Postpone

**Low Impact + High Effort**

Requests that may not justify their engineering investment.

---

# 📈 Dashboard Features

The Streamlit dashboard includes:

### Executive KPIs

* Total Feedback
* NPS
* Average CSAT
* High Priority Requests
* Roadmap Alignment %

### Customer Analytics

* Customer Sentiment
* Feedback Type Distribution
* Customer Segment Analysis
* Retention Risk Analysis

### Product Analytics

* Feature Request Ranking
* Product Area Analysis
* High Business-Value Requests
* Priority Distribution

### Prioritization

* Impact vs Effort Matrix
* Priority Analysis
* Customer Impact
* Business Value
* Strategic Alignment

### Roadmap Intelligence

* Feedback-to-Roadmap Funnel
* Roadmap Timeline
* Now / Next / Later Roadmap
* Roadmap-Aligned Requests
* Unaligned Feedback

### Decision Support

* Product Manager Recommendations
* Product Manager Decision Table
* Filtered Feedback Analysis
* CSV Export

---

# 🖼️ Dashboard Screenshots

The project includes **15 dashboard screenshots** demonstrating the complete Product Management analytics workflow.

## Dashboard 1

![Dashboard 1](screenshots/dashboard1.png)

## Dashboard 2

![Dashboard 2](screenshots/dashboard2.png)

## Dashboard 3

![Dashboard 3](screenshots/dashboard3.png)

## Dashboard 4

![Dashboard 4](screenshots/dashboard4.png)

## Dashboard 5

![Dashboard 5](screenshots/dashboard5.png)

## Dashboard 6

![Dashboard 6](screenshots/dashboard6.png)

## Dashboard 7

![Dashboard 7](screenshots/dashboard7.png)

## Dashboard 8

![Dashboard 8](screenshots/dashboard8.png)

## Dashboard 9

![Dashboard 9](screenshots/dashboard9.png)

## Dashboard 10

![Dashboard 10](screenshots/dashboard10.png)

## Dashboard 11

![Dashboard 11](screenshots/dashboard11.png)

## Dashboard 12

![Dashboard 12](screenshots/dashboard12.png)

## Dashboard 13

![Dashboard 13](screenshots/dashboard13.png)

## Dashboard 14

![Dashboard 14](screenshots/dashboard14.png)

## Dashboard 15

![Dashboard 15](screenshots/dashboard15.png)

---

# 📊 Key KPIs

### Total Feedback

Total number of customer feedback records analyzed.

### Customer Satisfaction Score

Measures customer satisfaction using a 1–5 scale.

### Net Promoter Score

NPS measures customer loyalty:

```text
NPS = % Promoters − % Detractors
```

### Sentiment Score

Represents the overall positive or negative tone of customer feedback.

### Feedback Frequency

Measures how frequently similar customer requests appear.

### Customer Impact Score

Measures the potential impact of solving a customer problem.

### Business Value Score

Measures potential business value generated by an improvement.

### Strategic Alignment Score

Measures how closely an opportunity supports product strategy.

### Retention Risk

Identifies feedback associated with potential customer churn.

### Priority Score

Combines multiple customer and business factors to support product prioritization.

---

# 🗺️ Now / Next / Later Roadmap

## 🔴 NOW

Includes:

* Critical customer pain points
* High-priority issues
* High-impact quick wins
* Important retention-risk problems

## 🟡 NEXT

Includes:

* High-value product improvements
* Strategically aligned opportunities
* Features requiring additional planning

## 🟢 LATER

Includes:

* Long-term opportunities
* Experimental ideas
* Lower-priority requests
* Items requiring further validation

---

# 💡 Product Manager Insights

The dashboard enables Product Managers to identify:

* Most common customer complaints
* Most requested features
* Highest-severity pain points
* High-value customer opportunities
* Churn-risk feedback
* Revenue-impacting requests
* Quick-win opportunities
* Strategic product opportunities
* Low-priority requests
* Requests that should not be added to the roadmap

---

# 🎯 Product Management Decision Principle

A key principle demonstrated by this project is:

> **Customer feedback should influence product strategy, but Product Managers should not blindly build every requested feature.**

Product decisions should balance:

```text
Customer Value
      +
Business Value
      +
Strategic Alignment
      +
Retention Impact
      +
Development Effort
```

---

# 🛠️ Technology Stack

| Technology | Purpose                       |
| ---------- | ----------------------------- |
| Python     | Application development       |
| Streamlit  | Interactive dashboard         |
| Pandas     | Data processing               |
| Plotly     | Data visualization            |
| CSV        | Dataset storage               |
| Git        | Version control               |
| GitHub     | Portfolio and project hosting |

---

# 📁 Project Structure

```text
Customer-Feedback-Roadmap-Dashboard/
│
├── data/
│   ├── customer_feedback.csv
│   └── product_roadmap.csv
│
├── screenshots/
│   ├── dashboard1.png
│   ├── dashboard2.png
│   ├── dashboard3.png
│   ├── dashboard4.png
│   ├── dashboard5.png
│   ├── dashboard6.png
│   ├── dashboard7.png
│   ├── dashboard8.png
│   ├── dashboard9.png
│   ├── dashboard10.png
│   ├── dashboard11.png
│   ├── dashboard12.png
│   ├── dashboard13.png
│   ├── dashboard14.png
│   └── dashboard15.png
│
├── reports/
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Open the project

```bash
cd Customer-Feedback-Roadmap-Dashboard
```

### 3. Create virtual environment

```bash
python -m venv .venv
```

### 4. Activate environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Streamlit

```bash
streamlit run app.py
```

The dashboard will open at:

```text
http://localhost:8501
```

---

# 🚀 Future Scope

The project can be extended with:

* AI-powered sentiment analysis
* NLP-based feedback classification
* Automated feedback clustering
* Jira integration
* Salesforce integration
* CRM integration
* Real-time feedback collection
* Customer churn prediction
* Product usage analytics
* Automated roadmap recommendations
* Real customer feedback APIs

---

# 🎓 Skills Demonstrated

This project demonstrates practical skills in:

**Product Management**

**Voice of Customer**

**Customer Feedback Analysis**

**Customer Insights**

**Product Analytics**

**Feature Prioritization**

**Product Strategy**

**Product Roadmapping**

**NPS & CSAT Analysis**

**Customer Retention**

**Business Analysis**

**Stakeholder Management**

**Data Visualization**

**Streamlit Dashboard Development**

---

# 🙏 Mentor Acknowledgement

I would like to sincerely thank my mentor **Umesh Yadav** for his continuous guidance, mentorship, encouragement, and valuable support throughout my learning and project development journey.

His guidance has helped me strengthen my understanding of practical industry-oriented projects, analytical thinking, and professional project presentation.

**Thank you for your constant support and mentorship.**

---

# 👩‍💻 Project Author

**Sai Hema**

Product Management | Data Analytics | AI/ML | Python

---

# ⭐ Portfolio Note

This project was developed as a practical Product Management portfolio project to demonstrate how customer feedback can be transformed into structured product insights, prioritization decisions, and roadmap strategy.

**Customer Voice → Product Insight → Business Impact → Prioritization → Roadmap**
