# Platformer Game (Pygame + Tiled)

## Опис проєкту
Це навчальний 2D платформер на **Python** з використанням **Pygame** та мап, створених у **Tiled** (`.tmx`).  
У грі є:
- гравець з рухом, стрибком та гравітацією;
- камера/зсув карти (скролінг);
- колізії з землею (object layer `ground_collision`);
- колізії з об’єктами (пляшки) та їх видалення з мапи (`bottle_collision`, `bottle`);
- ворог (курка), який патрулює та взаємодіє з гравцем;
- підрахунок **життів**, **кіллів** та **зібраних пляшок**;
- музика у фоні.

Проєкт підходить як приклад роботи з:
- **OOP** (класи `Sprite`, `Player`, `Enemy`, `Map`),
- колізіями через `pygame.Rect`,
- системою координат “світ/екран” (camera + MOVE_MAP),
- роботою з ресурсами через універсальний `create_path()`.

---

## Використані технології
- **Python 3.10+**
- **Pygame**
- **pytmx** (читання `.tmx` мап з Tiled)
- **Tiled Map Editor** (створення рівнів)

---

## Структура проєкту (приклад)
> Назви файлів/папок можуть відрізнятися — орієнтуйся на імпорти у коді.

```text
project/
│── assets/
│   ├── tilemap/
│   │   └── level.tmx
│   ├── player/
│   ├── chicken/
│   ├── images/
│   └── music/
│       └── time_for_adventure.mp3
│
│── modules/
│   
│   ├── main_loop.py       # Головний цикл гри
│   ├── app.py             # Налаштування вікна, FPS, clock
│   ├── map.py             # Клас Map: рендер тайлів, колізії, видалення пляшок
│   ├── sprite.py          # Базовий клас Sprite з фізикою та колізіями
│   ├── settings.py        # Settings: завантаження/рендер зображень
│   ├── player.py          # Клас Player
│   ├── enemy.py           # Клас Enemy + список ворогів
│   ├── events/
│   │   ├── keyboard.py    # keyboard_events()
│   │   └── quit.py        # quit_game()
│   ├── fonts.py           # Шрифти (life_font, bottle_font)
│   ├── music.py           # Клас Music
│   └── path.py            # create_path()
│
|
├── main.py            # Точка входу
└── README.md

```

---

## Встановлення та запуск

### 1) Створити та активувати віртуальне середовище (рекомендовано)
**Windows (PowerShell):**
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2) Встановити залежності
```bash
pip install pygame pytmx
```

> За бажанням створити `requirements.txt`:
```text
pygame
pytmx
```

### 3) Запуск гри
Точка входу `main.py`:
```bash
python main.py
```

---

## Керування
- **→ / ←** — рух вправо/вліво
- **Space** — стрибок
- **R** — вихід з гри (або закрити вікно)

---

## Як працює рівень (Tiled / TMX)

### Обов’язкові шари/лейери в `.tmx`
- `ground_collision` — object layer з прямокутниками колізії землі/платформ  
- `bottle` — tile layer з пляшками (візуальна частина)  
- `bottle_collision` — object layer з прямокутниками колізії пляшок  

> У коді використовується `SCALE`, щоб колізії відповідали розміру тайла `pixel_size`.

---

## Основні модулі та логіка

### `Map` (`modules/map.py`)
Відповідає за:
- рендер мапи (`blit_cells`)
- побудову колізій землі (`create_collision`)
- колізії пляшок (`create_object_collision`)
- видалення пляшки з tile layer + object layer (`delete_tile`)

### `Sprite` (`modules/sprite.py`)
Базовий клас для `Player` і `Enemy`:
- гравітація (`gravity`)
- перевірки колізій зі стінами/платформами (`can_move_*`)
- анімація та напрямок (`animation`, `direction`)

### `Player` (`modules/player.py`)
- рух/стрибок
- скролінг карти (`move_map`)
- взаємодія з ворогом (отримання шкоди, “вбивство” ворога)
- збір пляшок (колізія + виклик `level.delete_tile()`)

### `Enemy` (`modules/enemy.py`)
- патрулює по X (від 0 до `ENEMY_PATH`)
- враховує зсув карти (`level.MOVE_MAP`)


---

## Автор
Навчальний проєкт для практики **Python + Pygame**, роботи з **TMX (Tiled)** та колізіями.

---
