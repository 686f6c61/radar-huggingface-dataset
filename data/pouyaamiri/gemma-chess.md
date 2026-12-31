# PouyaAmiri/gemma-chess

## Resumen

`PouyaAmiri/gemma-chess` es una colección de modelos Gemma ajustados finamente (fine-tuning) para jugar al ajedrez, desarrollada por PouyaAmiri sobre el modelo base `google/gemma-3-270m` (y una variante sobre `google/gemma-4-E2B`). El entrenamiento se realizó a partir de posiciones anotadas por Stockfish extraídas de ChessBench (repositorio `google-deepmind/searchless_chess`, un proyecto de DeepMind para jugar al ajedrez sin búsqueda). El objetivo es evaluar cómo de lejos puede llegar un modelo de lenguaje de solo 270 millones de parámetros cuando se especializa en una tarea estructurada: predecir movimientos legales a partir de una posición dada en formato FEN.

El repositorio agrupa varias carpetas con enfoques distintos de representación (de `e1` a `e5`), con un Elo estimado contra Stockfish que oscila entre 1402 y 2081 según la variante. La propuesta técnica más destacable es la de los modelos `e4` y `e5`, que sustituyen el tokenizador de Gemma por un vocabulario específico de ajedrez de 2074 tokens (movimientos y FEN) y aplican RL consciente del mate y estimación de valores de acción. El modelo más fuerte de la colección, `270m-e5`, alcanza un Elo estimado de 2081 con evitación de tablas.

Es relevante porque demuestra que un transformer de tamaño muy pequeño puede jugar a un nivel de club (Elo ~2000 en la escala de Stockfish `UCI_Elo`) sin búsqueda explícita, puramente por modelado autoregresivo de movimientos, algo interesante para investigación en razonamiento estructurado y en destilación de motores clásicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3 / Gemma 4) |
| Parametros totales | ~270M (variantes `270m-*`); tamaño de `gemma4-e2b-e1` no disponible en detalle |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (el modelo opera sobre FEN y vocabulario de ajedrez) |
| Licencia | Gemma Terms of Use (variantes 270M) / Apache 2.0 (`gemma4-e2b-e1`) |
| Formato de pesos | safetensors (repo de 19.4 GB; incluye varias carpetas), vocabulario auxiliar `chess_vocab.json` |

## Arquitectura y entrenamiento

Las variantes de 270 millones de parámetros se construyen sobre `google/gemma-3-270m`, un transformer decoder-only estándar con tokenizador Gemma. El fine-tuning se realizó sobre posiciones en formato FEN normalizado de 86 caracteres anotadas por Stockfish desde ChessBench, con la idea de que el modelo aprenda a puntuar o generar movimientos legales sin búsqueda. Cada carpeta corresponde a una formulación distinta de la tarea: `e1` (FEN → movimiento en un solo paso), `e2` (FEN + k → top-k con valores → movimiento), `e3` (FEN → movimiento → siguiente FEN), `e4` (FEN → movimiento con vocabulario de ajedrez de 2074 tokens) y `e5` (FEN + movimiento → bucket de valor, es decir, valores de acción). La variante `e1-web-text` introduce un 50 % de tokens de FineWeb-Edu durante el ajuste, aparentemente como experimento de mitigación de olvido catastrófico.

Las innovaciones más relevantes son: (1) el reemplazo del tokenizador por un vocabulario ajedrecístico cuya representación compacta de movimientos mejora la precisión y el Elo; (2) una etapa de RL consciente del mate en `270m-e4-mate-rl`, que sube el Elo de 1809/1947 a 1962/2000; y (3) el enfoque `e5` de estimación de valores de acción por movimiento seguido de selección, que es el que obtiene mejor Elo y una preferencia por evitar tablas cuando va por delante en material. La variante `gemma4-e2b-e1` aplica el mismo esquema `e1` a Gemma 4 E2B, pero con las torres de visión y audio eliminadas; su evaluación está pendiente.

## Capacidades

