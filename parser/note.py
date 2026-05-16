# This is the data class for all the 
# characteristics of a Vault and its metatdata.

from dataclasses import dataclass

@dataclass
class Note:
    path: str   
    title: str
    content: str
    tags: list
    links: list
    headings: list
    metadata: dict