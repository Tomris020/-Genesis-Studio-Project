# -Genesis-Studio-Project

Genesis Studio is een multi-agent AI-framework, ontworpen om complexe taken uit te voeren door ze te delegeren aan gespecialiseerde agents. Het wordt gecoördineerd door een centrale orchestrator die verzoeken van gebruikers interpreteert en doorstuurt naar de juiste agent.

## Kerncomponenten

- **Orchestrator (`orchestrator.py`):** De centrale hub die gebruikersverzoeken verwerkt en commando's doorstuurt naar de juiste agents.
- **Code Agent (`code_agent.py`):** Een gespecialiseerde agent voor codegerelateerde taken, zoals het genereren, analyseren en refactoren van code. (Let op: Momenteel een simulatie).
- **Sigrok-CLI Agent (`sigrok_cli_agent.py`):** Een agent die een interface vormt met de `sigrok-cli` tool om hardware-apparaten zoals logic analyzers aan te sturen en data te verzamelen.
- **Master Supervisor (`master_supervisor.py`):** De 'ultimite Error(s) Eliminator en Fixer'. Een toezichthoudende agent die fouten van andere agents logt en analyseert om oplossingen voor te stellen of problemen te escaleren.

## Aan de slag

Dit project bevindt zich in een vroeg stadium. Het kernframework is aanwezig, maar belangrijke functies zoals directe LLM-integratie zijn nog in ontwikkeling.