- Generación de movimientos de ajedrez legales a partir de una posición en FEN.
- Puntuación de movimientos candidatos (scoring de todas las jugadas legales y selección de la mejor).
- Estimación de valores de acción por movimiento (`e5`) y buckets de valor.
- Generación de la siguiente posición FEN tras un movimiento (`e3`).
- Política de evitación de tablas cuando el modelo cree estar en ventaja material.
- Comportamiento consciente del mate tras el stage RL (`e4-mate-rl`).
- No soporta tool calling, agentes, ni capacidades multilingües generales: es un modelo especializado de un solo dominio.

## Casos de uso

- Análisis de posiciones en aplicaciones de ajedrez: el modelo puede actuar como evaluador ligero o generador de candidatos de bajo coste computacional en suplemento a un motor clásico, sin requerir búsqueda.
- Bot de ajedrez a nivel de club en entornos con recursos muy limitados: las variantes de 270M caben en GPUs de consumo y, con cuantización, podrían ejecutarse en portátiles; los Elo estimados (hasta 2081 en `270m-e5`) son realistas para entrenamiento o partidas casuales.
- Investigación en destilación de motores: el repositorio documenta una progresión sistemática de formulaciones (`e1` a `e5`) que permite a investigadores comparar cómo distintas representaciones influyen en el Elo, útil para estudiar destilación de conocimiento en transformers pequeños.
- Estudio de razonamiento estructurado: al trabajar con vocabulario específico de ajedrez (2074 tokens) y FEN normalizado, sirve como caso controlado de evaluación de razonamiento con espacio discreto cerrado.
- Benchmarking de RL sobre problemas con recompensa verificable: el stage `mate-rl` demuestra un flujo de RL para un objetivo verificable (mover a mate) que otros grupos pueden replicar en sus propios dominios.
- Educación y análisis de partidas: el modelo puede puntuar cada posición de una partida y mostrar qué jugadas habría descartado, útil en herramientas didácticas de ajedrez.
- Comparación de bases pequeñas frente a grandes: los modelos `270m-*` y `gemma4-e2b-e1` permiten comparar, con la misma formulación, lo que aporta el tamaño del backbone (E2B frente a 270M) para una tarea concreta.

## Benchmarks y rendimiento

Los únicos resultados publicados son los Elo estimados contra Stockfish, según un ajuste conjunto sobre niveles `UCI_Elo` de 1320 a 3190 (17 niveles × 100 partidas, 120 s + 1 s por jugada).

