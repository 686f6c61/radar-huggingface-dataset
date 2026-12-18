# zekun-shi/FreeSolo-L-341M

## Resumen

FreeSolo-L-341M es un modelo de lenguaje de tipo transformer, de 341 millones de parámetros, desarrollado por zekun-shi y aceptado en ICLR 2027. Su propuesta principal es una atención de largo alcance sin RoPE ("RoPE-free") que combina una ventana local con RoPE y un mecanismo de recuperación de fragmentos (chunks) seleccionados por norma de clave y recencia, lo que reduce el coste de atención a escala lineal con la longitud de la secuencia.

El modelo se entrenó sobre FineWeb-Edu con una longitud de contexto de 4.096 tokens, y está diseñado para extrapolación de longitud en zero-shot: es decir, mantener cierto rendimiento en contextos más largos que los vistos en entrenamiento. La variante FS-L mantiene un pool acotado de chunks y lee cuatro chunks seleccionados, lo que permite procesar secuencias más largas sin el coste cuadrático de la atención densa.

Es relevante ahora porque propone una alternativa práctica a las técnicas habituales de extensión de contexto (RoPE scaling, YaRN, ventanas deslizantes) en un modelo pequeño y abierto bajo licencia MIT, orientado a investigación en atención dispersa y evaluación con RULER. No es un modelo instruido: es una base model sin instruction tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de largo alcance RoPE-free y atención dispersa por chunks (FS-L) |
| Parametros totales | 341.102.208 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; extrapolación zero-shot evaluada hasta 16k |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

FreeSolo utiliza un transformer en el que RoPE se mantiene únicamente en la ventana local. Para el alcance largo, el modelo aprende claves medias por chunk ("chunk mean keys") que permiten búsqueda, poda por norma y resumen jerárquico. La variante FS-L conserva un pool acotado de chunks seleccionados por norma de clave y recencia, y lee cuatro chunks seleccionados; la atención resultante escala de forma lineal con la longitud de la secuencia. La atención de largo alcance lee tokens originales seleccionados sin rotar sus queries y keys.

El entrenamiento se realizó sobre el dataset FineWeb-Edu con un contexto de 4.096 tokens. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni sobre el uso de RLHF o DPO; la model card indica explícitamente que es un modelo base sin instruction tuning. La innovación técnica destacable es la eliminación de RoPE en la atención de largo alcance combinada con la selección jerárquica de chunks, lo que habilita extrapolación de longitud en zero-shot.

## Capacidades

- Generación de texto en inglés como modelo base (sin instruction tuning).
- Extrapolación de longitud en zero-shot: entrenado a 4k, evaluado hasta 16k.
- Recuperación de información en contexto largo mediante atención dispersa por chunks.
- Atención con coste lineal respecto a la longitud de secuencia.
- Evaluación en tareas de RULER (12 tareas a 2k/4k; 13 tareas a 8k/16k, incluyendo QA-2).
- No dispone de soporte documentado de tool calling, function calling ni modo agente.
- No dispone de capacidades multimodales (visión, audio) documentadas.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en atención dispersa: el modelo sirve como banco de pruebas para estudiar mecanismos de atención RoPE-free y poda por norma de clave, comparando su comportamiento frente a transformers densos.
- Evaluación de extrapolación de longitud: útil para reproducir experimentos de RULER a 2k, 4k, 8k y 16k y medir la degradación del rendimiento con la longitud.
- Recuperación de agujas en contexto largo: la model card incluye un ejemplo de recuperación de un número oculto (5437923), adecuado para validar pipelines de retrieval en secuencias largas.
- Base para fine-tuning específico: al ser un modelo base con licencia MIT, puede adaptarse con SFT a tareas concretas de generación de texto en inglés.
- Prototipado de sistemas de resumen jerárquico: las claves medias por chunk y el resumen jerárquico que describe la arquitectura son aplicables a tareas de summarización de documentos largos.
- Experimentos de eficiencia computacional: comparar el coste lineal de FS-L frente a atención cuadrática en GPUs de gama media, dado el tamaño reducido de 341M parámetros.
- Educación y reproducción de papers: el repositorio incluye comandos de instalación y de replicación de velocidad, útil para cursos y talleres sobre arquitecturas de contexto largo.

## Benchmarks y rendimiento

Resultados de RULER publicados en la model card (checkpoint evaluation, 100 ejemplos por tarea, seed 42):

| Contexto | RULER mean |
|---|---:|
| 2k | 32.32 |
| 4k | 21.72 |
| 8k | 15.27 |
| 16k | 10.36 |

Notas: 12 tareas a 2k/4k; 13 tareas a 8k/16k, donde QA-2 está disponible. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 341M parámetros en fp16 se sitúa en torno a 0,7 GB de pesos, más overhead de activaciones y caché, pero no hay cifra oficial.
- GPU recomendadas: no disponible; la model card indica que se requiere PyTorch con CUDA.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, aunque no se especifican modelos concretos.
- Opciones de despliegue: el autor proporciona un paquete `freesolo-source.zip` y el comando `freesolo-generate`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La model card marca `inference: false` en los metadatos.
- Latencia y throughput: no disponible; la model card menciona un comando de replicación de velocidad en USAGE.md, pero no se incluyen cifras.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas numéricas con modelos de la misma categoría. Como referencia estructural, se puede señalar:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| FreeSolo-L-341M | 341M | 4k entrenamiento, hasta 16k evaluado | Atención RoPE-free dispersa por chunks | MIT |
| FreeSolo-341M (base) | 341M | No disponible | Modelo base del que deriva | MIT |
| Alternativas de 300-400M | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning: no sigue instrucciones de forma fiable sin fine-tuning previo.
- El rendimiento en RULER cae de forma marcada al aumentar el contexto (de 32,32 a 2k hasta 10,36 a 16k), lo que indica degradación en extrapolación.
- La recuperación es dependiente de la tarea, especialmente cuando deben combinarse varios hechos o valores.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación propio de un modelo base de 341M entrenado en FineWeb-Edu; no se documentan mitigaciones.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero no se documentan garantías ni soporte.
- Los metadatos del Hub indican `inference: false`, por lo que el despliegue requiere el paquete de código del autor.
- No se documentan cuantizaciones oficiales ni compatibilidad con runtimes estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zekun-shi/FreeSolo-L-341M
- Paper (arXiv): https://arxiv.org/abs/2610.17191
- Repositorio GitHub: https://github.com/zekun-shi/freesolo
- Colección de modelos FreeSolo: https://huggingface.co/collections/zekun-shi/freesolo-6acf9578abafcae91b20b368
- Guía de uso (USAGE.md): https://huggingface.co/zekun-shi/FreeSolo-L-341M/blob/main/USAGE.md
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
