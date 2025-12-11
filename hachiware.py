import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


class DecisionTreeVisualizer:
    def __init__(self):
        # Параметры задачи (в тыс. рублей)
        self.cost = 50  # Стоимость игрушки
        self.ad_cost = 10  # Стоимость рекламы

        # Цены продажи при разных уровнях спроса
        self.prices = {
            'high': 120,
            'medium': 80,
            'low': 30
        }

        self.very_high_price = 150

    def calculate_outcomes(self):
        """Расчет всех исходов дерева"""
        outcomes = {}

        # Основные ветки
        outcomes['root'] = {'x': 0, 'y': 0, 'text': 'Начало\n0 тыс. руб.', 'type': 'decision'}

        # Ветка "Не купить"
        outcomes['not_buy'] = {'x': -2, 'y': -1.5, 'text': 'Не купить\n0 тыс. руб.', 'type': 'outcome', 'value': 0}

        # Ветка "Купить"
        outcomes['buy'] = {'x': 2, 'y': -1.5, 'text': 'Купить\n-50 тыс. руб.', 'type': 'decision'}

        # Уровни спроса
        outcomes['high_demand'] = {'x': 0.5, 'y': -3, 'text': 'Высокий спрос\nПродажа: 120 тыс.', 'type': 'chance'}
        outcomes['medium_demand'] = {'x': 2, 'y': -3, 'text': 'Средний спрос\nПродажа: 80 тыс.', 'type': 'chance'}
        outcomes['low_demand'] = {'x': 3.5, 'y': -3, 'text': 'Низкий спрос\nПродажа: 30 тыс.', 'type': 'chance'}

        # Решения при высоком спросе
        outcomes['high_sell_now'] = {'x': -1, 'y': -4.5, 'text': 'Продать сразу\n70 тыс. руб.', 'type': 'outcome',
                                     'value': 70}
        outcomes['high_invest'] = {'x': 1, 'y': -4.5, 'text': 'Инвестировать\n-10 тыс. руб.', 'type': 'decision'}

        # Результаты инвестиций при высоком спросе
        outcomes['high_invest_success'] = {'x': 0, 'y': -6, 'text': 'Успех\n150 тыс. продажа\nИтог: 90 тыс.',
                                           'type': 'outcome', 'value': 90}
        outcomes['high_invest_fail'] = {'x': 2, 'y': -6, 'text': 'Неудача\n120 тыс. продажа\nИтог: 60 тыс.',
                                        'type': 'outcome', 'value': 60}

        # Решения при среднем спросе
        outcomes['medium_sell_now'] = {'x': 1, 'y': -4.5, 'text': 'Продать сразу\n30 тыс. руб.', 'type': 'outcome',
                                       'value': 30}
        outcomes['medium_invest'] = {'x': 3, 'y': -4.5, 'text': 'Инвестировать\n-10 тыс. руб.', 'type': 'decision'}

        # Результаты инвестиций при среднем спросе
        outcomes['medium_invest_success'] = {'x': 2, 'y': -6, 'text': 'Успех\n120 тыс. продажа\nИтог: 60 тыс.',
                                             'type': 'outcome', 'value': 60}
        outcomes['medium_invest_fail'] = {'x': 4, 'y': -6, 'text': 'Неудача\n80 тыс. продажа\nИтог: 20 тыс.',
                                          'type': 'outcome', 'value': 20}

        # Решения при низком спросе
        outcomes['low_sell_now'] = {'x': 2.5, 'y': -4.5, 'text': 'Продать сразу\n-20 тыс. руб.', 'type': 'outcome',
                                    'value': -20}
        outcomes['low_invest'] = {'x': 4.5, 'y': -4.5, 'text': 'Инвестировать\n-10 тыс. руб.', 'type': 'decision'}

        # Результаты инвестиций при низком спросе
        outcomes['low_invest_success'] = {'x': 3.5, 'y': -6, 'text': 'Успех\n80 тыс. продажа\nИтог: 20 тыс.',
                                          'type': 'outcome', 'value': 20}
        outcomes['low_invest_fail'] = {'x': 5.5, 'y': -6, 'text': 'Неудача\n30 тыс. продажа\nИтог: -30 тыс.',
                                       'type': 'outcome', 'value': -30}

        return outcomes

    def draw_tree(self):
        """Рисует дерево решений"""
        fig, ax = plt.subplots(figsize=(16, 12))
        outcomes = self.calculate_outcomes()

        # Цвета для разных типов узлов
        colors = {
            'decision': '#4CAF50',  # Зеленый
            'chance': '#2196F3',  # Синий
            'outcome': '#FF9800'  # Оранжевый
        }

        # Соединения между узлами
        connections = [
            ('root', 'not_buy'),
            ('root', 'buy'),
            ('buy', 'high_demand'),
            ('buy', 'medium_demand'),
            ('buy', 'low_demand'),
            ('high_demand', 'high_sell_now'),
            ('high_demand', 'high_invest'),
            ('high_invest', 'high_invest_success'),
            ('high_invest', 'high_invest_fail'),
            ('medium_demand', 'medium_sell_now'),
            ('medium_demand', 'medium_invest'),
            ('medium_invest', 'medium_invest_success'),
            ('medium_invest', 'medium_invest_fail'),
            ('low_demand', 'low_sell_now'),
            ('low_demand', 'low_invest'),
            ('low_invest', 'low_invest_success'),
            ('low_invest', 'low_invest_fail')
        ]

        # Рисуем соединения
        for start, end in connections:
            x_start, y_start = outcomes[start]['x'], outcomes[start]['y']
            x_end, y_end = outcomes[end]['x'], outcomes[end]['y']

            # Для разных типов соединений используем разные стили
            if outcomes[start]['type'] == 'decision':
                line_style = '-'
                line_width = 2
                color = 'black'
            elif outcomes[start]['type'] == 'chance':
                line_style = '--'
                line_width = 1.5
                color = 'gray'
            else:
                line_style = '-'
                line_width = 1
                color = 'black'

            ax.plot([x_start, x_end], [y_start, y_end],
                    linestyle=line_style, linewidth=line_width,
                    color=color, alpha=0.7)

            # Добавляем подписи для решений
            if start == 'root' and end == 'buy':
                ax.text((x_start + x_end) / 2, (y_start + y_end) / 2 - 0.1,
                        'Купить', ha='center', va='top', fontsize=9,
                        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
            elif start == 'root' and end == 'not_buy':
                ax.text((x_start + x_end) / 2, (y_start + y_end) / 2 - 0.1,
                        'Не купить', ha='center', va='top', fontsize=9,
                        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))

        # Рисуем узлы
        for name, node in outcomes.items():
            color = colors[node['type']]

            # Разный размер для разных типов узлов
            if node['type'] == 'decision':
                size = 1200
                edgecolor = 'darkgreen'
                edgewidth = 2
            elif node['type'] == 'chance':
                size = 1000
                edgecolor = 'darkblue'
                edgewidth = 2
            else:
                size = 800
                edgecolor = 'darkorange'
                edgewidth = 1.5

            # Рисуем узел
            ax.scatter(node['x'], node['y'], s=size,
                       c=color, edgecolors=edgecolor,
                       linewidth=edgewidth, alpha=0.9, zorder=5)

            # Добавляем текст
            lines = node['text'].split('\n')
            for i, line in enumerate(lines):
                y_offset = -0.12 * (i - (len(lines) - 1) / 2)
                ax.text(node['x'], node['y'] + y_offset, line,
                        ha='center', va='center', fontsize=8,
                        fontweight='bold' if node['type'] != 'outcome' else 'normal',
                        color='white' if node['type'] != 'outcome' else 'black')

        # Настройка графика
        ax.set_xlim(-4, 7)
        ax.set_ylim(-7, 1)
        ax.set_aspect('equal')
        ax.axis('off')

        # Легенда
        legend_elements = [
            mpatches.Patch(facecolor=colors['decision'], edgecolor='darkgreen',
                           label='Узел решения (ЛПР)', alpha=0.9),
            mpatches.Patch(facecolor=colors['chance'], edgecolor='darkblue',
                           label='Узел случайности (Внешнее воздействие)', alpha=0.9),
            mpatches.Patch(facecolor=colors['outcome'], edgecolor='darkorange',
                           label='Итоговый исход', alpha=0.9)
        ]

        ax.legend(handles=legend_elements, loc='upper left',
                  fontsize=10, framealpha=0.9)

        # Заголовок
        ax.set_title('Дерево решений: Покупка гигантской игрушки Хачиваре',
                     fontsize=14, fontweight='bold', pad=20)

        plt.tight_layout()
        plt.savefig('decision_tree.png', dpi=300, bbox_inches='tight')
        plt.show()

    def analyze_criteria(self):
        """Анализ по всем критериям принятия решений"""
        # Оптимальные значения после принятия решений на втором шаге
        # (предполагаем оптимальные решения: всегда инвестировать в рекламу при равных вероятностях)

        # Матрица выигрышей (тыс. руб.)
        # Строки: стратегии (Купить, Не купить)
        # Столбцы: исходы спроса (Высокий, Средний, Низкий)
        payoff_matrix = np.array([
            [90, 60, 20],  # Купить (инвестировать в рекламу)
            [0, 0, 0]  # Не купить
        ])

        strategies = ["Купить", "Не купить"]
        outcomes = ["Высокий спрос", "Средний спрос", "Низкий спрос"]

        # Вероятности для критерия Байеса
        probabilities = [0.4, 0.4, 0.2]

        print("=" * 80)
        print("АНАЛИЗ ПО КРИТЕРИЯМ ПРИНЯТИЯ РЕШЕНИЙ")
        print("=" * 80)

        print(f"\nМатрица выигрышей (тыс. руб.):")
        print("-" * 60)
        print(f"{'Стратегия':<15} {'Высокий':<10} {'Средний':<10} {'Низкий':<10}")
        print("-" * 60)
        for i, strategy in enumerate(strategies):
            print(f"{strategy:<15}", end="")
            for j in range(3):
                print(f"{payoff_matrix[i][j]:<10}", end="")
            print()

        print(f"\nВероятности исходов: {probabilities}")

        # 1. Критерий Байеса
        print("\n" + "-" * 40)
        print("1. КРИТЕРИЙ БАЙЕСА (математическое ожидание)")
        print("-" * 40)
        expected_values = payoff_matrix @ probabilities
        for i, strategy in enumerate(strategies):
            print(f"{strategy}: {expected_values[i]:.2f} тыс. руб.")
        best_idx = np.argmax(expected_values)
        print(f"Рекомендация: {strategies[best_idx]}")

        # 2. Критерий Лапласа
        print("\n" + "-" * 40)
        print("2. КРИТЕРИЙ ЛАПЛАСА (равные вероятности)")
        print("-" * 40)
        laplace_probs = [1 / 3, 1 / 3, 1 / 3]
        laplace_values = payoff_matrix @ laplace_probs
        for i, strategy in enumerate(strategies):
            print(f"{strategy}: {laplace_values[i]:.2f} тыс. руб.")
        best_idx = np.argmax(laplace_values)
        print(f"Рекомендация: {strategies[best_idx]}")

        # 3. Критерий Вальда
        print("\n" + "-" * 40)
        print("3. КРИТЕРИЙ ВАЛЬДА (максимин)")
        print("-" * 40)
        min_values = np.min(payoff_matrix, axis=1)
        for i, strategy in enumerate(strategies):
            print(f"{strategy}: мин.значение = {min_values[i]} тыс. руб.")
        best_idx = np.argmax(min_values)
        print(f"Рекомендация: {strategies[best_idx]}")

        # 4. Критерий Сэвиджа
        print("\n" + "-" * 40)
        print("4. КРИТЕРИЙ СЭВИДЖА (матрица потерь)")
        print("-" * 40)

        # Создаем матрицу потерь
        regret_matrix = np.zeros_like(payoff_matrix)
        for j in range(payoff_matrix.shape[1]):
            best_outcome = np.max(payoff_matrix[:, j])
            for i in range(payoff_matrix.shape[0]):
                regret_matrix[i, j] = best_outcome - payoff_matrix[i, j]

        print("Матрица потерь:")
        for i, strategy in enumerate(strategies):
            print(f"{strategy}: {regret_matrix[i]}")

        max_regrets = np.max(regret_matrix, axis=1)
        print(f"\nМаксимальные потери:")
        for i, strategy in enumerate(strategies):
            print(f"{strategy}: {max_regrets[i]} тыс. руб.")

        best_idx = np.argmin(max_regrets)
        print(f"Рекомендация: {strategies[best_idx]}")

        # 5. Критерий Гурвица
        print("\n" + "-" * 40)
        print("5. КРИТЕРИЙ ГУРВИЦА")
        print("-" * 40)

        alphas = [0.0, 0.3, 0.5, 0.7, 1.0]
        max_values = np.max(payoff_matrix, axis=1)
        min_values = np.min(payoff_matrix, axis=1)

        for alpha in alphas:
            hurwicz_values = alpha * max_values + (1 - alpha) * min_values
            best_idx = np.argmax(hurwicz_values)

            if alpha == 0.0:
                label = "α=0.0 (полный пессимизм, аналог Вальда)"
            elif alpha == 0.5:
                label = "α=0.5 (нейтральный)"
            elif alpha == 1.0:
                label = "α=1.0 (полный оптимизм)"
            else:
                label = f"α={alpha}"

            print(f"\n{label}:")
            for i, strategy in enumerate(strategies):
                print(f"  {strategy}: {hurwicz_values[i]:.2f} тыс. руб.")
            print(f"  Рекомендация: {strategies[best_idx]}")

        # Сводная таблица
        print("\n" + "=" * 80)
        print("СВОДНАЯ ТАБЛИЦА РЕКОМЕНДАЦИЙ")
        print("=" * 80)

        recommendations = {
            "Байес": strategies[np.argmax(expected_values)],
            "Лаплас": strategies[np.argmax(laplace_values)],
            "Вальд": strategies[np.argmax(min_values)],
            "Сэвидж": strategies[np.argmin(max_regrets)],
            "Гурвиц α=0.0": strategies[np.argmax(0.0 * max_values + 1.0 * min_values)],
            "Гурвиц α=0.3": strategies[np.argmax(0.3 * max_values + 0.7 * min_values)],
            "Гурвиц α=0.5": strategies[np.argmax(0.5 * max_values + 0.5 * min_values)],
            "Гурвиц α=0.7": strategies[np.argmax(0.7 * max_values + 0.3 * min_values)],
            "Гурвиц α=1.0": strategies[np.argmax(1.0 * max_values + 0.0 * min_values)]
        }

        print(f"\n{'Критерий':<20} {'Рекомендация':<15}")
        print("-" * 35)
        for criterion, recommendation in recommendations.items():
            print(f"{criterion:<20} {recommendation:<15}")

        # Статистика
        buy_count = sum(1 for rec in recommendations.values() if rec == "Купить")
        dont_buy_count = len(recommendations) - buy_count

        print(f"\nИтог: {buy_count} критериев за 'Купить', {dont_buy_count} за 'Не купить'")
        if buy_count > dont_buy_count:
            print("ОБЩАЯ РЕКОМЕНДАЦИЯ: ПОКУПАТЬ ИГРУШКУ")
        else:
            print("ОБЩАЯ РЕКОМЕНДАЦИЯ: НЕ ПОКУПАТЬ ИГРУШКУ")


def main():
    """Основная функция"""
    print("=" * 80)
    print("АНАЛИЗ ДЕРЕВА РЕШЕНИЙ: ПОКУПКА ГИГАНТСКОЙ ИГРУШКИ ХАЧИВАРЕ")
    print("=" * 80)

    # Создаем визуализатор
    visualizer = DecisionTreeVisualizer()

    print("\n1. ПОСТРОЕНИЕ ДЕРЕВА РЕШЕНИЙ...")
    visualizer.draw_tree()
    print("✓ Дерево решений сохранено как 'decision_tree.png'")

    print("\n2. АНАЛИЗ ПО КРИТЕРИЯМ ПРИНЯТИЯ РЕШЕНИЙ...")
    visualizer.analyze_criteria()

    print("\n" + "=" * 80)
    print("АНАЛИЗ ЗАВЕРШЕН")
    print("=" * 80)


if __name__ == "__main__":
    main()