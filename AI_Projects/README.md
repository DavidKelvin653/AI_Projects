# AI Data Analyst 📊🤖

AI Data Analyst is a Streamlit-based web application that allows you to upload CSV datasets and interact with them using natural language questions. The app leverages OpenAI's GPT models to provide insights and generate charts automatically.

---

## 🚀 Features
- Upload CSV files for analysis.
- Preview your dataset in a clean interface.
- Ask natural language questions about your data.
- Get AI-generated insights and explanations.
- Automatically generate charts (line, bar, histogram) based on AI suggestions.
- Download charts as PNG files.

---

## 🛠️ Tech Stack
- **Python 3.9+**
- **Streamlit** – for the interactive web app.
- **Pandas** – for data handling.
- **Matplotlib** – for chart generation.
- **OpenAI API** – for AI-powered insights.

---

## 📂 Project Structure
AI-Data-Analyst/
│
├── FirstAI.py               # Main Streamlit application
├── README.md            # Project documentation
├── requirements.md      # Dependencies list


---

## ⚙️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/ai-data-analyst.git
   cd ai-data-analyst

Create a virtual environment (recommended):

bash
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows

Install dependencies:

bash
pip install -r requirements.txt

#Run
streamlit run app.py
