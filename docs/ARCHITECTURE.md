# System Architecture

## 1. Purpose

This document defines the technical architecture of crypto-data-hub.

The project is designed as a modular, extensible, and evidence-driven
infrastructure for discovering, evaluating, collecting, validating,
normalizing, and archiving cryptocurrency-related data.

The architecture must support a wide range of providers, access methods,
data structures, historical datasets, and collection frequencies.

The system should remain independent from any single exchange, API,
data provider, or storage format.

## 2. Architectural Principles

The architecture follows these principles:

- Modular components with clearly defined responsibilities.
- Separation of discovery, evaluation, collection, and archival.
- Source-independent data processing.
- Dataset-level identification and metadata.
- Reproducible collection and transformation.
- Evidence-based source evaluation.
- Fault tolerance and resumable operations.
- Configurable collection strategies.
- Explicit permission and governance checks.
- Support for historical and incremental collection.
- Minimal coupling between modules.
- Extensibility without redesigning the entire system.

## 3. System Overview

The high-level processing flow is:

Discovery
    |
    v
Source Catalog
    |
    v
Source and Dataset Evaluation
    |
    v
Governance Review
    |
    v
Collector Selection
    |
    v
Data Collection
    |
    v
Raw Data Storage
    |
    v
Validation
    |
    v
Normalization
    |
    v
Archival
    |
    v
Analytics and Downstream Applications

Each stage must be independently testable.

A failure in one stage should not unnecessarily destroy data
or interrupt unrelated sources.

## 4. Repository Structure

The planned repository structure is:

crypto-data-hub/
|
|-- catalog/
|   |-- source_catalog.json
|
|-- docs/
|   |-- PROJECT_SCOPE.md
|   |-- ARCHITECTURE.md
|   |-- DATA_GOVERNANCE.md
|   |-- CPK_INTEGRATION.md
|   |-- SOURCE_DISCOVERY.md
|
|-- schemas/
|   |-- source.schema.json
|
|-- src/
|   |-- discovery/
|   |-- collectors/
|   |-- common/
|   |-- validation/
|   |-- normalization/
|   |-- archival/
|
|-- tests/
|
|-- .github/
|   |-- workflows/

Additional modules and directories may be introduced as implementation
requirements become clearer.

## 5. Module Responsibilities

### 5.1 Discovery

Location:

src/discovery/

Responsibilities:

- Discover new data providers.
- Discover APIs and public interfaces.
- Discover SDKs and client libraries.
- Discover historical datasets.
- Discover public dashboards and data resources.
- Identify possible collection methods.
- Detect duplicate providers and endpoints.
- Record discovery evidence.
- Register candidate sources.

Discovery must not automatically imply that a source is usable
or legally approved.

### 5.2 Source Catalog

Location:

catalog/

Responsibilities:

- Maintain source identities.
- Store provider metadata.
- Describe available access methods.
- Identify datasets.
- Record authentication requirements.
- Record pricing and restrictions.
- Track source status.
- Maintain discovery and verification history.

The catalog should distinguish providers, interfaces, endpoints,
and individual datasets.

### 5.3 Collectors

Location:

src/collectors/

Responsibilities:

- Implement provider-specific collection logic.
- Support REST interfaces.
- Support WebSocket streams.
- Support downloadable datasets.
- Support other documented access methods.
- Manage pagination.
- Manage rate limits.
- Resume interrupted downloads.
- Record collection metadata.
- Handle provider-specific errors.

Collectors should use shared infrastructure wherever possible.

### 5.4 Common Infrastructure

Location:

src/common/

Responsibilities:

- Configuration management.
- Logging.
- Time handling.
- Retry mechanisms.
- HTTP utilities.
- Checksum utilities.
- Shared data structures.
- Error definitions.
- Environment and secret handling.

Common modules must not contain unnecessary provider-specific logic.

### 5.5 Validation

Location:

src/validation/

Responsibilities:

- Schema validation.
- Timestamp validation.
- Duplicate detection.
- Missing interval detection.
- Numerical range checks.
- Data completeness checks.
- Integrity verification.
- Historical consistency checks.

Validation results should be recorded rather than silently discarded.

### 5.6 Normalization

Location:

src/normalization/

Responsibilities:

- Convert provider-specific structures into common representations.
- Standardize timestamps.
- Standardize instrument identifiers.
- Normalize numerical fields.
- Preserve original source information.
- Document transformations.

Normalization must not silently alter the meaning or precision
of original observations.

### 5.7 Archival

Location:

src/archival/

Responsibilities:

- Select suitable storage formats.
- Compress datasets.
- Generate archive manifests.
- Verify archive integrity.
- Track format versions.
- Support restoration.
- Manage archival metadata.

CPK may be used for compatible numerical time-series datasets
after integrity and performance testing.

Other formats must remain available when more appropriate.

## 6. Data Layers

The system should distinguish these data layers:

### Raw

Data as received from the source.

### Validated

