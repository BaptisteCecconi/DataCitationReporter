"""ObsParis SKG script"""

from data_citation_reporter import Report
from data_citation_reporter.static import DOI_PREFIX_PADC


def obsparis_doi_report(doi_prefix=DOI_PREFIX_PADC):
    """Initialize with all DOIs registered for ObsParis and PADC."""

    report = Report.for_prefix(doi_prefix)
    return report
