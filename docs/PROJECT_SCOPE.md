# Crypto Data Hub

## 1. Mission

Build a comprehensive, continuously maintained research
and archival hub for discovering, documenting, validating,
collecting, and preserving cryptocurrency data sources.

The project aims to discover as many relevant sources as
reasonably possible before applying quality or availability
filters.

Discovery must be broad. Evaluation must be evidence-based.

## 2. Discovery Scope

The project includes, but is not limited to:

- Official exchange APIs
- Public and keyless APIs
- API services requiring authentication
- Unofficial APIs and community wrappers
- Python, JavaScript, and other SDKs
- Public web data sources
- Public chart and dashboard observations
- On-chain data providers
- Blockchain explorers and RPC providers
- DEX and DeFi data sources
- Spot and derivatives market data
- Order book and trade data
- Funding rates and open interest
- Liquidations and long/short ratios
- Options and volatility data
- Stablecoin and ETF data
- Market sentiment and social data
- News and research sources
- Public GitHub repositories
- Historical datasets and downloadable archives
- Academic and research datasets
- RSS feeds and public data catalogs

## 3. Discovery Before Evaluation

Sources must not be discarded merely because they are:

- Unofficial
- Old or potentially inactive
- Paid
- Limited by API quotas
- Authentication-dependent
- Available only through public web interfaces
- Poorly documented

Instead, each source must be recorded and evaluated
with an explicit status and evidence.

## 4. Source Classification

Each discovered source should eventually include:

- Source name
- Provider
- Source category
- Official website
- Documentation URL
- API or data access method
- Authentication requirements
- Supported datasets
- Supported symbols and markets
- Historical data coverage
- Update frequency
- Rate limits
- Pricing information
- Terms of service
- Redistribution restrictions
- Last verification timestamp
- Current operational status
- Evidence and notes

Unknown values must remain unknown rather than being guessed.

## 5. Data Collection Principles

Prefer official and documented access methods.

Support both historical backfills and continuous collection.

Preserve original timestamps and source information.

Normalize data without destroying the original raw records.

Detect missing data, duplicate records, schema changes,
timestamp inconsistencies, and abnormal values.

## 6. Data Integrity and Archival

Every archived dataset should have sufficient metadata
to identify its origin and reproduce its processing.

Where appropriate, use the CPK format:

https://github.com/Farshidtbn/crypto-cpk

CPK integration must include lossless round-trip tests
and comparisons against alternative compression methods.

Do not force unsuitable file types into CPK.

## 7. Automation

The long-term system should support:

- Automated source discovery
- Periodic source verification
- API availability checks
- Schema change detection
- Historical data downloads
- Incremental collection
- Data quality validation
- Compression and archival
- Collection logs
- Failure reporting

## 8. Legal and Access Boundaries

Use public, authorized, and documented access methods.

Do not bypass authentication, access controls, encryption,
paywalls, or technical restrictions.

Do not expose API keys, passwords, tokens, or private data.

An API key does not automatically grant permission
to redistribute collected data.

Respect provider terms, licensing, and applicable restrictions.

## 9. Project Philosophy

Discovery should be broad.

Documentation should be detailed.

Validation should be evidence-based.

Collection should be reproducible.

Archival should preserve data integrity.

No source should be described as active, free, complete,
or reliable without supporting evidence.
