# Crypto Data Hub — CPK Integration
 
## 1. Purpose
 
This document defines how the Crypto Data Hub project integrates the CPK compression and archival utility.
 
CPK repository:
 
https://github.com/Farshidtbn/crypto-cpk
 
Primary implementation:
 
`candle_pack.py`
 
CPK is intended primarily for suitable numerical time-series and candle datasets.
 
It must not be treated as a universal compression format for every type of data.
 
## 2. Current CPK Implementation
 
The current implementation identifies its binary format using:
 
```text
CPK1
```
 
The implementation uses:
 
- Python.
- NumPy.
- Standard-library LZMA.
- JSON metadata.
- Binary numerical arrays.
- Delta encoding.
- Relative numerical encoding.
- Raw float64 storage when exact integer scaling is unsuitable.

 
The current script supports:
 
- CSV input.
- ZIP input.
- Nested ZIP input.
- Directories containing CSV and ZIP files.
- CPK encoding.
- CPK decoding.
- Verification.
- CSV reconstruction.
- Reading CPK files through Python functions.

 
## 3. Lossless Integrity
 
The most important requirement is preservation of numerical values.
 
The current implementation attempts to represent suitable numeric columns as scaled integers.
 
It only uses that representation when the reconstructed float64 values are bit-identical to the original values.
 
Otherwise, it preserves raw float64 values.
 
The encoder decodes its generated output and compares numerical values before writing a packed file.
 
The verification requirement is:
 
```text
Original numerical values
          ==
Decoded numerical values
```
 
For float64 columns, comparisons should preserve the exact 64-bit representation.
 
Text formatting may differ after CSV reconstruction even when the underlying floating-point value is identical.
 
Therefore, textual CSV equality and numerical bit-level equality must be treated as different tests.
 
## 4. Intended Use Cases
 
CPK may be evaluated for:
 
- Exchange OHLCV candles.
- Historical candle archives.
- Numerical market time-series.
- Suitable bid/ask/mid price columns.
- Other compatible numerical time-series structures.

 
Before using CPK on a dataset, verify that:
 
- Its first column is a supported timestamp field.
- Its remaining columns are supported numeric values.
- Its schema is compatible with the current reader.
- Its timestamps can be interpreted correctly.
- Its data can be reconstructed without loss.

 
## 5. Non-Target Data
 
Do not force these data types into the current CPK format:
 
- News articles.
- HTML pages.
- JSON documents with complex nested structures.
- Social media text.
- Images.
- Videos.
- PDFs.
- Blockchain transaction objects.
- Arbitrary binary files.
- Data containing complex variable-length records.

 
Use suitable alternatives such as:
 
- gzip.
- zstd.
- xz.
- ZIP.
- Parquet.
- JSONL.
- SQLite.
- Other format-specific archival methods.

 
The best format must be selected through measurement and compatibility testing.
 
## 6. Integration Boundary
 
Crypto Data Hub should integrate with CPK as a separate component.
 
The CPK implementation should remain independently maintained in its own repository.
 
Crypto Data Hub should not silently copy or modify CPK implementation code.
 
Integration options may include:
 
1. Installing or cloning the CPK repository.
2. Importing the CPK module.
3. Invoking its command-line interface.
4. Using a version-pinned dependency.
5. Creating a documented adapter.

 
The selected integration method must be recorded.
 
## 7. Recommended Adapter
 
A future adapter may be implemented under:
 
`src/archival/cpk_adapter.py`
 
Its responsibilities should include:
 
- Checking CPK availability.
- Checking supported input types.
- Preparing compatible input files.
- Calling the CPK implementation.
- Capturing output logs.
- Running verification.
- Recording compression statistics.
- Generating archival metadata.
- Reporting failures.

 
The adapter must not silently alter source data to make it compatible.
 
## 8. Version Tracking
 
Every CPK archive should be associated with:
 
- CPK format identifier.
- CPK implementation version.
- CPK repository commit or release.
- Python version.
- NumPy version.
- Compression settings.
- Input dataset identifier.
- Input checksum.
- Output checksum.
- Verification result.

 
The current `CPK1` identifier should not be confused with the version of the Python script.
 
