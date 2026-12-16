# tirab/chess-commnet-qwen3-4b-ft

## Resumen

ChessCommNet-Qwen3-4B-FT es un ajuste fino (LoRA/QLoRA) del modelo Qwen3-4B de Alibaba, publicado por el usuario tirab, orientado a la generacion de comentarios de ajedrez "grounded" o anclados en hechos verificados. El modelo no pretende jugar al ajedrez ni razonar jugadas por si mismo, sino convertir fichas de hechos producidas por Stockfish 19 y la libreria `shakmaty` (`PositionFactSheet`) en prosa natural y concisa, sin inventar jugadas ilegales ni afirmaciones no soportadas.

Se integra en la pipeline neuro-simbolica Chess CommNet, donde un verificador determinista (ACT-Eval) valida cada comentario antes de mostrarlo. Su relevancia practica es la velocidad: con 4B parametros y cuantizacion Q4_K_M (2,3 GiB), ofrece 100,0% (30/30) de comentarios verificados en primera pasada y 0 alucinaciones sobre un split bloqueado de n=30, con una latencia media de 2.926 ms en Apple Silicon M4 (16 GB de memoria unificada). El entrenamiento se realizo con `mlx-lm` sobre la version 4-bit del modelo base, con un adaptador de rango 8 en 16 capas (7,34 M de parametros entrenables, 0,182% del total).

