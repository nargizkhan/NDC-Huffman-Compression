# NDC-Huffman-Compression
Python implementation of the proposed hybrid NDC–Huffman lossless compression method for binary images.

## Implementation

This repository contains the Python implementation
of five binary image compression methods:

- Run-Length Encoding (RLE)
- NDC
- Huffman coding
- RLE–Huffman
- Proposed hybrid NDC–Huffman

## Usage

1. Download the binary image dataset.
2. Place the bitstream TXT files in the `Bitstreams` folder.
3. Run the following command:

   python Compressionmethods.py

4. The comparison results are automatically saved
   in `Results/compression_results.txt`.

## Evaluation Metrics

- Original bitstream length
- Compressed bitstream length
- Compression ratio (CR)
- Space saving (%)
- Bits per pixel (BPP)
- Execution time (ms)

## Experimental Results

The experimental results are available in
[compression_results.txt](Results/compression_results.txt).

