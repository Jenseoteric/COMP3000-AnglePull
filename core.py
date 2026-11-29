from dataclasses import dataclass


@dataclass(frozen=True)
class Slice:
    language: str
    period: str
    source: str
    origin: str = "native"
    
    

@dataclass(frozen=True)
class Comparison:
    a: Slice
    b: Slice
    concepts: str     
    measure: str      