# -*- coding: utf-8 -*-
"""Module for handling DataCite EventData V3 API."""

from pydantic import BaseModel, ConfigDict, Field
from rdflib import URIRef

from .datacite_api import DataCiteAPIResult
from ..mappings import datacite_relation


class Attributes(BaseModel):
    """Attributes class"""

    model_config = ConfigDict(populate_by_name=True)
    subj_id: str = Field(alias="subj-id")
    obj_id: str = Field(alias="obj-id")
    source_id: str = Field(alias="source-id")
    relation_type_id: str = Field(alias="relation-type-id")
    total: int
    message_action: str = Field(alias="message-action")
    source_token: str = Field(alias="source-token")
    license: str
    occurred_at: str = Field(alias="occurred-at")
    timestamp: str


class RelationShipData(BaseModel):
    """RelationShip Data class"""

    id: str
    type: str


class RelationShipNode(BaseModel):
    """RelationShip Node class"""

    data: RelationShipData


class Relationships(BaseModel):
    """RelationShips class"""

    subj: RelationShipNode
    obj: RelationShipNode


class Data(BaseModel):
    """Data class"""

    id: str
    type: str
    attributes: Attributes
    relationships: Relationships


class MetadataObjectCore(BaseModel):
    """Metadata Object Core class"""

    id: str
    title: str


class MetadataObjectCoreCount(MetadataObjectCore):
    """Metadata Object with Count attribute class"""

    count: int


class MetadataObjectCoreSum(MetadataObjectCore):
    """Metadata Object with Sum attribute class"""

    sum: int


class RelationType(MetadataObjectCoreCount):
    """Metadata Object for Relation class"""

    model_config = ConfigDict(populate_by_name=True)
    year_months: list[MetadataObjectCoreSum] = Field(alias="year-months")


class Registrant(MetadataObjectCoreCount):
    """Metadata Object for Registrant class"""

    model_config = ConfigDict(populate_by_name=True)
    years: list[MetadataObjectCoreSum]


class Metadata(BaseModel):
    """Metadata class"""

    model_config = ConfigDict(populate_by_name=True)

    total: int
    total_pages: int = Field(alias="total-pages")
    page: int
    sources: list[MetadataObjectCoreCount]
    occurred: list[MetadataObjectCoreCount]
    prefixes: list[MetadataObjectCoreCount]
    citation_types: list[RelationType] = Field(alias="citation-types")
    relation_types: list[RelationType] = Field(alias="relation-types")
    registrants: list[Registrant]


class Links(BaseModel):
    """Links class"""

    self: str


class EventData(BaseModel):
    """EventData class"""

    data: list[Data]
    meta: Metadata
    links: Links


class Relation:
    """Relation class"""

    def __init__(self, data):
        self.target = data.attributes.obj_id
        self.source = data.attributes.subj_id
        self.relation = data.attributes.relation_type_id

    @property
    def target(self):
        """target"""
        return self._target

    @target.setter
    def target(self, value):
        self._target = URIRef(value)

    @property
    def source(self):
        """source"""
        return self._source

    @source.setter
    def source(self, value):
        self._source = URIRef(value)

    @property
    def relation(self):
        """relation"""
        return self._relation

    @relation.setter
    def relation(self, value):
        self._relation = datacite_relation(value)


class DataCiteEventsResultV3(DataCiteAPIResult):
    """DataCiteEventsResultV3 class"""

    api_version = 3
    api_name = "DataCite Events"
    results_loader = EventData
    relation_loader = Relation

    def __init__(self, raw_data: dict):
        DataCiteAPIResult.__init__(self, raw_data)

    @property
    def results(self):
        return self.data.data

    @property
    def relation_count(self):
        return self.data.meta.total
