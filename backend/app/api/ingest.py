"""
CLI Script: Batch-ingest PDFs from a directory in to ChromaDB.
Usage:
    python scripts/ingest_corpus.py --corpus_dir data/corpus
    python scripts/ingest_corpus.py --corpus_dir data/corpus --collection my_collection
    python scripts/ingest_corpus.py --corpus_dir data/corpus --reset  # wipe + re-ingest
"""

import sys
import os