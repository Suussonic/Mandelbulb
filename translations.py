"""UI translations, registered through bpy.app.translations.

Every msgid must match, character for character, the English string used in
__init__.py. English is the source language and needs no entry.
"""

LANGUAGES = (
    "fr_FR", "es", "de_DE", "it_IT", "pt_BR", "ru_RU", "ja_JP", "zh_HANS",
)

# msgid -> translations in the same order as LANGUAGES
_STRINGS = {
    # ── Properties ───────────────────────────────────────────────────────────
    "Resolution": (
        "Résolution", "Resolución", "Auflösung", "Risoluzione", "Resolução",
        "Разрешение", "解像度", "分辨率",
    ),
    "Number of voxels per axis (NxNxN). Warning: 64³ = 262,144 cells, 128³ = 2M": (
        "Nombre de voxels par axe (NxNxN). Attention : 64³ = 262 144 cellules, 128³ = 2M",
        "Número de vóxeles por eje (NxNxN). Atención: 64³ = 262.144 celdas, 128³ = 2M",
        "Anzahl der Voxel pro Achse (NxNxN). Achtung: 64³ = 262.144 Zellen, 128³ = 2 Mio.",
        "Numero di voxel per asse (NxNxN). Attenzione: 64³ = 262.144 celle, 128³ = 2M",
        "Número de voxels por eixo (NxNxN). Atenção: 64³ = 262.144 células, 128³ = 2M",
        "Количество вокселей на ось (NxNxN). Внимание: 64³ = 262 144 ячеек, 128³ = 2 млн",
        "軸あたりのボクセル数 (NxNxN)。注意: 64³ = 262,144 セル、128³ = 200万セル",
        "每个轴上的体素数量 (NxNxN)。注意：64³ = 262,144 个单元，128³ = 200 万个",
    ),
    "Grid Size": (
        "Taille de la grille", "Tamaño de la cuadrícula", "Rastergröße",
        "Dimensione griglia", "Tamanho da grade", "Размер сетки",
        "グリッドサイズ", "网格大小",
    ),
    "Half-width of the evaluated volume (Blender units)": (
        "Demi-largeur du volume évalué (unités Blender)",
        "Semiancho del volumen evaluado (unidades de Blender)",
        "Halbe Breite des ausgewerteten Volumens (Blender-Einheiten)",
        "Metà larghezza del volume valutato (unità Blender)",
        "Meia largura do volume avaliado (unidades do Blender)",
        "Половина ширины вычисляемого объёма (единицы Blender)",
        "評価するボリュームの半幅 (Blender単位)",
        "被计算体积的半宽 (Blender 单位)",
    ),
    "Power": (
        "Puissance", "Potencia", "Potenz", "Potenza", "Potência",
        "Степень", "べき乗", "幂",
    ),
    "Exponent of the White-Nylander formula (8 = classic Mandelbulb, 2 = Mandelbrot shape, non-integer values = exotic shapes)": (
        "Exposant de la formule de White-Nylander (8 = Mandelbulb classique, 2 = forme de Mandelbrot, valeurs non entières = formes exotiques)",
        "Exponente de la fórmula de White-Nylander (8 = Mandelbulb clásico, 2 = forma de Mandelbrot, valores no enteros = formas exóticas)",
        "Exponent der White-Nylander-Formel (8 = klassische Mandelbulb, 2 = Mandelbrot-Form, nicht ganzzahlige Werte = exotische Formen)",
        "Esponente della formula di White-Nylander (8 = Mandelbulb classico, 2 = forma di Mandelbrot, valori non interi = forme esotiche)",
        "Expoente da fórmula de White-Nylander (8 = Mandelbulb clássico, 2 = forma de Mandelbrot, valores não inteiros = formas exóticas)",
        "Показатель степени формулы Уайта — Нильсона (8 = классическая Мандельбульб, 2 = форма Мандельброта, нецелые значения = экзотические формы)",
        "White-Nylander式の指数 (8 = 標準のMandelbulb、2 = マンデルブロ形状、非整数 = 特殊な形状)",
        "White-Nylander 公式的指数 (8 = 经典 Mandelbulb，2 = 曼德博形状，非整数值 = 奇异形状)",
    ),
    "Max Iterations": (
        "Itérations max", "Iteraciones máx.", "Max. Iterationen",
        "Iterazioni max", "Iterações máx.", "Макс. итераций",
        "最大反復回数", "最大迭代次数",
    ),
    "Maximum number of iterations before deciding whether a point belongs to the set": (
        "Nombre maximal d'itérations avant de décider si un point appartient à l'ensemble",
        "Número máximo de iteraciones antes de decidir si un punto pertenece al conjunto",
        "Maximale Anzahl an Iterationen, bevor entschieden wird, ob ein Punkt zur Menge gehört",
        "Numero massimo di iterazioni prima di stabilire se un punto appartiene all'insieme",
        "Número máximo de iterações antes de decidir se um ponto pertence ao conjunto",
        "Максимальное число итераций, после которого определяется принадлежность точки множеству",
        "点が集合に属するかどうかを判定するまでの最大反復回数",
        "判定某个点是否属于该集合之前的最大迭代次数",
    ),
    "Bailout Radius": (
        "Rayon d'échappement", "Radio de escape", "Abbruchradius",
        "Raggio di fuga", "Raio de escape", "Радиус выхода",
        "脱出半径", "逃逸半径",
    ),
    "Distance beyond which the sequence is considered divergent. Standard value: 2.0": (
        "Distance au-delà de laquelle la suite est considérée comme divergente. Valeur standard : 2.0",
        "Distancia a partir de la cual la secuencia se considera divergente. Valor estándar: 2.0",
        "Abstand, ab dem die Folge als divergent gilt. Standardwert: 2.0",
        "Distanza oltre la quale la successione è considerata divergente. Valore standard: 2.0",
        "Distância além da qual a sequência é considerada divergente. Valor padrão: 2.0",
        "Расстояние, за которым последовательность считается расходящейся. Стандартное значение: 2.0",
        "この距離を超えると数列は発散とみなされます。標準値: 2.0",
        "超过该距离后序列被视为发散。标准值：2.0",
    ),
    "Julia Mode": (
        "Mode Julia", "Modo Julia", "Julia-Modus", "Modalità Julia",
        "Modo Julia", "Режим Жюлиа", "ジュリアモード", "朱利亚模式",
    ),
    "In Julia mode, c is fixed by julia_c instead of being equal to the evaluated point's position": (
        "En mode Julia, c est fixé par julia_c au lieu d'être égal à la position du point évalué",
        "En modo Julia, c se fija con julia_c en lugar de ser igual a la posición del punto evaluado",
        "Im Julia-Modus wird c durch julia_c festgelegt, statt der Position des ausgewerteten Punkts zu entsprechen",
        "In modalità Julia, c è fissato da julia_c invece di essere uguale alla posizione del punto valutato",
        "No modo Julia, c é fixado por julia_c em vez de ser igual à posição do ponto avaliado",
        "В режиме Жюлиа c задаётся значением julia_c, а не равно положению вычисляемой точки",
        "ジュリアモードでは、c は評価点の位置ではなく julia_c で固定されます",
        "在朱利亚模式下，c 由 julia_c 固定，而不是等于被计算点的位置",
    ),
    "Julia Constant (c)": (
        "Constante de Julia (c)", "Constante de Julia (c)",
        "Julia-Konstante (c)", "Costante di Julia (c)",
        "Constante de Julia (c)", "Константа Жюлиа (c)",
        "ジュリア定数 (c)", "朱利亚常数 (c)",
    ),
    "Constant c used in Julia mode": (
        "Constante c utilisée en mode Julia",
        "Constante c usada en el modo Julia",
        "Im Julia-Modus verwendete Konstante c",
        "Costante c usata in modalità Julia",
        "Constante c usada no modo Julia",
        "Константа c, используемая в режиме Жюлиа",
        "ジュリアモードで使用する定数 c",
        "朱利亚模式中使用的常数 c",
    ),
    "Offset": (
        "Décalage", "Desfase", "Versatz", "Scostamento", "Deslocamento",
        "Смещение", "オフセット", "偏移",
    ),
    "Translation of the evaluation point (zone exploration)": (
        "Translation du point d'évaluation (exploration de zone)",
        "Traslación del punto de evaluación (exploración de zonas)",
        "Verschiebung des Auswertungspunkts (Bereichserkundung)",
        "Traslazione del punto di valutazione (esplorazione di zone)",
        "Translação do ponto de avaliação (exploração de zonas)",
        "Смещение точки вычисления (исследование областей)",
        "評価点の移動 (領域の探索)",
        "计算点的平移 (区域探索)",
    ),
    "Twist": (
        "Torsion", "Torsión", "Verdrehung", "Torsione", "Torção",
        "Скручивание", "ツイスト", "扭曲",
    ),
    "Progressive rotation at each iteration (spirals)": (
        "Rotation progressive à chaque itération (spirales)",
        "Rotación progresiva en cada iteración (espirales)",
        "Fortschreitende Rotation bei jeder Iteration (Spiralen)",
        "Rotazione progressiva a ogni iterazione (spirali)",
        "Rotação progressiva a cada iteração (espirais)",
        "Постепенное вращение на каждой итерации (спирали)",
        "反復ごとに徐々に回転します (螺旋)",
        "每次迭代逐步旋转 (螺旋)",
    ),
    "Smooth Normals": (
        "Normales lissées", "Normales suaves", "Glatte Normalen",
        "Normali smussate", "Normais suaves", "Сглаженные нормали",
        "スムーズ法線", "平滑法线",
    ),
    "Enable smooth shading on all faces": (
        "Active l'ombrage lisse sur toutes les faces",
        "Activa el sombreado suave en todas las caras",
        "Aktiviert glatte Schattierung für alle Flächen",
        "Attiva l'ombreggiatura smussata su tutte le facce",
        "Ativa o sombreamento suave em todas as faces",
        "Включает плавное затенение для всех граней",
        "すべての面でスムーズシェーディングを有効にします",
        "对所有面启用平滑着色",
    ),
    "Iso Level": (
        "Niveau iso", "Nivel iso", "Iso-Level", "Livello iso",
        "Nível iso", "Изоуровень", "等値レベル", "等值水平",
    ),
    "SDF isosurface level to extract (0.0 = exact surface, positive = inflated surface, negative = shrunk surface)": (
        "Niveau d'isosurface SDF à extraire (0.0 = surface exacte, positif = surface gonflée, négatif = surface rétrécie)",
        "Nivel de isosuperficie SDF a extraer (0.0 = superficie exacta, positivo = superficie inflada, negativo = superficie reducida)",
        "Zu extrahierende SDF-Isofläche (0.0 = exakte Oberfläche, positiv = aufgeblähte Oberfläche, negativ = geschrumpfte Oberfläche)",
        "Livello di isosuperficie SDF da estrarre (0.0 = superficie esatta, positivo = superficie gonfiata, negativo = superficie ridotta)",
        "Nível de isosuperfície SDF a extrair (0.0 = superfície exata, positivo = superfície inflada, negativo = superfície reduzida)",
        "Уровень изоповерхности SDF для извлечения (0.0 = точная поверхность, положительный = раздутая, отрицательный = сжатая)",
        "抽出するSDF等値面のレベル (0.0 = 正確な表面、正 = 膨張した表面、負 = 収縮した表面)",
        "要提取的 SDF 等值面水平 (0.0 = 精确表面，正值 = 膨胀表面，负值 = 收缩表面)",
    ),

    # ── Operators ────────────────────────────────────────────────────────────
    "Add Mandelbulb": (
        "Ajouter un Mandelbulb", "Añadir Mandelbulb", "Mandelbulb hinzufügen",
        "Aggiungi Mandelbulb", "Adicionar Mandelbulb", "Добавить Mandelbulb",
        "Mandelbulbを追加", "添加 Mandelbulb",
    ),
    "Creates a new Mandelbulb object in the scene.": (
        "Crée un nouvel objet Mandelbulb dans la scène.",
        "Crea un nuevo objeto Mandelbulb en la escena.",
        "Erstellt ein neues Mandelbulb-Objekt in der Szene.",
        "Crea un nuovo oggetto Mandelbulb nella scena.",
        "Cria um novo objeto Mandelbulb na cena.",
        "Создаёт в сцене новый объект Mandelbulb.",
        "シーンに新しいMandelbulbオブジェクトを作成します。",
        "在场景中创建一个新的 Mandelbulb 物体。",
    ),
    "Regenerate Mandelbulb": (
        "Régénérer le Mandelbulb", "Regenerar Mandelbulb",
        "Mandelbulb neu erzeugen", "Rigenera Mandelbulb",
        "Regenerar Mandelbulb", "Пересоздать Mandelbulb",
        "Mandelbulbを再生成", "重新生成 Mandelbulb",
    ),
    "Forces regeneration of the active Mandelbulb.": (
        "Force la régénération du Mandelbulb actif.",
        "Fuerza la regeneración del Mandelbulb activo.",
        "Erzwingt die Neuerzeugung der aktiven Mandelbulb.",
        "Forza la rigenerazione del Mandelbulb attivo.",
        "Força a regeneração do Mandelbulb ativo.",
        "Принудительно пересоздаёт активный Mandelbulb.",
        "アクティブなMandelbulbを強制的に再生成します。",
        "强制重新生成活动的 Mandelbulb。",
    ),

    # ── UI ───────────────────────────────────────────────────────────────────
    "Mandelbulb Fractal": (
        "Fractale Mandelbulb", "Fractal Mandelbulb", "Mandelbulb-Fraktal",
        "Frattale Mandelbulb", "Fractal Mandelbulb", "Фрактал Mandelbulb",
        "Mandelbulbフラクタル", "Mandelbulb 分形",
    ),
    "SDF Grid": (
        "Grille SDF", "Cuadrícula SDF", "SDF-Raster", "Griglia SDF",
        "Grade SDF", "Сетка SDF", "SDFグリッド", "SDF 网格",
    ),
    "Mandelbulb Formula": (
        "Formule du Mandelbulb", "Fórmula de Mandelbulb", "Mandelbulb-Formel",
        "Formula del Mandelbulb", "Fórmula do Mandelbulb",
        "Формула Mandelbulb", "Mandelbulbの式", "Mandelbulb 公式",
    ),
    "Distortion": (
        "Distorsion", "Distorsión", "Verzerrung", "Distorsione", "Distorção",
        "Искажение", "ディストーション", "畸变",
    ),
    "Surface Nets": (
        "Surface Nets", "Surface Nets", "Surface Nets", "Surface Nets",
        "Surface Nets", "Surface Nets", "サーフェスネット", "Surface Nets",
    ),

    # ── Reports ──────────────────────────────────────────────────────────────
    "Mandelbulb generated ({N}³ = {voxels} voxels)": (
        "Mandelbulb généré ({N}³ = {voxels} voxels)",
        "Mandelbulb generado ({N}³ = {voxels} vóxeles)",
        "Mandelbulb erzeugt ({N}³ = {voxels} Voxel)",
        "Mandelbulb generato ({N}³ = {voxels} voxel)",
        "Mandelbulb gerado ({N}³ = {voxels} voxels)",
        "Mandelbulb создан ({N}³ = {voxels} вокселей)",
        "Mandelbulbを生成しました ({N}³ = {voxels} ボクセル)",
        "已生成 Mandelbulb ({N}³ = {voxels} 个体素)",
    ),
    "Please select a Mandelbulb object": (
        "Veuillez sélectionner un objet Mandelbulb",
        "Seleccione un objeto Mandelbulb",
        "Bitte ein Mandelbulb-Objekt auswählen",
        "Selezionare un oggetto Mandelbulb",
        "Selecione um objeto Mandelbulb",
        "Выберите объект Mandelbulb",
        "Mandelbulbオブジェクトを選択してください",
        "请选择一个 Mandelbulb 物体",
    ),
    "Mandelbulb regenerated": (
        "Mandelbulb régénéré", "Mandelbulb regenerado",
        "Mandelbulb neu erzeugt", "Mandelbulb rigenerato",
        "Mandelbulb regenerado", "Mandelbulb пересоздан",
        "Mandelbulbを再生成しました", "已重新生成 Mandelbulb",
    ),
}


def _build():
    result = {locale: {} for locale in LANGUAGES}
    for msgid, texts in _STRINGS.items():
        assert len(texts) == len(LANGUAGES), msgid
        for locale, text in zip(LANGUAGES, texts):
            result[locale][("*", msgid)] = text
    return result


translations_dict = _build()
