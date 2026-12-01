# Crypto Data Hub — Source Discovery Strategy
 
## 1. Purpose
 
This document defines the source discovery strategy for Crypto Data Hub.
 
The objective is to identify as many relevant cryptocurrency data sources as reasonably possible, document them, and evaluate them using verifiable evidence.
 
Discovery must be broad.
 
Evaluation must be evidence-based.
 
## 2. Discovery Philosophy
 
A candidate source must not be discarded merely because it is:
 
- Unofficial.
- Old.
- Potentially inactive.
- Paid.
- Authentication-dependent.
- Poorly documented.
- Available only through a public website.
- Maintained by an individual.
- Available through a community repository.
- Limited to specific datasets.
- Geographically restricted.

 
These characteristics must be recorded and evaluated.
 
A discovered source is not automatically an approved collection target.
 
## 3. Discovery Categories
 
The discovery process should cover the following categories.
 
### 3.1 Exchanges
 
Examples:
 
- Binance.
- Bybit.
- OKX.
- KuCoin.
- Kraken.
- Coinbase.
- Bitget.
- Gate.
- MEXC.
- Hyperliquid.
- Deribit.

 
Discover:
 
- Spot APIs.
- Futures APIs.
- Perpetual APIs.
- Options APIs.
- Public WebSockets.
- Historical archives.
- Market metadata.
- Trade and order-book feeds.

 
### 3.2 Market Data Aggregators
 
Examples:
 
- CoinGecko.
- CoinMarketCap.
- CoinPaprika.
- CoinCap.
- CryptoCompare.
- CoinAPI.
- Kaiko.
- Amberdata.
- Tardis.

 
Discover:
 
- Market prices.
- Historical OHLCV.
- Market capitalization.
- Trading volume.
- Exchange listings.
- Token metadata.
- Historical market snapshots.

 
### 3.3 Derivatives Data
 
Examples:
 
- Coinglass.
- Coinalyze.
- Velo.
- Laevitas.
- CryptoQuant.
- Glassnode.
- Hyblock.
- Datamish.
- Checkonchain.

 
Discover:
 
- Open interest.
- Funding rates.
- Liquidations.
- Long/short ratios.
- Taker buy/sell ratios.
- Basis.
- Options metrics.
- Implied volatility.
- Options open interest.
- Exchange-specific derivatives statistics.

 
### 3.4 DEX and DeFi
 
Examples:
 
- DexScreener.
- GeckoTerminal.
- DexPaprika.
- Defined.fi.
- Birdeye.
- DEXTools.
- Pump.fun.
- Raydium.
- Uniswap.
- Jupiter.
- PancakeSwap.
- DefiLlama.

 
Discover:
 
- Token prices.
- Pool liquidity.
- DEX trades.
- Pool OHLCV.
- Protocol TVL.
- Trading volume.
- Token holders.
- Swap events.
- Protocol activity.

 
### 3.5 On-chain Data
 
Examples:
 
- Etherscan.
- Blockscout.
- Blockchair.
- Mempool.space.
- Blockchain.com.
- BlockCypher.
- Alchemy.
- QuickNode.
- Helius.
- Moralis.
- Bitquery.
- GoldRush.
- DeBank.
- Zerion.
- Nansen.
- Arkham.
- Dune.
- Flipside.
- Allium.
- The Graph.

 
Discover:
 
- Blocks.
- Transactions.
- Addresses.
- Transfers.
- Token events.
- Contract events.
- Wallet activity.
- Network metrics.
- Mempool data.
- Historical chain data.

 
### 3.6 Stablecoins and ETFs
 
Discover data related to:
 
- Stablecoin supply.
- Stablecoin flows.
- Stablecoin market share.
- Exchange reserves.
- ETF holdings.
- ETF flows.
- Issuer disclosures.
- Public regulatory filings.

 
### 3.7 Sentiment, Social, and News
 
Examples:
 
- CryptoPanic.
- LunarCrush.
- Santiment.
- Messari.
- Alternative.me.
- CoinDesk.
- Cointelegraph.
- Reddit.
- X.
- Telegram.
- Public RSS feeds.

 
Discover:
 
