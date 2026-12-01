# Source Discovery Strategy

## 1. Purpose

This document defines the strategy for discovering, identifying,
documenting, and evaluating cryptocurrency-related data sources.

The objective is to build a broad and continuously expanding catalog
of available data sources.

Discovery should be comprehensive and evidence-driven.

The project must not limit discovery to well-known exchanges,
popular APIs, or providers with convenient documentation.

## 2. Discovery Philosophy

The discovery process must prioritize coverage before evaluation.

A source should not be excluded from discovery merely because it is:

- Unofficial.
- Paid.
- Authentication-required.
- Commercial.
- Limited in historical coverage.
- Difficult to access.
- Available only through a website.
- Available through an SDK.
- Available through a public dashboard.
- No longer actively maintained.
- Potentially deprecated.
- Not yet technically verified.

Instead, record the source and classify its current status.

Discovery does not mean approval for collection or redistribution.

## 3. Discovery Scope

The project should investigate the following categories.

### 3.1 Cryptocurrency Exchanges

Examples of discovery targets:

- Centralized exchanges.
- Spot markets.
- Futures markets.
- Perpetual contracts.
- Options markets.
- Exchange historical archives.
- Exchange public data endpoints.
- Exchange WebSocket interfaces.

Potential data types:

- OHLCV.
- Trades.
- Aggregated trades.
- Order books.
- Ticker data.
- Funding rates.
- Open interest.
- Liquidations.
- Mark prices.
- Index prices.
- Instrument metadata.

### 3.2 Market Data Aggregators

Discover providers that aggregate cryptocurrency market information.

Potential datasets:

- Historical prices.
- Market capitalization.
- Trading volume.
- Circulating supply.
- Total supply.
- Asset rankings.
- Exchange rankings.
- Market metadata.
- Historical snapshots.

### 3.3 Derivatives Data

Investigate specialized derivatives data providers.

Potential datasets:

- Funding rates.
- Open interest.
- Liquidations.
- Long/short ratios.
- Basis.
- Futures premiums.
- Options chains.
- Implied volatility.
- Options volume.
- Put/call ratios.
- Dealer and positioning metrics where available.

### 3.4 On-Chain Data

Discover:

- Blockchain explorers.
- RPC providers.
- Indexing services.
- On-chain analytics platforms.
- Blockchain datasets.
- Address and transaction data providers.
- Smart contract analytics.
- Token transfer datasets.

Potential data:

- Blocks.
- Transactions.
- Logs and events.
- Token transfers.
- Wallet activity.
- Network statistics.
- Gas metrics.
- Protocol activity.

### 3.5 DEX and DeFi Data

Investigate:

- Decentralized exchanges.
- Liquidity aggregators.
- DeFi analytics platforms.
- Protocol dashboards.
- Subgraphs.
- Public indexing services.

Potential datasets:

- Liquidity pools.
- Swaps.
- Token prices.
- Trading volume.
- Liquidity changes.
- Total value locked.
- Protocol fees.
- Lending metrics.
- Yield data.

### 3.6 Stablecoins and Institutional Data

Discover sources covering:

- Stablecoin supply.
- Stablecoin transfers.
- Stablecoin market capitalization.
- Exchange reserves.
- ETF flows.
- Institutional holdings.
- Fund flows.
- Treasury and reserve disclosures.
- Issuer transparency reports.

### 3.7 Social, Sentiment, and News Data

Investigate:

- Social media data providers.
- Public social feeds.
- News APIs.
- RSS feeds.
- Sentiment analytics.
- Search interest datasets.
- Community activity metrics.
- Public discussion archives.

Potential data:

- Posts.
- Engagement.
- Mention counts.
- Sentiment scores.
- News timestamps.
- Topic classifications.
- Search trends.

Access and redistribution restrictions must be evaluated carefully.

### 3.8 Research and Historical Datasets

Discover:

