"""Funkcje do generowania prostego procesu Poissona."""

from __future__ import annotations

import numpy as np


def generate_poisson_process(
    count: int = 100,
    lam: float = 1.0,
    seed: int | None = 42,
) -> tuple[np.ndarray, np.ndarray]:
    """Generuje czasy miedzy zdarzeniami i czasy zdarzen procesu Poissona.

    Proces Poissona opisuje losowe zdarzenia pojawiajace sie w czasie ze stala
    intensywnoscia lambda. W takim procesie odstepy czasu miedzy kolejnymi
    zdarzeniami sa niezalezne i maja rozklad wykladniczy Exp(lambda), dlatego
    najpierw losujemy te odstepy, a potem liczymy ich sumy skumulowane.
    """
    if count <= 0:
        raise ValueError("Liczba zdarzen musi byc dodatnia.")
    if lam <= 0:
        raise ValueError("Lambda musi byc dodatnia.")

    rng = np.random.default_rng(seed)
    interarrival_times = rng.exponential(scale=1.0 / lam, size=count)
    event_times = np.cumsum(interarrival_times)

    return interarrival_times, event_times


def validate_poisson_process(
    interarrival_times: np.ndarray,
    event_times: np.ndarray,
    expected_count: int = 100,
) -> None:
    """Sprawdza podstawowe wlasnosci wygenerowanego procesu."""
    if len(interarrival_times) != expected_count:
        raise AssertionError(f"Oczekiwano {expected_count} czasow miedzy zdarzeniami.")
    if len(event_times) != expected_count:
        raise AssertionError(f"Oczekiwano {expected_count} czasow zdarzen.")
    if not np.all(interarrival_times > 0):
        raise AssertionError("Wszystkie czasy miedzy zdarzeniami musza byc dodatnie.")
    if not np.all(np.diff(event_times) > 0):
        raise AssertionError("Czasy zdarzen musza byc rosnace.")