Format compatibility and implementation version must be tracked separately.
 
## 9. Verification Requirements
 
Each CPK integration test should verify:
 
1. Input can be read.
2. Input schema is recognized.
3. Encoding completes.
4. Decoding completes.
5. Column names are preserved.
6. Row counts are preserved.
7. Timestamp values are preserved.
8. Numeric values are preserved.
9. Float64 bit patterns are preserved where applicable.
10. The output can be read again.
11. Corrupted input is rejected.
12. Failed verification is reported.

 
Test datasets should include:
 
- Integer-like prices.
- Decimal prices.
- Large numerical values.
- Small numerical values.
- Negative values where supported.
- Empty or minimal datasets where supported.
- Irregular timestamps.
- Duplicate timestamps.
- Missing values and non-finite values.

 
Unsupported cases must be documented rather than silently accepted.
 
## 10. Compression Benchmarking
 
CPK must be benchmarked against suitable alternatives.
 
Recommended comparison formats:
 
- CSV without compression.
- CSV + gzip.
- CSV + zstd.
- CSV + xz.
- Parquet with suitable codecs.
- CPK.

 
Measure:
 
- Original file size.
- Compressed file size.
- Compression ratio.
- Compression time.
- Decompression time.
- Peak memory usage.
- CPU usage where measurable.
- Verification time.
- Reconstruction integrity.

 
Benchmark the same input dataset and the same hardware environment.
 
Do not compare results from different datasets or different measurement conditions as if they were equivalent.
 
## 11. Benchmark Metrics
 
Compression ratio:
 
```text
compression_ratio = original_size / compressed_size
```
 
Space reduction:
 
```text
space_reduction_percent =
    100 * (1 - compressed_size / original_size)
```
 
Compression speed:
 
```text
compression_speed = original_size / compression_time
```
 
Decompression speed:
 
```text
decompression_speed = original_size / decompression_time
```
 
All measurements should include units.
 
## 12. Archival Metadata
 
Each archived dataset should have a manifest.
 
Example:
 
```json
{
  "archive_id": "binance-btcusdt-1m-2025",
  "source_id": "binance",
  "dataset_id": "spot_ohlcv_1m",
  "symbol": "BTCUSDT",
  "market_type": "spot",
  "timeframe": "1m",
  "format": "CPK1",
  "compression": "LZMA_XZ",
  "original_format": "CSV",
  "original_size_bytes": null,
  "archive_size_bytes": null,
  "record_count": null,
  "start_timestamp": null,
  "end_timestamp": null,
  "sha256": null,
  "cpk_implementation_version": null,
  "verification_status": "pending"
}
```
 
The example contains placeholders and is not a verified archive record.
 
## 13. Failure Handling
 
An archive must not be marked successful if:
 
- Encoding fails.
- Decoding fails.
- Verification fails.
- Output is incomplete.
- Metadata cannot be written.
- The output checksum cannot be calculated.

 
Failed archives should be reported with:
 
- Dataset identifier.
- Input reference.
- Error category.
- Error message.
- Processing version.
- Timestamp.
- Retry status.

 
## 14. Storage Strategy
 
Small code, documentation, schemas, and metadata may be stored in Git.
 
Large datasets should be evaluated separately.
 
Possible storage targets:
 
- Local storage.
- External storage.
- Object storage.
- GitHub Releases for suitable release artifacts.
- Other authorized archival services.

 
Do not use the Git repository as an unlimited historical data warehouse.
 
## 15. Future Compatibility
 
Future CPK format versions may introduce additional capabilities.
 
Any format change must include:
 
- Version identification.
- Backward compatibility policy.
- Migration strategy.
- Decoder tests.
- Integrity tests.
- Benchmark results.

 
Existing archives must remain readable or have a documented migration path.
 
## 16. Integration Principle
 
CPK is a specialized lossless archival option.
 
The project must select compression formats based on data structure, integrity requirements, performance, compatibility, and measured results — not on a requirement to use one format everywhere.
