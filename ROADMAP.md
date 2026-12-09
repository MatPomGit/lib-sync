# lib-sync: roadmapa

**Wersja planu:** 1.1.0 · **Data:** 2026-12-03 · **Priorytet:** P0 (jeden replay badawczy)

## Stan i dowody

Pierwszy odbiór oprzeć na [MSC-SYNC-P01](https://github.com/MatPomGit/arc-ai/blob/7439f0c42b74b65a697ce66976b703cc54ed4de3/manuscripts/MSC-SYNC-P01/ROADMAP.md) albo [MSC-ADHD-P05](https://github.com/MatPomGit/arc-neuro/blob/2790be3d7d254c5fd06ee091e832c5c8a564a08a/manuscripts/MSC-ADHD-P05/ROADMAP.md). Nie uzależniać odbioru od zatrzymanego SYNC-P04 ani opcjonalnego RGBT-P08.

## Następny pakiet prac

Porównać roboczy model afiniczny ADHD-P05 i reużyć sprawdzone elementy, zamiast budować drugi estymator. Uzgodnić wspólny replay z `lib-events`: jawne domeny, syntetyczny offset, dryf, jitter i utrata pakietów, bez wniosków o sprzęcie.

## Kryterium odbioru

Zapisać dokładne rewizje, polecenie i zakres faktycznie wykonanego testu. Walidacja sprzętu, zgoda na badanie i wydanie pozostają odrębnymi bramkami, jeśli dotyczą zadania.

## Pierwszy przepływ w kodzie

Mapowanie afiniczne między wskazanymi domenami z dwoma osobnymi punktami kalibracji. Znacznik źródłowy jest zachowany. W jednym segmencie dopuszczane są wyłącznie rosnące indeksy i niemalejące czasy. Luki indeksów są raportowane, a odczyt poza kalibracją odrzucany. Szczegóły uruchomienia: [README.md](README.md). Wpięcie do odbiorcy pozostaje oddzielnym krokiem.
