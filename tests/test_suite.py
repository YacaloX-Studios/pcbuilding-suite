"""Tests for suite module registry."""

import pytest

from pcbuilding_suite.registry import discover_modules, get_available_modules, get_missing_modules, ModuleInfo


class TestRegistry:
    def test_discover_modules(self):
        modules = discover_modules()
        assert len(modules) == 6
        names = [m.name for m in modules]
        assert "Analytics" in names
        assert "Builder" in names
        assert "Library" in names
        assert "Benchmark" in names
        assert "Compatibility" in names
        assert "Database" in names

    def test_core_always_available(self):
        modules = discover_modules()
        # core is always installed as it's a dependency of all
        available = [m.name for m in modules if m.available]
        assert len(available) > 0

    def test_module_info_fields(self):
        modules = discover_modules()
        for mod in modules:
            assert isinstance(mod, ModuleInfo)
            assert mod.name
            assert mod.package
            assert mod.description
            assert mod.icon

    def test_get_available_modules(self):
        available = get_available_modules()
        assert len(available) > 0
        for mod in available:
            assert mod.available

    def test_get_missing_modules(self):
        missing = get_missing_modules()
        # Some modules may or may not be installed
        assert isinstance(missing, list)
