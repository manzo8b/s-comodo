# Dossier 03 — Release gate (Sprint 03.6)

Data: 1 dicembre 2026. Stato: candidato approvato per la pubblicazione, in attesa di merge e verifica pubblica.

## File
- `_posts/2026-12-01-chi-ci-ha-veramente-dato-i-nostri-diritti.md`
- `_posts/2026-12-01-quien-nos-dio-realmente-nuestros-derechos.md`
- `_includes/dossier-03-data.html`
- `assets/css/dossier-03.css`
- Copertina prevista: `assets/images/dossier-03-cover.webp` (1280×720, 61.982 byte; file presente nel ramo editoriale, blob 38729d1e950f2702496d65bbf3b3d861bf245bc2 verificato byte per byte).

## Verifiche eseguite
- 5 sezioni e 7 richiami alle figure in ciascuna lingua; 35 fonti in ciascun front matter.
- Voto finale Cirinnà per gruppi: somma 372 favorevoli + 51 contrari + 99 astenuti = 522 presenti; 423 votanti. Fonte: scheda ufficiale Camera, seduta 622, voto 26.
- Fiducia: 369/193/2; distinta dal voto finale.
- Spagna 1931: 161/121, percentuali su 282 voti favorevoli e contrari.
- Spagna 2005: 187/147/4, confermato nel resoconto del Congreso n. 103.
- UK 2013: 400/175, seconda lettura, non voto finale.
- Recepimento delle sei correzioni VERUM, tra cui natura volontaria della previdenza italiana del 1898, copertura limitata del Retiro Obrero, Bevan, Cirinnà, natura giuridica della Dichiarazione universale e rimozione dell'ipotesi sui cento intervistati.
- ID comune IT/ES, title, description, permalink, metadati immagine, didascalia IA, autore e data. I layout esistenti generano canonical, Open Graph, Twitter, dati strutturati e, quando entrambe le versioni sono pubblicate, hreflang.
- Il ramo principale non è stato modificato.

## Blocco rilascio
1. COMPLETATO: trasferimento WebP e corrispondenza del blob.
2. Verificare tutte le fonti residue, comprese attribuzioni biografiche e movimenti (non certificazione storiografica esaustiva).
3. PASS: build e collaudo Chromium a 320/375/768/1024/1440 px per entrambe le lingue, run 46753427866. Verifica finale sul commit di rilascio; non è un audit completo WCAG.
4. Verificati front matter e URL dei dossier 01 e 02; allineato ID della serie e data per l'ordinamento in home.
5. COMPLETATO nel ramo di release: reviewed true, pubblicato, noindex rimosso, data di rilascio 1 dicembre 2026 ore 22:52 CET.
6. Integrare nel ramo principale e verificare deploy GitHub Pages, URL pubblici, canonical, hreflang, immagine social, home IT/ES e archivio.

Nota: build e QA Chromium passati nell'anteprima isolata; il sito pubblico resta da verificare dopo il deploy. Il controllo web iniziale non riusciva ad accedere al sito. Le fonti storiche sono selettive; non si tratta di certificazione storiografica esaustiva. Le figure sono statiche, con valori testuali accessibili; il grafico per gruppi mostra percentuali proporzionali e conteggi, non il selettore interattivo del prototipo.

## Sprint 04.0 — Brief di ricerca
Titolo: «2026 o 1939?». Verificare la cronologia della guerra civile spagnola e dell'instaurazione della dittatura franchista; confrontare il quadro istituzionale della Spagna democratica con quello del regime senza equivalenze automatiche. Documentare repressione, pluralismo, elezioni, separazione dei poteri, memoria storica e revisionismo attraverso atti, archivi e storiografia. Verificare ogni dichiarazione contemporanea prima di attribuirla; non usare il risultato elettorale come prova di fascismo. Separare fatti, analogie retoriche, interpretazioni e rischio documentabile. Non anticipare l'analisi dei programmi del dossier 05. 