- Academic datasets.
- Public research archives.
- University datasets.
- Kaggle datasets.
- Hugging Face datasets.
- GitHub repositories.
- Data competition archives.
- Research papers with supplementary data.
- Historical market data archives.

Record dataset publication dates, coverage, formats,
licenses, and known limitations.

### 3.9 Public Websites and Dashboards

Discover data available through:

- Public charts.
- Public dashboards.
- Market overview pages.
- Historical tables.
- Downloadable reports.
- Publicly documented endpoints.
- Public data exports.

A website displaying information may not grant permission
to extract or redistribute its underlying data.

Document access methods and restrictions separately.

## 4. Discovery Channels

The discovery process should use multiple independent channels.

### 4.1 Official Provider Websites

Investigate:

- API documentation.
- Developer portals.
- Data pages.
- Download pages.
- Product documentation.
- Terms of Service.
- Pricing pages.
- Historical data pages.

### 4.2 GitHub

Search for:

- Official provider repositories.
- Unofficial API clients.
- SDKs.
- Data collectors.
- Historical datasets.
- Scrapers operating within permitted access.
- Data processing tools.
- Research projects.

Record repository activity and maintenance status.

### 4.3 Package Registries

Investigate relevant packages from:

- PyPI.
- npm.
- crates.io.
- RubyGems.
- Other language-specific registries.

Packages may reveal undocumented integrations,
alternative access methods, and provider capabilities.

### 4.4 API Directories

Investigate API catalogs and developer directories.

Examples include:

- Public API directories.
- API marketplaces.
- Developer portals.
- OpenAPI specifications.
- Postman collections.

### 4.5 Search Engines

Use multiple search engines and varied search queries.

Search by:

- Provider names.
- Dataset names.
- Endpoint terminology.
- API terminology.
- Download terminology.
- Historical data terminology.
- Cryptocurrency-specific metrics.
- Technical documentation terms.

### 4.6 Academic and Research Sources

Investigate:

- Academic papers.
- Supplementary files.
- Institutional repositories.
- Research labs.
- Public benchmark datasets.
- Data archives.

### 4.7 Community and Technical Discussions

Investigate relevant technical communities and discussions
to identify lesser-known sources.

Community claims should be treated as discovery leads,
not verified facts.

## 5. Candidate Registration

Every discovered candidate should receive a stable source identifier.

Candidate registration should capture, where available:

- Source ID.
- Provider name.
- Source name.
- Category.
- Description.
- Official website.
- Documentation URL.
- API URL.
- Repository URL.
- Discovery channel.
- Discovery date.
- Known access methods.
- Authentication requirements.
- Known datasets.
- Pricing information.
- Terms and license references.
- Initial status.
- Evidence.
- Notes.

Incomplete information is acceptable during initial discovery.

Unknown fields should remain explicitly unknown rather than
being filled with assumptions.

## 6. Source and Dataset Discovery

A provider and its datasets must be investigated separately.

One provider may expose many datasets through different interfaces.

For each dataset, attempt to identify:

- Dataset name.
- Dataset description.
- Data category.
- Available instruments.
- Available markets.
- Historical coverage.
- Update frequency.
- Timestamp precision.
- Data format.
- Access method.
- Authentication requirements.
- Pricing.
- Rate limits.
- License.
- Redistribution conditions.

Dataset-level discovery is essential because provider-level
documentation may hide important differences between products.

## 7. Access Method Classification

Record all known access methods independently.

Possible methods include:

- REST API.
- WebSocket.
- GraphQL.
- JSON-RPC.
- Web interface.
- Public downloadable files.
- Bulk archives.
- SDK or client library.
- RSS or Atom.
- Official data exports.
- Other documented interfaces.

Do not assume that one provider has only one access method.

Do not assume that an SDK grants rights beyond the underlying service terms.

## 8. Authentication Classification

Possible authentication classifications include:

- No authentication.
- API key.
- API key and secret.
- OAuth.
- Session-based access.
- Wallet signature.
- Account subscription.
- Other documented authentication.

