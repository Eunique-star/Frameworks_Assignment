# 📊 CORD-19 Metadata Analysis & Streamlit App

This project explores the **CORD-19 metadata dataset** using Python for data cleaning, visualization, and interactive exploration with **Streamlit**.
It follows the structure of a beginner-friendly assignment designed to practice real-world data analysis.

---

## 🏆 Learning Objectives

By completing this project, you will:

* Load and explore a real-world dataset
* Perform **data cleaning** and preparation
* Create **meaningful visualizations**
* Build a **Streamlit app** for interactive analysis
* Document findings and reflect on challenges

---

## 📂 Dataset

* Source: **CORD-19 metadata (sample)** → `metadata_sample.csv`
* Contains metadata about COVID-19 research papers:

  * **title** – Paper title
  * **abstract** – Abstract text
  * **journal** – Publishing journal
  * **publish\_time** – Date of publication
  * **source\_x** – Dataset source

---

## ⚙️ Project Structure

### Part 1: Data Exploration

* Loaded dataset into a **pandas DataFrame**
* Inspected shape, data types, missing values
* Generated summary statistics

**Key Insight:**
The dataset is mostly **textual metadata**, with publication dates and journal names being most useful for structured analysis.

---

### Part 2: Data Cleaning & Preparation

* Converted `publish_time` to **datetime**
* Extracted **year** for time-based analysis
* Filled missing journals with `"Unknown"`
* Added `abstract_word_count` column

**Key Insight:**
Cleaning missing values preserved data integrity and allowed meaningful grouping by **year** and **journal**.

---

### Part 3: Data Analysis & Visualization

#### 1. Publications Over Time 📈

* Publications surged in **2020**, aligning with the pandemic outbreak.

#### 2. Top Journals 📊

* *The BMJ, Nature, Journal of Virology* were major contributors.

#### 3. Frequent Words in Titles ☁️

* Most common words: *covid, coronavirus, pandemic, health, sars, response*.

#### 4. Distribution by Source 📰

* Preprint repositories (*bioRxiv, medRxiv*) contributed heavily to early COVID-19 research.

**Key Insight:**
Research activity grew exponentially in 2020, with high-impact journals and preprints driving rapid dissemination of findings.

---

### Part 4: Streamlit Application

The interactive **Streamlit app** includes:

* 📌 **Year filter** (slider)
* 📌 Publications over time (line chart)
* 📌 Top journals (bar chart)
* 📌 Word cloud of titles
* 📌 Sample data table

**Run the app locally:**

```bash
streamlit run cord19_analysis.py
```

---

### Part 5: Documentation & Reflection

#### Findings

* COVID-19 caused a dramatic spike in research output in **2020**.
* Key journals (*BMJ, Nature, Journal of Virology*) were central to publishing.
* Title word analysis showed focus on *pandemic response and health*.
* Preprint servers accelerated early knowledge-sharing.

#### Challenges

* Many missing values in `abstract` and `journal`.
* Text cleaning required handling punctuation and stopwords.
* Full dataset (not sample) is very large and can be memory-intensive.

#### Reflections

* Learned **data cleaning & preparation** with pandas.
* Practiced **visualization** with matplotlib & seaborn.
* Built a **Streamlit app** for interactive exploration.
* Gained experience in **documenting insights clearly**.

---

## 📦 Requirements

Install dependencies before running:

```bash
pip install pandas matplotlib seaborn wordcloud streamlit
```

---

## 🚀 How to Use

1. Clone this repository or copy the files
2. Run the analysis script:

   ```bash
   python cord19_analysis.py
   ```
3. Launch the interactive app:

   ```bash
   streamlit run cord19_analysis.py
   ```

---

## ✅ Conclusion

The CORD-19 dataset provides clear evidence of the **rapid growth in research output during the COVID-19 pandemic**.
By combining **data cleaning, visualization, and an interactive app**, we can make insights more accessible to both researchers and the public.
