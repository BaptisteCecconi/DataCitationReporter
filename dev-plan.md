## Separating harveting part from graph

Notes:
- include reverse relations, with `prov:wsGeneratedBy` inference Activity.
- harvester returns dict of raw metadata
- formatter prepares common dict structure 
- importer transforms to Graph object

| source        | key                                                   | graph                                 | skg-if |
|---------------|-------------------------------------------------------|---------------------------------------|--------|
| DataCite      | `attributes.doi`                                      | Node id<br/>`dct:identifier`          |        |
|               | "DataCite"                                            | `prov:wasInformedBy`                  |        |
|               | "doi"                                                 | `biblinks:scheme`                     |        |
|               | `attributes.publisher`                                | `dct:publisher`                       |        |
|               | `attributes.titles`                                   | `dct:title`                           |        |
|               | `attributes.types`                                    | `rdf:type`                            |        |
|               | `attributes.creators`                                 | `foaf:Person`<br/>`foaf:Organization` |        |
|               | `attributes.creators.nameIdentifiers.nameidentifier`  | Node id<br/>`dct:identifier`          |        |
|               | "DataCite"                                            | `prov:wasInformedBy`                  |        |
|               | "ordcid"                                              | `biblinks:scheme`                     |        |
|               | `attributes.creators.name`                            | `foaf:name`                           |        |
|               | `attributes.relatedIdentifiers.relatedIdentifier`     | Node id<br/>`dct:identifier`          |        |
|               | `attributes.relatedIdentifiers.relatedIdentifierType` | Select URIRef formatter               |        |
|               | `attributes.relatedIdentifiers.relationType`          | datacite relation                     |        |
|               | "DataCite"                                            | `prov:wasInformedBy`                  |        |
|               | `attributes.citations.id`                             | Node id<br/>`dct:identifier`          |        |
|               | `attributes.parts.id`                                 | Node id<br/>`dct:identifier`          |        |
|               | `attributes.partOf.id`                                | Node id<br/>`dct:identifier`          |        |
|               | "DataCite Commons"                                    | `prov:wasInformedBy`                  |        |
| CrossRef      | `attributes.doi`                                      | Node id<br/>`dct:identifier`          |        |
|               | "CrossRef"                                            | `prov:wasInformedBy`                  |        |
|               | "doi"                                                 | `biblinks:scheme`                     |        |
|               | `publisher`                                           | `dct:publisher`                       |        |
|               | `container-title`                                     | `dct:isPartOf`                        |        |
|               | `title`                                               | `dct:title`                           |        |
|               | `type`                                                | `rdf:type`                            |        |
|               | `author.family`                                       | `foaf:name`                           |        |
|               | `author.given`                                        | `foaf:name`                           |        |
|               | `author.ORCID`                                        | Node id<br/>`dct:identifier`          |        |
|               | "orcid"                                               | `biblinks:scheme`                     |        |
| NASA ADS      | `response.docs.doi`                                   | Node id<br/>`dct:identifier`          |        |
|               | input doi                                             | Node id<br/>`dct:identifier`          |        |
|               | default relation                                      | `dct:references`                      |        |
|               | "NASA ADS"                                            | `prov:wasInformedBy`                  |        |
| BibLinks      | `dataset-ref`                                         | Node id<br/>`dct:identifier`          |        |
|               | `bib-ref`                                             | Node id<br/>`dct:identifier`          |        |
|               | `relationship`                                        | `vorel:`+value                        |        |
|               | `bib-format`                                          | `biblinks:scheme`                     |        |
|               | "PADC" (example)                                      | `dct:publisher`                       |        |
|               | "{`dct:publisher`} (biblinks)"                        | `prov:wasInformedBy`                  |        |
| OpenCitations | `citing`                                              | Node id<br/>`dct:identifier`          |        |
|               | input doi                                             | Node id<br/>`dct:identifier`          |        |
|               | "doi"                                                 | `biblinks:scheme`                     |        |
|               | default relation                                      | `dct:references`                      |        |
|               | "OpenCitations"                                       | `prov:wasInformedBy`                  |        |
| ScholExplorer | `result.source.ID`                                    | Node id                               |        |
|               | `result.source.IDScheme`                              | `biblinks:scheme`                     |        |
|               | `result.source.IDURL`                                 | `dct:identifier`                      |        |
|               | `result.target.ID`                                    | Node id                               |        |
|               | `result.target.IDScheme`                              | `biblinks:scheme`                     |        |
|               | `result.target.IDURL`                                 | `dct:identifier`                      |        |
|               | `result.relType.Name`                                 |                                       |        |
|               | `result.relType.SubType`                              | datacite relation                     |        |
|               | `result.relType.SubTypeSchema`                        |                                       |        |
|               | "Openaire Scholexplorer v3"                           | `prov:wasInformedBy`                  |        |
| OpenaireGraph | `result.source.identifiers.id`                        | Node id                               |        |
|               | `result.source.identifiers.idScheme`                  | `biblinks:scheme`                     |        |
|               | `result.source.identifiers.idurl`                     | `dct:identifier`                      |        |
|               | `result.target.identifiers.id`                        | Node id                               |        |
|               | `result.target.identifiers.idScheme`                  | `biblinks:scheme`                     |        |
|               | `result.target.identifiers.idUrl`                     | `dct:identifier`                      |        |
|               | `result.relType.name`                                 |                                       |        |
|               | `result.relType.type`                                 | datacite relation                     |        |
|               | `result.relType.typeSchema`                           |                                       |        |
|               | "Openaire Graph v3"                                   | `prov:wasInformedBy`                  |        |
