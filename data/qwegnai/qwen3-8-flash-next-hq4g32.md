# qwegnai/Qwen3.8-Flash-Next-hq4g32

## Resumen

Qwen3.8-Flash-Next-hq4g32 es un pack de pesos cuantizados del modelo Qwen3.8-Flash-Next de Qwen (Alibaba), publicado por el usuario qwegnai. No es un modelo entrenado desde cero, sino una conversión del checkpoint original a un contenedor propietario llamado QWP1, diseñado exclusivamente para el motor de inferencia Qwegn, un runtime en Swift y Metal 4 optimizado para Apple Silicon. El modelo base es un transformer híbrido MoE de 128,80 mil millones de parámetros con 48 capas, que combina 36 capas Gated-DeltaNet con 12 capas de atención dispersa entrenada (QSA), 512 expertos (10 enrutados más uno compartido) y un cabezal MTP.

La relevancia de este pack radica en que permite ejecutar un modelo de casi 129 mil millones de parámetros en hardware de consumo Apple Silicon con memoria unificada, algo inviable con el checkpoint en BF16. El pack ocupa 76,46 GiB más una tabla PLE de n-gramas de 54,6 GB, con una cuantización de 5,10 bits por parámetro que mantiene el 95,7% de los parámetros de los expertos en formato HQ4_G32_M5.

El autor advierte que este pack ha quedado superado por una versión posterior (Qwen3.8-Flash-Next-QWP-Mixed) con menor tamaño y menor divergencia KL, por lo que recomienda esta última para nuevos despliegues. La licencia es qwen-community-1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas (36 Gated-DeltaNet + 12 atención dispersa QSA), 512 expertos (10 enrutados + 1 compartido), embeddings n-grama por capa (PLE), cabezal MTP, torre de visión |
| Parametros totales | 128,80 B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensión en inferencia probada cerca de 1M con QSA nativa |
| Tipos de cuantizacion | HQ4_G32_M5 (4 bits con rotación Walsh-Hadamard, escala y sesgo FP16) + BF16 en embedding de tokens, torre de visión y compuertas del router; 5,10 bits por parámetro |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que alterna capas Gated-DeltaNet (un mecanismo de estado recurrente) con capas de atención dispersa entrenada (QSA). Esta combinación busca reducir el coste computacional del contexto largo manteniendo la capacidad de recuperación de información. El modelo incluye además 512 expertos en configuración MoE con 10 expertos enrutados y uno compartido por token, embeddings n-grama por capa (PLE) que añaden una tabla de 54,6 GB, un cabezal de predicción multi-token (MTP) para decodificación especulativa y una torre de visión para entrada multimodal.

El pack cuantizado aplica la transformación ortogonal de Walsh-Hadamard por grupos de 32 pesos antes de almacenar los códigos de 4 bits, con escala y sesgo en FP16 (20 bytes por cada 32 pesos, equivalente a 5 bits por peso). El 95,7% de los parámetros (expertos enrutados y compartidos) usa este formato, el 3,4% (atención, DeltaNet, lm_head) también, y solo el 0,9% (embedding de tokens, torre de visión y compuertas del router) permanece en BF16. El autor no proporciona detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (hasta 262.144 tokens nativos, extensible a cerca de 1M en inferencia).
- Razonamiento y recuperación de información en contextos extensos: el pack reporta recuperación 3/3 en pruebas de needle-in-a-haystack desde 64K hasta 1M tokens.
- Generación de código: evaluación de 50 tareas HumanEval más 50 de MBPP con un resultado de 83/100 con razonamiento desactivado.
- Decodificación especulativa mediante el cabezal MTP (Variational MTP-3), que acelera la generación a costa de posible divergencia respecto a la decodificación greedy exacta.
- Capacidades de visión por la torre de visión incluida en el modelo base (los detalles concretos no se especifican en la información disponible).
- Soporte de atención dispersa nativa (QSA) con sidecar opcional `model.qlsa` para el modo `qsa-cluster`.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Análisis de documentos extensos en Apple Silicon: el modelo puede procesar prompts de hasta 262.144 tokens nativos (y cerca de 1M en extensión de inferencia) en un Mac con memoria unificada, lo que permite resumir o extraer información de libros, expedientes o bases de código completas sin fragmentación.
- Asistencia de código en local: con 83/100 en HumanEval+MBPP y decodificación especulativa a 113,7 tok/s en M5 Max, es adecuado para autocompletado y generación de funciones en entornos de desarrollo sobre macOS sin depender de la nube.
- Recuperación aumentada sobre corpus largos: la atención dispersa entrenada y el sidecar QLSA permiten indexar y consultar grandes volúmenes de texto manteniendo la recall en contextos de hasta 1M tokens, útil para sistemas RAG con documentos muy largos.
- Procesamiento por lotes en estación de trabajo: con 2.688 tok/s de prefill en prompts de 10,4K, el pack sirve para tareas de clasificación, extracción o resumen sobre lotes de documentos en un único equipo Apple.
- Investigación en eficiencia de inferencia: al ser un pack con cuantización de 5,10 bits y atención dispersa, es un banco de pruebas para estudiar el equilibrio entre calidad (KLD) y velocidad en hardware de consumo.
- Evaluación de modelos multimodal en local: la torre de visión del modelo base permite experimentar con tareas imagen-texto en un Mac, aunque la información disponible no detalla el alcance exacto de estas capacidades.
- Desarrollo de prototipos de agentes conversacionales: el contexto largo y la decodificación rápida facilitan iterar sobre diálogos multi-turno con historial extenso, siempre que se validen las capacidades de tool calling del modelo base.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), macOS 26, con `llmprobe v0.6.16`, `--kv-mode q4 --temperature 0`:

| Metrica | Resultado |
|---|---|
| Prefill (prompt de 10,4K) | 2.688 tok/s (pico 2.696) |
| TTFT en frío | 113 ms |
| TTFT con caché de prompt caliente | 7 ms |
| Decodificación estándar (serial) | 72,3 tok/s |
| Decodificación especulativa (Variational MTP-3) | 113,7 tok/s |
| Prefill / decodificación a 1M tokens (QSA nativa) | 1.353 / 45,4 tok/s |
| Recuperación needle 64K → 1M | 3/3 en cada longitud |
| Evaluación de código (50 HumanEval + 50 MBPP) | 83/100 (79 con MTP exacto) |

Rendimiento por longitud de contexto (QSA nativa / qsa-cluster):

| Contexto | Prefill tok/s | TTFT | Decode tok/s | Recall |
|---|---|---|---|---|
| 64K | 2.542 / 2.280 | 25,2 s / 28,1 s | 81,7 / 63,0 | 3/3 vs 3/3 |
| 262K | 2.171 / 1.553 | 113,1 s / 158,0 s | 72,3 / 34,8 | 3/3 vs 3/3 |
| 1M | 1.353 / — | 766,5 s / — | 45,4 / — | 3/3 |

El autor advierte que las etiquetas de contexto son nominales y que las longitudes reales tokenizadas difieren (por ejemplo, 245.423 tokens para la rung de 262K y aproximadamente 1.037.119 para 1M). No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el pack ocupa 76,46 GiB más 54,6 GB de tabla PLE, lo que exige un equipo con al menos 128 GB de memoria unificada en la práctica.
- GPU recomendadas: Apple Silicon de gama alta; los benchmarks se realizaron en un M5 Max con 40 núcleos de GPU y 585 GB/s de ancho de banda.
- No cabe en GPUs de consumo NVIDIA (RTX 4090 con 24 GB) ni en Apple Silicon con menos de 128 GB de memoria unificada.
- Opciones de despliegue: exclusivamente el motor Qwegn (Swift + Metal 4); no es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX, al usar el contenedor propietario QWP1.
- Latencia y throughput estimados: TTFT en frío de 113 ms y en caliente de 7 ms para prompts de 10,4K; decodificación de 72,3 tok/s en serie y 113,7 tok/s con MTP-3; a 1M tokens, 1.353 tok/s de prefill y 45,4 tok/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-hq4g32 (este pack) | 128,80 B | 262.144 nativo, ~1M extendido | qwen-community-1.0 | QWP1, solo Qwegn | 5,10 bits/param, 76,46 GiB + 54,6 GB PLE |
| Qwen3.8-Flash-Next-QWP-Mixed (mismo autor) | 128,80 B | 262.144 nativo, ~1M extendido | qwen-community-1.0 | QWP1, solo Qwegn | 98,42 GiB, 2,62× menor KLD, hasta 3.035 tok/s de prefill a 8K |
| Qwen/Qwen3.8-Flash-Next (original) | 128,80 B | 262.144 | qwen-community-1.0 | safetensors (BF16) | Requiere hardware de servidor; no cabe en consumo |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El pack está marcado como superado por Qwen3.8-Flash-Next-QWP-Mixed; el autor recomienda este último para nuevos despliegues por su menor tamaño y menor divergencia KL.
- Formato propietario QWP1: solo carga en el motor Qwegn, lo que limita la portabilidad y ata el despliegue a un runtime concreto en Apple Silicon.
- La decodificación especulativa (Variational MTP-3) puede alterar la salida respecto a la decodificación greedy exacta; el propio autor lo advierte.
- La extensión de contexto más allá de 262.144 tokens es una técnica de inferencia, no un entrenamiento adicional, por lo que la calidad más allá de ese límite no está garantizada.
- El resultado de recuperación 3/3 corresponde a un único ejercicio de tres needles y no constituye una garantía general de precisión.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas en la información disponible.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; debe revisarse el texto de la licencia antes de desplegar en producción.
- El rendimiento depende de la carga de trabajo y de la temperatura del equipo; los números reportados son de un M5 Max concreto.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-hq4g32
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Pack sucesor recomendado: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-QWP-Mixed
