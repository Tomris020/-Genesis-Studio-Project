# Project Standby / TODO

Dit bestand houdt problemen en beslissingen bij die zijn uitgesteld voor latere beoordeling.

---

### Opgeloste punten

-   **Gitignore voor `__pycache__`:** Opgelost op 2025-09-01. Een `.gitignore`-bestand is toegevoegd en `__pycache__`-mappen worden nu genegeerd.
-   **Gecommit `.pyc`-bestand:** Opgelost op 2025-09-01. Het per ongeluk gecommitte `.pyc`-bestand is uit de Git-geschiedenis verwijderd.

---

### Nieuwe taken

### 1. Implementeer echte LLM-integratie in CodeAgent

-   **Wat:** Vervang de gesimuleerde LLM-aanroepen in `code_agent.py` door daadwerkelijke API-aanroepen naar een externe Large Language Model (LLM) zoals DeepSeek Coder.
-   **Waar:** `code_agent.py`, met name de `_call_llm_api` methode.
-   **Waarom:** Om de kernfunctionaliteit van de CodeAgent te realiseren en van simulatie naar echte functionaliteit te gaan.
-   **Status:** Gerefactored en voorbereid voor integratie.

### 2. Verbeter intentieherkenning Orchestrator

-   **Wat:** Vervang de eenvoudige keyword-matching in `orchestrator.py` door een geavanceerder Natural Language Processing (NLP) model of techniek voor intentieherkenning.
-   **Waar:** `orchestrator.py`, met name de `process_user_request` methode.
-   **Waarom:** Om de Orchestrator robuuster en intelligenter te maken in het begrijpen van complexe gebruikersverzoeken.

### 3. Verfijn Master Supervisor analyse

-   **Wat:** Verbeter de regelgebaseerde foutanalyse in `master_supervisor.py` met meer geavanceerde logica of machine learning-modellen.
-   **Waar:** `master_supervisor.py`, met name de `_analyze_error` methode.
-   **Waarom:** Om de foutafhandeling van het systeem intelligenter en proactiever te maken.