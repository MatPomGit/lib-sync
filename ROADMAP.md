# lib-sync: roadmapa

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P0 (zacząć teraz)
**Szacunek:** 3–4 PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

## Punkt wyjścia

Szkielet bez kodu biblioteki i z polami REPLACE. Issue #3 precyzuje synchronizację domen zegarowych; CI dotyczy szkieletu.

Wersja źródłowa zapisana w metadanych: `0.1.0`.

Źródła: [main 15af588b3e](https://github.com/MatPomGit/lib-sync/commit/15af588b3e4af5abda9436b719d3daf7518ca43f) · [README](https://github.com/MatPomGit/lib-sync/blob/15af588b3e4af5abda9436b719d3daf7518ca43f/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-sync/blob/15af588b3e4af5abda9436b719d3daf7518ca43f/PROJECT_STATE.yaml) · [Issue #3](https://github.com/MatPomGit/lib-sync/issues/3).

## Kolejność realizacji

1. **Pierwsze zadanie.** Uzupełnić metadane. Zdefiniować `clock_id`, całkowite ns, jawny kierunek mapowania i model afiniczny estymowany po centrowaniu. Nie utożsamiać monotonicznego czasu lokalnego z UTC.
2. **Weryfikacja.** W testach syntetycznych odzyskać znany offset i dryf w jawnej tolerancji. Sprawdzić jitter, utratę par, nieidentyfikowalność, reszty, założenia niepewności i zakaz niejawnej ekstrapolacji.
3. **Odbiór i dalszy zakres.** Uzgodnić przenośny JSON i jeden przykład z parowaniem ramek w `lib-vis` albo projektem MSC-SYNC. Bez obowiązkowego ROS 2, LSL i sterowników.

## Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.
