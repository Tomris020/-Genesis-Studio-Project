document.addEventListener('DOMContentLoaded', () => {
    // Referenties naar UI-elementen
    const chatInput = document.getElementById('chat-input');
    const sendButton = document.getElementById('send-button');
    const chatHistory = document.getElementById('chat-history');
    const outputArea = document.querySelector('#output-area pre code');
    const centerPanel = document.getElementById('center-panel');
    const codeViewBtn = document.getElementById('code-view-btn');
    const visualViewBtn = document.getElementById('visual-view-btn');

    const codeContent = `
    <div id="center-panel-header">
        <h2>Output</h2>
    </div>
    <div id="output-area">
        <pre><code>// Gegenereerde code of analyse-resultaten verschijnen hier...</code></pre>
    </div>`;

    const visualContent = `
    <div id="center-panel-header">
        <h2>Visuele Werkruimte</h2>
    </div>
    <div id="visual-workspace">
        <div class="dropped-component" style="position: absolute; top: 50px; left: 100px; background-color: #007acc; color: white; padding: 10px 20px; border-radius: 5px;">Knop</div>
        <p style="text-align: center; color: #888; margin-top: 20px;">Sleep componenten hierheen</p>
    </div>`;

    // --- View Switcher Logica ---
    function switchToCodeView() {
        centerPanel.innerHTML = codeContent;
        codeViewBtn.classList.add('active');
        visualViewBtn.classList.remove('active');
    }

    function switchToVisualView() {
        centerPanel.innerHTML = visualContent;
        visualViewBtn.classList.add('active');
        codeViewBtn.classList.remove('active');
    }

    codeViewBtn.addEventListener('click', switchToCodeView);
    visualViewBtn.addEventListener('click', switchToVisualView);


    // --- Chat Logica ---
    function addMessageToHistory(message, sender) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message', sender === 'user' ? 'user-message' : 'system-message');
        messageElement.textContent = message;
        chatHistory.appendChild(messageElement);
        chatHistory.scrollTop = chatHistory.scrollHeight; // Auto-scroll
    }

    // Functie om een gesimuleerde respons van de Orchestrator te verwerken
    function handleUserRequest() {
        const userInput = chatInput.value.trim();
        if (userInput === '') return;

        addMessageToHistory(userInput, 'user');
        chatInput.value = '';

        // Simuleer een kleine vertraging voor de respons
        setTimeout(() => {
            simulateOrchestratorResponse(userInput);
        }, 800);
    }

    // Simuleer de logica van de Orchestrator
    function simulateOrchestratorResponse(request) {
        const requestLower = request.toLowerCase();
        let responseMessage = `Orchestrator: Ik begrijp uw verzoek '${request}' niet.`;

        if (requestLower.includes("generate code") || requestLower.includes("write code")) {
            responseMessage = "Orchestrator: Begrepen. Ik vraag de Code Agent om code te genereren...";

            // Schakel naar code view als die niet actief is
            if (!codeViewBtn.classList.contains('active')) {
                switchToCodeView();
            }

            setTimeout(() => {
                // We moeten outputArea opnieuw selecteren omdat het DOM misschien is veranderd
                const currentOutputArea = document.querySelector('#output-area pre code');
                if (currentOutputArea) {
                    currentOutputArea.textContent = `// Code gegenereerd op basis van uw verzoek:\n\nfunction greet(name) {\n    return \`Hello, \${name}!\`;\n}`;
                }
                addMessageToHistory("Code Agent: Code succesvol gegenereerd in het output-paneel.", 'system');
            }, 1200);
        } else if (requestLower.includes("list devices")) {
            responseMessage = "Orchestrator: Begrepen. Ik vraag de Sigrok-CLI Agent om apparaten te listen...";
            setTimeout(() => {
                 addMessageToHistory("Sigrok Agent: Fout - Kon geen verbinding maken met de hardware (simulatie).", 'system');
            }, 1000);
        } else if (requestLower.includes("analyze code")) {
            responseMessage = "Orchestrator: Begrepen. Ik vraag de Code Agent om de code te analyseren...";
             setTimeout(() => {
                outputArea.textContent = `// Analyse-rapport:\n\n- Geen kritieke bugs gevonden (simulatie).\n- Variabel 'x' is niet gebruikt.`;
                addMessageToHistory("Code Agent: Code-analyse voltooid. Resultaten in het output-paneel.", 'system');
            }, 1500);
        }

        addMessageToHistory(responseMessage, 'system');
    }

    sendButton.addEventListener('click', handleUserRequest);
    chatInput.addEventListener('keypress', (event) => {
        if (event.key === 'Enter') {
            handleUserRequest();
        }
    });

    // --- Terminal Tab Logica ---
    const terminalTabs = document.querySelectorAll('.terminal-tab');
    const terminalContent = document.querySelector('#terminal-content pre code');

    const terminalOutputs = {
        Bash: "user@genesis-studio:~$ ",
        Logs: "[INFO] Orchestrator initialized.\n[INFO] Code Agent initialized.\n[WARN] Sigrok-CLI Agent is offline.",
        Git: "* main\n  feature/prototype-2.0"
    };

    terminalTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            // Verwijder 'active' van alle tabs
            terminalTabs.forEach(t => t.classList.remove('active'));
            // Voeg 'active' toe aan de geklikte tab
            tab.classList.add('active');
            // Update de content
            terminalContent.textContent = terminalOutputs[tab.textContent];
        });
    });

});
