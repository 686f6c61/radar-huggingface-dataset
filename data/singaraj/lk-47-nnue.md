# Singaraj/lk-47-nnue

## Resumen

LK-47 NNUE (`lk47-400.bin`) es un conjunto de pesos de red neuronal para evaluación de posiciones de ajedrez, diseñado específicamente para el motor de ajedrez LK-47, un motor UCI escrito desde cero en Rust que declara alcanzar aproximadamente 3393 Elo. No se trata de un modelo de lenguaje: es una red neuronal eficiente (NNUE, *Efficiently Updatable Neural Network*) que sustituye la función de evaluación heurística clásica de un motor de ajedrez por una red entrenada sobre millones de posiciones.

La arquitectura es compacta y está optimizada para inferencia de altísima frecuencia dentro de una búsqueda alfa-beta: `(768 x 4 -> 1024) x 2 -> 8` con activación SCReLU, cuantizada a enteros de 16 bits y con un tamaño de fichero de solo 6,1 MB. Se entrena con un trainer en Rust construido sobre la librería `bullet` y consume datos en formato binpack generados por Stockfish.

Su relevancia radica en que demuestra que un motor con recursos de entrenamiento modestos (unas 9,9 horas de GPU en Tesla T4 gratuitas de Kaggle) puede competir en el rango de 3300-3400 Elo CCRL, y en que el formato de pesos y el código del motor son abiertos (licencia MIT), lo que permite reproducir el entrenamiento y auditar el binario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NNUE SCReLU `(768 x 4 -> 1024) x 2 -> 8` |
| Parámetros totales | no disponible (pesos cuantizados a i16; fichero de 6,1 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (evaluación de posiciones de ajedrez, no modelo de lenguaje) |
| Tipos de cuantización | enteros i16 con `QA = 255`, `QB = 64`, `SCALE = 400` |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | binario propietario `.bin` (`lk47-400.bin`), cargable por el motor LK-47 |

## Arquitectura y entrenamiento

La red es una NNUE con dos perspectivas (una por color), cada una con una capa de entrada de `768 x 4` características correspondientes a 4 *buckets* de posición del rey reflejados, una capa oculta de 1024 neuronas por lado con activación SCReLU y una salida con 8 *buckets* según el recuento de piezas (`(pieces - 2) / 4`). Los pesos están cuantizados a enteros de 16 bits, lo que reduce el tamaño a 6,1 MB y acelera la inferencia incremental durante la búsqueda, requisito crítico en motores de ajedrez.

El entrenamiento se realizó con un trainer propio en Rust sobre la librería `bullet`, durante aproximadamente 9,9 horas de GPU en instancias Tesla T4 gratuitas de Kaggle, con 400 *superbatches* y una función de pérdida WDL con peso 0,2. Los datos de entrenamiento son ficheros binpack de Stockfish (`test80-2022-08-aug-16tb7p.v6-dd.min.binpack`, `farseerT76.binpack`, `farseerT74.binpack`) distribuidos bajo la licencia Open Database License (ODbL) v1.0.

## Capacidades

- Evaluación estática de posiciones de ajedrez con precisión de nivel maestro/GM, sustituyendo la función de evaluación heurística del motor.
- Integración con el motor LK-47 mediante la opción UCI `EvalFile`, permitiendo cargar los pesos en tiempo de ejecución.
- Inferencia incremental eficiente: la estructura NNUE permite actualizar solo las características afectadas por cada movimiento, lo que mantiene el coste por nodo muy bajo.
- Soporte de búsqueda alfa-beta con *buckets* de rey y de recuento de piezas, lo que mejora la especialización por fase de partida.
- No soporta *tool calling*, agentes, visión, audio ni generación de texto: su dominio es exclusivamente el ajedrez.
- Compatible con el protocolo UCI estándar a través del motor anfitrión.

## Casos de uso

- **Motor de ajedrez para análisis de partidas**: cargar `lk47-400.bin` en LK-47 y usar el motor como analizador en GUI como Arena, CuteChess o BanksiaGUI para revisar partidas propias o de terceros con evaluaciones a profundidad alta.
- **Entrenamiento de jugadores**: emplear el motor como sparring en modo de fuerza limitada (si el motor lo permite) o como referencia de evaluación para estudiar posiciones críticas de aperturas y finales.
- **Investigación en evaluación de ajedrez**: el código del motor y el trainer son abiertos, lo que permite reproducir el entrenamiento, modificar la arquitectura NNUE y medir el impacto en Elo con el framework de *match* incluido.
- **Benchmarking de hardware**: al ser un motor ligero (6,1 MB de pesos, 16 MB de hash en las pruebas), sirve para comparar rendimiento de CPU y de compilación con `target-cpu=x86-64-v3` en distintas máquinas.
- **Desarrollo de motores derivados**: al estar bajo licencia MIT, se puede integrar la red en otros motores compatibles con el formato binario o adaptar el trainer para generar pesos propios a partir de binpacks de Stockfish.
- **Competiciones de motores**: participar en torneos CCRL, CEDR o ligas locales con un motor de código abierto de ~3393 Elo, útil para categorías intermedias y para probar variantes de búsqueda.
- **Educación en NNUE**: estudiar una implementación completa y compacta de NNUE en Rust, desde la generación de datos hasta la cuantización y la integración UCI, como material docente.

## Benchmarks y rendimiento

| Versión | Oponente / Evento | Condiciones | Resultado |
|---|---|---|---|
| LK-47 1.0 | 8 motores con rating CCRL | `8+0.08`, 1 hilo, 16 MB hash | ~3376 Elo CCRL 40/15 (estimado) |
| LK-47 1.0 | Critter 1.6a | `3+3`, 1 hilo, 64 MB hash, 400 partidas | 85,6 % (314V 57T 29D) |
| LK-47 1.0 | CEDR Examination (2026-10-23) | `3+3`, Ryzen 9 6900HX | 7.º de 14, 29,0 / 46 (63,04 %) |
| LK-47 1.0 | CEDR Challenger Group E (2026-11-11) | `3+3`, Ryzen 9 6900HX | 18.º, 6,5 / 11 (59,1 %) |
| LK-47 1.1 | LK-47 1.0 | `8+0.08`, 1 hilo, 16 MB hash, 2122 partidas | +12,12 ± 8,22 Elo (~3393 CCRL) |
| LK-47 1.1 | Stockfish 19 (fuerza completa) | `8+0.08`, 1 hilo, 16 MB hash, 100 partidas | 2V 15T 83D (-391,57 ± 83,10 Elo) |

## Requisitos de hardware

- **VRAM**: no aplica; la inferencia se ejecuta en CPU. El fichero de pesos ocupa 6,1 MB y el motor usa típicamente 16 MB de tabla hash en las pruebas reportadas.
- **CPU**: cualquier x86-64 con soporte de `x86-64-v3` (AVX2) para la compilación recomendada; también puede compilarse para otras arquitecturas ajustando `RUSTFLAGS`.
- **GPU**: no se requiere GPU para inferencia; solo se usó GPU (Tesla T4) para el entrenamiento.
- **Cabe en hardware de consumo**: sí, en cualquier PC de escritorio o portátil moderno; el cuello de botella es la CPU, no la memoria.
- **Despliegue**: el motor se compila con Cargo (`cargo build --release`) y se ejecuta como binario UCI nativo; se integra en GUIs de ajedrez compatibles con UCI (Arena, CuteChess, BanksiaGUI, Nibbler).
- **Latencia y throughput**: no se han publicado medidas de nodos por segundo (NPS) en la información disponible; el rendimiento depende de la CPU y de la profundidad de búsqueda configurada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Elo aproximado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LK-47 NNUE (`lk47-400.bin`) | NNUE para motor LK-47 (Rust) | 6,1 MB | ~3393 CCRL | MIT | Hugging Face + GitHub |
| Stockfish NNUE | NNUE para Stockfish (C++) | ~40 MB (red grande) | >3600 CCRL | GPLv3 | GitHub oficial |
| Berserk NNUE | NNUE para Berserk (C) | no disponible | ~3400 CCRL | MIT | GitHub |
| Critter 1.6a | Motor clásico (sin NNUE) | no disponible | ~3100 CCRL | GPLv3 | Sitio del autor |

La comparación con Stockfish no es directa: LK-47 usa una red mucho más pequeña y un motor con menos optimizaciones, lo que explica la diferencia de ~390 Elo en el *match* directo. Frente a Critter 1.6a, el resultado del 85,6 % sugiere una superioridad clara del enfoque NNUE moderno sobre motores clásicos de generación anterior.

## Limitaciones y advertencias

- **Sesgos de los datos**: los binpacks de Stockfish pueden heredar sesgos de estilo de juego y de aperturas sobrerrepresentadas; el motor podría ser menos preciso en posiciones atípicas o de ajedrez variante.
- **Riesgo de alucinación**: no aplica en el sentido de modelos de lenguaje, pero la red puede evaluar incorrectamente posiciones fuera de la distribución de entrenamiento (por ejemplo, con material muy desequilibrado o reglas no estándar).
- **Dependencia del motor**: los pesos solo funcionan con LK-47 (o motores que implementen exactamente la misma arquitectura y formato); no son portables a Stockfish ni a otros motores sin conversión.
- **Licencia**: MIT permite uso comercial y modificación, pero los datos de entrenamiento están bajo ODbL v1.0, lo que impone obligaciones de atribución y *share-alike* sobre la base de datos derivada; conviene revisar el fichero `NOTICE` antes de redistribuir.
- **Madurez**: el repositorio tiene 0 descargas y 0 *likes* en el momento de la consulta, y el proyecto es muy reciente (creado en diciembre de 2026); no hay historial de mantenimiento a largo plazo.
- **Idioma y contexto**: no aplica; el modelo no procesa texto ni mantiene contexto conversacional.
- **Producción**: para uso en torneos oficiales conviene verificar la elegibilidad del motor y la versión exacta de los pesos, ya que pequeñas variaciones de red pueden alterar el Elo declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Singaraj/lk-47-nnue
- Repositorio del motor LK-47: https://github.com/LK-maker-007/Underdog-src
- Librería `bullet` (trainer): https://github.com/jw1912/bullet
- Dataset de binpacks de Stockfish: https://huggingface.co/datasets/official-stockfish/master-binpacks
- CEDR Examination (2026-10-23): https://chessengines.blogspot.com/2026/10/new-chess-engines-examination-by-chess.html
- CEDR Challenger Group E (2026-11-11): https://chessengines.blogspot.com/2026/11/ravager-3-wins-challenger-group-e.html
