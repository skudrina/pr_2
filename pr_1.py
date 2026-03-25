import matplotlib.pyplot as plt
import numpy as np

from var_2 import laptops_by_char


characteristics = [
    {"key": "Процессор (ГГц)", "weight": 0.25},
    {"key": "ОЗУ (ГБ)", "weight": 0.20},
    {"key": "SSD (ГБ)", "weight": 0.15},
    {"key": "Видеокарта (ГБ)", "weight": 0.25},
    {"key": "Экран (дюймы)", "weight": 0.05},
    {"key": "Вес (кг)", "weight": 0.10, "reverse": True},
]


def get_models(items):
    first_characteristic = next(iter(items.values()))
    return list(first_characteristic.keys())


def get_characteristic_names(specs):
    return [spec["key"] for spec in specs]


def get_values(items, specs, models):
    values = []

    for model in models:
        row = []
        for spec in specs:
            row.append(items[spec["key"]][model])
        values.append(row)

    return values


def get_normal(values, specs):
    normal = []
    base_values = values[0]

    for item in values:
        row = []

        for index, value in enumerate(item):
            base_value = base_values[index]
            spec = specs[index]

            if spec.get("reverse", False):
                ratio = base_value / value
            else:
                ratio = value / base_value

            row.append(round(ratio, 2))

        normal.append(row)

    return normal


def get_quality(normal, specs):
    result = []

    for item in normal:
        total = 0

        for index, value in enumerate(item):
            total += value * specs[index]["weight"]

        result.append(round(total, 2))

    return result


def create_bar(models, values):
    plt.figure(figsize=(10, 6))
    plt.bar(models, values)
    plt.xlabel("Модель")
    plt.ylabel("КТУ")
    plt.title("Коэффициент технического уровня ноутбуков")
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    plt.show()


def create_radial(models, names, values):
    radial_values = [item + item[:1] for item in values]

    angles = np.linspace(0, 2 * np.pi, len(names), endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection="polar"))

    for index, item in enumerate(radial_values):
        ax.plot(angles, item, "o-", linewidth=2, label=models[index])

    max_value = max(max(item) for item in radial_values)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(names, fontsize=10)
    ax.set_ylim(0, max_value + 0.2)
    ax.legend(loc="upper right", bbox_to_anchor=(1.45, 1.1))
    plt.title("Сравнение нормализованных характеристик ноутбуков", pad=20)
    plt.show()


def print_quality(models, values):
    print("Коэффициенты технического уровня:")
    for model, value in zip(models, values):
        print(f"{model}: {value}")


def main():
    models = get_models(laptops_by_char)
    names = get_characteristic_names(characteristics)
    values = get_values(laptops_by_char, characteristics, models)
    normal_values = get_normal(values, characteristics)
    quality = get_quality(normal_values, characteristics)

    print_quality(models, quality)
    create_bar(models, quality)
    create_radial(models, names, normal_values)


if __name__ == "__main__":
    main()
