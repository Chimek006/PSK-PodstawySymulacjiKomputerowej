# Laboratoria PSK - wspolne okno

Projekt laczy trzy laboratoria w jedna aplikacje okienkowa:

- `lab 0.9 - macierz`
- `lab 1.2 - algorytm kwadratowy von Neumanna`
- `lab 2.4 - poisson-process`

## Uruchomienie

Zainstaluj zaleznosci z katalogu glownego:

```bash
pip install -r requirements.txt
```

Uruchom aplikacje:

```bash
python main.py
```

Po starcie pojawi sie jedno okno z trzema przyciskami. Kazdy widok ma strzalke
powrotu do ekranu wyboru, a rozmiar okna pozostaje staly podczas przechodzenia
miedzy laboratoriami.

## Struktura

```text
projekt/
|-- main.py
|-- requirements.txt
|-- README.md
|-- psk_labs/
|   |-- app.py
|   |-- matrix_calculations.py
|   |-- middle_square.py
|   `-- poisson_process.py
`-- tests/
    |-- test_matrix_calculations.py
    |-- test_middle_square.py
    `-- test_poisson_process.py
```

`main.py` jest krotkim punktem startowym. Kod aplikacji i logika obliczeniowa
znajduja sie w pakiecie `psk_labs`, a testy w katalogu `tests`.

## Testy

```bash
python -m unittest discover tests
```
