# I miei acquisti

App web installabile (PWA) per tenere traccia degli acquisti: incolli il link di un prodotto e l'app prova a leggere nome, prezzo, foto e negozio dalla pagina (dati JSON-LD e Open Graph). Se il sito blocca la lettura, nome e negozio vengono ricavati dal link e il resto si inserisce a mano.

- Lista divisa per mese, totali, filtri per periodo e negozio, ricerca e ordinamento
- Dati salvati solo sul telefono (localStorage), con backup esportabile in JSON e CSV
- Su Android si può condividere un link direttamente all'app

Per installarla: apri il sito dal telefono, poi in Safari Condividi > "Aggiungi alla schermata Home" (su Android, menu > "Installa app").

La lettura delle pagine passa da servizi pubblici CORS (r.jina.ai, allorigins, codetabs, microlink), che vedono il link del prodotto.
