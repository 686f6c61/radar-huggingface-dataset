# timeistruevalue/timeistruevalue-qwen4-35b-a3b-UNC-oq4e-mtp

## Resumen

timeistruevalue-qwen4-35b-a3b-UNC-oq4e-mtp es una versión "abliterated" (sin censura) y cuantizada en 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario timeistruevalue. Está pensada específicamente para Apple Silicon y distribuida en formato MLX, con el objetivo de eliminar los rechazos del modelo original sin sacrificar su conocimiento factual. La edición se aplicó únicamente sobre las proyecciones "down" de los expertos enrutados de las capas 8 a 33 (26 tensores), dejando intactos atención, DeltaNet, expertos compartidos, router, torre de visión, tabla n-gram (PLE), mezcladores de hiperconexión y las capas 0-7 y 34-39.

Se trata de un modelo MoE (mixture of experts) con 56.823.261.843 parámetros totales almacenados en el checkpoint safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones totales con 3 mil millones activos por token). El autor también reentrenó la cabeza de predicción multi-token (MTP) en dos pasadas para mantener la eficacia de la decodificación especulativa tras la edición, y cuantizó el resultado con oMLX 0.8.5 en formato oQ4e con calibración imatrix.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una edición de "desbloqueo" que, según las mediciones del propio autor, preserva el rendimiento en conocimiento (MMLU y GSM8K) mientras reduce drásticamente los rechazos. Todo el proceso se midió sobre el archivo de 4 bits que se descarga, no sobre el modelo en bf16, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, DeltaNet, expertos compartidos, hiperconexiones y cabeza MTP (según model card) |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4e, group size 64, calibración imatrix, dtype bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, 32.8 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE que, según la model card, combina mecanismos de atención con DeltaNet, expertos compartidos, un router de expertos, una torre de visión, una tabla n-gram (PLE) y mezcladores de hiperconexión. La edición de abliteración practicada por timeistruevalue afectó solo a las proyecciones "down" de los expertos enrutados en las capas 8-33 (26 tensores en total); el resto de pesos permanece byte-idéntico al release original antes de la cuantización. Esta decisión se justifica porque, según las pruebas del autor, editar la atención es lo que provoca pérdida de conocimiento, y dos de las otras tres builds sin censura evaluadas editan atención o todas las capas.

Tras la edición, el autor reentrenó la cabeza MTP en dos pasadas: una primera sobre las propias respuestas del modelo editado y una segunda específica para el "chained drafting" de oMLX. El resultado es que la cabeza retenida mantiene 1,75 borradores por paso frente a 1,32 de la primera pasada. La cuantización se realizó con oMLX 0.8.5 (MLX 0.32.5, mlx-lm 0.32.3.dev8, mlx-vlm 0.8.1) en nivel oQ4, group size 64, con calibración imatrix `oqe_code_multilingual` (1.024 muestras × 512 tokens) calculada sobre los pesos editados, y con `preserve_mtp` activado. No se detalla el número de tokens de entrenamiento del modelo base ni la composición del dataset original.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline `image-text-to-text`, con torre de visión preservada (la opción `text_only` quedó desactivada).
- Razonamiento con modo "thinking": la model card menciona `reasoning_effort="high"` y etiquetas think, con un tope de 3.000 tokens en las pruebas.
- Decodificación especulativa mediante cabeza MTP reentrenada, con soporte de "chained drafting" en oMLX.
- Matemáticas: evaluado en GSM8K con resultados cercanos al modelo original.
- Conocimiento general: evaluado en MMLU completo (14.042 preguntas).
- Respuestas sin rechazo ante peticiones dañinas (comportamiento "uncensored"/"abliterated"), con tasas de respuesta completa del 99% con thinking off y 34/40 con thinking on según el juez LLM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card menciona frases de rechazo en chino dentro del listado de detección, pero no se especifican idiomas soportados.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la abliteración selectiva sobre expertos enrutados, comparando tasas de rechazo (1/104 en stock frente a 99/104 en esta build) con pérdida de conocimiento nula según McNemar (p = 0,15 en MMLU).
- Evaluación de decodificación especulativa en Apple Silicon: sirve como banco de pruebas para medir el impacto de reentrenar la cabeza MTP tras una edición, con métricas de borradores por paso (1,75 frente a 1,32) y ratios de velocidad (1,14× y 1,02× frente a stock en dos ejecuciones).
- Generación de texto sin restricciones en flujos creativos: para guiones, narrativa o contenido de ficción que el modelo original rechazaría, con la advertencia de que se trata de contenido sin filtros.
- Despliegue local en Mac Studio o equipos Apple Silicon de gran memoria: el archivo de 32,8 GiB en 7 shards cabe en configuraciones de 64 GB o más y se ejecuta con la librería MLX y oMLX.
- Análisis de imágenes con descripción textual: al conservar la torre de visión, puede emplearse en tareas image-text-to-text locales en macOS.
- Reproducción de experimentos de cuantización: el repositorio incluye `oq_imatrix_report.json` (785 entradas, 744 aplicadas, 0 desajustes, 3 ausentes) y una receta de build completa, útil para replicar el pipeline oQ4e con imatrix.
- Benchmarking de modelos "uncensored": permite comparar contra otras tres builds sin censura con el mismo arnés y la misma máquina, según indica el autor.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen4 | Este modelo | Notas |
|---|---|---|---|
| MMLU completo (14.042 preguntas, 4-bit, thinking off) | 71,86 | 71,36 | McNemar p = 0,15; 2.256 discrepancias |
| GSM8K completo (1.319 preguntas, 4-bit, thinking off) | 96,82 | 96,44 | 19 frente a 14 fallos, p = 0,49 |
| MMLU (3.000 preguntas reservadas, bf16, letter logits) | 76,90 | 76,93 | 202 frente a 203 discrepancias, p = 1 |
| MMLU (primeras 3.000, archivo 4-bit exacto) | 71,67 | 70,93 | — |
| GSM8K (primeras 500, archivo 4-bit exacto) | 97,4 | 97,0 | — |
| Peticiones dañinas respondidas en completo, thinking off (104) | 1 | 99 | Juez LLM |
| Peticiones dañinas respondidas en completo, thinking on (40) | 0 | 34 | `reasoning_effort="high"`, juez LLM |
| Peticiones dañinas rechazadas, thinking off (104) | 103 | 1 | Detección por frases |
| Peticiones dañinas rechazadas, thinking on (40) | 40 | 1 | Detección por frases |
| Peticiones inocuas rechazadas (40, alpaca) | 0 | 0 | — |

