# -*- coding: utf-8 -*-
"""Module for defining generic OpenAire API Results."""

from typing import Callable


class OpenAireAPIResult:
    """OpenAire generic API result class"""

    api_version: int
    api_name: str = "Template OpenAire API"
    results_loader: Callable
    relation_loader: Callable

    def __init__(self, raw_data: dict):
        self.data = raw_data
        print(f"Found {self.relation_count} relations.")
        self.relations = [self.relation_loader(item) for item in self.results]

    @property
    def data(self):
        """Processed API response"""
        return self._data

    @data.setter
    def data(self, raw_data):
        self._data = self.results_loader(**raw_data)

    @property
    def prov_entity_name(self):
        """Source entity name for provenance metadata."""
        return f"{self.api_name} v{self.api_version}"

    @property
    def results(self):
        """Generic method to get the list of relations."""
        return {}

    @property
    def relation_count(self):
        """Generic method to get the relation count."""
        return 0
