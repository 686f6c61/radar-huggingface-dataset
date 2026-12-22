# tirab/chess-commnet-qwen3-8b-ft

## Resumen

ChessCommNet-Qwen3-8B-FT (v3) es un ajuste fino de Qwen3-8B desarrollado por tirab, orientado a comentario y entrenamiento de ajedrez ejecutado de forma 100 % local en Apple Silicon. El sistema combina el modelo de lenguaje con hechos de posición generados por Stockfish 19 y la librería shakmaty (PositionFactSheet), de modo que el modelo no razona sobre el tablero de memoria, sino que redacta comentario anclado a datos verificados por motor. El ajuste se realizó con MLX QLoRA sobre mlx-community/Qwen3-8B-4bit y se distribuye como GGUF Q4_K_M de 4,7 GiB y como adaptador LoRA en safetensors.

La relevancia del proyecto está en su enfoque neuro-simbólico: separa la evaluación táctica (motor) de la generación de lenguaje (LLM) y añade una verificación determinista denominada ACT-Eval (Atomic Claim Tool-Augmented Evaluation) que comprueba cada afirmación atómica del comentario contra el fact sheet. Con ello el autor reporta una tasa de cero alucinaciones del 100 % tras el guardián en el conjunto de puzles de Lichess, y una exactitud del 75,0 % (90/120) en el benchmark estratificado ChessQA en modo 4-View, frente al 40,0 % del modelo sin decodificación asistida.

