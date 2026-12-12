# AI-assisted construction schedule compliance checking

Supporting data for the systematic literature review by Athish Ramdas, Eric M. Wetzel and Salman Azhar.

## Contents
- `search_strategy.md`, `search_counts.csv`: recorded searches and reconciliation.
- `screening_criteria.md`, `exclusion_criteria.csv`: eligibility rules.
- `screening_results.csv`: 67 shortlisted records, original working decisions and reconciled final dispositions.
- `extraction_data.csv`: static export of the 35 included papers from the original Paper Review Form, including evidence notes.
- `study_coding.csv`: final Appendix B coding and appraisal; authoritative for descriptive analysis. An asterisk identifies core studies.
- `codebook.csv`: original extraction codebook; working extraction labels are not necessarily identical to final manuscript codes.
- `not_retrieved.csv`: seven unavailable reports.
- `reported_distribution.csv`, `reported_appraisal.csv`: manuscript Tables 2 and 3 for comparison.
- `analysis.py`: reconstructed analysis script, not the original analysis code.

## Reproduce descriptive counts
Run `python analysis.py` using Python 3 (standard library only).

## Data provenance and limitations
The final manuscript in Figures.zip is the source for final study coding and reconciliation. The supplied Literature_Review_Form workbook is the source for working extraction and screening records. Broken spreadsheet references are omitted as blank cells; missing DOI values were not invented. The Evidence Bank was not exported because its formulas were broken; the underlying evidence field is preserved in extraction_data.csv. The original working workbook is not distributed. Screening records for the 497 title/abstract exclusions and original database exports were not supplied. Qualitative synthesis and screening judgments cannot be independently reproduced from counts alone. The extraction notes were AI-assisted as described in the manuscript and have not been independently revalidated for this export.

The final screening disposition supersedes working labels for P030, P045, P061 and P067.

## Citation and reuse
Cite the associated article and the archived dataset DOI once available. No license has been assigned pending author approval. No third-party full-text articles are included.
