# CPK Integration

## 1. Purpose

This document defines how the crypto-data-hub project integrates with the
custom CPK compression and archival system maintained in:

https://github.com/Farshidtbn/crypto-cpk

The objective is to evaluate and use CPK where it provides reliable,
lossless, and efficient storage for numerical cryptocurrency time-series
data.

CPK is an optional archival component, not a mandatory format for every
file in this project.

## 2. CPK Repository

Repository:
https://github.com/Farshidtbn/crypto-cpk

Primary implementation:
candle_pack.py

The integration must track:

- CPK implementation version.
- Supported input formats.
- Supported numerical data types.
- Encoding and decoding behavior.
- Compression dependencies.
- Compatibility between versions.
- Known limitations.

The integration must not assume that every future CPK version is
automatically compatible with previously archived files.

## 3. Intended Use Cases

CPK should initially be evaluated for:

- OHLCV candle datasets.
- Historical market time-series.
- Numerical indicator series.
- Other structured numerical datasets with compatible layouts.

Potential future use cases may include:

- Funding-rate history.
- Open interest time-series.
- Liquidation time-series.
- Aggregated trade statistics.
- Numerical market metrics.

Each dataset type must be evaluated independently.

## 4. Data Integrity Requirements

Lossless integrity is mandatory.

The integration must verify:

- Successful encoding.
- Successful decoding.
- Exact preservation of timestamps.
- Exact preservation of numerical values.
- Correct row ordering.
- Correct column ordering.
- Correct handling of missing values.
- Correct handling of special floating-point values where supported.

For floating-point datasets, bit-level equality should be tested whenever
the underlying format and implementation support it.

A successful compression operation alone does not prove data integrity.

## 5. Integration Architecture

The planned integration module is:

src/archival/cpk_adapter.py

Responsibilities:

- Detect supported dataset structures.
- Prepare input data for CPK.
- Invoke the CPK encoder.
- Invoke the CPK decoder.
- Verify round-trip integrity.
- Record compression statistics.
- Record implementation and format versions.
- Report errors without silently modifying source data.

The adapter should remain independent from discovery and collection logic.

## 6. Compression Benchmarking

CPK must be benchmarked against suitable alternatives.

Candidate formats include:

- Uncompressed source files.
- gzip.
- zstd.
- xz.
- Parquet with appropriate compression.
- CPK.

Benchmark dimensions:

- Original file size.
- Compressed file size.
- Compression ratio.
- Compression time.
- Decompression time.
- Peak memory usage.
- CPU consumption.
- Round-trip integrity.
- Practical storage and retrieval costs.

Benchmarks must use identical input datasets and equivalent test conditions.

No compression format should be selected based on compression ratio alone.

## 7. Format Selection Policy

CPK is preferred only when testing demonstrates a practical advantage
without compromising integrity, compatibility, or maintainability.

Other formats should remain available when they are more suitable.

Examples:

- JSON metadata should remain human-readable where practical.
- Text documentation should not be converted to CPK.
- Images, videos, and arbitrary binary files should not be forced into CPK.
- Tabular analytical datasets may be better suited to Parquet.
- General-purpose archives may be better suited to standard compression.

The original source data must remain recoverable.

## 8. Archive Metadata

Every CPK archive should have an associated manifest.

The manifest should record:

- Archive identifier.
- Dataset identifier.
- Source identifier.
- Original filename.
- Original format.
- CPK format version.
- CPK implementation version.
- Creation timestamp.
- Time range.
- Symbol or instrument.
- Exchange or provider.
- Row count.
- Column definitions.
- Data types.
- Original size.
- Compressed size.
- Integrity verification result.
- Checksum of the original data where available.
- Checksum of the archive where available.

Metadata must be sufficient to identify, decode, validate, and trace the archive.

## 9. Versioning and Compatibility

Every archive must identify the encoding version used to create it.

The project should preserve compatibility information for historical
archives.

Before upgrading the CPK implementation:

1. Run the existing test suite.
2. Decode representative historical archives.
3. Compare decoded data with original reference datasets.
4. Benchmark the new implementation.
5. Document compatibility changes.
6. Approve migration only when required.

Existing archives must not be silently overwritten during migration.

## 10. Failure Handling

The integration must detect and report:

- Unsupported dataset structures.
- Invalid input files.
- Encoding failures.
- Decoding failures.
- Integrity mismatches.
- Missing dependencies.
- Incompatible format versions.
- Insufficient storage.
- Interrupted archival operations.

Failed archival operations must not destroy or overwrite the original data.

## 11. Storage Strategy

The repository should primarily contain:

- Integration code.
- Schemas.
- Documentation.
- Tests.
- Small representative fixtures.
- Benchmark summaries.

Large historical archives should be stored separately when GitHub repository
size, bandwidth, or maintenance constraints make direct storage unsuitable.

Possible storage targets include:

- GitHub Releases for appropriate release artifacts.
- External object storage.
- Other explicitly configured archival destinations.

Storage decisions must account for access permissions, retention, cost,
and redistribution rights.

## 12. Testing Strategy

The integration test suite should include:

- Small synthetic candle datasets.
- Large historical candle datasets.
- Multiple symbols.
- Different numerical ranges.
- Empty datasets.
- Missing-value cases.
- Boundary values.
- Historical archive compatibility.
- Corrupted archive detection.
- Round-trip integrity tests.

Tests must distinguish between successful decoding and exact data recovery.

## 13. Implementation Roadmap

### Phase 1: Inspection

Inspect the CPK repository and document its actual capabilities,
dependencies, limitations, and format behavior.

### Phase 2: Adapter

Implement a dedicated adapter in src/archival/cpk_adapter.py.

### Phase 3: Validation

Add round-trip integrity tests and representative fixtures.

### Phase 4: Benchmarking

Compare CPK with alternative formats using real datasets.

### Phase 5: Integration

Connect the adapter to the archival pipeline.

### Phase 6: Automation

Automate archival, validation, metadata generation, and failure reporting.

## 14. Core Principle

CPK integration must be evidence-based.

The project should use CPK where it is technically appropriate and
demonstrably beneficial, while preserving data integrity, reproducibility,
compatibility, and long-term accessibility.