- News feeds.
- Sentiment metrics.
- Social activity.
- Public engagement metrics.
- Community discussions.
- Public announcements.
- Research reports.

 
Access restrictions and platform terms must be reviewed before automated collection.
 
### 3.8 Research and Historical Datasets
 
Discover:
 
- Academic datasets.
- Public research repositories.
- Historical exchange archives.
- Kaggle datasets.
- Hugging Face datasets.
- GitHub-hosted datasets.
- Institutional research datasets.
- Public downloadable files.
- Research papers with accompanying data.

 
## 4. Discovery Channels
 
The discovery engine should search multiple independent channels.
 
### 4.1 Official Provider Websites
 
Search:
 
- API documentation.
- Developer portals.
- Download pages.
- Public data pages.
- Product documentation.
- Terms and licensing pages.
- Status pages.

 
### 4.2 GitHub
 
Search:
 
- Repository names.
- Repository descriptions.
- README files.
- Source code.
- API wrappers.
- SDKs.
- Scrapers.
- Historical downloaders.
- Data parsers.
- Example projects.
- GitHub Topics.
- Awesome lists.
- Forks.
- Archived repositories.

 
A GitHub repository is evidence of a project, not proof that its underlying service is authorized or operational.
 
### 4.3 Package Registries
 
Search:
 
- PyPI.
- npm.
- crates.io.
- RubyGems.
- Maven Central.
- NuGet.
- Other relevant package registries.

 
Record package version, maintenance status, repository URL, and documentation.
 
### 4.4 Public API Directories
 
Search API directories and public service catalogs.
 
Examples include:
 
- Public API lists.
- Cryptocurrency API directories.
- Blockchain API directories.
- RPC provider directories.
- Developer tool catalogs.

 
### 4.5 Search Engines
 
Use multiple search queries and search engines.
 
Example queries:
 
```text
cryptocurrency historical funding rate API
bitcoin open interest historical dataset
crypto liquidation data API
exchange order book historical data
cryptocurrency options implied volatility API
public blockchain data API
DEX historical OHLCV API
crypto market data websocket
```
 
Search results should be treated as discovery evidence, not verification.
 
### 4.6 Academic and Research Sources
 
Search:
 
- Research papers.
- University datasets.
- Public data repositories.
- Scientific archives.
- Research code repositories.
- Benchmark datasets.

 
### 4.7 Public Websites and Dashboards
 
Discover public charts, dashboards, tables, and downloadable reports.
 
Record whether data is:
 
- Publicly visible.
- Downloadable.
- Accessible through documented endpoints.
- Available through an authorized API.
- Restricted by login or subscription.

 
Do not bypass technical restrictions.
 
## 5. Candidate Registration
 
Every candidate should receive a stable source identifier.
 
Recommended format:
 
```text
provider_name
provider_name_api
provider_name_unofficial
provider_name_dataset
```
 
Examples:
 
```text
binance
coinglass
coinalyze
dexscreener
defillama
etherscan
```
 
Identifiers must be lowercase and use only supported characters.
 
Before creating a new record, search the existing catalog for duplicates.
 
Different access methods belonging to the same provider should generally be recorded under the same source, unless they represent genuinely separate services or products.
 
## 6. Discovery Record
 
A candidate source should initially record:
 
- Source ID.
- Name.
- Provider.
- Category.
- Description.
- Discovery timestamp.
- Discovery method.
- Discovery evidence.
- Website.
- Documentation URL.
- GitHub URL where applicable.
- Known access methods.
- Initial status.
- Notes.

 
Unknown information must remain unknown.
 
Do not invent API endpoints, pricing, historical coverage, or licensing permissions.
 
## 7. Discovery and Verification Are Separate
 
Discovery stages:
 
1. Candidate found.
2. Candidate registered.
3. Candidate classified.
4. Candidate technically inspected.
5. Access method tested where authorized.
6. Dataset capabilities evaluated.
7. Legal and licensing status reviewed.
8. Source status updated.

 
A candidate may remain in the catalog even if it is inactive, inaccessible, or legally unsuitable for collection.
 
## 8. Technical Verification
 
Where authorized, verification may include:
 
