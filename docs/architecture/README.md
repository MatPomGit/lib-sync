# Architektura biblioteki

[ARCHITECTURE.md](../../ARCHITECTURE.md) jest krótkim przeglądem systemu. Szczegóły przechowuj wyłącznie tutaj, nie powielając kontraktów `config/api.json`.

- [Komponenty](components.md): rzeczywiste moduły, granice i API.
- [Przepływy](data-flow.md): wejścia, serializacja, wyjścia i uprawnienia.
- [Dystrybucja](distribution.md): build, pakiet, instalacja i wydanie.
- [ADR](../adr/README.md): uzasadnienia istotnych decyzji.
- [Model zagrożeń](../security/threat-model.md): ryzyka i dowody kontroli.

**Stan: NOT_IMPLEMENTED.** Wraz z pierwszym działającym modułem podaj rzeczywistą ścieżkę kodu, kontrakt, test i wspierane środowisko. Nie opisuj planu jako zweryfikowanej implementacji.

## MVP

Kod wykonawczy: [src/lib_sync](../../src/lib_sync). Mapowanie afiniczne między wskazanymi domenami z dwoma osobnymi punktami kalibracji. Znacznik źródłowy jest zachowany. W jednym segmencie dopuszczane są wyłącznie rosnące indeksy i niemalejące czasy. Luki indeksów są raportowane, a odczyt poza kalibracją odrzucany.
