# PP12546/Tiisu-Mahjong-MLP

## Resumen

7Neuu v4 es una red de política neuronal de pequeño tamaño desarrollada por PP12546 (DSH) para elegir descartes en Tiisu Mahjong (七子麻将), una variante de mahjong de escritorio para un solo jugador construida en torno a manos mínimas de 7 fu, declaraciones tipo call/riichi y partidas contra tres IAs. El modelo no es un LLM ni un transformer: es un perceptrón multicapa de tres capas (339 → 128 → 128 → 34) con activación ReLU y aproximadamente 64.000 parámetros, entrenado exclusivamente mediante self-play sobre el motor propio del proyecto.

La entrada son 339 características hechas a mano y normalizadas con z-score que describen el estado público de la mesa (ríos de descartes de los cuatro jugadores, melds, puntuaciones, honba, vientos de ronda y asiento) junto con la mano propia y un conjunto de patrones de mano (secuencias, tríos, parejas, tendencias flush/outside, combinaciones de tres colores y parejas de honores). La salida son 34 logits, uno por clase de ficha, y el descarte se selecciona por argmax.

Su relevancia es acotada pero clara: sirve como referencia reproducible de política de descarte entrenada por self-play en una variante no estándar de mahjong, con pesos en un JSON personalizado de 1,4 MB y licencia MIT. No compite con modelos de lenguaje ni con motores de mahjong de nivel experto; es una pieza de referencia dentro de una aplicación de escritorio en C#.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas: 339 → 128 → 128 → 34, activación ReLU |
| Parametros totales | ~64.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 339 características) |
| Tipos de cuantizacion | no disponible (pesos en JSON de precisión nativa) |
| Idiomas soportados | en (inglés; la model card incluye un resumen en chino) |
| Licencia | MIT |
| Formato de pesos | JSON personalizado (`policy_weights_v4.json`), 1.427.116 bytes |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa totalmente conectado de tres capas con activación ReLU, que mapea un vector de 339 características normalizadas a 34 logits de clase de ficha. El vector de entrada se divide en bloques: recuentos de fichas de la mano propia (0–33), ríos de descartes de los cuatro jugadores (34–169), melds de los cuatro jugadores (170–305), recuentos de grupos de melds (306–309), puntuaciones y diferencias de puntuación (310–317), honba (318), one-hot del viento de ronda (319–322), one-hot del viento de asiento (323–326) y características de patrón de mano (327–338). El modelo no observa el orden del muro ni las manos ocultas de los rivales: solo estado público y mano propia.

El entrenamiento se generó íntegramente con el motor del propio proyecto: 100.000 partidas de self-play con un 10 % de exploración mediante descartes legales aleatorios, lo que produjo 2.365.513 muestras. La recompensa combina la diferencia final de puntos con términos de call, shanten, misfire, deal-in, fold y lead-decay, normalizada con `tanh(raw / 20)`. Se aplicó label smoothing de 0,02 y la normalización z-score de características se almacena junto a los pesos. No se usaron datasets externos de MCR, Tenhou ni otras manos. El script de entrenamiento es `ml/train_policy_selfplay.py`.

## Capacidades

- Selección de descarte: elige una ficha de entre las 14 de la mano actual, devolviendo la clase de ficha con mayor logit.
- Modelado del estado público: incorpora ríos, melds, puntuaciones, honba y vientos de los cuatro jugadores.
- Detección de patrones de mano: secuencias, tríos, parejas, tendencias flush/outside, combinaciones de tres colores y parejas de honores.
- Integración en la app de escritorio mediante el cargador C# `NeuralPolicyAi.ChooseDiscard(context, weightsPath)`.
- Fallback controlado: si falta el archivo de pesos, la aplicación recurre a una IA que solo descarta y no contabiliza la partida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no aplica; el modelo no procesa lenguaje natural.

## Casos de uso

