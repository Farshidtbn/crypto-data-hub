# Data Governance

## 1. Purpose

This document defines the governance principles for discovering,
accessing, collecting, storing, processing, validating, archiving,
and distributing data within crypto-data-hub.

The objective is to build a reliable and traceable data infrastructure
while respecting source-specific technical, contractual, and legal
restrictions.

Data availability does not automatically imply permission to store,
process commercially, or redistribute that data.

## 2. Governance Principles

The project follows these principles:

- Preserve data provenance.
- Record the original source of every dataset.
- Separate technical accessibility from legal permission.
- Record uncertainty instead of making unsupported assumptions.
- Preserve original data whenever permitted.
- Make transformations reproducible.
- Maintain data integrity.
- Respect source terms, licenses, and access restrictions.
- Never bypass authentication, encryption, paywalls, or technical
  access controls.
- Review permissions when source terms or licenses change.

## 3. Permission Classification

Permissions must be evaluated independently for each relevant activity.

### 3.1 Permission Types

The catalog should distinguish:

- Access permission.
- Collection permission.
- Storage permission.
- Processing permission.
- Commercial use permission.
- Redistribution permission.
- Public publication permission.

Permission for one activity must not be interpreted as permission
for another activity.

### 3.2 Permission States

Use the following states:

| State | Meaning |
|---|---|
| allowed | Explicitly permitted by available evidence |
| restricted | Permitted only under specified conditions |
| prohibited | Explicitly disallowed |
| unknown | Insufficient evidence to determine permission |
| not_applicable | The permission type does not apply |

Unknown must never be treated as allowed.

## 4. Legal and License Evidence

For every source, record available evidence such as:

- Terms of Service URL.
- API Terms URL.
- Data license URL.
- Privacy policy URL, where relevant.
- Redistribution policy.
- Commercial use restrictions.
- Attribution requirements.
- Retention requirements.
- Rate-limit policies.
- Relevant access restrictions.
- Date of last review.

Whenever possible, retain the exact document URL and the date
on which the relevant terms were reviewed.

Do not assume that a public website, public API, or freely accessible
endpoint grants unrestricted data rights.

## 5. Authentication and Credentials

Authentication requirements must be recorded separately from
permission classification.

Possible authentication methods include:

- No authentication.
- API key.
- API key and secret.
- OAuth.
- Session-based authentication.
- Wallet signature.
- Other documented authentication mechanisms.

Security requirements:

- Never commit API keys or secrets to Git.
- Never include credentials in logs.
- Never publish private configuration files.
- Use environment variables or secure secret storage.
- Restrict credentials to the minimum required permissions.
- Avoid using withdrawal-enabled exchange API keys for data collection.
- Rotate exposed credentials immediately.

Example configuration files must contain placeholders only.

## 6. Access Boundaries

The project may investigate publicly documented interfaces and
technically accessible resources within their applicable permissions.

The project must not:

- Bypass authentication requirements.
- Circumvent paywalls.
- Defeat encryption or access controls.
- Exploit undocumented vulnerabilities.
- Evade technical restrictions.
- Ignore applicable rate limits.
- Use stolen or unauthorized credentials.
- Circumvent restrictions through account rotation or identity manipulation.

If a source blocks access or requires authorization, record the
restriction and use an authorized access method where available.

## 7. Data Provenance

Every collected dataset should be traceable to its origin.

Where available, record:

- Source ID.
- Provider name.
- Original endpoint or download URL.
- Collection method.
- Collection timestamp.
- Original publication or observation timestamp.
- Instrument or asset identifier.
- Market type.
- Geographic or network scope, if relevant.
- Collector version.
- Collection parameters.
- Original filename.
- Original format.
- Checksum.
- Relevant license and permission references.

Derived datasets must retain references to their parent datasets.

## 8. Data Integrity

Data integrity must be maintained throughout the complete pipeline.

Required checks may include:

