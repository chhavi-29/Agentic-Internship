# 📰 Agentic AI Internship – Qualifying Assignment

## 📌 Task
- Extract **Opinion / Editorial** pages from newspaper PDFs.
- Merge them into a single consolidated PDF.

---

## ⚙️ Tools
- Python 3.x  
- PyMuPDF (`fitz`) for text extraction  
- PyPDF2 for merging  

---

## 🚀 Usage
1. Clone this repo:
   ```bash
   git clone https://github.com/<your-username>/Agentic-Internship.git
   cd Agentic-Internship
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate      # Windows
   ```

3. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the pipeline:
   ```bash
   python pipeline.py
   ```

5. Output:
   - Final merged PDF → `merged_opinions.pdf`

---

## 📂 Repo Structure
```
├── pipeline.py
├── requirements.txt
├── merged_opinions.pdf
├── .gitignore
└── README.md
```