- Descarte asistido en la app de escritorio Tiisu Mahjong: el modelo se carga desde `%APPDATA%\TiisuMahjong\models\policy_weights_v4.json` y sustituye a la IA de descarte por defecto, mejorando la selección de ficha en cada turno.
- Referencia para investigación en políticas de descarte pequeñas: sirve como baseline reproducible para comparar variantes de arquitectura o de recompensa en self-play, dado que el pipeline y los pesos son públicos.
- Evaluación A/B de variantes de personalidad/rol: la model card indica que v4 se trata como referencia neutra frente a variantes experimentales, lo que permite medir el efecto de cambios en la política.
- Pruebas de integración del motor de juego: al ser un JSON con esquema documentado, se puede usar para validar el cargador C#, la normalización de características y el flujo de fallback.
- Docencia y divulgación sobre self-play: el tamaño reducido (64k parámetros) y el formato JSON legible permiten inspeccionar pesos y características en un entorno controlado.
- Desarrollo de la variante Tiisu Mahjong: el modelo actúa como oponente de referencia en partidas de un solo jugador contra cuatro IAs, ayudando a validar reglas de call, riichi y recuento de 7 fu.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Top-1 de validación (acuerdo con el teacher de self-play) | 0,947 | Mide imitación del teacher, no fuerza humana |
| Muestras de entrenamiento | 2.365.513 | Generadas con 100.000 partidas de self-play |
| Exploración aleatoria | 10 % | Descartes legales aleatorios durante self-play |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de mahjong) en la información disponible. El único dato de rendimiento es el top-1 de validación, que el propio autor advierte que no equivale a tasa de victoria.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos (1,4 MB en JSON) más el overhead del runtime; no requiere GPU.
- GPU recomendadas: no aplica; la inferencia es trivial en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: cargador C# incluido en la app de escritorio (`NeuralPolicyAi.ChooseDiscard`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del MLP, la inferencia por turno es del orden de microsegundos a milisegundos en CPU.
- Almacenamiento: 1.427.116 bytes para `policy_weights_v4.json`, con espejo de descarga en `hf-mirror.com`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 7Neuu v4 (PP12546/Tiisu-Mahjong-MLP) | MLP de política de descarte | ~64k | no aplica | MIT | Hugging Face, 0 descargas |
| Políticas de descarte de motores de mahjong de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de lenguaje para razonamiento sobre juegos | transformer | miles de millones | miles de tokens | variable | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (políticas de descarte para Tiisu Mahjong o variantes no estándar) en la documentación proporcionada. La comparación con LLM no es pertinente por diferencia de tarea, escala y formato.

## Limitaciones y advertencias

- Entrenado en una variante no estándar de mahjong (Tiisu Mahjong); no se debe asumir fuerza equivalente en riichi estándar.
- Solo elige descartes: las llamadas, melds, declaraciones de riichi/call y decisiones de victoria las gestiona la capa de reglas del juego.
- No modela psicología del oponente a largo plazo ni búsqueda completa del juego.
- El top-1 de validación (0,947) mide imitación del teacher de self-play, no tasa de victoria ni fuerza humana.
- Riesgo de sobreajuste al estilo del motor propio, ya que no se usaron datasets externos.
- Sesgos conocidos: no documentados explícitamente; al entrenarse solo con self-play del propio motor, hereda las limitaciones estratégicas de ese motor.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es elegir descartes subóptimos en estados poco representados.
- Licencia MIT permite uso comercial, pero la model card restringe el uso previsto a partidas offline para un jugador e investigación; no para juego online, apuestas con dinero real ni ocultación de información a los oponentes.
- Si falta el archivo de pesos, la app entra en modo de descarte simple y no contabiliza la partida, lo que puede alterar métricas de evaluación.
- Idiomas: solo inglés en la documentación; el resumen en chino de la model card no implica soporte multilingüe del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/PP12546/Tiisu-Mahjong-MLP
- Código fuente (app de escritorio C#): https://github.com/Pub-Polaris/Tiisu-Mahjong-CSharp
- Repositorio principal y reglas: https://github.com/Pub-Polaris/Tiisu-Mahjong-main
- Pipeline de entrenamiento: `docs/SELFPLAY_TRAINING.md` y `docs/ML-PROVENANCE.md` en el repositorio principal
- Espejo de descarga: `hf-mirror.com`
