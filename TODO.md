# Project Standby / TODO

Dit bestand houdt problemen en beslissingen bij die zijn uitgesteld voor latere beoordeling.

---

### 1. Gitignore voor `__pycache__`

-   **Wat:** Het project mist een `.gitignore`-bestand om `__pycache__`-mappen te negeren.
-   **Waar:** Niet-gecommitte `__pycache__`-mappen in de project-root en de `tests/`-map.
-   **Wanneer:** Genoteerd op 2025-09-01 na de eerste commits en test-runs.
-   **Waarom:** Beslissing uitgesteld om eerst te focussen op andere ontwikkelstappen. Moet worden geïmplementeerd om de repository schoon te houden.

---

### 2. Gecommit `.pyc`-bestand

-   **Wat:** Een gecompileerd Python-bestand (`.pyc`) is per ongeluk meegecommit.
-   **Waar:** `tests/__pycache__/test_code_agent.cpython-312.pyc` in commit `e6ccfdb`.
-   **Wanneer:** Genoteerd op 2025-09-01 na het committen van het eerste testbestand.
-   **Waarom:** Beslissing uitgesteld. Om dit op te lossen moet het bestand uit de Git-geschiedenis worden verwijderd en moet een `.gitignore` worden toegevoegd.
