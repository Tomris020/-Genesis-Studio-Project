# Gemini CLI Overzicht

Dit document biedt een overzicht van de Gemini Command Line Interface (CLI), inclusief ondersteunde editors, basisinteractie, commando's en sneltoetsen.

## 1. Editors en Sandbox Modus

De Gemini CLI ondersteunt de volgende externe editors:

*   **Cursor** (Niet geïnstalleerd)
*   **Emacs** (Niet geïnstalleerd)
*   **Neovim** (Niet geïnstalleerd)
*   **Vim** (Niet geïnstalleerd)
*   **VS Code** (Niet geïnstalleerd)
*   **VSCodium** (Niet geïnstalleerd)
*   **Windsurf** (Niet geïnstalleerd)
*   **Zed** (Niet geïnstalleerd)

**Belangrijke opmerking over Sandbox Modus:**
Sommige editors kunnen niet worden gebruikt in de sandbox-modus. Een sandbox is een beveiligingsmechanisme dat programma's isoleert van de rest van uw systeem. Dit kan leiden tot beperkingen in bestandssysteemtoegang, netwerktoegang en systeemrechten, wat de functionaliteit van bepaalde editors kan beïnvloeden.

*Uw voorkeurseditor is momenteel ingesteld op: Geen.*

## 2. Basisinteractie

*   **Context toevoegen:** Gebruik `@` om specifieke bestanden of mappen als context toe te voegen.
    *   Voorbeeld: `@src/myFile.ts` om een specifiek bestand te targeten.
*   **Shell-modus:** Voer shell-commando's uit via `!` of gebruik natuurlijke taal.
    *   Voorbeeld: `!npm run start`
    *   Voorbeeld: `start server`

## 3. Commando's

Hier is een selectie van de beschikbare commando's in de Gemini CLI:

*   `/about` - Toon versie-informatie
*   `/auth` - Wijzig de authenticatiemethode
*   `/bug` - Dien een bugrapport in
*   `/chat` - Beheer conversatiegeschiedenis
    *   `list` - Lijst opgeslagen conversatie-checkpoints
    *   `save <tag>` - Sla de huidige conversatie op als een checkpoint
    *   `resume <tag>` - Hervat een conversatie vanaf een checkpoint
    *   `delete <tag>` - Verwijder een conversatie-checkpoint
*   `/clear` - Wis het scherm en de conversatiegeschiedenis
*   `/compress` - Comprimeert de context door deze te vervangen door een samenvatting
*   `/copy` - Kopieer het laatste resultaat of codefragment naar het klembord
*   `/corgi` - Schakelt corgi-modus in/uit
*   `/docs` - Open volledige Gemini CLI-documentatie in uw browser
*   `/directory` - Beheer werkruimtemappen
    *   `add` - Voeg mappen toe aan de werkruimte
    *   `show` - Toon alle mappen in de werkruimte
*   `/editor` - Stel externe editorvoorkeur in
*   `/extensions` - Lijst actieve extensies
*   `/help` - Voor hulp bij gemini-cli
*   `/ide` - Beheer IDE-integratie
*   `/init` - Analyseert het project en creëert een op maat gemaakt GEMINI.md-bestand
*   `/mcp` - Lijst geconfigureerde MCP-servers en tools, of authenticeer met OAuth-enabled servers
    *   `list` - Lijst geconfigureerde MCP-servers en tools
    *   `auth` - Authenticeer met een OAuth-enabled MCP-server
    *   `refresh` - Herstart MCP-servers
*   `/memory` - Commando's voor interactie met geheugen
    *   `show` - Toon de huidige geheugeninhoud
    *   `add` - Voeg inhoud toe aan het geheugen
    *   `refresh` - Vernieuw het geheugen vanuit de bron
*   `/privacy` - Toon de privacyverklaring
*   `/quit` - Verlaat de cli
*   `/stats` - Controleer sessiestatistieken
    *   `model` - Toon modelspecifieke gebruiksstatistieken
    *   `tools` - Toon tool-specifieke gebruiksstatistieken
*   `/theme` - Wijzig het thema
*   `/tools` - Lijst beschikbare Gemini CLI-tools
*   `/settings` - Bekijk en bewerk Gemini CLI-instellingen
*   `/vim` - Schakel vim-modus in/uit
*   `/setup-github` - Stel GitHub Actions in
*   `/terminal-setup` - Configureer terminaltoetsenbindingen voor meerregelige invoer (VS Code, Cursor, Windsurf)
*   `!` - Shell-commando

## 4. Toetsenbord Sneltoetsen

*   `Alt+Left/Right` - Spring door woorden in de invoer
*   `Ctrl+C` - Sluit applicatie
*   `Ctrl+J` - Nieuwe regel
*   `Ctrl+L` - Wis het scherm
*   `Ctrl+X` - Open invoer in externe editor
*   `Ctrl+Y` - Schakel YOLO-modus in/uit
*   `Enter` - Verzend bericht
*   `Esc` - Annuleer bewerking
*   `Shift+Tab` - Schakel automatisch accepteren van bewerkingen in/uit
*   `Up/Down` - Blader door uw promptgeschiedenis

Voor een volledige lijst met sneltoetsen, zie `docs/keyboard-shortcuts.md`.
