# AI Email Intelligence

An AI-powered email management application built with **Python** and **Streamlit**. It combines machine-learning-based email classification, deadline detection, smart notifications, calendar integration, and AI-assisted email replies to help users identify important messages and take action on time.

## Overview

Important academic, college, meeting, work, and personal emails often get mixed together. Deadlines can be buried in long messages, and manually tracking every task is time-consuming. AI Email Intelligence helps organize an inbox by predicting each email's priority and category, detecting deadlines in its text, and surfacing urgent items through a dashboard and alerts.

## Key Features

- **Priority prediction:** Classifies emails as High, Medium, or Low priority.
- **Email categorization:** Sorts messages into Academic, College, Meeting, Work, and Personal categories.
- **Deadline detection:** Extracts explicit dates and times, as well as relative phrases such as “tomorrow” and “next week.”
- **Urgency adjustment:** Raises an email's priority when a detected deadline is approaching.
- **Urgent assignment alerts:** Flags high-priority academic assignments with very near deadlines and can trigger Windows desktop notifications and an audio alert.
- **AI-assisted replies:** Generates short, professional, and friendly email reply suggestions using Gemma 4.
- **Email provider integration:** Supports Gmail and Microsoft Outlook.
- **Calendar integration:** Supports Google Calendar and Outlook Calendar event creation.
- **Interactive dashboard:** Displays email summaries, priority counts, analysis results, and calendar information.
- **Dark and light themes:** Provides a dashboard with switchable visual themes.

## How It Works

1. **Connect:** Authenticate with Gmail or Outlook.
2. **Fetch:** Retrieve inbox messages through the relevant provider API.
3. **Predict:** Analyze the email subject and body to predict priority and category.
4. **Detect and refine:** Extract deadlines from message text and adjust urgency when a deadline is close.
5. **Act:** Display the results, trigger supported desktop alerts, and create calendar events when configured.

## Machine Learning Approach

The application uses scikit-learn text-classification models for email analysis.

| Component | Purpose | Reported result |
|---|---|---:|
| Priority classifier | Predicts High, Medium, or Low priority | **90.6% test accuracy** |
| Balanced category classifier | Predicts one of five email categories | **65.6% test accuracy** |
| Naive Bayes baseline | Baseline for category-classification comparison | **43.8% test accuracy** |

The category model was evaluated on a manually labelled dataset of **128 emails** across five categories. The dataset is imbalanced, so class balancing was used to improve the category classifier's handling of less-represented classes. In the reported comparison, the balanced category model achieved a macro F1-score of **0.64**, compared with **0.23** for the Naive Bayes baseline.

*These are results reported for this project's test split; performance may differ on new emails or a larger dataset.*

## Technology Stack

- **Language:** Python
- **Application interface:** Streamlit, HTML, CSS
- **Data handling:** pandas
- **Machine learning:** scikit-learn, joblib
- **Email integrations:** Gmail API, Microsoft Graph / Outlook authentication
- **Calendar integrations:** Google Calendar API, Outlook Calendar
- **Deadline processing:** Python regular expressions and date/time utilities
- **Desktop alerts:** Windows toast notifications and audio alerts
- **AI reply generation:** Gemma 4

## Running the Application

The Streamlit entry point is `app.py` inside the `email_priority_project` directory.

1. Clone this repository:

   ```bash
   git clone https://github.com/CAPITANO983/repo.git
   cd repo/email_priority_project
   ```

2. Create and activate a Python virtual environment (recommended).

   ```bash
   python -m venv .venv
   ```

   On Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   On macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install the dependencies used by the project. If the repository includes a `requirements.txt`, run:

   ```bash
   pip install -r requirements.txt
   ```

   Otherwise, install the dependencies listed in the project's imports and setup instructions.

4. Configure the required Gmail, Microsoft, Google Calendar, and Outlook credentials for the integrations you intend to use. Keep API secrets and OAuth credentials private; do not commit them to GitHub.

5. Start the Streamlit application:

   ```bash
   streamlit run app.py
   ```

   Streamlit will display the local address for the application in the terminal.

> **Note:** Email and calendar integrations require valid provider credentials and their respective OAuth setup. Some notification features are designed for Windows.

## Project Structure

```text
repo/
└── email_priority_project/
    ├── app.py
    ├── ... model files, data, and supporting modules
```

The exact supporting files may vary as the project evolves.

## Limitations and Future Improvements

- Expand the labelled email dataset, especially for under-represented categories.
- Evaluate the classifiers on a larger and more varied set of real-world messages.
- Explore transformer-based NLP models for richer contextual understanding.
- Add mobile or cross-platform notifications.
- Extend support to additional email providers.

## Security and Privacy

Use OAuth credentials and API tokens only through secure local configuration. Never publish client secrets, access tokens, refresh tokens, passwords, or private email data in the repository. Review provider permissions before connecting an account.

## Author

**Shaurya**  
B.Tech, Computer Science and Engineering (Data Science)  
Bennett University, Greater Noida

---

If you find this project interesting, feel free to explore the code and share suggestions for improvement.
