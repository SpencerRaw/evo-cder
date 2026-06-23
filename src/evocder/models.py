"""
Data models for evo-CDer — carbon dots research domain.

All domain entities: CD materials, synthesis, characterization, literature.
These are the foundational types that every engine module imports from.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


# ══════════════════════════════════════════
# Enums
# ══════════════════════════════════════════


class SynthesisMethod(str, Enum):
    HYDROTHERMAL = "hydrothermal"
    MICROWAVE = "microwave"
    SOLVOTHERMAL = "solvothermal"
    ELECTROCHEMICAL = "electrochemical"
    PYROLYSIS = "pyrolysis"
    ULTRASONIC = "ultrasonic"
    ARC_DISCHARGE = "arc_discharge"
    LASER_ABLATION = "laser_ablation"
    OTHER = "other"


class PLMechanism(str, Enum):
    SURFACE_STATE = "surface_state"
    CARBON_CORE = "carbon_core"
    MOLECULAR_STATE = "molecular_state"
    CROSSLINK_ENHANCED = "crosslink_enhanced"
    AGGREGATION_INDUCED = "aggregation_induced"
    UNKNOWN = "unknown"


class ApplicationDomain(str, Enum):
    BIOIMAGING = "bioimaging"
    BIOSENSING = "biosensing"
    DRUG_DELIVERY = "drug_delivery"
    PHOTODYNAMIC_THERAPY = "photodynamic_therapy"
    PHOTOTHERMAL_THERAPY = "photothermal_therapy"
    LED = "led"
    ANTICOUNTERFEITING = "anticounterfeiting"
    PHOTOCATALYSIS = "photocatalysis"
    SOLAR_CELL = "solar_cell"
    OTHER = "other"


# ══════════════════════════════════════════
# Core Domain Models
# ══════════════════════════════════════════


class Precursor(BaseModel):
    """A precursor material used in CD synthesis."""

    name: str
    cas_number: Optional[str] = None
    role: str = "carbon_source"  # carbon_source, dopant, passivator, solvent
    mass_ratio: Optional[float] = None  # relative mass ratio in synthesis


class SynthesisProtocol(BaseModel):
    """A complete synthesis protocol for carbon dots."""

    method: SynthesisMethod
    temperature_c: Optional[float] = None  # synthesis temperature (°C)
    duration_min: Optional[int] = None  # synthesis duration (minutes)
    precursors: list[Precursor] = []
    solvent: str = "water"
    atmosphere: str = "air"
    post_treatment: Optional[str] = None  # dialysis, centrifugation, column chromatography...
    yield_percent: Optional[float] = None


class OpticalProperties(BaseModel):
    """Optical properties of a CD material."""

    absorption_peak_nm: Optional[float] = None
    emission_peak_nm: Optional[float] = None
    excitation_peak_nm: Optional[float] = None
    quantum_yield_percent: Optional[float] = None
    fwhm_nm: Optional[float] = None  # full width at half maximum
    fluorescence_lifetime_ns: Optional[float] = None
    photostability: Optional[str] = None  # qualitative description
    two_photon_cross_section_gm: Optional[float] = None
    pl_mechanism: PLMechanism = PLMechanism.UNKNOWN


class StructuralProperties(BaseModel):
    """Structural characterization of a CD material."""

    mean_size_nm: Optional[float] = None
    size_std_nm: Optional[float] = None
    shape: str = "quasi-spherical"
    lattice_spacing_nm: Optional[float] = None
    crystallinity: Optional[str] = None  # amorphous, graphitic, turbostratic
    surface_groups: list[str] = []  # -OH, -COOH, -NH2, ...
    zeta_potential_mv: Optional[float] = None
    xps_c_content: Optional[float] = None  # C atomic %
    xps_o_content: Optional[float] = None  # O atomic %
    xps_n_content: Optional[float] = None  # N atomic %


class BiologicalProperties(BaseModel):
    """Biological properties for biomedical CD applications."""

    cytotoxicity: Optional[str] = None  # qualitative
    ic50_ug_ml: Optional[float] = None
    cell_line: Optional[str] = None
    cellular_uptake: Optional[str] = None
    targeting: Optional[str] = None  # specific organelle or receptor
    in_vivo_model: Optional[str] = None
    biodistribution: Optional[str] = None


class CarbonDot(BaseModel):
    """Complete representation of a carbon dot material from literature."""

    id: str = Field(default_factory=lambda: f"CD_{datetime.now().strftime('%Y%m%d%H%M%S')}")
    name: str  # e.g., "PDA-CDs", "N-CDs from citric acid"
    synthesis: SynthesisProtocol
    optical: OpticalProperties = Field(default_factory=OpticalProperties)
    structural: StructuralProperties = Field(default_factory=StructuralProperties)
    biological: Optional[BiologicalProperties] = None
    applications: list[ApplicationDomain] = []
    source_doi: Optional[str] = None
    source_title: Optional[str] = None
    extracted_at: datetime = Field(default_factory=datetime.now)
    notes: str = ""


class LiteratureEntry(BaseModel):
    """A research paper about carbon dots."""

    doi: str
    title: str
    authors: list[str] = []
    year: Optional[int] = None
    journal: Optional[str] = None
    abstract: Optional[str] = None
    keywords: list[str] = []
    carbon_dots: list[CarbonDot] = []  # CD materials described in this paper
    methods: list[str] = []  # key methods used
    findings: list[str] = []  # key findings
    citations: int = 0
    relevance_score: float = 0.0  # relevance to a given research question


class ResearchHypothesis(BaseModel):
    """A research hypothesis for CD domain."""

    id: str = Field(default_factory=lambda: f"HYP_{datetime.now().strftime('%Y%m%d%H%M%S')}")
    statement: str  # the hypothesis
    rationale: str  # why this is worth testing
    precursors: list[Precursor] = []
    predicted_properties: OpticalProperties = Field(default_factory=OpticalProperties)
    novelty_score: float = 0.0  # 0-1
    feasibility_score: float = 0.0  # 0-1
    supporting_papers: list[str] = []  # DOIs
    conflicting_papers: list[str] = []  # DOIs
    created_at: datetime = Field(default_factory=datetime.now)
    status: str = "proposed"  # proposed, under_review, validated, rejected
