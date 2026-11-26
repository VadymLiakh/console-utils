"""Форматування даних у вигляді текстової таблиці."""


def format_table(headers, rows):
    """Повертає рядок з таблицею, вирівняною за шириною колонок."""
    widths = [len(str(h)) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))
    border = "+" + "+".join("-" * (w + 2) for w in widths) + "+"

    def fmt(cells):
        return "|" + "|".join(f" {str(c):<{w}} " for c, w in zip(cells, widths)) + "|"

    lines = [border, fmt(headers), border]
    lines += [fmt(r) for r in rows]
    lines.append(border)
    return "\n".join(lines)
