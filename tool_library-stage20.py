# === Stage 20: Аномальные значения ===
# Project: ToolLibrary
import statistics
from typing import List, Dict, Any


def calculate_zscore(value: float, mean: float, std_dev: float) -> float:
    if std_dev == 0:
        return 0.0
    return (value - mean) / std_dev


def detect_anomalies(data: List[float], threshold: float = 3.0) -> List[int]:
    if len(data) < 2:
        return []
    mean = statistics.mean(data)
    std_dev = statistics.pstdev(data)
    anomalies = []
    for index, value in enumerate(data):
        if abs(calculate_zscore(value, mean, std_dev)) > threshold:
            anomalies.append(index)
    return anomalies


def analyze_numeric_field(field_name: str, data: Dict[str, Any]) -> Dict[str, Any]:
    values = [value for value in data.get(field_name, []) if isinstance(value, (int, float))]
    if len(values) < 2:
        return {"field_name": field_name, "anomalies": [], "message": "Недостаточно данных"}
    mean = statistics.mean(values)
    std_dev = statistics.pstdev(values)
    anomalies = detect_anomalies(values, threshold=3.0)
    return {
        "field_name": field_name,
        "mean": mean,
        "std_dev": std_dev,
        "anomalies": anomalies,
        "message": f"Найдено аномальных значений: {len(anomalies)}"
    }


def print_anomaly_report(report: Dict[str, Any]) -> None:
    print(f"Поле: {report.get('field_name')}")
    print(f"Среднее: {report.get('mean')}")
    print(f"Стандартное отклонение: {report.get('std_dev')}")
    print(f"Аномальные индексы: {report.get('anomalies')}")
    print(f"Сообщение: {report.get('message')}")