- Website availability.
- Documentation availability.
- DNS resolution.
- HTTP response.
- API authentication behavior.
- Endpoint response structure.
- WebSocket connectivity.
- Rate-limit behavior.
- Schema consistency.
- Historical data availability.
- Latest timestamp.
- Data freshness.
- Pagination behavior.
- Symbol coverage.

 
A successful HTTP response does not prove that the returned data is correct.
 
A blocked request does not prove that the provider is inactive.
 
Record the testing environment and timestamp.
 
## 9. Dataset-Level Discovery
 
One provider may expose many independent datasets.
 
Each dataset should eventually have its own record containing:
 
- Dataset ID.
- Source ID.
- Dataset name.
- Description.
- Market type.
- Asset or symbol coverage.
- Timeframe.
- Historical coverage.
- Update frequency.
- Data format.
- Access method.
- Authentication.
- Known limitations.
- Legal restrictions.
- Verification status.

 
Examples:
 
```text
binance_spot_ohlcv_1m
binance_futures_ohlcv_1m
binance_funding_rate
binance_open_interest
binance_agg_trades
coinglass_liquidations
coinalyze_open_interest
```
 
These are illustrative identifiers, not claims about current access or availability.
 
## 10. Duplicate Detection
 
Potential duplicates should be identified using:
 
- Provider name.
- Website domain.
- Documentation domain.
- API base URL.
- GitHub repository.
- Package name.
- Dataset identity.

 
Do not merge two records solely because their names are similar.
 
Different services may share a brand or domain.
 
Maintain aliases and relationships where useful.
 
## 11. Discovery Prioritization
 
Discovery priority may consider:
 
- Dataset relevance.
- Historical depth.
- Market coverage.
- Update frequency.
- Access feasibility.
- Documentation quality.
- Reliability evidence.
- Legal clarity.
- Collection cost.

 
Priority must not determine whether a candidate is retained in the discovery catalog.
 
Low-priority candidates should remain recorded.
 
## 12. Discovery Automation
 
The future discovery engine should support:
 
- Scheduled searches.
- GitHub repository discovery.
- Package registry searches.
- Documentation discovery.
- Website link extraction.
- RSS discovery.
- Public API directory scanning.
- Candidate extraction.
- Duplicate detection.
- Catalog suggestions.
- Discovery history.

 
Automated discovery must not automatically approve a candidate for collection.
 
Human review or explicitly defined verification rules should govern approval.
 
## 13. Evidence Management
 
Every important claim should have supporting evidence.
 
Examples:
 
- Official API documentation.
- Official pricing page.
- Terms of Service.
- License file.
- Repository README.
- Package registry metadata.
- Successful test response.
- Archived documentation.
- Provider announcement.

 
Evidence should include:
 
- URL.
- Observation date.
- Claim supported.
- Evidence type.
- Notes.

 
Old evidence should not be treated as proof of current status.
 
## 14. Status Management
 
Use the status definitions in:
 
`catalog/source_catalog.json`
 
Possible statuses include:
 
- discovered
- documented
- testing
- operational
- limited
- degraded
- inactive
- deprecated
- blocked
- unknown

 
Status changes must be evidence-based.
 
A source may be operational for one access method and blocked for another.
 
Where necessary, track status at the access-method or dataset level.
 
## 15. Discovery Outputs
 
The discovery process should generate:
 
- New candidate records.
- Updated source records.
- Duplicate reports.
- Verification reports.
- Failed discovery reports.
- Dataset capability reports.
- Evidence references.
- Discovery statistics.

 
The source catalog should remain the central registry.
 
Temporary search results should not replace documented source records.
 
## 16. Continuous Expansion
 
Discovery should be continuous rather than a one-time task.
 
New providers, APIs, repositories, datasets, and access methods appear regularly.
 
The discovery process should periodically revisit:
 
- Previously discovered sources.
- Archived repositories.
- Deprecated APIs.
- Newly released SDKs.
- New historical datasets.
- New blockchain networks.
- New market data products.

 
Inactive sources should remain documented when they provide historical or research value.
 
## 17. Final Discovery Rule
 
The objective is not merely to find popular APIs.
 
The objective is to build a broad, evidence-backed map of the cryptocurrency data ecosystem.
 
Discover broadly, record carefully, verify independently, and collect only through authorized methods.
