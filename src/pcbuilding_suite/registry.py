"""Module registry — discovers and loads available submodules."""

from __future__ import annotations

import importlib
from dataclasses import dataclass, field
from typing import Optional, Callable


@dataclass
class ModuleInfo:
    """Metadata about a discovered submodule."""

    name: str
    package: str
    description: str
    version: str = ""
    available: bool = False
    icon: str = ""
    _loader: Optional[Callable] = field(default=None, repr=False)

    def load(self):
        """Lazy-load the module's GUI entry point."""
        if self._loader:
            return self._loader()
        return None


def discover_modules() -> list[ModuleInfo]:
    """Discover all available PC Building submodules."""
    modules = [
        ModuleInfo(
            name="Analytics",
            package="pcbuilding_analytics",
            description="Spending analytics and charts",
            icon="📈",
        ),
        ModuleInfo(
            name="Database",
            package="pcbuilding_database",
            description="Component catalog and benchmark data",
            icon="🗄️",
        ),
        ModuleInfo(
            name="Compatibility",
            package="pcbuilding_compatibility",
            description="Compatibility rule engine",
            icon="🔗",
        ),
        ModuleInfo(
            name="Benchmark",
            package="pcbuilding_benchmark",
            description="Performance estimation and bottleneck detection",
            icon="⚡",
        ),
        ModuleInfo(
            name="Builder",
            package="pcbuilding_builder",
            description="Automated build generator with budget allocation",
            icon="🔧",
        ),
        ModuleInfo(
            name="Library",
            package="pcbuilding_library",
            description="Build library with SQLite persistence and share codes",
            icon="📚",
        ),
    ]

    for mod in modules:
        try:
            importlib.import_module(mod.package)
            mod.available = True
            try:
                mod.version = importlib.import_module(mod.package).__version__
            except AttributeError:
                mod.version = "?"
        except ImportError:
            mod.available = False

    return modules


def get_available_modules() -> list[ModuleInfo]:
    return [m for m in discover_modules() if m.available]


def get_missing_modules() -> list[ModuleInfo]:
    return [m for m in discover_modules() if not m.available]
