<p align="center">
  <img src="packaging/icon_128.png" alt="Icona di Iskida MatchLab" width="128">
</p>

<h1 align="center">Iskida MatchLab</h1>

<p align="center">
  Scouting, statistiche e video per la pallavolo, con la panchina collegata in diretta e l'intelligenza artificiale che risponde sulla partita.
</p>

<p align="center">
  Windows · macOS · Linux<br>
  Italiano · English · Deutsch · Español · Polski · Français
</p>

![Schermata di rilevazione con campo, punteggio e codici](docs/immagini/rilevazione.png)

## Cosa fa

- **Rileva la partita** scrivendo codici brevi: punteggio, rotazioni e statistiche si aggiornano da soli.
- **Analizza** squadre, giocatori, rotazioni, zone, direzioni e scelte del palleggiatore, durante e dopo la partita.
- **Collega il video**: ogni azione si rivede con un clic.
- **Porta i dati in panchina** su telefono, tablet o PC, senza installare niente.
- **Risponde alle domande** sulla partita con l'IA che preferisci e stima le probabilità di vittoria.

Le schermate di questa pagina mostrano la partita di esempio inclusa nel programma: squadre e giocatori sono inventati.

## Scarica e installa

I file si trovano nella pagina [Releases](../../releases).

| Sistema | File | Come si installa |
|---|---|---|
| Windows (64 bit) | `IskidaMatchLab-1.0.0-Windows-Setup.exe` | Aprilo e segui i passaggi. Non serve la password di amministratore. |
| macOS 11 o successivo (Apple e Intel) | `IskidaMatchLab-1.0.0-Mac.zip` | Apri lo zip e trascina l'app in Applicazioni. |
| Debian, Ubuntu e derivate (64 bit) | `IskidaMatchLab-1.0.0-Linux.deb` | `sudo apt install ./IskidaMatchLab-1.0.0-Linux.deb` |
| Altre distribuzioni Linux (64 bit) | `IskidaMatchLab-1.0.0-Linux.tar.gz` | Estrai la cartella ed esegui `./install.sh`. Per rimuovere: `./install.sh --remove` |

**Primo avvio.** I programmi non hanno una firma a pagamento, quindi il sistema può mostrare un avviso.

- **Windows:** scegli *Ulteriori informazioni* e poi *Esegui comunque*.
- **macOS:** vai in *Impostazioni di Sistema > Privacy e sicurezza* e scegli *Apri comunque*.

> [!NOTE]
> Le versioni macOS e Linux sono sperimentali: non sono ancora state provate su computer reali. Video, webcam e telecamere IP funzionano solo su Windows.

## Funzioni

### Rilevazione

Si scrive un codice per ogni tocco, anche più di uno sulla stessa riga. Il programma assegna i punti, gestisce rotazioni, cambi e time out, e disegna le formazioni sul campo.

| Codice | Significato |
|---|---|
| `7SQ-` | Il 7 di casa batte in salto, battuta negativa |
| `a9R#` | Il 9 ospite riceve perfetto; la battuta viene aggiunta in automatico |
| `a9AX5#48` | Il 9 ospite attacca con la combinazione X5 da zona 4 a zona 8: punto |
| `4B/` | Il 4 di casa mura, l'attacco avversario è murato |
| `c5:12` | Cambio: esce il 5, entra il 12 |

- La guida completa ai codici è nella scheda **Guida**.
- Combinazioni d'attacco, chiamate del palleggiatore, pesi e formule di efficienza si modificano nella scheda **Tabelle**.
- I tasti da F1 a F11 si possono programmare con i codici che usi di più.
- La **Verifica** cerca errori nei codici, nel punteggio e nelle formazioni.
- C'è una modalità per le sedute di allenamento.

### Analisi

Il tabellino mostra voto, punti e percentuali di ogni giocatore. Clicca su un numero per vedere le azioni che lo compongono.

![Tabellino delle due squadre](docs/immagini/analisi.png)

Le altre viste sono: per giocatore, per fondamentale, per rotazione, punti, zone, direzioni, combinazioni, distribuzione del palleggiatore, effetti, dettaglio azioni, grafici e sequenza punti.

