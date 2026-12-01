
# Crypto Data Hub — Data Governance
 
## 1. Purpose
 
This document defines the policies for discovering, accessing, collecting, storing, processing, sharing, and archiving data.
 
The objective is to preserve data quality, traceability, legal compliance, and reproducibility.
 
## 2. Core Principles
 
- Data provenance must be recorded.
- Unknown permissions must remain unknown.
- Technical accessibility does not imply legal permission.
- API access does not automatically grant redistribution rights.
- Original data should be preserved whenever permitted.
- Transformations must be documented.
- Sensitive credentials must never be stored in public files.
- Data quality must be measured rather than assumed.

 
## 3. Separate Permission Dimensions
 
The following permissions must be evaluated independently:
 
### Access Permission
 
Are we permitted to access the source using the selected method?
 
### Storage Permission
 
Are we permitted to retain downloaded or collected data?
 
### Processing Permission
 
Are we permitted to transform, normalize, analyze, or derive information from the data?
 
### Commercial Use Permission
 
Are we permitted to use the data in commercial products or services?
 
### Redistribution Permission
 
Are we permitted to redistribute the original or transformed data?
 
These permissions must never be treated as interchangeable.
 
A source may allow API access but prohibit redistribution.
 
A source may permit personal research but restrict commercial use.
 
## 4. Legal and Licensing Classification
 
Each source should record the available evidence for:
 
- Terms of Service.
- API terms.
- Data license.
- Copyright notices.
- Commercial-use restrictions.
- Storage restrictions.
- Redistribution restrictions.
- Attribution requirements.
- Geographic restrictions.
- Rate-limit policies.

 
Recommended internal permission states:
 
- `allowed`
- `restricted`
- `prohibited`
- `unknown`
- `not_applicable`

 
These are governance states, not assumptions about a provider.
 
Every permission assessment should include:
 
- Evidence URL.
- Date checked.
- Relevant terms or license section.
- Short explanation.
- Reviewer or verification process.

 
If the legal status cannot be established, it must remain `unknown`.
 
## 5. Access Boundaries
 
The project may investigate and document:
 
- Official APIs.
- Public APIs.
- Public documentation.
- Public SDKs.
- Public GitHub repositories.
- Public downloadable archives.
- Public web pages.
- Public RSS feeds.
- Authorized scraping interfaces.
- Community-maintained wrappers.

 
The project must not bypass:
 
- Authentication requirements.
- Access controls.
- Paywalls.
- Encryption or protected application data.
- Technical restrictions.
- Provider-imposed security mechanisms.

 
Unofficial does not automatically mean prohibited.
 
However, unofficial access methods require careful review of their technical and legal boundaries.
 
A publicly visible endpoint is not automatically authorized for automated collection.
 
## 6. Credentials and Secrets
 
Credentials must never be committed to Git.
 
Examples include:
 
- API keys.
- API secrets.
- Access tokens.
- OAuth refresh tokens.
- Session cookies.
- Passwords.
- Private wallet keys.
- Database credentials.

 
Use environment variables or a suitable secret-management system.
 
Recommended environment variable naming:
 
```text
BINANCE_API_KEY
BINANCE_API_SECRET
COINGLASS_API_KEY
COINGECKO_API_KEY
```
 
These are examples only.
 
Never include actual credentials in:
 
- Source code.
- Public configuration files.
- Logs.
- Error reports.
- Dataset manifests.
- Documentation.
- Commit messages.

 
If a secret is accidentally committed, removing it from the latest file is insufficient. The credential should be revoked or rotated, and the repository history should be addressed appropriately.
 
## 7. Data Provenance
 
Every collected dataset should be traceable to its origin.
 
Recommended metadata:
 
- Source ID.
- Provider name.
- Dataset ID.
- Access method.
- Endpoint or download reference.
- Collection timestamp.
- Requested time range.
- Actual time range.
- Symbol or entity.
- Market type.
- Original filename.
- File format.
- Record count.
- File size.
- Checksum.
- Collector version.
- Processing version.
- Validation status.

 
Do not store secrets or private session information in provenance metadata.
 
## 8. Data Integrity
 
The system should detect:
 
- Missing records.
- Duplicate records.
- Unexpected timestamp ordering.
- Invalid numeric values.
- Unexpected null values.
- Schema changes.
- Inconsistent units.
- Corrupted files.
- Truncated downloads.
- Unexpected changes in historical data.

 
Checksums should be calculated for archived files.
 
Where applicable, use SHA-256.
 
A checksum confirms file identity, not data correctness.
 
## 9. Original and Processed Data
 
The system should distinguish:
 
### Original Data
 
The response or file as received from the provider.
 
### Validated Data
 
Data that passed defined structural and integrity checks.
 
### Normalized Data
 
Data transformed into a documented canonical structure.
 
### Derived Data
 
Metrics, indicators, aggregations, and research outputs calculated from other datasets.
 
Never silently replace original data with normalized or derived data.
 
If original retention is not permitted, record the restriction and retain only the information that is authorized.
 
## 10. Data Quality
 
Quality should be evaluated using measurable dimensions.
 
Recommended dimensions:
 
- Completeness.
- Accuracy.
- Consistency.
- Timeliness.
- Continuity.
- Uniqueness.
- Timestamp reliability.
- Historical coverage.
- Schema stability.

 
Quality scores must be based on documented tests.
 
A source should not receive a high reliability score solely because it is popular or widely used.
 
## 11. Historical Data Corrections
 
Providers may revise historical records.
 
When a difference is detected:
 
1. Preserve the previous version if retention is permitted.
2. Record the observation time.
3. Record the newly retrieved version.
4. Compare affected records.
5. Identify the changed time range.
6. Record the reason if known.
7. Update downstream datasets only through a traceable process.

 
Never silently rewrite historical research results.
 
## 12. Retention and Deletion
 
Retention policies should consider:
 
- Provider terms.
- Applicable law.
- License requirements.
- Storage costs.
- Research requirements.
- Data sensitivity.
- User or account privacy.

 
When deletion is required, record the deletion event and its scope where legally appropriate.
 
Do not retain personal or sensitive information unnecessarily.
 
## 13. Redistribution Policy
 
Before publishing a dataset, verify:
 
- Redistribution permission.
- Commercial-use permission.
- Attribution requirements.
- License compatibility.
- Restrictions on derived datasets.
- Provider branding requirements.
- Required disclaimers.

 
A public GitHub repository does not make its contents legally redistributable.
 
The repository license, source data license, and provider terms are separate matters.
 
## 14. Dataset Classification
 
Recommended internal classifications:
 
- `public_redistributable`
- `public_restricted`
- `research_only`
- `private`
- `licensed`
- `unknown`

 
These classifications must be assigned based on evidence.
 
## 15. Governance Review
 
A source should be reviewed:
 
- Before automated collection begins.
- When its terms change.
- When its access method changes.
- Before commercial use.
- Before redistribution.
- When a legal or security concern is reported.

 
## 16. Governance Rule
 
When permission is uncertain, do not assume permission.
 
Record the uncertainty, restrict the affected operation, and seek reliable evidence before proceeding.
