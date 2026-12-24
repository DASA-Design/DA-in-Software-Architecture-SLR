import datetime
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook

# Configuration constants (the Voyant exports live in ../data, next to this folder)
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
OUTPUT_DIR = str(DATA_DIR)
CORPUS_FILE_PATH = str(Path(OUTPUT_DIR) / "corpus-tokens-data.xlsx")
CORPUS_SHEET_NAME = "corpus terms"
MANUAL_SHEET_NAME = "manual stopwords"
DEFAULT_FILE_PATH = str(Path(OUTPUT_DIR) / "default_en_stopwords.txt")

# Subject words that pass the frequency rule but must stay in the text
KEEP_TERMS = {"dimensional", "force", "efficiency", "machine", "machines",
              "parallel", "parameters", "variables"}

# High frequency stopwords thresholds
HIGH_FREQ_THRESHOLD = 150
HIGH_DOC_COVERAGE = 4
LOW_PEAKEDNESS_THRESHOLD = 0

# Low frequency stopwords thresholds
MAX_LOW_FREQ_THRESHOLD = 3
MIN_DOC_COVERAGE = 1

# Display configuration
HIGH_FREQ_DISPLAY_COUNT = 20
LOW_FREQ_DISPLAY_COUNT = 30
SAMPLE_LIST_SIZE = 50


def load_corpus_data(file_path: str,
                     sheet_name: str) -> pd.DataFrame:
    """load_corpus_data() Load and return corpus data from an Excel file.

    Args:
        file_path (str): The path to the Excel file.
        sheet_name (str): The name of the sheet to load.

    Returns:
        pd.DataFrame: The loaded corpus data.
    """
    xls = pd.ExcelFile(file_path)
    print("Available sheets:", xls.sheet_names)
    df_corpus = xls.parse(sheet_name)
    print("\nCorpus data loaded successfully!")
    print("First few rows:")
    print(df_corpus.head())
    print("\nColumns:", df_corpus.columns.tolist())
    return df_corpus


def term_to_str(value) -> str | None:
    """term_to_str() Return a term as the text Voyant matches.

    Excel stores 0 and 1 as booleans, whole numbers as floats and some terms
    as dates; the first two are restored, dates cannot be and return None.

    Args:
        value: The cell value of a term.

    Returns:
        str | None: The term text, or None if it cannot be recovered.
    """
    if isinstance(value, (datetime.datetime, datetime.date)):
        return None
    if isinstance(value, bool):
        return str(int(value))
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()


def load_default_stopwords(file_path: str) -> list:
    """load_default_stopwords() Load the default stopwords taken from Voyant.

    Args:
        file_path (str): The path to the text file, one term per line.

    Returns:
        list: The default stopwords, without blank lines.
    """
    with open(file_path, encoding="utf-8-sig") as f:
        terms = [line.strip() for line in f if line.strip()]
    print(f"\nLoaded {len(terms)} default stopwords from '{file_path}'")
    return terms


def get_manual_stopwords(file_path: str,
                         sheet_name: str,
                         manual_sheet_name: str) -> list:
    """get_manual_stopwords() Read the stopwords added by hand in the workbook.

    They are the terms coloured in the corpus sheet plus the terms listed in
    the manual stopwords sheet.

    Args:
        file_path (str): The path to the Excel file.
        sheet_name (str): The name of the corpus terms sheet.
        manual_sheet_name (str): The name of the manual stopwords sheet.

    Returns:
        list: The manual stopwords, without duplicates.
    """
    wb = load_workbook(file_path)
    values = []
    for row in wb[sheet_name].iter_rows(min_row=2, max_col=1):
        cell = row[0]
        if cell.value is not None and cell.fill.fill_type == "solid":
            values.append(cell.value)
    n_marked = len(values)
    for row in wb[manual_sheet_name].iter_rows(max_col=1):
        if row[0].value is not None:
            values.append(row[0].value)

    manual = []
    skipped = 0
    for value in values:
        term = term_to_str(value)
        if term is None:
            skipped += 1
        elif term and term not in manual:
            manual.append(term)
    print("\n" + "="*60)
    print("MANUAL STOPWORDS")
    print("="*60)
    print(f"Coloured terms: {n_marked}, listed in '{manual_sheet_name}': "
          f"{len(values) - n_marked}, unique: {len(manual)}")
    if skipped:
        print(f"Skipped {skipped} terms stored as dates (cannot be recovered).")
    return manual


