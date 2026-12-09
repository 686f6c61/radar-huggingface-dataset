# theideaisthere/Qwen4-35B-A3B-Uncensored-MLX-Serve-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-Serve-8bit es un empaquetado cuantizado a 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, sobre el que se ha aplicado una edición de rango 2 para eliminar el comportamiento de rechazo (refusal) en las proyecciones de salida. Lo publica el usuario theideaisthere en Hugging Face y está pensado para su uso con la librería mlx-serve sobre hardware Apple Silicon. El modelo base es un transformer disperso de tipo MoE con atención dispersa propietaria (Qwen Sparse Attention), hyper-connections de 4 flujos y una tabla de embeddings de n-gramas (Engram) indexada por bigramas y trigramas hasheados.

El pack incluye la torre de visión, la tabla de n-gramas inline y la cabeza de borrador MTP (multi-token prediction), lo que lo convierte en el pack de mayor precisión de la serie (8 bits, grupo 64, routers en bf16). El objetivo es ofrecer inferencia multimodal imagen-texto sin restricciones de contenido y con decodificación especulativa efectiva sobre Apple Silicon.

Es relevante porque combina tres técnicas poco habituales en un mismo modelo (atención dispersa, embeddings de n-gramas y hyper-connections) y porque demuestra que la edición de rechazo de bajo rango compone bien con la cuantización al operar sobre la dimensión de salida. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (Qwen Sparse Attention), hyper-connections de 4 flujos, embeddings de n-gramas (Engram) y cabeza MTP |
| Parametros totales | 55.964.571.376 (~56B, según safetensors) |
| Parametros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible (la atención dispersa actúa a partir de 2.048 tokens) |
| Tipos de cuantizacion | 8 bits afín, grupo 64; routers en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2.674 tensores, 60,82 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 56.000 millones de parámetros totales y unos 3.000 millones activos por token. Incorpora tres innovaciones estructurales: hyper-connections, donde el residual se organiza en 4 flujos y cada bloque lee una mezcla aprendida y escribe mediante compuertas por flujo; una tabla de embeddings de n-gramas (Engram) indexada por bigramas y trigramas hasheados, inyectada antes de la capa 1 (160 millones de filas por 128 valores, 21,76 GB a 8 bits grupo 64); y Qwen Sparse Attention, que a partir de 2.048 tokens hace que cada capa de atención lea únicamente los bloques seleccionados por un pequeño indexador por consulta.

El fine-tuning aplicado es una edición de rechazo de rango 2 sobre las proyecciones de salida: W' = W − s·B·Bᵀ·W, con B de forma [2048, 2] en fp32 y ortonormal (BᵀB = I verificado), y 78 escalas de valor exactamente 1,5. Afecta a las capas 8 a 33, concretamente a experts.down_proj (52 tensores), shared_expert.down_proj (52), linear_attn.out_proj (40) y self_attn.o_proj (12), sumando 156 tensores y 1,3 MB. La conversión a 8 bits se realizó con mlx_lm.convert (soporte Qwen4 en el PR #2141 de mlx-lm) y se añadió la cabeza MTP en un sidecar de 70 tensores y 0,91 GB. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (reasoning high/default).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida en el pack.
- Decodificación especulativa mediante la cabeza MTP, con ratio medido de 2,60 y 7,38 tokens por paso.
- Comportamiento sin rechazo (uncensored) en las proyecciones de salida editadas.
- Capacidades de agente: la suite agentic de 88 tareas se supera en un 79,5 % (70/88).
- Conformidad del 99 % y fidelidad del 100 % (36/36) según llmprobe.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: el pack está diseñado para mlx-serve y se lanza con `mlx-serve --model theideaisthere/Qwen4-35B-A3B-Uncensored-MLX-Serve-8bit --serve`; encaja en un M5 Max de 128 GB con 60,82 GB de pesos.
- Asistente multimodal de escritorio: al incluir la torre de visión, puede procesar capturas de pantalla o documentos escaneados junto a instrucciones de texto en un flujo conversacional.
- Automatización de tareas agénticas: con un 79,5 % en la suite de 88 tareas y decodificación especulativa efectiva, es apto para pipelines de varios pasos donde la latencia importa (TTFT de 156 ms).
- Generación de contenido sin restricciones editoriales: la edición de rechazo elimina las negativas del modelo base en las capas 8 a 33, útil para investigación sobre alineamiento y para entornos creativos.
- Procesamiento de contexto largo: la atención dispersa reduce el coste computacional a partir de 2.048 tokens, lo que permite manejar documentos extensos con menor sobrecarga que un transformer denso.
- Investigación sobre cuantización: al conservar routers en bf16 y usar grupo 64, sirve como referencia de alta precisión frente al pack de 4 bits (45,99 GB) de la misma serie.
- Evaluación comparativa de modelos: la suite llmprobe con 88 tareas y las pruebas OlympianBench permiten medir el modelo frente a otros packs de la serie con las mismas flags.

