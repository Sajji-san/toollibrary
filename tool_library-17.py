# === Stage 17: Просмотр истории ===
# Project: ToolLibrary
def format_tool_record(tool, history):
    """Формирует компактное представление записи инструмента вместе с историей операций.

    tool - словарь или объект с полями: название, категория, залог, состояние.
    history - список событий (например, выдач и ремонтов), связанных с инструментом.
    Возвращает строку с кратким описанием инструмента и списком операций.
    """
    name = getattr(tool, 'name', tool.get('name', 'неизвестный'))
    category = getattr(tool, 'category', tool.get('category', 'без категории'))
    deposit = getattr(tool, 'deposit', tool.get('deposit', 0))
    condition = getattr(tool, 'condition', tool.get('condition', 'неизвестно'))

    lines = [f'Инструмент: {name}']
    lines.append(f'Категория: {category}')
    lines.append(f'Залог: {deposit}')
    lines.append(f'Состояние: {condition}')
    lines.append('-' * 40)

    if history:
        for event in history:
            lines.append(format_history_event(event))
    else:
        lines.append('История операций: отсутствует')

    return '\n'.join(lines)


def format_history_event(event):
    """Формирует строку описания одного события из истории инструмента.

    event - словарь или объект с полями: дата, тип операции, детали.
    Типы операций: 'выдача', 'возврат', 'ремонт', 'запись в залог'.
    """
    date = getattr(event, 'date', event.get('date', 'дата не указана'))
    op_type = getattr(event, 'type', event.get('type', 'операция'))
    details = getattr(event, 'details', event.get('details', ''))

    if details:
        return f'{date} | {op_type}: {details}'
    else:
        return f'{date} | {op_type}'


if __name__ == '__main__':
    tool = {'name': 'Отвёртка', 'category': 'механика', 'deposit': 100, 'condition': 'хорошее'}
    history = [
        {'date': '2024-01-15', 'type': 'выдача', 'details': 'Ивану'},
        {'date': '2024-01-20', 'type': 'возврат', 'details': 'от Ивана'},
        {'date': '2024-01-22', 'type': 'ремонт', 'details': 'замена наконечника'},
    ]
    print(format_tool_record(tool, history))
