# tirab/chess-commnet-qwen3-8b-ft

## Resumen

ChessCommNet-Qwen3-8B-FT es un ajuste fino (QLoRA) de Qwen3-8B desarrollado por el usuario tirab, especializado en comentario ajedrecístico y comprensión semántica de posiciones de ajedrez. Forma parte de la arquitectura neuro-simbólica Chess CommNet, en la que Stockfish 19 y la librería `shakmaty` generan hechos verificados (líneas de motor, evaluaciones, capturas, jaques, seguridad del rey) en una estructura denominada `PositionFactSheet`, y el modelo produce comentarios anclados a esos hechos en modo sin etiquetas think.

El modelo se entrenó con QLoRA sobre `mlx-community/Qwen3-8B-4bit` en un Apple Silicon M4 con 16 GB de memoria unificada, con un adaptador de rango 16 y 43,6 millones de parámetros entrenables (0,533% del total). Su relevancia radica en que mejora la precisión semántica cruda en ChessQA del 40,0% al 50,0% (+10 puntos porcentuales) respecto al Qwen3-8B base, y se distribuye como GGUF cuantizado Q4_K_M de 4,7 GiB listo para llama.cpp y Apple Silicon.

La ficha se publica con licencia Apache-2.0, heredada del modelo base, y está orientada a un único idioma: inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`) |
| Parametros totales | 8B (modelo base Qwen3-8B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó `max_seq_length: 1280`) |
| Tipos de cuantizacion | Q4_K_M (4,9049 BPW) en GGUF; adaptador LoRA en safetensors; base de entrenamiento en 4 bits MLX |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero fusionado y cuantizado) y safetensors (adaptador MLX LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante QLoRA del transformer decoder-only Qwen3-8B. El adaptador cubre todas las capas del transformer (`num_layers: -1`) con rango 16, escala 32,0 y dropout 0,05, lo que supone 43,647M de parámetros entrenables (0,533% del total). El entrenamiento se realizó con `mlx-lm` sobre `mlx-community/Qwen3-8B-4bit`, con tasa de aprendizaje 3e-5 (Adam), `batch_size: 1`, acumulación de gradiente de 4 pasos, checkpointing de gradiente, longitud máxima de secuencia 1280, máscara de prompt activada y 350 iteraciones. La curva de pérdida de validación descendió de 5,035 en la iteración 1 a 1,125 en la 250 y repuntó a 1,257 en la 350 (pérdida de entrenamiento final: 1,307).

El conjunto de datos de entrenamiento (`sft_v2`) se construyó con fuga cero respecto a los splits de evaluación: de 1.933 filas candidatas se descartaron 8 con más de 1.220 tokens, quedando 1.731 de entrenamiento y 194 de validación (1.925 en total), sin plantillas sintéticas y con solapamiento de FEN verificado como nulo frente a los splits de benchmark [0..30). La mezcla incluye 1.000 anotaciones de PGN humanas verificadas con Stockfish y ACT-Eval (procedentes de `Waterhorse/chess_data`), 300 ejemplos de repetición de instrucciones generales (`HuggingFaceH4/ultrachat_200k`) y 244 ejemplos equilibrados y disjuntos de `wieeii/ChessQA-Benchmark` (el desglose completo de la mezcla no está disponible en la información proporcionada). No se menciona el uso de RLHF ni DPO.

La innovación técnica principal no está en el modelo en sí, sino en el sistema que lo rodea: el verificador determinista ACT-Eval comprueba cada comentario generado en busca de jugadas ilegales alucinadas, menciones incorrectas de pieza o casilla y contradicciones sobre la seguridad del rey, antes de mostrarlo o de activar el mecanismo Fact-Locked Polish.

## Capacidades

- Generación de comentario ajedrecístico en prosa de estilo humano, aprendido de anotaciones PGN verificadas.
- Respuesta a preguntas semánticas sobre posiciones de ajedrez (ChessQA) ancladas a hechos deterministas del motor.
- Comprensión posicional y táctica asistida por el `PositionFactSheet` generado con Stockfish 19 y `shakmaty`.
- Modo sin etiquetas think (`/no_think`) para respuestas directas sin razonamiento extenso.
- Integración con un verificador determinista (ACT-Eval) que filtra alucinaciones de jugadas, piezas y casillas.
- Capacidad de "Fact-Locked Polish" para reparar comentarios que no superan la verificación.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Comentario automatizado de partidas en directo o en diferido: el modelo genera prosa descriptiva de cada jugada anclada a las líneas y evaluaciones de Stockfish 19, y ACT-Eval valida cada comentario antes de publicarlo, lo que permite emitir texto sin alucinaciones tácticas en retransmisiones o plataformas de análisis.
- Análisis post-partida para jugadores de club: dado un PGN anotado, el modelo produce explicaciones posicionales de los momentos críticos, apoyándose en el `PositionFactSheet` para citar capturas, jaques y motivos tácticos correctos.
- Generación de material didáctico de ajedrez: creación de explicaciones de puzles de Lichess con recuperación de motivos tácticos (el modelo alcanza un 78,6% de recall de motivos en el benchmark), útil para libros de ejercicios o cursos interactivos.
- Preguntas y respuestas sobre posiciones (ChessQA): integrado en una interfaz conversacional donde el usuario pega un FEN y pregunta por la mejor continuación o por la seguridad del rey; el pipeline neuro-simbólico aporta los hechos y el modelo redacta la respuesta.
- Asistente de entrenamiento con verificación estricta: en escenarios donde una jugada ilegal o una pieza mal citada es inaceptable, el verificador ACT-Eval con Fact-Locked Polish garantiza una tasa de cero alucinaciones en la salida final (100% en el benchmark de puzles de Lichess).
- Despliegue local en Apple Silicon: con el GGUF Q4_K_M de 4,7 GiB y llama.cpp, el modelo cabe en un Mac con 16 GB de memoria unificada, lo que permite ejecutar el asistente de comentario completamente en local sin depender de la nube.
- Evaluación comparativa de motores o de jugadores: el modelo puede resumir en lenguaje natural las diferencias entre líneas de motor o entre jugadas candidatas, siempre que los datos de evaluación se inyecten en el prompt como hechos verificados.

## Benchmarks y rendimiento

Evaluación sobre un split fijo de n = 30 no visto, con 0 solapamiento de FEN con los conjuntos de entrenamiento y validación, usando Stockfish 19:

| Modelo | ChessQA Semantic (Raw) | ChessQA Semantic (Grounded) | ChessQA Short Tactics (Raw LLM) | ChessQA Short Tactics (Engine Grounded) | Lichess Puzzles Zero-Hallucination | Lichess 1st-Pass Verified | Lichess Motif Recall | Latencia media |
|---|---|---|---|---|---|---|---|---|
| Qwen3-4B (Base) | 26,7% (8/30) | 50,0% (15/30) | 0,0% (0/30) | 100,0% (30/30) | 100,0% (30/30) | 93,3% (28/30) | 78,6% (11/14) | 2.436 ms |
| ChessCommNet-Qwen3-4B-FT | 20,0% (6/30) | 50,0% (15/30) | 0,0% (0/30) | 100,0% (30/30) | 100,0% (30/30) | 100,0% (30/30) | 78,6% (11/14) | 2.926 ms |
| Qwen3-8B (Base) | 40,0% (12/30) | 70,0% (21/30) | 0,0% (0/30) | 100,0% (30/30) | 100,0% (30/30) | 86,7% (26/30) | 78,6% (11/14) | 4.110 ms |
| ChessCommNet-Qwen3-8B-FT | 50,0% (15/30) | 63,3% (19/30) | 0,0% (0/30) | 100,0% (30/30) | 100,0% (30/30) | 66,7% (20/30) | 78,6% (11/14) | 6.814 ms |

Notas del autor sobre la evaluación: el modelo de 8B se evaluó con el verificador ACT-Eval v2, más estricto, lo que produjo 7 elementos reparados y 3 con fallback (66,7% de acierto en primera pasada, pero 100,0% final sin alucinaciones). También se detectó un bug de notación de número de jugada de las negras (`65.` frente a `65...`) en la cabecera del prompt, corregido posteriormente en la aplicación de escritorio. El autor recomienda el 8B-FT para la mayor puntuación semántica cruda en ChessQA (50,0%, +10,0 pp sobre el 8B base) y prosa más rica, y el 4B-FT para menor latencia (2,9 s de media en Apple M4) y 100,0% de acierto verificado en primera pasada.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 4,7 GiB en disco; en la práctica requiere algo más de memoria para el contexto y las estructuras de ejecución, pero el autor lo ejecuta en un Apple M4 con 16 GB de memoria unificada.
- GPU recomendadas: no se especifican GPU discretas en la información proporcionada; el entrenamiento y las pruebas se hicieron en Apple Silicon M4 (16 GB). Por tamaño, un modelo de 8B en Q4_K_M es viable en GPU consumer con 8 GB o más de VRAM, aunque esto no está confirmado por el autor.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más de VRAM en cuantización Q4_K_M; no hay confirmación explícita del autor.
- Opciones de despliegue: llama.cpp (el repo incluye GGUF), MLX para Apple Silicon (el adaptador LoRA y la configuración de entrenamiento usan `mlx-lm`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: latencia media de 6.814 ms en el benchmark de puzles de Lichess sobre Apple M4; no se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ChessQA Semantic (Raw) | Lichess 1st-Pass Verified | Latencia media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ChessCommNet-Qwen3-8B-FT | 8B | no disponible | 50,0% | 66,7% | 6.814 ms | Apache-2.0 | GGUF + adaptador MLX |
| ChessCommNet-Qwen3-4B-FT | 4B | no disponible | 20,0% | 100,0% | 2.926 ms | Apache-2.0 | GGUF + adaptador MLX |
| Qwen3-8B (base) | 8B | no disponible | 40,0% | 86,7% | 4.110 ms | Apache-2.0 | Hugging Face |
| Qwen3-4B (base) | 4B | no disponible | 26,7% | 93,3% | 2.436 ms | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor en el mismo split; no se dispone de datos de otros modelos especializados en comentario ajedrecístico.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no hay soporte multilingüe documentado.
- En modo crudo (sin grounding del motor), la precisión semántica en ChessQA es del 50,0%, lo que implica que la mitad de las respuestas crudas son incorrectas; el uso en producción depende del pipeline neuro-simbólico (Stockfish + `PositionFactSheet` + ACT-Eval) para garantizar corrección.
- La tasa de acierto en primera pasada del verificador ACT-Eval v2 es del 66,7%, inferior a la del Qwen3-8B base (86,7%) y a la del 4B-FT (100,0%); se requiere el mecanismo de reparación o Fact-Locked Polish para alcanzar el 100% final sin alucinaciones.
- La latencia media (6.814 ms) es la más alta de la comparativa, aproximadamente 2,3 veces la del 4B-FT; no es adecuado para aplicaciones con requisitos de tiempo real estrictos.
- El entrenamiento se realizó en Apple Silicon M4 con 16 GB; no hay datos de rendimiento en GPU discretas ni de throughput.
- Riesgo de alucinación en jugadas, piezas y casillas si el modelo se usa sin el verificador ACT-Eval; el propio autor lo señala como el problema principal que el pipeline mitiga.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones del Qwen3-8B base, no documentados en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (16 de diciembre de 2026), por lo que no hay validación independiente de la comunidad.
- El alcance del recuento de parámetros está sin verificar; el tamaño de 8B procede del nombre del modelo base y no de una inspección de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/tirab/chess-commnet-qwen3-8b-ft
- Modelo hermano (4B): https://huggingface.co/tirab/chess-commnet-qwen3-4b-ft
- Familia de modelos Chess CommNet: https://huggingface.co/tirab?search_models=chess-commnet
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Base cuantizada para entrenamiento: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Dataset Waterhorse/chess_data: https://huggingface.co/datasets/Waterhorse/chess_data
- Dataset wieeii/ChessQA-Benchmark: https://huggingface.co/datasets/wieeii/ChessQA-Benchmark
- Dataset Lichess/chess-puzzles: https://huggingface.co/datasets/Lichess/chess-puzzles
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
