# === Stage 24: Прогноз сроков ===
# Project: ToolLibrary
import random
from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class Interval:
    """Предыдущий интервал возврата инструмента в днях."""
    days: int


@dataclass
class ToolForecast:
    """Прогноз ближайших сроков возврата инструмента."""
    tool_id: str
    name: str
    intervals: List[Interval]
    predicted_days: Optional[int]
    prediction_method: str


class ToolForecastModel:
    """Прогнозирует ближайшие сроки возврата на основе истории интервалов.

    Поддерживает несколько методов прогнозирования:
    - mean: среднее арифметическое предыдущих интервалов
    - median: медиана
    - last: последний известный интервал
    - weighted: взвешенное скользящее среднее с экспоненциальным затуханием
    """

    def __init__(self, method: str = "mean"):
        if method not in ("mean", "median", "last", "weighted"):
            raise ValueError(
                f"Неизвестный метод прогноза: {method!r}. "
                "Доступны: mean, median, last, weighted"
            )
        self.method = method
        self.forecasts: Dict[str, ToolForecast] = {}

    def add_interval(self, tool_id: str, name: str, days: int) -> None:
        """Добавить новый интервал возврата для инструмента."""
        forecast = self.forecasts.get(tool_id)
        if forecast is None:
            forecast = ToolForecast(tool_id, name, [], None, self.method)
            self.forecasts[tool_id] = forecast
        forecast.intervals.append(Interval(days))

    def predict(self, tool_id: str) -> Optional[int]:
        """Вернуть прогнозируемое число дней до следующего возврата."""
        forecast = self.forecasts.get(tool_id)
        if forecast is None or not forecast.intervals:
            return None
        return self._compute(forecast.intervals)

    def _compute(self, intervals: List[Interval]) -> int:
        values = [interval.days for interval in intervals]
        if self.method == "mean":
            return int(round(sum(values) / len(values)))
        if self.method == "median":
            return int(round(self._median(values)))
        if self.method == "last":
            return values[-1]
        if self.method == "weighted":
            return int(round(self._exponential_weighted(values)))

    @staticmethod
    def _median(values: List[int]) -> float:
        ordered = sorted(values)
        n = len(ordered)
        if n == 0:
            return 0.0
        middle = n // 2
        if n % 2 == 1:
            return float(ordered[middle])
        return (ordered[middle - 1] + ordered[middle]) / 2

    @staticmethod
    def _exponential_weighted(values: List[int]) -> float:
        alpha = 0.3
        weighted_sum = 0.0
        weight
