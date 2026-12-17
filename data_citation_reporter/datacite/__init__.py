# -*- coding: utf-8 -*-
"""Module for handling DataCite interfaces."""

from urllib.parse import quote as url_quote

from rdflib import URIRef, Literal
from rdflib.namespace import PROV

from ..connect import get
from ..static import DATACITE_EVENTS_URL
from ..rdf import Graph
from .datacite_events_v3 import DataCiteEventsResultV3

api_config = {
    "DataCite Events": {
        "function_stem": "query_datacite_events_v",
        "versions": [3],
        "loaders": {3: DataCiteEventsResultV3},
    }
}


def query_datacite_api_v3(pid: URIRef, api_name: str, api_url: str, use_cache: bool):
    """Generic DataCite API query interface.

    :param pid: Persistent identifier
    :param api_url: Openaire DataCite API URL (defaults to DATACITE_EVENTS_URL)
    :param use_cache: Use cached data
    :return: citation data as a Graph object
    """
    g = Graph()

    doi = str(pid)
    if not doi.startswith("https://doi.org/"):
        raise ValueError("PID must be a full URL")

    for pid_role in ["obj-id", "subj-id"]:
        access_url = f"{api_url}?{pid_role}={url_quote(doi, safe='')}"

        data = get(access_url, use_cache=use_cache)
        if data is None:
            continue

        print(f"{pid_role}={doi}")
        data = api_config[api_name]["loaders"][3](data)

        for item in data.relations:
            print(item.source, item.relation, item.target)

            g.add_with_prov(
                (item.source, item.relation, item.target),
                prov={PROV.wasInformedBy: Literal(data.prov_entity_name)},
            )
    return g


# https://api.datacite.org/events?subj-id=https%3A%2F%2Fdoi.org%2F10.25935%2Fwxv0-vr90
def query_datacite_events_v3(pid, api_url=DATACITE_EVENTS_URL, use_cache: bool = True):
    """Get citation data from DataCite Events V3 API.

    The query is done twice, to get relations where the PID is listed as a source or as a target.

    :param pid: Persistent identifier
    :param api_url: DataCite Events API URL (defaults to DATACITE_EVENTS_URL)
    :param use_cache: Use cached data
    :return: citation data as a Graph object
    """
    return query_datacite_api_v3(pid, "DataCite Events", api_url, use_cache)
