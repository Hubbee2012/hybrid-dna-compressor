# Hybrid DNA File Compressor

A lossless two-stage command-line file compressor and decompressor built from scratch in pure Python (zero external libraries).

## How It Works
1. **Stage 1 – Motif Dictionary Tokenization:** Scans input sequences for frequent 3-mer and 4-mer DNA patterns (`ACGT`), ranks them by net byte savings, and replaces them with collision-free 1-byte tokens stored in a self-contained header.
2. **Stage 2 – Threshold Run-Length Encoding (RLE):** Compresses consecutive runs of 4 or more identical characters using a `~` escape sequence (`~64A`), while leaving short non-repeating runs untouched to prevent file bloat.

## Benchmark Results (`sample.txt`)
Tested on a 2,363-byte FASTA genomic sequence file:

| Version | Algorithm | File Size | Space Saved |
| :--- | :--- | :--- | :--- |
| **v1** | Naive Unconditional RLE (`\u200b`) | 8,475 bytes | -258.7% (Bloated) |
| **v2** | Threshold Escape RLE (`~`) | 1,925 bytes | **18.5%** |
| **v3** | Hybrid Motif Dictionary + Threshold RLE | **1,479 bytes** | **37.4%** |

## How to Run
1. Make sure you have Python 3 installed.
2. Run the script in your terminal:
   ```bash
   python3 compressor.py
   ```
3. Choose **1** to compress a `.txt` file into `output.rle`, or **2** to decompress an `.rle` file back into `restored.txt`.