Data that has passed defined technical checks.

### Normalized

Data represented using the project's common data conventions.

### Archived

Data stored using an appropriate archival format.

### Derived

Data generated through calculations, aggregation, or transformation.

Each layer should preserve provenance and relationships to its source.

## 7. Source and Dataset Separation

A provider may expose many interfaces and datasets.

For example, one provider may offer:

- Spot market data.
- Futures market data.
- Funding rates.
- Open interest.
- Historical trades.
- Order books.
- Liquidation data.

These datasets may have different:

- Endpoints.
- Authentication requirements.
- Update frequencies.
- Historical coverage.
- Pricing.
- Rate limits.
- Licensing conditions.

Therefore, provider identity and dataset identity must be maintained
separately.

## 8. Collection Modes

The system should support multiple collection modes.

### Historical Collection

Download available historical data over a specified time range.

### Incremental Collection

Retrieve new data after the latest successfully collected observation.

### Continuous Collection

Maintain ongoing collection from supported streaming or polling interfaces.

### Reconciliation

Compare stored data against the provider to detect missing or revised records.

### On-Demand Collection

Collect a specific dataset or time range when requested.

Each mode should support configurable limits and resumable execution.

## 9. Reliability and Fault Tolerance

The system must anticipate:

- Network interruptions.
- API failures.
- Rate limits.
- Authentication expiration.
- Provider downtime.
- Partial responses.
- Invalid payloads.
- Schema changes.
- Missing historical intervals.
- Storage failures.
- Interrupted processes.

Required capabilities include:

- Controlled retries.
- Exponential backoff where appropriate.
- Checkpointing.
- Resumable downloads.
- Structured error logs.
- Failure classification.
- Duplicate-safe collection.
- Integrity verification.

Repeated failures should not produce uncontrolled request loops.

## 10. Configuration and Secrets

Configuration should be separated from application logic.

The system should support:

- Environment-specific configuration.
- Provider-specific settings.
- Collection parameters.
- Time-range selection.
- Symbol selection.
- Rate-limit configuration.
- Storage configuration.
- Secure credential management.

Secrets must never be committed to the repository.

Example configuration files must contain placeholders only.

## 11. Observability

The system should record:

- Collection start and end times.
- Source and dataset identifiers.
- Requested time ranges.
- Downloaded record counts.
- Data size.
- Request counts.
- Retry counts.
- Failure details.
- Validation results.
- Compression statistics.
- Archive verification results.
- Last successful collection time.

Logs and metrics should make failures diagnosable.

## 12. Scalability

The architecture should support gradual expansion from a small
number of providers to a large multi-source ecosystem.

Potential improvements include:

- Parallel collection.
- Asynchronous network operations.
- Distributed workers.
- Queue-based scheduling.
- Incremental processing.
- Partitioned datasets.
- Independent provider adapters.
- Centralized monitoring.

Scalability improvements should be introduced when justified
by measurable requirements.

## 13. Testing Architecture

Testing should cover:

- Unit tests for individual modules.
- Integration tests for collectors.
- Schema validation tests.
- Historical data consistency tests.
- Failure recovery tests.
- Archive integrity tests.
- Performance benchmarks.
- Provider compatibility tests.

Representative test fixtures should be small and reproducible.

Large datasets should not be required for every routine test.

## 14. Automation

The project should progressively automate:

- Source discovery.
- Catalog updates.
- Endpoint availability checks.
- Schema change detection.
- Collection scheduling.
- Historical downloads.
- Incremental updates.
- Data validation.
- Normalization.
- Compression.
- Archival.
- Integrity checks.
- Failure reporting.

Automation must preserve evidence and operational logs.

Automated technical checks must not be presented as legal approval.

## 15. Storage Strategy

The repository should primarily contain source code, schemas,
documentation, tests, and manageable metadata.

Large datasets should use suitable external or release-based storage
when direct Git storage is impractical.

Storage choices should consider:

- Dataset size.
- Access frequency.
- Retention.
- Download bandwidth.
- Cost.
- Integrity.
- Portability.
- Redistribution rights.

The storage layer should not be tightly coupled to one provider.

## 16. Implementation Strategy

Implementation should proceed incrementally.

Suggested phases:

1. Establish repository structure and documentation.
2. Define source and dataset schemas.
3. Build source discovery and catalog management.
4. Implement shared infrastructure.
5. Add initial provider collectors.
6. Implement validation.
7. Implement normalization.
8. Implement archival adapters.
9. Add automated tests.
10. Add scheduling and monitoring.
11. Expand provider and dataset coverage.
12. Optimize performance based on benchmarks.

Each phase should produce independently testable results.

## 17. Core Architectural Principle

The system must be designed around sources and datasets,
not around individual trading strategies or a single provider.

Discovery, governance, collection, validation, normalization,
and archival must remain separate but interoperable.

The architecture should make it possible to add new sources,
datasets, formats, and collection methods without redesigning
the entire project.