| Variante | Formato | Elo (move scoring) | Elo (move scoring + evitación de tablas) |
|---|---|---:|---:|
| `270m-e1` | FEN → movimiento (tokenizador Gemma) | 1613 | 1676 |
| `270m-e2` | FEN + k → top-k con valores → movimiento | 1573 | no disponible |
| `270m-e3` | FEN → movimiento → siguiente FEN | 1536 | no disponible |
| `270m-e4` | FEN → movimiento, vocabulario de 2074 tokens | 1809 | 1947 |
| `270m-e4-mate-rl` | `e4` + RL consciente del mate | 1962 | 2000 |
| `270m-e5` | FEN + movimiento → bucket de valor (valores de acción) | 1977 | 2081 |
| `270m-e1-web-text` | `e1` con 50 % de tokens de FineWeb-Edu | 1402 | 1474 |
| `gemma4-e2b-e1` | Gemma 4 E2B, como `e1` | pendiente | pendiente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para las variantes de 270M: en pesos brutos, ~540 MB en fp16 (0,27B × 2 bytes); en 8-bit, ~270 MB; en 4-bit, ~135 MB. Cabe en cualquier GPU de consumo mínimamente moderna.
- GPU recomendadas: para las variantes de 270M cualquier GPU con ≥1 GB de VRAM libre es suficiente (RTX 3060, RTX 4090, A100, H100, Apple Silicon). Para `gemma4-e2b-e1` no se dispone de estimación específica; al ser una variante E2B, se espera que requiera varios GB y se recomienda GPU de gama alta o cuantización.
- Cabe en consumer GPU: sí, las variantes de 270M caben incluso en iGPU y en dispositivos móviles con cuantización.
- Opciones de despliegue: carga vía `transformers` (el README muestra `AutoModelForCausalLM.from_pretrained(repo, subfolder=...)`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni existen conversiones GGUF publicadas. `gemma4-e2b-e1` requiere el loader propio del código de tesis (`gemma3_270m/bench.py`) porque las torres de visión y audio han sido eliminadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ajedrez | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `PouyaAmiri/gemma-chess` (`270m-e5`) | ~270M | no disponible | Elo ~2081 (Stockfish `UCI_Elo` self-play) | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-270m` (base) | ~270M | no disponible | No entrenado para ajedrez | Gemma Terms of Use | Hugging Face |
| `google/gemma-4-E2B` (base, sin `gemma-chess-e1`) | no disponible en detalle | no disponible | No entrenado para ajedrez | Apache 2.0 (según LICENSE de la carpeta) | Hugging Face |
| Chess engines clásicos (Stockfish, Leela Chess Zero) | n/a | n/a | Muy superior (Elo > 3000 con hardware adecuado) | GPLv3 (Stockfish) / similar | Ampliamente disponibles |

No se han localizado otros modelos de lenguaje ajustados finamente para ajedrez con Elo publicado en la información disponible para una comparativa más directa. La diferencia clave frente a motores como Stockfish o Lc0 no es comparativamente útil en fuerza absoluta (están décadas por delante), sino en enfoque: `gemma-chess` juega sin búsqueda y mediante modelado autoregresivo, lo que permite estudios sobre razonamiento y destilación en modelos pequeños.

## Limitaciones y advertencias

- Modelo muy especializado: las capacidades fuera del ajedrez no están garantizadas tras el fine-tuning; el ajuste puede degradar la generación general de lenguaje y de código.
- Entradas en formato FEN normalizado de 86 caracteres: introducir FEN en otra forma puede degradar o invalidar la salida.
- Las variantes `270m-e4`, `270m-e4-mate-rl` y `270m-e5` no tienen tokenizador de Hugging Face; requieren usar `chess_vocab.json` del propio repositorio para codificar/decodificar correctamente.
- `gemma4-e2b-e1` necesita un loader personalizado (`gemma3_270m/bench.py`) porque se han eliminado las torres de visión y audio; no se carga directamente con `AutoModelForCausalLM` estándar.
- El Elo reportado es un ajuste conjunto frente a Stockfish `UCI_Elo` en partidas de 120 s + 1 s; puede no ser directamente comparable con Elo FIDE u otras tablas de motores.
- Riesgo de alucinación de movimientos ilegales si el FEN de entrada está mal formado o fuera de distribución; el README no detalla el mecanismo de filtrado de jugadas legales en inferencia (sí menciona "every legal move", pero no documenta cómo se fuerza la legalidad).
- Licencia: las variantes de 270M son versiones modificadas de Gemma 3 y están sujetas a los Gemma Terms of Use, incluidas las restricciones de uso de la sección 3.2 y la Gemma Prohibited Use Policy. Para uso comercial es imprescindible leer y cumplir esos términos. `gemma4-e2b-e1` está bajo Apache 2.0 según el LICENSE de su carpeta.
- Tamaño del repo (19.4 GB) sugiere que puede contener pesos intermedios, checkpoints o duplicados; conviene revisar el árbol de carpetas antes de descargar en entornos con cuota reducida.
- No hay pipeline declarado, ni card de idiomas, ni contexto publicado: la información de inferencia (longitud máxima, estrategia de decodificación) debe inferirse del porter del modelo base y probarse empíricamente.
- El modelo no está pensado para ser un asistente general; su uso como chatbot o generador de código daría resultados pobres.

## Enlaces

- Hugging Face: https://huggingface.co/PouyaAmiri/gemma-chess
- ChessBench (repositorio de DeepMind): https://github.com/google-deepmind/searchless_chess
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Modelo base Gemma 3 270M: https://huggingface.co/google/gemma-3-270m
- Modelo base Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B (referenciado en la card como `google/gemma-4-E2B`)
