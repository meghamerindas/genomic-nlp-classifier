"""kmers.py

--------
Utility module for processing biological sequences (DNA/RNA) into k-mer token representations
for Natural Language Processing (NLP) and Machine Learning models.
"""

from typing import List
import pandas as pd


def generate_kmers(sequence: str, k: int = 6) -> List[str]:
  """Converts a raw DNA sequence into overlapping k-mer tokens."""
  if not isinstance(sequence, str):
    raise TypeError("Sequence must be a string.")

  sequence = sequence.upper().strip()
  if len(sequence) < k:
    return [sequence.lower()]

  return [sequence[i : i + k].lower() for i in range(len(sequence) - k + 1)]


def format_sequence_to_sentence(sequence: str, k: int = 6) -> str:
  """Converts a DNA sequence into a space-separated string of k-mers."""
  kmers = generate_kmers(sequence, k=k)
  return " ".join(kmers)


def add_kmer_column(
    df: pd.DataFrame,
    seq_col: str = "sequence",
    target_col: str = "words",
    k: int = 6,
) -> pd.DataFrame:
  """Applies k-mer conversion across a DataFrame column."""
  df = df.copy()
  df[target_col] = df[seq_col].apply(
      lambda s: format_sequence_to_sentence(s, k=k)
  )
  return df