Record authentication requirements for each relevant interface.

Never attempt to bypass authentication or access restrictions.

## 9. Discovery Versus Verification

Discovery and verification are separate processes.

### Discovery

Establishes that a source or dataset appears to exist.

### Verification

Checks whether the documented source is currently accessible,
whether its structure is understood, and whether its technical
behavior matches expectations.

Verification may include:

- Documentation inspection.
- Endpoint availability checks.
- Response structure inspection.
- Authentication checks.
- Schema inspection.
- Historical coverage checks.
- Freshness checks.
- Rate-limit observation.
- Error behavior testing.

Technical verification does not establish legal permission.

## 10. Status Classification

Suggested source statuses:

| Status | Meaning |
|---|---|
| discovered | Candidate identified but not yet verified |
| documented | Relevant documentation located |
| verified | Technical behavior checked |
| active | Currently operating based on recent evidence |
| limited | Available with known restrictions |
| deprecated | Officially deprecated |
| inactive | Evidence indicates the source is no longer operating |
| inaccessible | Could not be accessed during verification |
| unknown | Insufficient evidence to classify |

Status changes should be supported by evidence and timestamps.

A failed request does not automatically prove that a provider
is permanently inactive.

## 11. Duplicate Detection

Discovery may identify the same provider through multiple channels.

The system should compare:

- Official domains.
- Repository ownership.
- API base URLs.
- Provider names.
- Dataset identifiers.
- Documentation links.
- Product descriptions.

Do not merge distinct services merely because they share
a company name.

Preserve aliases and alternative discovery references.

## 12. Discovery Prioritization

Candidates may be prioritized using:

- Dataset relevance.
- Historical coverage.
- Data uniqueness.
- Market coverage.
- Update frequency.
- Technical accessibility.
- Documentation quality.
- Reliability evidence.
- Cost.
- Potential analytical value.

Prioritization must not cause lower-priority sources
to disappear from the catalog.

The goal is broad coverage, not only a shortlist of popular providers.

## 13. Automated Discovery

The project should progressively support automated discovery.

Potential automation tasks:

- Search for new provider documentation.
- Monitor GitHub repositories.
- Discover new SDK packages.
- Detect new API documentation.
- Identify downloadable historical archives.
- Detect documentation changes.
- Discover new datasets.
- Detect deprecated endpoints.
- Detect new access methods.
- Identify duplicate candidates.
- Update source metadata.

Automated discovery results must retain their evidence
and should not automatically be classified as verified.

## 14. Evidence Management

Every important source claim should be traceable.

Evidence may include:

- Official documentation.
- API responses.
- Repository files.
- Package metadata.
- Provider announcements.
- Terms and license documents.
- Historical download samples.
- Technical test results.

Record:

- Evidence URL.
- Evidence type.
- Observation date.
- Relevant description.
- Verification status.

Prefer official evidence for provider-specific claims.

Community reports and third-party descriptions may be retained
as supplementary evidence.

## 15. Discovery Output

The discovery process should produce:

- New source candidates.
- New dataset candidates.
- Updated source records.
- Updated access method records.
- Verification tasks.
- Duplicate reports.
- Deprecation reports.
- Evidence references.
- Unresolved questions.

All discoveries should be represented in a structured format
compatible with the source catalog and its schema.

## 16. Continuous Expansion

Discovery should be continuous rather than a one-time activity.

The project should periodically revisit:

- Existing providers.
- Previously inaccessible sources.
- Deprecated interfaces.
- Newly released datasets.
- New research archives.
- New repositories.
- New SDKs.
- New market metrics.
- New blockchain networks.

Previously rejected or inactive candidates may be reconsidered
when new evidence becomes available.

## 17. Core Principle

Discover broadly, record evidence, distinguish candidates from verified
sources, and evaluate each dataset independently.

Do not confuse popularity with coverage.

Do not confuse technical accessibility with permission.

Do not discard potentially useful sources simply because
they are not immediately ready for collection.
