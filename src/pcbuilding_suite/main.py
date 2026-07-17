"""Main GUI — CustomTkinter launcher with sidebar navigation."""

from __future__ import annotations

import customtkinter as ctk

from pcbuilding_suite.registry import discover_modules, ModuleInfo


class SuiteApp(ctk.CTk):
    """Main application window for PC Building Suite."""

    APP_NAME = "PC Building Suite ++ Pro Plus"
    WIDTH = 1200
    HEIGHT = 750

    def __init__(self):
        super().__init__()
        self.title(self.APP_NAME)
        self.geometry(f"{self.WIDTH}x{self.HEIGHT}")
        self.minsize(900, 600)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self._modules = discover_modules()
        self._current_frame: ctk.CTkFrame | None = None

        self._build_sidebar()
        self._build_content_area()
        self._show_dashboard()

    def _build_sidebar(self):
        self._sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self._sidebar.pack(side="left", fill="y")

        title = ctk.CTkLabel(
            self._sidebar,
            text="PC Building\nSuite",
            font=ctk.CTkFont(size=18, weight="bold"),
        )
        title.pack(pady=(20, 10), padx=10)

        sep = ctk.CTkFrame(self._sidebar, height=2, fg_color="gray40")
        sep.pack(fill="x", padx=10, pady=(0, 10))

        # Dashboard button
        self._btn_dashboard = ctk.CTkButton(
            self._sidebar,
            text="🏠 Dashboard",
            anchor="w",
            height=36,
            fg_color="transparent",
            text_color=("gray10", "gray90"),
            hover_color=("gray70", "gray30"),
            command=self._show_dashboard,
        )
        self._btn_dashboard.pack(fill="x", padx=10, pady=2)

        # Module buttons
        self._module_buttons: dict[str, ctk.CTkButton] = {}
        for mod in self._modules:
            status = "✅" if mod.available else "❌"
            btn = ctk.CTkButton(
                self._sidebar,
                text=f"{mod.icon} {mod.name} {status}",
                anchor="w",
                height=36,
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray70", "gray30"),
                command=lambda m=mod: self._show_module(m),
            )
            btn.pack(fill="x", padx=10, pady=2)
            self._module_buttons[mod.name] = btn

        # Version label
        ctk.CTkLabel(
            self._sidebar,
            text="v0.1.0 — YacaloX Studios",
            font=ctk.CTkFont(size=10),
            text_color="gray50",
        ).pack(side="bottom", pady=10)

    def _build_content_area(self):
        self._content = ctk.CTkFrame(self, corner_radius=0, fg_color=("gray95", "gray10"))
        self._content.pack(side="right", fill="both", expand=True)

    def _clear_content(self):
        if self._current_frame:
            self._current_frame.destroy()

    def _show_dashboard(self):
        self._clear_content()
        frame = ctk.CTkFrame(self._content, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=30, pady=30)

        ctk.CTkLabel(
            frame,
            text="PC Building Suite ++ Pro Plus",
            font=ctk.CTkFont(size=28, weight="bold"),
        ).pack(pady=(0, 5))

        ctk.CTkLabel(
            frame,
            text="Modular PC building ecosystem — 8 independent packages",
            font=ctk.CTkFont(size=14),
            text_color="gray60",
        ).pack(pady=(0, 30))

        # Module cards
        cards_frame = ctk.CTkFrame(frame, fg_color="transparent")
        cards_frame.pack(fill="x")

        for i, mod in enumerate(self._modules):
            row, col = divmod(i, 4)
            card = ctk.CTkFrame(cards_frame, height=120)
            card.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
            cards_frame.grid_columnconfigure(col, weight=1)

            status_color = "green" if mod.available else "red"
            ctk.CTkLabel(
                card,
                text=f"{mod.icon} {mod.name}",
                font=ctk.CTkFont(size=16, weight="bold"),
            ).pack(pady=(12, 4))

            ctk.CTkLabel(
                card,
                text=mod.description,
                font=ctk.CTkFont(size=11),
                text_color="gray60",
                wraplength=180,
            ).pack(padx=10)

            ctk.CTkLabel(
                card,
                text=f"{'Available' if mod.available else 'Missing'} {mod.version}",
                font=ctk.CTkFont(size=10),
                text_color=status_color,
            ).pack(side="bottom", pady=(0, 8))

        self._current_frame = frame

    def _show_module(self, mod: ModuleInfo):
        self._clear_content()
        frame = ctk.CTkFrame(self._content, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=30, pady=30)

        ctk.CTkLabel(
            frame,
            text=f"{mod.icon} {mod.name}",
            font=ctk.CTkFont(size=24, weight="bold"),
        ).pack(pady=(0, 5))

        ctk.CTkLabel(
            frame,
            text=mod.description,
            font=ctk.CTkFont(size=13),
            text_color="gray60",
        ).pack(pady=(0, 20))

        if mod.available:
            ctk.CTkLabel(
                frame,
                text=f"Version {mod.version} — Installed",
                font=ctk.CTkFont(size=12),
                text_color="green",
            ).pack(pady=(0, 20))

            # Module-specific content
            if mod.name == "Builder":
                self._show_builder_content(frame)
            elif mod.name == "Library":
                self._show_library_content(frame)
            elif mod.name == "Benchmark":
                self._show_benchmark_content(frame)
            elif mod.name == "Analytics":
                self._show_analytics_content(frame)
            elif mod.name == "Compatibility":
                self._show_compatibility_content(frame)
            elif mod.name == "Database":
                self._show_database_content(frame)
        else:
            ctk.CTkLabel(
                frame,
                text="This module is not installed.\nInstall it with:\n\n"
                     f"pip install {mod.package}",
                font=ctk.CTkFont(size=13),
                text_color="red",
            ).pack(pady=20)

        self._current_frame = frame

    def _show_builder_content(self, parent):
        try:
            from pcbuilding_builder.budget import BudgetProfile, list_profiles
            from pcbuilding_builder.generator import BuildGenerator

            ctk.CTkLabel(parent, text="Generate a build:", font=ctk.CTkFont(size=13)).pack(anchor="w")

            budget_entry = ctk.CTkEntry(parent, placeholder_text="Budget (COP)", width=300)
            budget_entry.pack(anchor="w", pady=5)
            budget_entry.insert(0, "5000000")

            profile_var = ctk.StringVar(value="balanced")
            profiles = list_profiles()
            profile_menu = ctk.CTkOptionMenu(
                parent, variable=profile_var,
                values=[p.value for p in profiles],
                width=300,
            )
            profile_menu.pack(anchor="w", pady=5)

            result_label = ctk.CTkLabel(parent, text="", font=ctk.CTkFont(size=12))

            def on_generate():
                try:
                    budget = float(budget_entry.get())
                    profile = BudgetProfile(profile_var.get())
                    gen = BuildGenerator()
                    build = gen.generate(budget, profile)
                    lines = [f"{c.name} — {c.price_display}" for c in build.components]
                    total = sum(c.price or 0 for c in build.components)
                    result_label.configure(text="\n".join(lines) + f"\n\nTotal: {total:,.0f} COP")
                except Exception as e:
                    result_label.configure(text=f"Error: {e}")

            ctk.CTkButton(parent, text="Generate Build", command=on_generate, width=300).pack(anchor="w", pady=10)
            result_label.pack(anchor="w", pady=5)

        except ImportError:
            ctk.CTkLabel(parent, text="Builder module not fully installed", text_color="red")

    def _show_library_content(self, parent):
        try:
            from pcbuilding_library.store import BuildStore
            from pcbuilding_library.share import ShareCode

            store = BuildStore()
            builds = store.list_builds()

            ctk.CTkLabel(parent, text=f"Saved builds: {len(builds)}", font=ctk.CTkFont(size=13)).pack(anchor="w")

            if builds:
                for b in builds[:10]:
                    fav = "⭐" if b["favorite"] else "  "
                    ctk.CTkLabel(
                        parent,
                        text=f"{fav} #{b['id']} — {b['name']}",
                        font=ctk.CTkFont(size=12),
                    ).pack(anchor="w")
            else:
                ctk.CTkLabel(parent, text="No builds saved yet.", text_color="gray60").pack(anchor="w", pady=5)

            store.close()
        except ImportError:
            ctk.CTkLabel(parent, text="Library module not fully installed", text_color="red")

    def _show_benchmark_content(self, parent):
        ctk.CTkLabel(
            parent,
            text="Benchmark estimation for builds.\nUse the Builder to generate and benchmark builds.",
            font=ctk.CTkFont(size=12), text_color="gray60",
        ).pack(anchor="w", pady=10)

    def _show_analytics_content(self, parent):
        ctk.CTkLabel(
            parent,
            text="Spending analytics and charts.\nAnalyze your component spending patterns.",
            font=ctk.CTkFont(size=12), text_color="gray60",
        ).pack(anchor="w", pady=10)

    def _show_compatibility_content(self, parent):
        ctk.CTkLabel(
            parent,
            text="Compatibility rule engine.\nCheck if components work together.",
            font=ctk.CTkFont(size=12), text_color="gray60",
        ).pack(anchor="w", pady=10)

    def _show_database_content(self, parent):
        try:
            from pcbuilding_database.catalog import CatalogManager

            cat = CatalogManager()
            ctk.CTkLabel(
                parent,
                text=f"Catalog: {cat.count} components across {len(cat.categories)} categories",
                font=ctk.CTkFont(size=13),
            ).pack(anchor="w", pady=5)

            for c in cat.categories:
                count = len(cat.get_all(c))
                ctk.CTkLabel(parent, text=f"  • {c.value}: {count}", font=ctk.CTkFont(size=12)).pack(anchor="w")
        except ImportError:
            ctk.CTkLabel(parent, text="Database module not fully installed", text_color="red")


def main():
    app = SuiteApp()
    app.mainloop()


if __name__ == "__main__":
    main()