- Timestamp consistency.
- Duplicate detection.
- Missing interval detection.
- Invalid numerical values.
- Unexpected null values.
- Schema validation.
- Row count verification.
- Checksum verification.
- Compression round-trip verification.
- Historical continuity checks.

Corrections must not silently overwrite original observations.

When data is corrected or reconstructed, preserve the original version
where permitted and record the transformation.

## 9. Original, Processed, and Derived Data

The project distinguishes between:

### Original Data

Data obtained directly from the source without intentional modification.

### Validated Data

Original data that has passed defined technical and structural checks.

### Normalized Data

Data transformed into a consistent internal representation.

### Derived Data

Data calculated from one or more original or normalized datasets.

Examples include:

- Indicators.
- Aggregated market metrics.
- Statistical features.
- Market structure measurements.
- Cross-exchange comparisons.

Every transformation should be documented and reproducible.

## 10. Data Quality and Reliability

Technical quality and legal permission are separate dimensions.

A source may be legally usable but technically unreliable.

A source may also be technically reliable while its redistribution
rights remain unknown or restricted.

Quality assessment should consider:

- Completeness.
- Accuracy.
- Freshness.
- Historical coverage.
- Timestamp precision.
- Update frequency.
- Consistency.
- Availability.
- Known limitations.
- Reproducibility.

Quality scores must be based on recorded evidence and tests.

## 11. Historical Data and Corrections

Historical datasets may change over time due to:

- Provider corrections.
- Exchange revisions.
- Reorganizations.
- Adjustments.
- Data backfills.
- Endpoint changes.
- Historical deletion.

The project should record:

- Collection date.
- Dataset time range.
- Source revision information, if available.
- Last verification date.
- Detected changes.
- Reconciliation results.

Historical snapshots should not be silently replaced.

Where storage permissions allow, preserve versioned snapshots
or change records.

## 12. Retention and Deletion

Retention policies must consider:

- Source-specific requirements.
- License restrictions.
- Contractual obligations.
- Data sensitivity.
- Storage costs.
- Operational requirements.

If a source requires deletion or imposes a retention limit,
the project must evaluate and apply the applicable requirement.

Deletion operations should be traceable.

Backups and derived datasets must also be considered when deletion
obligations apply.

## 13. Redistribution and Publication

Before publishing or distributing any dataset, evaluate:

- Redistribution permission.
- Commercial use permission.
- Attribution requirements.
- License compatibility.
- Contractual restrictions.
- Personal or sensitive information.
- Provider-specific publication conditions.

Public accessibility does not establish redistribution permission.

When redistribution rights are unknown, do not publish the
underlying source data.

Where appropriate, publish metadata, schemas, statistics,
or independently generated results instead.

## 14. Dataset Classification

Datasets should be classified according to their governance status.

Suggested classifications:

- public_metadata
- public_data
- restricted_data
- licensed_data
- proprietary_data
- derived_data
- unknown_rights

Classification must not replace the detailed permission records.

A dataset may require additional restrictions even when its
classification appears to allow general use.

## 15. Governance Review

Governance information should be reviewed:

- Before enabling a new collector.
- Before storing a new dataset.
- Before commercial use.
- Before redistribution.
- After source terms change.
- After access methods change.
- When a legal or contractual issue is reported.

Review results should include:

- Reviewer or responsible process.
- Review timestamp.
- Evidence examined.
- Permission decisions.
- Outstanding uncertainties.
- Required actions.

Automated checks may identify changes but must not invent
legal conclusions.

## 16. Implementation Requirements

Governance information should be represented in the source catalog
and relevant dataset metadata.

The implementation should support:

- Independent permission fields.
- Evidence URLs.
- Review timestamps.
- Access restrictions.
- License references.
- Retention requirements.
- Redistribution restrictions.
- Unknown and unresolved states.

Validation should detect missing governance information
where it is required.

## 17. Core Principle

The project must distinguish what can technically be accessed
from what is permitted to be collected, stored, processed,
used commercially, and redistributed.

When evidence is insufficient, record the uncertainty.

Do not convert uncertainty into permission.