El modelo está pensado para ejecutarse en un Apple M4 con 16 GB de RAM, con una latencia media de comentario de 3,88 s y reutilización de prefijo de KV-cache superior al 44 %. La licencia es Apache 2.0 y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) ajustado con LoRA; pipeline neuro-simbólico con Stockfish 19 y shakmaty |
| Parametros totales | 8B (modelo base Qwen3-8B); adaptador LoRA con rank 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó max_seq_length=1536) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,7 GiB) y Q6_K (6,3 GiB); base entrenada desde una versión 4-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/Metal) y safetensors (adaptador LoRA MLX: adapters.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only, y se ajusta mediante MLX QLoRA con rango 16, escala 32,0, programación de learning rate coseno de 4e-5 a 4e-6 y longitud máxima de secuencia de 1536 tokens. El checkpoint seleccionado es la iteración 400, con val_loss de 1,026. La particularidad del sistema es que el LLM no recibe el tablero en crudo: recibe un PositionFactSheet generado de forma determinista por Stockfish 19 y shakmaty, que actúa como fuente de verdad para el comentario.

El conjunto de entrenamiento consta de 3.501 filas sin fuga de datos (0 solapamiento de FEN con las 120 posiciones de evaluación de ChessQA y con Lichess-30). Se compone de 1.820 filas semánticas de ChessQA ancladas a Stockfish, repartidas en los cuatro niveles de distractores (easy_random, keyword, piece_stage, embedding) en formatos de opción múltiple y pointwise sí/no, más 1.681 filas de comentarios humanos de GM en PGN, ejemplos de pulido con hechos bloqueados, preguntas y respuestas contrafactuales y filas de replay de chat general. Los datasets citados son wieeii/ChessQA-Benchmark, Lichess/chess-puzzles y Waterhorse/chess_data. La verificación posterior se realiza con ACT-Eval, que descompone el comentario en afirmaciones atómicas y las contrasta contra el fact sheet.

## Capacidades

- Generación de comentario de ajedrez en inglés anclado a hechos de posición verificados por motor.
- Evaluación semántica de posiciones en formato de opción múltiple y pointwise sí/no (4-View).
- Comentario en directo sobre puzles reales de Lichess con detección de motivos tácticos multi-jugada.
- Verificación determinista de afirmaciones atómicas mediante ACT-Eval, con tasa de cero alucinaciones tras el guardián.
- Integración con Stockfish 19 y shakmaty como herramientas externas de verdad.
- Ejecución local en Apple Silicon mediante MLX y llama.cpp con Metal, con reutilización de prefijo de KV-cache Q8_0.
- No se documentan capacidades de visión, audio, tool calling genérico ni agentes multi-paso fuera del flujo de ajedrez descrito.

## Casos de uso

- Comentario de partidas en directo para plataformas de ajedrez: el modelo redacta comentario jugada a jugada a partir del fact sheet de Stockfish, con latencia media de 3,88 s en M4 y cero alucinaciones tras el guardián, lo que permite emitir texto fiable sin revisión humana.
- Entrenamiento y corrección de jugadores: el sistema explica motivos tácticos multi-jugada (recall del 100 % en 14/14 en el conjunto de puzles) y responde preguntas contrafactuales sobre variantes, útil para generar explicaciones didácticas.
- Generación de material de estudio para clubes y academias: a partir de puzles de Lichess, el modelo produce explicaciones en inglés verificadas contra el motor, evitando afirmaciones falsas sobre el tablero.
- Evaluación automática de posiciones: el modo 4-View con Q4_K_M alcanza el 75,0 % en ChessQA estratificado, por lo que puede usarse como clasificador semántico de posiciones en pipelines de anotación.
- Despliegue en portátil sin conexión: con 4,7 GiB en Q4_K_M cabe en un Apple M4 de 16 GB y funciona íntegramente en local, adecuado para entornos sin acceso a la nube o con requisitos de privacidad.
- Análisis de partidas PGN en lote: el modelo se entrenó con comentarios de GM en PGN y ejemplos de pulido con hechos bloqueados, por lo que puede enriquecer ficheros PGN con comentario consistente en un proceso offline.
- Integración en herramientas de ajedrez existentes: al exponerse como GGUF para llama.cpp y como adaptador LoRA MLX, puede insertarse en visores o bots que ya dispongan de Stockfish como backend de evaluación.

## Benchmarks y rendimiento

Stratified wieeii/ChessQA-Benchmark Semantic (n = 120, 30 por nivel):

| Modelo y metodo | easy_random (30) | keyword (30) | piece_stage (30) | embedding (30) | Overall (n = 120) |
|---|---|---|---|---|---|
| Raw 8B-FT-v3 (0-decode, sin motor) | 36,7 % (11/30) | 50,0 % (15/30) | 43,3 % (13/30) | 30,0 % (9/30) | 40,0 % (48/120) |
| 8B-FT v2 (2-Pass Adaptive) | 76,7 % (23/30) | 50,0 % (15/30) | 56,7 % (17/30) | 53,3 % (16/30) | 59,2 % (71/120) |
| 8B-FT v2 (3-View Pointwise) | 76,7 % (23/30) | 66,7 % (20/30) | 66,7 % (20/30) | 60,0 % (18/30) | 67,5 % (81/120) |
| 8B-FT-v3 Q6_K (6,3 GiB, 4-View) | 80,0 % (24/30) | 83,3 % (25/30) | 73,3 % (22/30) | 60,0 % (18/30) | 74,2 % (89/120) |
| 8B-FT-v3 Q4_K_M (4,7 GiB, 4-View) | 80,0 % (24/30) | 76,7 % (23/30) | 76,7 % (23/30) | 66,7 % (20/30) | 75,0 % (90/120) |

El recall top-2 sobre n = 120 es del 91,7 % (110/120) y del 96,7 % en easy_random. Q4_K_M iguala o supera ligeramente a Q6_K siendo un 25 % más pequeño.

Comentario en directo sobre Lichess/chess-puzzles (n = 30):

| Metrica | 8B-FT v2 | 8B-FT-v3 |
|---|---|---|
| 1st-Pass ACT-Eval Verified | 76,7 % (23/30) | 90,0 % (27/30) |
| Zero-Hallucination Rate (post-guard) | 100,0 % | 100,0 % |
| Multi-Ply Tactical Motif Recall | 100,0 % (14/14) | 100,0 % (14/14) |
| Mean Latency (Apple M4 Metal) | 4.217 ms | 3.880 ms |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,7 GiB para Q4_K_M y 6,3 GiB para Q6_K, según el autor.
- Hardware de referencia: Apple M4 con 16 GB de RAM y Metal; es el entorno en el que se midieron los benchmarks.
- GPU recomendadas: no se documentan GPU NVIDIA en la información proporcionada; el despliegue se describe para Apple Silicon con Metal.
- Cabe en GPU de consumo: sí en Apple Silicon de 16 GB; no hay datos sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: llama.cpp con Metal (formato GGUF), MLX con el adaptador LoRA (adapters.safetensors). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 3.880 ms de latencia media de comentario en M4 Metal, con reutilización de prefijo de KV-cache Q8_0 superior al 44 %. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessCommNet-Qwen3-8B-FT v3 | 8B (+ LoRA rank 16) | No disponible (entrenamiento a 1536) | 75,0 % ChessQA (n = 120); 90,0 % ACT-Eval en Lichess-30 | Apache 2.0 | Hugging Face, GGUF y LoRA |
| ChessCommNet-Qwen3-4B-FT | 4B | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (tirab/chess-commnet-qwen3-4b-ft) |
| Qwen3-8B (base) | 8B | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (Qwen/Qwen3-8B) |
| 8B-FT v2 (versión anterior) | 8B | No disponible | 59,2 % (2-Pass Adaptive) y 67,5 % (3-View) en ChessQA; 76,7 % ACT-Eval en Lichess-30 | Apache 2.0 | Versión previa del mismo autor |

No se dispone de datos de otros modelos de comentario de ajedrez comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Su rendimiento depende de la disponibilidad de Stockfish 19 y shakmaty: sin el fact sheet, la exactitud cae al 40,0 % en ChessQA (Raw 8B-FT-v3, 0-decode).
- La tasa de cero alucinaciones del 100 % se reporta tras aplicar el guardián ACT-Eval; no se garantiza sin la verificación posterior.
- La longitud de contexto no está documentada; el entrenamiento usó 1536 tokens, por lo que no hay evidencia de comportamiento en ventanas más largas.
- El ajuste se realizó sobre una base cuantizada a 4 bits (mlx-community/Qwen3-8B-4bit), lo que introduce la pérdida propia de esa cuantización.
- Los benchmarks son de dominio específico (ChessQA y puzles de Lichess) y con tamaños muestrales pequeños (n = 120 y n = 30); no hay evaluación en tareas generales de lenguaje.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El despliegue documentado se limita a Apple Silicon; no hay datos de rendimiento en GPU NVIDIA ni de integración con servidores de inferencia como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/chess-commnet-qwen3-8b-ft
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Base cuantizada usada para el ajuste: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Modelo companion 4B: https://huggingface.co/tirab/chess-commnet-qwen3-4b-ft
- Dataset ChessQA-Benchmark: https://huggingface.co/datasets/wieeii/ChessQA-Benchmark
- Dataset Lichess/chess-puzzles: https://huggingface.co/datasets/Lichess/chess-puzzles
- Dataset Waterhorse/chess_data: https://huggingface.co/datasets/Waterhorse/chess_data