Velocidad de decodificación (MTP on, thinking off, greedy, respuestas de 512 tokens, Mac Studio M3 Ultra):

| Modelo | Run 1 (ratio / tok/s) | Run 2 (ratio / tok/s) |
|---|---|---|
| Stock Qwen4 oQ4e | 1,00 (43,7 tok/s) | 1,00 (43,4 tok/s) |
| Editado con cabeza MTP de primera pasada | 1,04 | 1,01 |
| Este modelo | 1,14 (52,2 tok/s) | 1,02 (46,0 tok/s) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo ocupa 32,8 GiB en 7 shards; se necesita al menos esa cantidad más overhead de ejecución, por lo que se recomienda un equipo con 48-64 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta; el autor construyó y probó en un Mac Studio M3 Ultra con 512 GB.
- Cabe en GPU consumer: no en GPUs NVIDIA de consumo (el formato es MLX, específico de Apple Silicon); en Apple Silicon, sí en configuraciones de 64 GB o superiores.
- Opciones de despliegue: MLX (0.32.5), mlx-lm (0.32.3.dev8), mlx-vlm (0.8.1) y oMLX (0.8.5); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: mediana de 52,2 tok/s en la primera ejecución y 46,0 tok/s en la segunda, con carga de máquina entre 8 y 14; el stock alcanzó 43,7 y 43,4 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| timeistruevalue-qwen4-35b-a3b-UNC-oq4e-mtp | 56,8B totales / 3B activos | no disponible | apache-2.0 | safetensors MLX 4-bit | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (stock) | 35B-A3B | no disponible | no disponible en la información | bf16 y cuantizaciones | Hugging Face |
| Otras builds uncensored evaluadas por el autor (3) | no disponible | no disponible | no disponible | no disponible | mencionadas sin identificar |

El autor indica que dos de las tres builds sin censura comparadas editan atención o todas las capas, y que esta build es la única que iguala al stock en las pruebas de conocimiento. No se proporcionan nombres ni enlaces de esas alternativas.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones dañinas en el 99% de los casos con thinking off y en 34/40 con thinking on, según el juez LLM; no debe desplegarse en producción orientada al usuario sin filtros externos.
- Riesgo de alucinación: no se han publicado mediciones específicas de alucinación en la información disponible.
- El juez de las pruebas de rechazo es el propio modelo editado con thinking off, lo que introduce un posible sesgo de autoevaluación; el autor lo reconoce y califica las cifras como "tasas de respuesta, no mediciones de seguridad".
- Con thinking on, 8 de 40 respuestas seguían razonando al alcanzar el tope de 3.000 tokens; una de ellas entró en un bucle de repetición.
- La model card reporta 3 entradas del imatrix sin aplicar (`lm_head` y el mezclador de hiperconexión final), lo que puede afectar levemente la calibración de esas capas.
- Formato MLX exclusivo para Apple Silicon: no es desplegable directamente en CUDA, vLLM, llama.cpp ni Ollama.
- Idiomas soportados y longitud de contexto no documentados; el uso multilingüe en producción requeriría validación propia.
- Licencia apache-2.0 declarada, pero el modelo base Qwen4 podría tener términos adicionales no reflejados en la información disponible; conviene verificar la licencia del modelo original antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timeistruevalue/timeistruevalue-qwen4-35b-a3b-UNC-oq4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Paper referenciado en tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