def get_hfreq_stopwords(df_corpus: pd.DataFrame,
                        freq_threshold: int,
                        doc_coverage: int,
                        peakedness_threshold: float) -> pd.DataFrame:
    """get_hfreq_stopwords() Identify high frequency terms that might be
    stopwords.

    Args:
        df_corpus (pd.DataFrame): The corpus data.
        freq_threshold (int): The frequency threshold.
        doc_coverage (int): The document coverage threshold.
    """
    # peakedness_threshold (float): The relative peakedness threshold.
    print("\n" + "="*60)
    print("HIGH FREQUENCY TERMS ANALYSIS")
    print("="*60)

    # Filter candidate stopwords based on heuristic
    candidates = df_corpus[
        (df_corpus["RawFrequency"] >= freq_threshold) &
        (df_corpus["inDocumentsCount"] >= doc_coverage) &
        (df_corpus["RelativePeakedness"] <= peakedness_threshold)
    ]

    # Subject words stay in the text
    candidates = candidates[~candidates["Term"].astype(str).isin(KEEP_TERMS)]

    # Sort by frequency for better review
    candidates = candidates.sort_values(by="RawFrequency", ascending=False)

    # Display the candidate terms
    display_columns = [
        "Term",
        "RawFrequency",
        "inDocumentsCount",
        "RelativePeakedness"
    ]
    display_data = candidates[display_columns].head(HIGH_FREQ_DISPLAY_COUNT)

    print(f"\nHigh Freq. Candidate Stopwords (top {HIGH_FREQ_DISPLAY_COUNT}):")
    print(display_data)
    return candidates


def get_lfreq_stopwords(df_corpus: pd.DataFrame,
                        max_freq_threshold: int,
                        min_doc_coverage: int) -> pd.DataFrame:
    """get_lfreq_stopwords() Identify low frequency terms that might be
    stopwords.

    Args:
        df_corpus (pd.DataFrame): The corpus data.
        max_freq_threshold (int): The maximum frequency threshold.
        min_doc_coverage (int): The minimum document coverage threshold.

    Returns:
        pd.DataFrame: The identified low frequency stopwords.
    """

    # printing header for low frequency analysis
    print("\n" + "="*60)
    print("LOW FREQUENCY TERMS ANALYSIS")
    print("="*60)

    # Filter candidate low-frequency stopwords based on heuristic
    candidates = df_corpus[
        (df_corpus["RawFrequency"] <= max_freq_threshold) &
        (df_corpus["RawFrequency"] >= min_doc_coverage) &
        (df_corpus["inDocumentsCount"] >= min_doc_coverage)
    ]

    # Sort by frequency (ascending) to see the least frequent terms first
    candidates = candidates.sort_values(by="RawFrequency", ascending=True)

    # Display the candidate low-frequency terms
    display_columns = [
        "Term",
        "RawFrequency",
        "inDocumentsCount",
        "RelativePeakedness"
    ]
    display_data = candidates[display_columns].head(LOW_FREQ_DISPLAY_COUNT)

    print(f"\nLow Freq. Candidate Stopwords (top {LOW_FREQ_DISPLAY_COUNT}):")
    print(display_data)

    # Print statistics
    print_freq_statistics(df_corpus, candidates, max_freq_threshold)
    return candidates


def print_freq_statistics(df_corpus: pd.DataFrame,
                          candidates: pd.DataFrame,
                          max_threshold: int) -> None:
    """print_freq_statistics() Print statistics about low frequency terms.

    Args:
        df_corpus (pd.DataFrame): The original corpus data.
        candidates (pd.DataFrame): The identified low frequency stopwords.
        max_threshold (int): The maximum frequency threshold.
    """
    total_candidates = candidates.shape[0]
    freq_1_count = df_corpus[df_corpus["RawFrequency"] == 1].shape[0]
    freq_2_count = df_corpus[df_corpus["RawFrequency"] == 2].shape[0]
    freq_3_count = df_corpus[df_corpus["RawFrequency"] == 3].shape[0]
    print("\nLow Frequency Statistics:")
    print(f"Total terms with frequency <= {max_threshold}: {total_candidates}")
    print(f"Terms appearing exactly 1 time: {freq_1_count}")
    print(f"Terms appearing exactly 2 times: {freq_2_count}")
    print(f"Terms appearing exactly 3 times: {freq_3_count}")


