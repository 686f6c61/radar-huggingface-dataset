# wm9kkk/Chessy-D1

## Resumen

Chessy D1 es un motor de ajedrez neuronal de 880.538 parámetros compartidos, desarrollado por el usuario wm9kkk a partir de los pesos de TinyPawn David v1 (obra de Xavier Tardy). El modelo evalúa posiciones de ajedrez y selecciona jugadas mediante una única llamada a un grafo ONNX que puntúa todos los movimientos legales de la posición actual. Su relevancia reside en que incluye directamente en el grafo un bucle de lookahead de una jugada (evaluación en lote de los dos candidatos mejor puntuados), por lo que no requiere un motor de ajedrez externo para jugar.

El repositorio distribuye únicamente la exportación Turbo en FP32 (D1Turbo.onnx), aunque la model card documenta también las variantes Original e INT8. La fuerza de juego estimada, medida contra Stockfish 19 limitado a 2.500 Elo y 15.000 nodos por jugada, es de 2.439 Elo aproximados con un intervalo de confianza del 95% de 2.380 a 2.497 para la variante Turbo. El modelo está pensado para inferencia en CPU: 5,64 ms de mediana por jugada en un Ryzen 7 5700X con un hilo y ONNX Runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal para ajedrez (TinyPawn David) exportada a grafo ONNX con atención relativa y lookahead integrado |
| Parámetros totales | 880.538 (compartidos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de tablero int64 de forma [1, 67] más movimientos [1, N]) |
| Tipos de cuantización | FP32 (D1Turbo.onnx, recomendada) e INT8 dinámica (D1Int8.onnx, documentada pero no incluida en el repo) |
| Idiomas soportados | Inglés (documentación y prompts de la model card) |
| Licencia | MIT (los pesos de TinyPawn y el arte de las piezas conservan sus licencias originales) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Chessy D1 reutiliza sin cambios los pesos de TinyPawn David v1, una red de 880.538 parámetros compartidos portada a PyTorch y exportada a ONNX. La innovación principal está en el grafo de despliegue, no en el entrenamiento: la exportación Turbo precalcula los desplazamientos de atención relativa y simplifica las operaciones de normalización para que el runtime de CPU pueda fusionar operaciones. La variante INT8 cuantiza dinámicamente las multiplicaciones de matrices.

El entrenamiento original corresponde íntegramente a TinyPawn David v1; no se realizó ningún entrenamiento nuevo para D1. La lógica de selección de jugadas se implementa como un lookahead de una jugada: cada candidato recibe el doble del cambio de logit de valor desde la perspectiva del bando que mueve, recortado antes de escalarlo a ±2,2. Además, una jugada desde una posición repetida recibe una penalización de seis puntos cuando la sigmoide raíz supera 0,58. El grafo recibe un tablero int64 de forma [1, 67] y movimientos [1, N], y devuelve puntuaciones en el orden de los movimientos legales; las subpromociones están enmascaradas.

## Capacidades

- Evaluación de posiciones de ajedrez estándar no terminales y generación de jugadas legales.
- Lookahead de una jugada integrado en ONNX: puntúa la posición, juega internamente los dos candidatos mejor clasificados y evalúa ambos tableros resultantes en lote.
- Gestión de repeticiones mediante penalización configurable según la sigmoide raíz.
- Enmascarado de subpromociones.
- Ejecución en CPU sin motor de ajedrez externo ni dependencias de GPU.
- No incluye capacidades de lenguaje natural, visión, audio, tool calling ni razonamiento multi-paso; es exclusivamente un motor de ajedrez.
- Idiomas: únicamente inglés en la documentación y los ejemplos.

## Casos de uso