La ficha refleja unicamente los datos publicados en la model card y los metadatos de Hugging Face; cualquier dato no disponible se indica explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Qwen3, `Qwen3ForCausalLM`) con ajuste fino LoRA/QLoRA |
| Parametros totales | No disponible en la model card (modelo base Qwen/Qwen3-4B; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica `max_seq_length: 2048` durante el entrenamiento) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (4,9548 BPW); adaptador MLX QLoRA en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`chess-commnet-qwen3-4b-ft-q4_k_m.gguf`, 2,3 GiB) y adaptador MLX (`mlx-lora/adapters.safetensors`, 28 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal decoder-only de la familia Qwen3, y se ajusta mediante QLoRA con `mlx-lm` sobre `mlx-community/Qwen3-4B-4bit`. El adaptador cubre 16 capas con rango 8, escala 20,0 y dropout 0,0, lo que supone 7,340 M de parametros entrenables (0,182% del total). La optimizacion usa Adam con tasa de aprendizaje 5e-5, `batch_size` 2, `max_seq_length` 2048, `mask_prompt: true` y 280 iteraciones. La curva de perdida de validacion desciende de 3,585 (iter 1) a 0,645 (iter 50), 0,522 (iter 200) y 0,377 (iter 280), con una perdida final de entrenamiento de 0,360.

El conjunto de entrenamiento tiene 588 filas (529 de entrenamiento, 59 de validacion) con solapamiento nulo de FEN verificado contra los splits de evaluacion bloqueados `[0..30)`. Se compone de 236 ejemplos de opcion multiple de `wieeii/ChessQA-Benchmark` disjuntos, 149 ejemplos directos de ficha de hechos de `Lichess/chess-puzzles` (offset >= 50), 145 ejemplos de pulido Fact-Locked generados por el profesor Qwen3-8B y 58 ejemplos de prosa de gran maestro de ChessQA no vistos. El modelo se entrena para responder en modo `/no_think`, es decir, sin bloques de razonamiento (etiquetas think), lo que reduce la latencia y evita divagaciones en la tarea de pulido.

## Capacidades

- Generacion de texto en ingles orientada a comentario de ajedrez conciso a partir de hechos verificados.
- Pulido Fact-Locked: reescribe fichas de hechos (mejores jugadas, puntuaciones en centipeones o mate, jaques y capturas forzadas, indicadores de seguridad del rey, motivos de puzzle) en prosa natural sin anadir afirmaciones no soportadas.
- Modo `/no_think`: responde sin bloques de razonamiento, adecuado para baja latencia en produccion.
- Integracion con pipeline neuro-simbolica: disenado para ser validado por ACT-Eval antes de mostrar la salida.
- Capacidad multilingue: no disponible (solo ingles declarado).
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible; el modelo no esta entrenado para esas tareas.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Comentario en vivo de partidas en una interfaz de escritorio: el modelo recibe la `PositionFactSheet` generada por Stockfish 19 y `shakmaty` y produce una frase breve por jugada en menos de 3 segundos en Apple Silicon M4, lo que permite actualizar el comentario sin bloquear la interfaz.
- Analisis post-partida con anotaciones verificadas: se procesa cada posicion de la partida, se genera el comentario y ACT-Eval lo valida antes de exportarlo a PGN o a un informe, garantizando cero alucinaciones sobre jugadas legales.
- Explicacion de puzzles de Lichess: a partir de los motivos detectados por el motor, el modelo redacta una pista o solucion en prosa; la model card reporta 100,0% (30/30) de cero alucinaciones y 78,6% (11/14) de recuperacion de motivos en el split bloqueado.
- Asistente de estudio para jugadores de club: integrado en una app local con Ollama (`ollama run hf.co/tirab/chess-commnet-qwen3-4b-ft`), traduce evaluaciones numericas del motor en explicaciones legibles sin requerir GPU dedicada.
- Generacion de contenido editorial sobre ajedrez: redaccion de resumenes de partidas o articulos a partir de fichas de hechos, con la ventaja de que el texto resultante es verificable y no inventa variantes.
- Componente de bajo coste en pipelines de analisis masivo: al ocupar 2,3 GiB en Q4_K_M, puede ejecutarse en portatiles con Apple Silicon o CPU para procesar lotes de posiciones sin depender de APIs externas.
- Filtro previo en herramientas de entrenamiento: generar descripciones de posiciones para datasets de ajedrez con hechos anclados y verificacion determinista posterior.

## Benchmarks y rendimiento

Evaluacion bloqueada sobre un split no visto de n=30 con 0 solapamiento de FEN contra entrenamiento y validacion, con Stockfish 19 como motor de referencia:

| Modelo | ChessQA Semantic (Raw) | ChessQA Semantic (Grounded) | ChessQA Short Tactics (Raw LLM) | ChessQA Short Tactics (Engine Grounded) | Lichess Zero-Hallucination | Lichess 1st-Pass Verified | Lichess Motif Recall | Latencia media |
|---|---|---|---|---|---|---|---|---|
| Qwen3-4B (Base) | 26,7% (8/30) | 50,0% (15/30) | 0,0% (0/30) | 100,0% (30/30) | 100,0% (30/30) | 93,3% (28/30) | 78,6% (11/14) | 2.436 ms |
| ChessCommNet-Qwen3-4B-FT | 20,0% (6/30) | 50,0% (15/30) | 0,0% (0/30) | 100,0% (30/30) | 100,0% (30/30) | 100,0% (30/30) | 78,6% (11/14) | 2.926 ms |
| Qwen3-8B (Base) | 40,0% (12/30) | 70,0% (21/30) | 0,0% (0/30) | 100,0% (30/30) | 100,0% (30/30) | 86,7% (26/30) | 78,6% (11/14) | 4.110 ms |
| ChessCommNet-Qwen3-8B-FT | 50,0% (15/30) | 63,3% (19/30) | 0,0% (0/30) | 100,0% (30/30) | 100,0% (30/30) | 66,7% (20/30) | 78,6% (11/14) | 6.814 ms |

Notas de la model card: el ajuste 4B mejora la verificacion en primera pasada de ACT-Eval del 93,3% (28/30) al 100,0% (30/30), sin reparaciones ni fallbacks, manteniendo 2.926 ms de latencia media. El ajuste 8B se evaluo con un verificador ACT-Eval v2 mas estricto y prioriza la precision semantica bruta en ChessQA (50,0%, +10,0 pp sobre el base 8B) a cambio de 6.814 ms de latencia media.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3 GiB para los pesos GGUF Q4_K_M; el consumo real en inferencia depende del backend y de la longitud de contexto, no disponible en la model card.
- GPU recomendadas: no se especifican en la model card; el entrenamiento y la evaluacion se realizaron en Apple Silicon M4 con 16 GB de memoria unificada.
- Compatibilidad con GPU de consumo: el tamano de pesos (2,3 GiB en Q4_K_M) permite ejecucion en GPUs de consumo con al menos 4 GB de VRAM, aunque la model card no publica mediciones en esas plataformas.
- Opciones de despliegue: `llama.cpp` (CLI con `llama-cli -hf tirab/chess-commnet-qwen3-4b-ft`), Ollama (`ollama run hf.co/tirab/chess-commnet-qwen3-4b-ft`) y `mlx-lm` con el adaptador MLX sobre `mlx-community/Qwen3-4B-4bit`.
- Latencia y throughput: latencia media de 2.926 ms en el split bloqueado de n=30 sobre Apple Silicon M4; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessCommNet-Qwen3-4B-FT | No disponible (base Qwen3-4B) | No disponible | Pulido Fact-Locked de comentario de ajedrez | Apache-2.0 | Hugging Face (GGUF y adaptador MLX) |
| ChessCommNet-Qwen3-8B-FT | No disponible (base Qwen3-8B) | No disponible | Pulido Fact-Locked con mayor precision semantica bruta | No disponible en la informacion proporcionada | Hugging Face (`tirab/chess-commnet-qwen3-8b-ft`) |
| Qwen3-4B (base) | 4B (familia Qwen3) | No disponible | Modelo generalista | Apache-2.0 | Hugging Face (`Qwen/Qwen3-4B`) |
| Qwen3-8B (base) | 8B (familia Qwen3) | No disponible | Modelo generalista | No disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a los modelos presentes en la evaluacion publicada; no se dispone de datos de otros modelos de comentario de ajedrez para comparar.

## Limitaciones y advertencias

- Disenado como pulidor Fact-Locked: la precision semantica bruta en ChessQA sin anclaje del motor es baja (20,0%, 6/30) y el rendimiento en tacticas cortas sin motor es 0,0% (0/30); no debe usarse como motor de analisis autonomo.
- Dependencia fuerte de la pipeline: requiere una `PositionFactSheet` correcta generada por Stockfish 19 y `shakmaty`; errores en la ficha se propagan al comentario.
- Solo ingles: no se declara soporte de otros idiomas.
- Modo `/no_think` obligatorio: el prompt debe incluir `/no_think` para obtener respuestas concisas; sin el, el comportamiento no esta documentado.
- Evaluacion reducida: los benchmarks se basan en un split bloqueado de n=30, por lo que las cifras tienen alta incertidumbre estadistica.
- Riesgo de alucinacion: la model card reporta 0 alucinaciones en el split evaluado con verificacion ACT-Eval, pero no garantiza ausencia de errores fuera de ese dominio.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-4B y los datasets empleados (`wieeii/ChessQA-Benchmark`, `Lichess/chess-puzzles`) tienen sus propias condiciones que deben revisarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- No se especifican limitaciones de contexto distintas de `max_seq_length: 2048` durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/chess-commnet-qwen3-4b-ft
- Modelo hermano 8B: https://huggingface.co/tirab/chess-commnet-qwen3-8b-ft
- Familia Chess CommNet: https://huggingface.co/tirab?search_models=chess-commnet
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Version 4-bit usada en entrenamiento: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Dataset ChessQA-Benchmark: https://huggingface.co/datasets/wieeii/ChessQA-Benchmark
- Dataset Lichess chess-puzzles: https://huggingface.co/datasets/Lichess/chess-puzzles
