# tirab/chess-commnet-qwen3-8b-ft

## Resumen

ChessCommNet-Qwen3-8B-FT (v3) es un ajuste fino de Qwen3-8B desarrollado por tirab, orientado a comentario y entrenamiento de ajedrez con enfoque neuro-simbólico. El modelo no se emplea en solitario: forma parte de un pipeline que combina Stockfish 19 y la librería `shakmaty` para generar fichas de hechos objetivos de la posición (`PositionFactSheet`) y utiliza el LLM para redactar comentarios en lenguaje natural sobre esas verdades verificadas.

La propuesta técnica es eliminar el problema de las alucinaciones en el dominio del ajedrez. El ajuste se realizó con MLX QLoRA sobre la variante cuantizada en 4 bits de Qwen3-8B (`mlx-community/Qwen3-8B-4bit`), con 3.501 filas de entrenamiento libres de fuga (0 solapamiento de FEN con los conjuntos de evaluación) y una ventana de secuencia máxima de 1.536 tokens. La evaluación se realiza con un verificador determinista denominado ACT-Eval (*Atomic Claim Tool-Augmented Evaluation*).

El modelo es relevante como ejemplo de integración entre un motor de búsqueda determinista y un LLM pequeño que cabe en consumo local: la versión `Q4_K_M` ocupa 4,7 GiB y se ejecuta en un Apple M4 con Metal a ~3,88 s de latencia media por comentario, con una tasa de alucinación del 100 % tras el guard de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA ajustado sobre una base cuantizada en 4 bits |
| Parametros totales | 8B (heredados del modelo base Qwen3-8B; el recuento del autor no esta verificado de forma independiente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_seq_length de entrenamiento: 1.536 tokens; contexto nativo del modelo base no especificado |
| Tipos de cuantizacion | GGUF `Q4_K_M` (4,7 GiB) y `Q6_K` (6,3 GiB); adaptador LoRA en `adapters.safetensors` sobre base 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Q4_K_M`, `Q6_K`) y adaptador LoRA en safetensors (`mlx-lora-v3/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parámetros, y se adapta mediante LoRA de rango 16 con escala 32,0 sobre la base cuantizada en 4 bits de MLX. El entrenamiento usa QLoRA con programación coseno de learning rate de 4e-5 a 4e-6, longitud máxima de secuencia de 1.536 tokens y checkpoint seleccionado en la iteración 400 con `val_loss` de 1,026.

El conjunto de entrenamiento tiene 3.501 filas estrictamente sin fuga de datos (0 solapamiento de FEN frente a las 120 posiciones estratificadas de ChessQA y las 30 de Lichess): 1.820 filas de ChessQA semántico fundamentadas en Stockfish en los cuatro niveles de distractores (`easy_random`, `keyword`, `piece_stage`, `embedding`), y 1.681 filas de comentarios PGN de grandes maestros verificados, ejemplos de pulido con hechos bloqueados, preguntas contrafactuales y réplicas de chat general. Los conjuntos de datos declarados son `wieeii/ChessQA-Benchmark`, `Lichess/chess-puzzles` y `Waterhorse/chess_data`.

La innovación principal es el bucle de verificación ACT-Eval, que comprueba cada afirmación atómica generada contra el `PositionFactSheet` derivado de Stockfish 19, de modo que los comentarios factuales se validan antes de mostrarse. El modelo se sirve también con reutilización de prefijo de caché KV en `Q8_0` (más del 44 % de reutilización de prefijo), lo que reduce la latencia en comentarios sucesivos sobre una misma posición.

## Capacidades

- Generación de texto en inglés en forma de comentario conversacional sobre posiciones y jugadas de ajedrez.
- Respuesta a preguntas de selección múltiple y a formatos pointwise sí/no sobre hechos de la posición.
- Fundamentación factual mediante tool use: el modelo redacta citando los hechos proporcionados por Stockfish 19 y `shakmaty` y se verifica con ACT-Eval.
- Razonamiento táctico multijugada: recuperación de motivos tácticos de 14 de 14 casos positivos en Lichess-30.
- Generación de comentarios sobre PGN y preguntas contrafactuales del tipo "qué pasaría si".
- Degradación controlada: la tasa de alucinación tras el guard es del 100 % de cumplimiento; la verificación previa es del 90,0 % en la primera pasada sobre n=30.
- Soporte conversacional multi-turno sobre el mismo estado de la partida gracias a la reutilización de cada KV-cache de prefijo.
- Capacidades de etiquetas think heredadas de la familia Qwen3.

## Casos de uso

- Comentario en vivo de partidas de ajedrez: el modelo recibe el `PositionFactSheet` de Stockfish 19 y redacta un comentario en menos de 4 s en Apple M4, con la ventaja de que las afirmaciones tácticas quedan verificadas por ACT-Eval antes de emitirse.
- Análisis de puzles tácticos de Lichess: con un 90,0 % de aciertos verificados en la primera pasada y un 100 % de recuperación de motivos tácticos multijugada, es apto para generar explicaciones del movimiento solución en aplicaciones de entrenamiento.
- Asistente de estudio para jugadores de nivel club hasta avanzado: atiende preguntas de tipo contrafactual («¿qué habría pasado con ...?») apoyándose en los huscos de la posición y la memoria conversacional.
- Generación de material escrito de partida: a partir de un PGN y su análisis de motor, produce comentarios por jugada en formato texto legible, reutilizable para libros, newsletters o anotaciones de equipo.
- Tutor especializado con extracción de datos estáticos: al estar fijada la parte factual a Stockfish, permite construir bancos de preguntas y respuestas etiquetas sin revisión humana adicional.
- Control de calidad de un front-end de análisis: el modelo cabe en dispositivos de 16 GB RAM (4,7 GiB en `Q4_K_M`) y se puede embeber en una app de escritorio local junto a la librería `chess-commnet` en Rust, con CLI o GUI.
- Integración en servidores de análisis: el repositorio incluye un `Dockerfile` para NVIDIA CUDA que permite desplegar el pipeline en servidores con GPU sin reentrenamiento.

## Benchmarks y rendimiento

### ChessQA autocomprobación semántica estratificada (n = 120, 30 por nivel, Stockfish 19, sin solapamiento de FEN)

| Modelo y metodo | easy_random (30) | keyword (30) | piece_stage (30) | embedding (30) | Total (120) |
|---|---:|---:|---:|---:|---:|
| 8B-FT-v3 bruto (0-decode, sin motor) | 36,7 % (11/30) | 50,0 % (15/30) | 43,3 % (13/30) | 30,0 % (9/30) | 40,0 % (48/120) |
| 8B-FT v2 (2-Pass Adaptive) | 76,7 % (23/30) | 50,0 % (15/30) | 56,7 % (17/30) | 53,3 % (16/30) | 59,2 % (71/120) |
| 8B-FT v2 (3-View Pointwise) | 76,7 % (23/30) | 66,7 % (20/30) | 66,7 % (20/30) | 60,0 % (18/30) | 67,5 % (81/120) |
| 8B-FT-v3 Q6_K (6,3 GiB, 4-View) | 80,0 % (24/30) | 83,3 % (25/30) | 73,3 % (22/30) | 60,0 % (18/30) | 74,2 % (89/120) |
| **8B-FT-v3 Q4_K_M (4,7 GiB, 4-View)** | 80,0 % (24/30) | 76,7 % (23/30) | 76,7 % (23/30) | 66,7 % (20/30) | **75,0 % (90/120)** |

Top-2 recall sobre n = 120: 91,7 % (110/120), y 96,7 % en `easy_random`. La mejora respecto a la versión bruta es de +35,0 puntos porcentuales.

### Comentario en directo (Lichess/chess-puzzles, n = 30)

| Metrica | 8B-FT v2 | 8B-FT-v3 (Final) |
|---|---:|---:|
| Verificacion ACT-Eval en 1.a pasada | 76,7 % (23/30) | 90,0 % (27/30) |
| Tasa de cero alucinaciones (tras guard) | 100,0 % | 100,0 % |
| Recuperacion de motivos tacticos multijugada | 100,0 % (14/14) | 100,0 % (14/14) |
| Latencia media (Apple M4 Metal) | 4.217 ms | 3.880 ms |

## Requisitos de hardware

- VRAM/RAM para inferencia: 4,7 GiB en Q4_K_M y 6,3 GiB en Q6_K, conforme a los tamaños publicados por el autor.
- GPU objetivo del autor: Apple Silicon (M4 con 16 GB de RAM y Metal). El repositorio incluye un `Dockerfile` para NVIDIA CUDA, sin requisitos concretos de VRAM indicados.
- Cabe en GPU de consumo: sí, en el rango de tarjetas de 8 GB en adelante si se respeta la cuantización Q4_K_M; el autor no publica datos de rendimiento para GPU NVIDIA.
- Opciones de despliegue: `llama.cpp` (Metal/GGUF), MLX, Ollama u otros runners compatibles con GGUF; el repositorio `chess-commnet` ofrece CLI y GUI en Rust y un contenedor CUDA.
- Latencia medida: ~3.880 ms de media en Apple M4 Metal con reutilización de prefijo KV `Q8_0` (más del 44 % de reutilización). No se ha publicado throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| tirab/chess-commnet-qwen3-8b-ft-v3 | 8B | 1.536 tokens de entrenamiento | Apache 2.0 | Libre en Hugging Face | Comentario de ajedrez neuro-simbolico con Stockfish 19 y ACT-Eval |
| tirab/chess-commnet-qwen3-4b-ft | 4B | no disponible | no disponible | Libre en Hugging Face | Version ligera del mismo pipeline, para maquinas con menos memoria |
| Qwen3-8B (base) | 8B | Consulte la ficha del modelo base | Apache 2.0 | Libre en Hugging Face | Modelo generalista sin especializacion en ajedrez ni verificacion factual de tablero |
| Motores UCI (Stockfish 19) | no aplica (no es un LLM) | no aplica | GPL-3.0 (Stockfish) | Libre | Motor deterministico, sin generacion de lenguaje natural |

## Limitaciones y advertencias

- El modelo no mantiene un mapa interno del tablero; cualquier afirmación tactica depende del `PositionFactSheet` de Stockfish. Usado en bruto y sin motor solo acierta el 40,0 % en ChessQA.
- Idioma: solo inglés según la model card; no hay pruebas de otras lenguas.
- La longitud de entrenamiento es de 1.536 tokens; las partidas largas o el análisis multi-jugada extenso pueden requerir troceado.
- Licencia Apache 2.0 en el modelo, pero el componente de verificación y el código de la aplicación están bajo MIT en `github.com/tirab/chess-commnet`; conviene revisar la licencia de Stockfish (GPL) segun el caso de uso.
- La evaluación publicada procede del propio autor, con 120 posiciones estratificadas y 30 puzles; no hay validación independiente en torneos ni contra otros sistemas.
- Los benchmarks se han verificado en Apple M4; no hay cifras de latencia o throughput en GPU NVIDIA.
- El recuento de parámetros declarado no está verificado de forma independiente por la plataforma.
- Los datos de entrenamiento tienen sesgo Gráfico hacia el estilo de grandes maestros (1.681 filas de comentarios PGN de GM) y a posiciones de Lichess y ChessQA, por lo que la cobertura de variantes exóticas o de niveles muy bajos es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/chess-commnet-qwen3-8b-ft
- Repositorio de la aplicación (Rust, Stockfish, ACT-Eval, CUDA): https://github.com/tirab/chess-commnet
- Modelo compañero 4B: https://huggingface.co/tirab/chess-commnet-qwen3-4b-ft
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Datasets empleados: https://huggingface.co/datasets/wieeii/ChessQA-Benchmark
- https://huggingface.co/datasets/Lichess/chess-puzzles
- https://huggingface.co/datasets/Waterhorse/chess_data
- No se han encontrado papers ni demos adicionales en la información disponible.
