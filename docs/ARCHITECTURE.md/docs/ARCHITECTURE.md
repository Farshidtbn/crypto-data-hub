# Crypto Data Hub — System Architecture
 
## 1. Purpose
 
This document defines the high-level technical architecture of Crypto Data Hub.
 
The system is designed to discover, document, evaluate, validate, collect, normalize, and archive cryptocurrency-related data from a broad range of sources.
 
The architecture must support gradual expansion without requiring major structural changes whenever a new provider, dataset, access method, or processing capability is introduced.
 
Core principles:
 
- Broad source discovery.
- Evidence-based evaluation.
- Modular components.
- Reproducible data collection.
- Preservation of original data.
- Lossless processing wherever required.
- Explicit legal and licensing controls.
- Automated monitoring and reporting.

 
## 2. System Overview
 
The system consists of the following logical layers:
 
1. Source Discovery
2. Source Catalog
3. Source Evaluation
4. Collection
5. Raw Data Storage
6. Data Validation
7. Data Normalization
8. Compression and Archival
9. Monitoring and Reporting

 
Logical workflow:
 
```text
                    SOURCE DISCOVERY
                           |
                           v
                    SOURCE CATALOG
                           |
                           v
                    SOURCE EVALUATION
                           |
                           v
                    COLLECTION ENGINE
                           |
                           v
                     RAW DATA STORE
                           |
                           v
                    DATA VALIDATION
                           |
                           v
                  DATA NORMALIZATION
                           |
                           v
                 COMPRESSION / ARCHIVAL
                           |
                           v
                  DATASET REGISTRY
                           |
                           v
                 MONITORING / REPORTING
```
 
Not every source must pass through every processing stage.
 
For example, news articles, RSS feeds, blockchain events, and numerical market candles require different processing pipelines.
 
## 3. Repository Structure
 
The initial repository structure is:
 
```text
crypto-data-hub/
│
├── README.md
│
├── catalog/
│   └── source_catalog.json
│
├── docs/
│   ├── PROJECT_SCOPE.md
│   ├── ARCHITECTURE.md
│   ├── DATA_GOVERNANCE.md
│   ├── CPK_INTEGRATION.md
│   └── SOURCE_DISCOVERY.md
│
├── schemas/
│   └── source.schema.json
│
├── src/
│   ├── discovery/
│   ├── collectors/
│   ├── common/
│   ├── validation/
│   ├── normalization/
│   └── archival/
│
├── tests/
│
└── .github/
    └── workflows/
```
 
Additional directories may be introduced when justified by implementation requirements.
 
Examples include:
 
- `config/`
- `data/`
- `logs/`
- `reports/`
- `scripts/`
- `benchmarks/`

 
Large generated datasets should not automatically be committed to the Git repository.
 
## 4. Component Responsibilities
 
### 4.1 Discovery
 
Location:
 
`src/discovery/`
 
Responsibilities:
 
- Search for new data providers.
- Discover APIs and public endpoints.
- Discover SDKs and client libraries.
- Inspect public GitHub repositories.
- Discover downloadable datasets.
- Identify public dashboards and web data sources.
- Record discovery evidence.
- Generate candidate source records.
- Detect possible duplicates.

 
Discovery must not automatically classify a source as reliable or operational.
 
### 4.2 Source Catalog
 
Location:
 
`catalog/source_catalog.json`
 
The catalog is the central registry of discovered sources.
 
It stores source identity, classification, access methods, datasets, status, evidence, and relevant restrictions.
 
The catalog must support:
 
- Multiple access methods per provider.
- Multiple datasets per provider.
- Multiple authentication methods.
- Unofficial and historical sources.
- Unknown and unverified information.
- Status history and verification evidence.

 
The catalog structure is governed by:
 
`schemas/source.schema.json`
 
### 4.3 Collectors
 
Location:
 
`src/collectors/`
 
Responsibilities:
 
- REST API collection.
- WebSocket collection.
- GraphQL collection.
- RPC collection.
- SDK-based collection.
- Authorized public web collection.
- Historical downloads.
- Incremental downloads.
- RSS and file-based collection.

 
Collectors must be modular.
 
A provider-specific collector must not contain unrelated normalization or archival logic.
 
### 4.4 Common Utilities
 
Location:
 
`src/common/`
 
Shared functionality includes:
 
- Configuration loading.
- Logging.
- Time handling.
- Retry policies.
- Rate-limit handling.
- HTTP utilities.
- Checkpoint management.
- File naming.
- Hashing.
- Error classification.

 
Credentials must be loaded from secure environment variables or an appropriate secret-management mechanism.
 
Credentials must never be committed to the repository.
 
### 4.5 Validation
 
Location:
 
