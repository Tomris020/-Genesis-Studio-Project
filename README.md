# -Genesis-Studio-Project

Genesis Studio is een multi-agent AI-framework, ontworpen om complexe taken uit te voeren door ze te delegeren aan gespecialiseerde agents. Het wordt gecoördineerd door een centrale orchestrator die verzoeken van gebruikers interpreteert en doorstuurt naar de juiste agent.

## Kerncomponenten

- **Orchestrator (`orchestrator.py`):** De centrale hub die gebruikersverzoeken verwerkt en de communicatie tussen agents en de Master Supervisor regelt.
- **Code Agent (`code_agent.py`):** Een gespecialiseerde agent voor codegerelateerde taken, zoals het genereren, analyseren en refactoren van code. (Let op: Momenteel een simulatie).
- **Sigrok-CLI Agent (`sigrok_cli_agent.py`):** Een agent die een interface vormt met de `sigrok-cli` tool om hardware-apparaten zoals logic analyzers aan te sturen en data te verzamelen.
- **Master Supervisor (`master_supervisor.py`):** De centrale 'toezichthouder' (MSEE) die `error_reports` van de `Orchestrator` ontvangt voor analyse en logging. Zie de sectie Architectuur voor details.

## Architectuur & Foutafhandeling

Het framework is ontworpen met een robuuste, gelaagde aanpak voor foutafhandeling:

1.  **Interne Afhandeling:** Elke agent heeft een eigen interne 'error afdeling'. Wanneer een fout optreedt, probeert de agent deze eerst zelfstandig op te lossen of te verwerken.
2.  **Gestructureerd Rapport:** In plaats van te crashen, creëert de agent een gestructureerd `error_report` als het de fout niet zelf kan oplossen.
3.  **Centrale Regie:** De `Orchestrator` ontvangt dit `error_report` van de agent. Het fungeert als de centrale hub die de status van alle agents bijhoudt.
4.  **Escalatie naar Supervisor:** De `Orchestrator` stuurt het rapport vervolgens door naar de `Master Supervisor` (MSEE) voor diepgaande analyse, logging en eventuele escalatie.

Dit model voorkomt dat het systeem stopt door onverwachte fouten en zorgt voor een duidelijke en traceerbare afhandeling van problemen.


## Aan de slag

Dit project bevindt zich in een vroeg stadium. Het kernframework is aanwezig, maar belangrijke functies zoals directe LLM-integratie zijn nog in ontwikkeling.