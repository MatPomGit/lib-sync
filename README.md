# lib-sync

**Wersja źródła:** 1.0.0 · **Stan:** MVP biblioteki w rozwoju, bez wydania.

## Syntetyczny replay zegarów

Mapowanie afiniczne między wskazanymi domenami z dwoma osobnymi punktami kalibracji. Znacznik źródłowy jest zachowany. W jednym segmencie dopuszczane są wyłącznie rosnące indeksy i niemalejące czasy. Luki indeksów są raportowane, a odczyt poza kalibracją odrzucany.

Python 3.11 lub nowszy. Brak zależności wykonawczych. Z katalogu repozytorium wykonaj `python -m pip install .`.

```python
from lib_sync import ClockMap, replay

print(replay(ClockMap("sensor", "host", 0, 1000, 20, 1022), [(0, 100), (2, 300)]))
```

Test: `python -m unittest discover -s tests -v`. Kontrakt: [config/api.json](config/api.json). Odbiorcy i dalsze kroki: [ROADMAP.md](ROADMAP.md). Przykład jest syntetyczny; integracja z rzeczywistym odbiorcą pozostaje odrębnym etapem.

Autor: Mateusz Pomianek. Licencja: [Apache-2.0](LICENSE).
