# Stabilność API, interfejsy i migracje

Zdefiniuj publiczny API, nazwy symboli, typy, wyjątki, jednostki, semantykę wejść/wyjść i wersję schematu.
Dla semantycznie niezgodnej zmiany: nowy MAJOR, udokumentowana migracja i testy kompatybilności odbiorców.
`config/api.json` jest rejestrem planu; nie oznacza, że biblioteka udostępnia już API.

## API 1.0.0

Mapowanie afiniczne między wskazanymi domenami z dwoma osobnymi punktami kalibracji. Znacznik źródłowy jest zachowany. W jednym segmencie dopuszczane są wyłącznie rosnące indeksy i niemalejące czasy. Luki indeksów są raportowane, a odczyt poza kalibracją odrzucany. Zobacz przykład w [README](../README.md).