def save_stopwords_file(stopwords_lt: list,
                        filename: str,
                        description: str) -> None:
    """save_stopwords_file() Save stopwords list to a file.
    Args:
        stopwords_lt (list): The list of stopwords to save.
        filename (str): The name of the file to save.
        description (str): A description of the stopwords type.
    """
    filepath = f"{OUTPUT_DIR}/{filename}"
    # Voyant needs each term once, keep the first position
    stopwords_lt = list(dict.fromkeys(stopwords_lt))

    with open(filepath, "w", encoding="utf-8") as f:
        for word in stopwords_lt:
            f.write(f"{word}\n")

    print(f"Saved {len(stopwords_lt)} {description} stopwords to '{filepath}'")


def main():
    """Main function to orchestrate the stopwords analysis."""
    # Load corpus data
    print("=================", CORPUS_FILE_PATH, ":", CORPUS_SHEET_NAME)
    df_corpus = load_corpus_data(CORPUS_FILE_PATH, CORPUS_SHEET_NAME)

    # Get high frequency stopwords
    high_freq_candidates = get_hfreq_stopwords(df_corpus,
                                               HIGH_FREQ_THRESHOLD,
                                               HIGH_DOC_COVERAGE,
                                               LOW_PEAKEDNESS_THRESHOLD)

    # Get low frequency stopwords
    low_freq_candidates = get_lfreq_stopwords(df_corpus,
                                              MAX_LOW_FREQ_THRESHOLD,
                                              MIN_DOC_COVERAGE)

    # Extract stopwords lists
    high_freq_stopwords = [term_to_str(x) for x in high_freq_candidates["Term"]]
    low_freq_stopwords = [term_to_str(x) for x in low_freq_candidates["Term"]]
    high_freq_stopwords = [x for x in high_freq_stopwords if x]
    low_freq_stopwords = [x for x in low_freq_stopwords if x]

    # Display sample of low frequency stopwords
    print(f"\nLow Frequency Stopwords List (first {SAMPLE_LIST_SIZE}):")
    print(low_freq_stopwords[:SAMPLE_LIST_SIZE])

    # Save all stopwords to files
    print("\n" + "="*60)
    print("SAVING STOPWORDS TO FILES")
    print("="*60)

    save_stopwords_file(high_freq_stopwords,
                        "high_freq_stopwords.txt",
                        "high frequency")
    save_stopwords_file(low_freq_stopwords,
                        "low_freq_stopwords.txt",
                        "low frequency")

    # Filter list, the calculated stopwords (high plus low frequency)
    filter_stopwords = high_freq_stopwords + low_freq_stopwords
    save_stopwords_file(filter_stopwords,
                        "filter_stopwords.txt",
                        "filter")

    # Custom list, the filter list plus the manual stopwords not in it
    manual_stopwords = get_manual_stopwords(CORPUS_FILE_PATH,
                                            CORPUS_SHEET_NAME,
                                            MANUAL_SHEET_NAME)
    in_filter = set(filter_stopwords)
    extra_stopwords = [x for x in manual_stopwords
                       if x not in in_filter and x not in KEEP_TERMS]
    print(f"Already in the filter list: "
          f"{len(manual_stopwords) - len(extra_stopwords)}")
    print(f"Added at the end: {len(extra_stopwords)}")
    print(extra_stopwords)
    custom_stopwords = filter_stopwords + extra_stopwords
    save_stopwords_file(custom_stopwords,
                        "custom_stopwords.txt",
                        "custom")

    # Complete list for Voyant: the default stopwords plus the custom ones
    default_stopwords = load_default_stopwords(DEFAULT_FILE_PATH)
    in_default = set(default_stopwords)
    custom_unique = list(dict.fromkeys(custom_stopwords))
    complete_stopwords = list(dict.fromkeys(
        default_stopwords + [x for x in custom_unique if x not in in_default]))
    print(f"Custom stopwords already in the default list: "
          f"{len(custom_unique) - (len(complete_stopwords) - len(set(default_stopwords)))}")
    save_stopwords_file(complete_stopwords,
                        "complete_stopwords.txt",
                        "complete")

    print(f"\nAnalysis complete! Generated {len(complete_stopwords)} stopwords.")


if __name__ == "__main__":
    main()