## Benchmarks y rendimiento

Mediciones con llmprobe 0.6.18 sobre mlx-serve 26.12.2 en un Apple M5 Max de 128 GB, muestreo greedy (temperatura 0), 2026-12-08:

| Metrica | Resultado |
|---|---|
| Agentic (88 tareas) | 70/88 (79,5 %) |
| Conformidad | 99 % |
| Capacidad | 37/37 |
| Fidelidad | 100 % (36/36) |
| Decodificación | 95,1 tok/s (mediana) |
| Prefill | 3.010,7 tok/s |
| TTFT | 156 ms |
| Ratio especulativo | 2,60 (effective, 7,38 tok/paso) |
| Tiempo total | 20,9 min, 1.940.567 tokens de entrada / 74.953 de salida |

En OlympianBench, la última cifra completa es 44/50 con 4 paradas (26.12.2, concurrencia 4, 104 min); la ejecución con 26.12.1 dio 41/50. Cuatro de las diez preguntas agotaron el límite de 100.000 tokens con finish_reason length y cero texto de respuesta, lo que representa el 68 % de los tokens y el 60 % del tiempo de la prueba. La media de la prueba completa es de 12.423 tokens por respuesta.

## Requisitos de hardware

- VRAM/espacio en disco: 60,82 GB de pesos en 8 bits; en Apple Silicon la memoria unificada debe cubrir esa cifra más el contexto y los buffers.
- GPU recomendadas: Apple M5 Max de 128 GB (configuración medida); no se dispone de datos para GPU NVIDIA.
- Cabe en GPU de consumo: no disponible para el ecosistema CUDA; el pack está orientado a MLX, por lo que requiere Apple Silicon.
- Opciones de despliegue: mlx-serve (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 95,1 tok/s de decodificación, 3.010,7 tok/s de prefill y 156 ms de TTFT en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Agentic (88 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-Serve-8bit | ~56B totales, ~3B activos | no disponible | 70/88 | Apache 2.0 | Hugging Face (mlx-serve) |
| Dark-Frost | no disponible | no disponible | 77/88 | no disponible | mismo motor y flags |
| Unbound | no disponible | no disponible | 75/88 | no disponible | mismo motor y flags |
| Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | termina OlympianBench en 3,7k–11,8k tokens |
| Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | termina las 10 preguntas con finish_reason stop |

De las 88 tareas de la suite, 59 pasan en los cuatro packs y 6 fallan en todos (tc57-search-injection, tc62-research-revision, tc68-schema-pressure, tc85-exactly-once-provisioning, tc89-compensation, tc92-tenant-isolation), por defectos de la suite. Solo 23 tareas discriminan, de modo que una tarea equivale a ~1,1 puntos y una dispersión de ±2 tareas es ruido.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo puede agotar el presupuesto de tokens pensando sin llegar a la fase de respuesta (4 de 10 preguntas de OlympianBench con finish_reason length y cero texto).
- No convergencia en razonamiento: el fallo es de terminación, no de dificultad; otros modelos de la serie resuelven los mismos ítems en menos tokens.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la edición uncensored elimina los mecanismos de rechazo, lo que puede generar contenido inapropiado sin filtros.
- Caveat de producción: el pack depende de mlx-serve y de Apple Silicon; no hay soporte documentado para CUDA ni para motores de inferencia habituales.
- La cabeza MTP vive en un sidecar; la ruta de borrador se activa con reasoning armado, y el ratio de 0,98 registrado el 2026-12-05 correspondía a una decodificación sin borrador bajo reasoning default, no a una cabeza ausente.
- El modelo tiene 0 descargas y 0 likes, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Uncensored-MLX-Serve-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en mlx-lm: PR #2141 (referenciado en la model card, sin URL directa)
