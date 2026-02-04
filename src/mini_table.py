class Table:
    """A tiny, prettytable-like table just for this exercise."""

    def __init__(self):
        self._field_names = []
        self._rows = []

    @property
    def field_names(self):
        return list(self._field_names)

    @field_names.setter
    def field_names(self, names):
        if not isinstance(names, (list, tuple)):
            raise TypeError("field_names must be a list or tuple")
        self._field_names = list(names)

    def add_row(self, row):
        if self._field_names and len(row) != len(self._field_names):
            raise ValueError("row has different length than field_names")
        self._rows.append(list(row))

    def get_string(self):
        # Very small and naive formatter: join by ' | ' and add a header line.
        lines = []
        if self._field_names:
            lines.append(" | ".join(str(col) for col in self._field_names))
            lines.append("-+-".join("-" * len(str(col)) for col in self._field_names))
        for row in self._rows:
            lines.append(" | ".join(str(col) for col in row))
        return "\n".join(lines)