`src/validation/`
 
Responsibilities:
 
- Schema validation.
- Timestamp validation.
- Duplicate detection.
- Missing-record detection.
- Numeric integrity checks.
- Continuity checks.
- Outlier detection.
- Source-versus-output comparisons.
- Collection completeness checks.

 
Validation rules must be dataset-specific where necessary.
 
### 4.6 Normalization
 
Location:
 
`src/normalization/`
 
Responsibilities:
 
- Standardize timestamps.
- Standardize symbol identifiers.
- Standardize market identifiers.
- Standardize column names.
- Convert units when explicitly defined.
- Map provider-specific structures into canonical structures.

 
Original source values must remain recoverable.
 
Normalization must not silently discard information.
 
### 4.7 Archival
 
Location:
 
`src/archival/`
 
Responsibilities:
 
- Compression.
- Archive creation.
- Metadata generation.
- Checksums.
- Archive verification.
- Dataset manifests.
- Storage lifecycle management.
- Restore and recovery tests.

 
CPK is one supported archival format for suitable numerical time-series data.
 
It is not a mandatory format for every dataset.
 
## 5. Data Processing Layers
 
The system should distinguish the following data layers.
 
### Raw
 
The original response or downloaded file, preserved as received when legally permitted.
 
### Validated
 
Data that has passed the applicable integrity and structural checks.
 
### Normalized
 
Data converted into a documented canonical structure.
 
### Archived
 
Data stored using an appropriate compression and archival format.
 
### Derived
 
Calculated datasets, indicators, metrics, and research outputs.
 
Derived data must retain references to its input datasets and processing version.
 
## 6. Source and Dataset Separation
 
A provider and a dataset are not the same entity.
 
One provider may expose:
 
- Spot candles.
- Futures candles.
- Trades.
- Order books.
- Funding rates.
- Open interest.
- Liquidations.
- Options data.

 
Each dataset should eventually have its own metadata and validation profile.
 
The source catalog identifies providers and access methods.
 
Dataset manifests identify individual collected datasets.
 
## 7. Collection Modes
 
The system should support:
 
### Historical Backfill
 
Collect available historical records over a specified period.
 
### Incremental Collection
 
Collect records newer than the last confirmed checkpoint.
 
### Continuous Collection
 
Maintain a live or near-real-time data stream.
 
### Reconciliation
 
Revisit previously collected periods to identify missing or changed records.
 
### On-Demand Collection
 
Collect a dataset for a specific research task.
 
## 8. Reliability and Fault Tolerance
 
Collection must support:
 
- Retries with controlled backoff.
- Rate-limit awareness.
- Network interruption recovery.
- Persistent checkpoints.
- Partial failure reporting.
- Duplicate-safe writes.
- Idempotent processing where possible.

 
A failed collection must not silently appear successful.
 
## 9. Automation
 
GitHub Actions may initially be used for lightweight tasks:
 
- JSON and schema checks.
- Unit tests.
- Documentation checks.
- Scheduled source verification.
- Catalog consistency checks.
- Small metadata updates.

 
Long-running collectors and large historical downloads may require a separate execution environment.
 
GitHub Actions must not be assumed to provide unlimited compute or storage.
 
## 10. Observability
 
Every important operation should produce structured logs.
 
Recommended fields:
 
- Run ID.
- Source ID.
- Dataset ID.
- Operation.
- Start time.
- End time.
- Status.
- Records processed.
- Records rejected.
- Bytes downloaded.
- Bytes archived.
- Retry count.
- Error category.
- Error message.

 
Sensitive information must be excluded from logs.
 
## 11. Scalability
 
The architecture must support adding:
 
- New providers.
- New exchanges.
- New blockchains.
- New dataset types.
- New compression formats.
- New storage backends.
- New validation rules.

 
Provider-specific code should remain isolated.
 
Shared functionality should be implemented in reusable modules.
 
## 12. Design Constraints
 
The system must not:
 
- Assume every provider has a public API.
- Assume every API is free.
- Assume API access grants redistribution rights.
- Assume a successful HTTP response means valid data.
- Treat all timestamps as UTC without checking source semantics.
- Force every dataset into a single schema.
- Force every file into CPK.
- Store secrets in Git.
- Silently overwrite original data.

 
## 13. Implementation Strategy
 
Implementation should proceed incrementally:
 
1. Repository and schema validation.
2. Source catalog validation.
3. Discovery utilities.
4. Initial source records.
5. Source verification framework.
6. Collector framework.
7. Raw data storage.
8. Validation framework.
9. Normalization framework.
10. CPK integration.
11. Archival manifests.
12. Automated monitoring.
13. Historical collection expansion.

 
The architecture is intended to evolve through tested, documented changes.
