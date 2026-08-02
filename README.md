# 🧬 Genomic Sequence Classification via NLP & Fine-Tuned DNABERT

A complete Machine Learning & Computational Biology pipeline comparing classical NLP feature extraction (**TF-IDF + XGBoost**) against a pre-trained genomic Transformer model (**DNABERT-6**) for multi-class human gene function prediction.

## 📂 Repository Structure

```text
genomic-nlp-classifier/
├── README.md                 <-- Project Overview & Benchmarks
├── requirements.txt          <-- Python Package Dependencies
├── notebooks/
│   └── genomic_nlp_pipeline.ipynb
└── src/
    └── kmers.py              <-- Modular K-Mer Tokenizer Utility