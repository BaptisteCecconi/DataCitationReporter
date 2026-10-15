# -*- coding: utf-8 -*-
"""Module for handling OpenAire interfaces."""

from rdflib import Literal
from rdflib.namespace import PROV

from ..connect import get
from ..static import (
    SCHOLEXPLORER_V1_URL,
    SCHOLEXPLORER_V2_URL,
    SCHOLEXPLORER_V3_URL,
    OPENAIREGRAPH_V1_URL,
    OPENAIREGRAPH_V2_URL,
    OPENAIREGRAPH_V3_URL,
    OPENAIREGRAPH_V4_URL,
)
from ..rdf import Graph
from .scholexplorer_v3 import ScholexplorerResultV3
from .openaire_graph_v3 import OpenAireGraphLinksResultV3

# Current Default OpenAire API versions :
# - Scholexplorer v3
# - Openaire Graph v3

api_config = {
    "OpenAire Scholexplorer": {
        "function_stem": "query_scholexplorer_v",
        "versions": [1, 2, 3],
        "loaders": {3: ScholexplorerResultV3},
    },
    "OpenAire Graph Links": {
        "function_stem": "query_openaire_graph_v",
        "versions": [1, 2, 3, 4],
        "loaders": {3: OpenAireGraphLinksResultV3},
    },
}


def query_openaire_api_v3(pid, api_name, api_url, use_cache):
    """Generic OpenAire V3 API query interface.

    :param pid: Persistent identifier
    :param api_url: Openaire Scholexplorer API URL (defaults to SCHOLEXPLORER_V1_URL)
    :param use_cache: Use cached data
    :return: citation data as a Graph object
    """
    g = Graph()

    doi = str(pid).replace("https://doi.org/", "")

    for pid_role in ["targetPid", "sourcePid"]:
        access_url = f"{api_url}?{pid_role}={doi.replace('/', '%2F')}&page=0&size=100"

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


def query_scholexplorer_v1(pid, api_url=SCHOLEXPLORER_V1_URL, use_cache: bool = True):
    """OpenAire Scholexplorer API v1: Not implemented"""
    raise NotImplementedError


def query_scholexplorer_v2(pid, api_url=SCHOLEXPLORER_V2_URL, use_cache: bool = True):
    """OpenAire Scholexplorer API v2: Not implemented"""
    raise NotImplementedError


# https://api.scholexplorer.openaire.eu/v3/Links?targetPid=10.25935%2Fwxv0-vr90&page=0&size=100
def query_scholexplorer_v3(pid, api_url=SCHOLEXPLORER_V3_URL, use_cache: bool = True):
    """Get citation data from OpenAire Scholexplorer V3 API.

    The query is done twice, to get relations where the PID is listed as a source or as a target.

    :param pid: Persistent identifier
    :param api_url: Openaire Scholexplorer API URL (defaults to SCHOLEXPLORER_V1_URL)
    :param use_cache: Use cached data
    :return: citation data as a Graph object
    """
    return query_openaire_api_v3(pid, "OpenAire Scholexplorer", api_url, use_cache)


def query_openaire_graph_v1(pid, api_url=OPENAIREGRAPH_V1_URL, use_cache: bool = True):
    """OpenAire Graph v1: Not implemented"""
    raise NotImplementedError


def query_openaire_graph_v2(pid, api_url=OPENAIREGRAPH_V2_URL, use_cache: bool = True):
    """OpenAire Graph v2: Not implemented"""
    raise NotImplementedError


# https://api.openaire.eu/graph/v3/researchProducts/links?targetPid=10.25935%2Fnhb2-wy29&page=0&pageSize=100
def query_openaire_graph_v3(pid, api_url=OPENAIREGRAPH_V3_URL, use_cache: bool = True):
    """Get citation data from OpenAire Graph Links API.

    The query is done twice, to get relations where the PID is listed as a source or as a target.

    :param pid: Persistent identifier
    :param api_url: OpenAire Graph API URL (defaults to OPENAIREGRAPH_V1_URL)
    :param use_cache: Use cached data
    :return: citation data as a Graph object
    """
    return query_openaire_api_v3(pid, "OpenAire Graph Links", api_url, use_cache)


#    data = data["results"]
#    print(f"{doi}: {len(data)}")
#    if len(data) > 0:
#        # citation_set = set()
#        for item in data:
#            source_pid = None
#            for identifier in item["source"]["identifiers"]:
#                if identifier["idScheme"] == "doi":
#                    source_pid = URIRefDoi(identifier["idUrl"])
#                    break
#            if source_pid is not None:
#                relation = OPENAIRE_RELATIONS[item["relType"]["typeSchema"]][item["relType"]["name"]]
#                provenance = item["provenance"]#
#
#                provenance = "OpenAIRE Graph (via " + ", ".join(provenance) + ")"
#
#                # citation_set.add((source_pid, relation, provenance))
#                print(f"{source_pid} {relation} {doi} ({provenance})")
#
#                g.add_with_prov(
#                    (source_pid, relation, pid),
#                    prov={PROV.wasInformedBy: Literal(provenance)},
#                )
#
#                g.add((source_pid, BIBLINK.scheme, Literal("doi")))
#
#    return g


def query_openaire_graph_v4(pid, api_url=OPENAIREGRAPH_V4_URL, use_cache: bool = True):
    """OpenAire Graph v4: Not implemented"""
    raise NotImplementedError


def query_openaire_api(pid, api_name: str, api_version: int, use_cache: bool = True):
    """Get citation data from an OpenAire API.

    :param pid: Persistent identifier
    :param api_name: name of the API (two values allowed: `OpenAire Scholexplorer` and `OpenAire Graph Links`)
    :param api_version: version of the Scholexplorer API (should be 1, 2 or 3, default is 3)
    :param use_cache: Use cached data
    :return: citation data as a Graph object
    """

    doi = str(pid).replace("https://doi.org/", "")
    if api_name not in (api_names := list(api_config)):
        raise ValueError(f"Unknown API name. Must be {' or '.join(f'`{item}`' for item in api_names)}")
    if api_version not in (versions := api_config[api_name]["versions"]):
        raise ValueError(f"API Version must be in {str(versions)}")

    api_function_name = api_config[api_name]["function_stem"] + str(api_version)
    return globals()[api_function_name](doi, use_cache=use_cache)


def get_openaire_graph(doi, use_cache: bool = True):
    """Get OpenAire Graph Links API results.

    Currently using OpenAire Graph Links v3."""
    return query_openaire_api(doi, "OpenAire Graph Links", 3, use_cache=use_cache)


def get_scholexplorer(doi, use_cache: bool = True):
    """Get OpenAire Scholexplorer API results.

    Currently using OpenAire Scholexplorer v3."""
    return query_openaire_api(doi, "OpenAire Scholexplorer", 3, use_cache=use_cache)