| Rotazioni | Direzioni d'attacco |
|---|---|
| ![Break e cambio palla per rotazione](docs/immagini/rotazione.png) | ![Direzioni d'attacco disegnate sul campo](docs/immagini/direzioni.png) |
| **Distribuzione del palleggiatore** | **Grafici** |
| ![Distribuzione del palleggiatore per rotazione](docs/immagini/distribuzione.png) | ![Grafici per set e andamento del punteggio](docs/immagini/grafici.png) |

Tabellino e azioni si esportano per Excel (CSV); tabellino e play by play anche come pagina web (HTML).

### Panchina live

Allenatore, assistenti e stampa aprono un indirizzo nel browser, sulla stessa rete del PC che rileva. Per ognuno scegli quali analisi può vedere.

| Punteggio e formazioni | Analisi | Ultime azioni |
|---|---|---|
| ![Punteggio e formazioni sul telefono](docs/immagini/panchina-punteggio.png) | ![Tabellino sul telefono](docs/immagini/panchina-analisi.png) | ![Ultime azioni sul telefono](docs/immagini/panchina-azioni.png) |

La panchina ha anche le immagini del video e una chat con chi rileva. La stampa non vede chat, video e ultime azioni.

> [!IMPORTANT]
> Cambia le password iniziali nella scheda **Panchina live** prima di usarla in una rete condivisa.

### Video e diretta (solo Windows)

- **Filmato della partita:** allinea i codici al video, poi rivedi un'azione con un clic, al rallentatore o in avanti veloce. L'audio non viene riprodotto.
- **Ricerca e montaggi:** trova le azioni che ti interessano, riproducile in fila e salva la ricerca.
- **Disegno:** disegna su un fotogramma e salvalo come immagine.
- **Diretta:** usa una webcam, una scheda di cattura, una telecamera IP o un altro PC con MatchLab, con replay ritardato e clip delle ultime 4 azioni.
- **Registrazione e streaming:** salva la diretta in MP4 e trasmettila alla panchina e ad altri PC della rete.

### Intelligenza artificiale e previsioni

![Scheda IA con domande pronte, previsione e collegamenti](docs/immagini/ia-app.png)

MatchLab stima le probabilità di vincere il set e la partita e i risultati finali più probabili. Il calcolo avviene sul tuo computer, senza IA, e parte dai cambi palla di questa partita e di quelle in archivio.

Per fare domande libere puoi collegare un'IA in tre modi:

| Modo | Con cosa funziona |
|---|---|
| **Chiave API** | Claude, ChatGPT, Gemini, Mistral, DeepSeek, Grok, Perplexity, Groq, OpenRouter, Ollama, LM Studio o un altro servizio compatibile con OpenAI |
| **App collegata (MCP)** | Claude Desktop, LM Studio, Codex, Gemini CLI, Cursor, VS Code (Copilot), Windsurf |
| **Copia e incolla** | ChatGPT, Claude, Gemini, Copilot, Perplexity, Grok, DeepSeek, Le Chat |

Le risposte dell'IA possono contenere errori: controlla i numeri nelle analisi.

### Archivio partite

Le partite si raccolgono per stagione. Puoi filtrarle per squadra e competizione, importare file di scout e analizzare più incontri insieme.

## I tuoi dati

- Partite, squadre e impostazioni restano sul tuo computer: in `%APPDATA%\IskidaMatchLab` su Windows, in `~/.config/IskidaMatchLab` su macOS e Linux.
- Un servizio IA con chiave API riceve i dati della partita solo quando fai una domanda. Puoi leggere prima il testo inviato e nascondere i nomi dei giocatori.
- Un'app IA collegata può leggere la partita in corso e l'archivio.
- Le chiavi API sono cifrate su Windows. Su macOS e Linux sono salvate in un file leggibile solo dal tuo utente.
- L'uso delle API può essere a pagamento, secondo il servizio scelto.

## Compilare dal codice

Il programma è scritto in [Rust](https://www.rust-lang.org/tools/install) con [egui](https://github.com/emilk/egui).

```sh
cargo run --release
```

Per eseguire i test:

```sh
cargo test
```