- Motor de ajedrez embebido en aplicaciones de escritorio o web: al ejecutarse en CPU con 5,64 ms por jugada en un Ryzen 7 5700X y un hilo, puede integrarse en clientes ligeros sin GPU ni dependencias de Stockfish.
- Análisis de partidas y ejercicios de táctica en plataformas educativas: el modelo puntúa posiciones y propone jugadas legales, útil para corrección automática de problemas de ajedrez.
- Bots de ajedrez en servidores o servicios en la nube con presupuesto reducido: el tamaño de 880.538 parámetros y el formato ONNX permiten desplegar muchas instancias concurrentes en CPU.
- Evaluación comparativa de motores neuronales: sirve como referencia reproducible frente a Pawn (d3xvn/pawn) y otras redes pequeñas, con métricas de concordancia de jugadas documentadas (133/133 en Turbo frente a la original).
- Generación de datos de partidas para entrenamiento o benchmarking: al jugar de forma autónoma contra otros modelos (se documenta una victoria contra Pawn con 31. Qh8#), puede producir partidas etiquetadas.
- Integración en pipelines de pruebas de motores: el grafo ONNX acepta entradas deterministas ([1, 67] y [1, N]) y devuelve puntuaciones en orden, lo que facilita la validación automatizada en CI.

## Benchmarks y rendimiento

| Exportación | Victorias / Empates / Derrotas | Puntuación | Elo aproximado | IC 95% |
|---|---|---|---|---|
| Original | 21 / 35 / 64 | 32,08% | 2370 | 2313 - 2420 |
| Turbo | 32 / 35 / 53 | 41,25% | 2439 | 2380 - 2497 |
| Int8 | 28 / 29 / 63 | 35,42% | 2396 | 2335 - 2453 |

Las pruebas se realizaron contra Stockfish 19 con UCI_LimitStrength activado, UCI_Elo 2500 y 15.000 nodos por jugada, con 120 partidas desde 60 aperturas y colores invertidos. Los intervalos se solapan, por lo que estos datos no demuestran que la optimización mejore la fuerza.

| Archivo | Mediana CPU, 1 hilo | Mismas jugadas que la original |
|---|---:|---:|
| Swift.onnx (D1 original) | 8,56 ms | referencia |
| D1Turbo.onnx | 5,64 ms | 133/133 |
| D1Int8.onnx | 4,72 ms | 119/133 |

Medido en Ryzen 7 5700X con ONNX Runtime CPU, batch uno, excluyendo la preparación de la entrada. En un enfrentamiento FP32 separado, Swift obtuvo un 73,30% contra Pawn en 500 aperturas con colores invertidos (570 victorias, 326 empates, 104 derrotas); con la misma regla de repetición activada en Pawn, el resultado fue del 71,55%.

## Requisitos de hardware

- VRAM: no aplica; la inferencia está pensada para CPU (ONNX Runtime CPU).
- GPU recomendadas: no disponibles; el diseño prioriza ejecución en CPU.
- ¿Cabe en GPU consumer? Sí, aunque no es el escenario previsto; con 880.538 parámetros el modelo ocupa unos pocos megabytes.
- Opciones de despliegue: ONNX Runtime (CPU), con dependencias numpy, python-chess y onnxruntime. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: mediana de 5,64 ms por jugada con D1Turbo.onnx en un hilo de Ryzen 7 5700X; 4,72 ms con D1Int8.onnx; 8,56 ms con la exportación original. No se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuerza / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chessy D1 (Turbo) | 880.538 | Entrada tablero [1, 67] + movimientos [1, N] | ~2439 Elo vs Stockfish 19 limitado; 5,64 ms/jugada en CPU | MIT | Hugging Face (wm9kkk/Chessy-D1) |
| Pawn (d3xvn/pawn) | No disponible | No disponible | Referencia de comparación: Swift le ganó 73,30% en 500 aperturas | No disponible en la información proporcionada | Hugging Face (d3xvn/pawn) |
| TinyPawn David v1 | 880.538 (compartidos) | No disponible | Base de Chessy D1; sin entrenamiento nuevo | No disponible en la información proporcionada | GitHub (Xtardy/tinypawn) |
| Stockfish 19 (limitado) | No disponible | No disponible | UCI_Elo 2500 y 15.000 nodos por jugada como referencia de calibración | No disponible en la información proporcionada | Referencia externa |

## Limitaciones y advertencias

- Solo admite posiciones estándar no terminales; el adaptador debe mantener el historial del tablero para gestionar repeticiones.
- Las subpromociones están enmascaradas: el modelo no las considera.
- La cuantización INT8 puede cambiar decisiones (119/133 jugadas coincidentes con la original frente a 133/133 en Turbo).
- Los intervalos de confianza de Elo se solapan; los tests no establecen que la optimización mejore la fuerza.
- Las estimaciones de Elo son relativas a Stockfish 19 limitado y no miden ratings FIDE ni en línea.
- La muestra de concordancia de jugadas es pequeña, según la propia model card.
- No se realizó entrenamiento nuevo: los sesgos y limitaciones de TinyPawn David v1 se heredan íntegramente.
- El arte de las piezas (Cburnett) tiene licencia CC BY-SA 3.0 y conserva su propia licencia, distinta de la MIT del modelo.
- Es un motor de ajedrez, no un modelo de lenguaje: no genera texto ni responde a prompts.
- No se publican resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K); solo existen evaluaciones de ajedrez descritas arriba.

## Enlaces

- Hugging Face: https://huggingface.co/wm9kkk/Chessy-D1
- TinyPawn David v1 (release): https://github.com/Xtardy/tinypawn/releases/tag/v1
- Pawn (d3xvn/pawn): https://huggingface.co/d3xvn/pawn
- Arte de piezas Cburnett (lichess-org/lila): https://github.com/lichess-org/lila/tree/master/public/piece/cburnett
- Licencia CC BY-SA 3.0 del arte: https://creativecommons.org/licenses/by-sa/3.0/
