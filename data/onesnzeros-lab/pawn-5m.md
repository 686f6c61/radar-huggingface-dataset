# onesnzeros-lab/pawn-5m

## Resumen

Pawn-5M es un transformer de ajedrez de 4.959.671 parámetros desarrollado por onesnzeros-lab que juega partidas en un único forward pass, sin búsqueda en árbol ni lookahead. Está construido sobre el proyecto `d3xvn/pawn` y sigue la línea de investigación "searchless chess", en la que una red neuronal aprende a predecir la mejor jugada directamente a partir de la posición del tablero, eliminando el coste computacional de Stockfish u otros motores clásicos durante la inferencia.

El modelo resuelve el problema de generar jugadas de calidad razonable con un coste de cómputo mínimo: 4,96 millones de parámetros permiten ejecutarlo en CPU y en hardware muy modesto. Su relevancia radica en que, con un tamaño reducido, alcanza un 81,83% de acierto en el benchmark de 10.000 puzzles de DeepMind, frente al 74,61% del baseline de 0,94M de parámetros, lo que demuestra que escalar un transformer searchless mejora sustancialmente la calidad táctica sin recurrir a búsqueda.

La arquitectura es un transformer pre-norm de 12 bloques con dimensión 192 y 6 cabezas de atención, con sesgo posicional relativo 2D específico del tablero y compresión por casilla aprendida. La longitud de contexto no está especificada en la información disponible, aunque por la naturaleza del dominio se infiere una secuencia fija correspondiente a las 64 casillas del tablero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm, 12 bloques, dim=192, 6 cabezas, QK-RMSNorm, SwiGLU 2x |
| Parámetros totales | 4.959.671 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors, bloques en bfloat16 y cabezas en float32) |
| Idiomas soportados | No aplica (modelo de ajedrez, sin capacidades de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo usa un backbone de 12 bloques transformer pre-norm con dimensión 192 y 6 cabezas de atención. Incorpora QK-RMSNorm y una MLP SwiGLU con factor de expansión 2x. La geometría de atención se modela con un sesgo posicional relativo 2D estático basado en diferencias de rango y columna `(Δrank, Δfile)`, más una compresión aprendida por casilla (GAB) con `gab_pool=6`, `gab_hidden=48` y 24 plantillas compartidas. Las cabezas son una política bilineal (`policy_dim=48`, 4.096 logits de pares `(from, to)`) y una cabeza de valor WDL de 3 clases (victoria, tablas, derrota), ambas en float32.

El entrenamiento se realizó durante 120.000 pasos con batch de 2.048, muestreando aproximadamente 245 millones de posiciones de un conjunto de 416,3 millones de evaluaciones únicas de Lichess con Stockfish. Se usaron bloques en bfloat16 y cabezas en float32, optimizadores Muon y AdamW, EMA con factor 0,995 cada 10 pasos y ponderación de agudeza táctica con `alpha=1.0`. No se menciona RLHF ni DPO, lo cual es coherente con un dominio de ajedrez sin interacción humana en lenguaje natural.

## Capacidades

- Predicción de la mejor jugada en un único forward pass, sin búsqueda en árbol ni lookahead.
- Política sobre 4.096 pares `(from, to)`, es decir, todas las jugadas legales codificables en el tablero.
- Evaluación de posición mediante cabeza WDL de 3 clases (victoria, tablas, derrota).
- Reconocimiento de patrones tácticos gracias a la ponderación de agudeza táctica durante el entrenamiento.
- Ejecución en CPU y en hardware de bajos recursos por su tamaño reducido.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Análisis táctico rápido en aplicaciones de ajedrez: el modelo evalúa una posición y devuelve la jugada recomendada en un solo forward pass, lo que permite integrarlo en interfaces interactivas sin el coste de un motor de búsqueda.
- Entrenamiento de jugadores principiantes e intermedios: con un 96,67% de acierto en puzzles de rating 800-1199 y un 90,70% en 1200-1599, puede usarse como tutor de táctica para niveles bajos y medios.
- Filtrado y etiquetado de puzzles: dado su rendimiento por bandas de rating, sirve para clasificar la dificultad de puzzles nuevos comparando la solución del modelo con la solución oficial.
- Benchmarking de investigación en searchless chess: al ser un modelo pequeño y reproducible con licencia MIT, es una referencia útil para comparar arquitecturas y estrategias de entrenamiento en esta línea.
- Inferencia en dispositivos embebidos o de bajo consumo: 4,96M de parámetros permiten desplegarlo en CPU, Raspberry Pi o móviles para aplicaciones de ajedrez offline.
- Generación de datasets sintéticos de jugadas: puede producir jugadas candidatas para posiciones masivas de forma rápida, útiles para preentrenar modelos mayores o para aumentar datasets de ajedrez.
- Módulo de evaluación rápida en pipelines de análisis de partidas: la cabeza WDL proporciona una estimación de resultado que puede combinarse con otras señales en herramientas de análisis post-partida.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark de 10.000 puzzles de DeepMind:

| Modelo | Parámetros | 10K puzzles | Mejor jugada Stockfish (val) |
|---|---:|---:|---:|
| `d3xvn/pawn` (baseline) | 0,94M | 74,61% | 53,90% |
| `onesnzeros-lab/pawn-5m` | 4,96M | 81,83% | 58,46% |

Precisión por banda de rating de puzzle:

| Banda de rating | Resueltos | Cantidad |
|---|---:|---:|
| 0-399 | 100,00% | 1 |
| 400-799 | 99,18% | 850 |
| 800-1199 | 96,67% | 2.886 |
| 1200-1599 | 90,70% | 2.485 |
| 1600-1999 | 76,81% | 1.923 |
| 2000-2399 | 52,04% | 1.372 |
| 2400-2799 | 21,71% | 479 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (4,96M de parámetros), y del orden de decenas de MB en cuantizaciones de 8 o 4 bits, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090 o A100 queda enormemente sobredimensionada. El modelo está pensado para CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna, y también en CPU.
- Opciones de despliegue: el quickstart oficial usa `pawn.model_torch.load` y `pawn.engine.Engine` en PyTorch sobre CPU o GPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de ajedrez.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos por posición en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | 10K puzzles | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `onesnzeros-lab/pawn-5m` | 4,96M | No disponible | 81,83% | MIT | Hugging Face |
| `d3xvn/pawn` | 0,94M | No disponible | 74,61% | No disponible | GitHub |
| Stockfish (motor clásico) | No aplica (búsqueda) | No aplica | No comparable directamente | GPLv3 | Descarga directa |

No se dispone de información sobre otros transformers de ajedrez searchless comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de dominio específico: solo predice jugadas de ajedrez y evaluaciones WDL; no genera texto ni mantiene conversaciones.
- Sin búsqueda: la calidad de juego está acotada por la política aprendida y no alcanza a motores clásicos con búsqueda en posiciones complejas.
- Rendimiento decreciente con la dificultad: cae al 52,04% en puzzles de rating 2000-2399 y al 21,71% en 2400-2799, por lo que no es fiable como analista de alto nivel.
- Sesgos de los datos: entrenado sobre evaluaciones de Stockfish en Lichess, puede heredar sesgos de ese motor y de la distribución de posiciones de Lichess.
- Riesgo de alucinación en el sentido de jugadas legales pero incorrectas: la política puede proponer jugadas legales con evaluación errónea en posiciones fuera de distribución.
- Sin datos sobre idiomas, contexto, cuantizaciones ni latencia, lo que limita la planificación de despliegues en producción.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias de las dependencias (`d3xvn/pawn`) y de los datos de entrenamiento (Lichess y Stockfish).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/onesnzeros-lab/pawn-5m
- Repositorio base: https://github.com/d3xvn/pawn
