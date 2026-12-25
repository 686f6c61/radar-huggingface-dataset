# Transl/Nested-MoE-Qwen3.5-122B-A10B

## Resumen

Nested-MoE-Qwen3.5-122B-A10B es un checkpoint destilado y multimodal del modelo Qwen3.5-122B-A10B, publicado por el autor Transl bajo licencia Apache 2.0. El proyecto, denominado Nested-MoE, propone una metodología para obtener una familia de modelos con distintos presupuestos de memoria a partir de un único MoE preentrenado: se ordenan los expertos de cada capa y se exportan subconjuntos de entre 16 y 256 expertos sin reentrenar.

El modelo mantiene activos 8 expertos por token en cada capa enrutada, independientemente del tamaño exportado. La variante de referencia con 128 de 256 expertos ocupa 120,26 GiB de pesos y obtiene una media de 73,28 en nueve benchmarks (el 96,3 % de la media del profesor congelado, 76,12). El checkpoint publicado en el repositorio corresponde al tamaño máximo evaluado (256 expertos, 228,29 GiB, media 75,76).

Resulta relevante porque demuestra que es posible adaptar el mismo modelo base a restricciones de memoria muy distintas (desde 25,73 GiB con 16 expertos hasta 228,29 GiB con 256) sin reentrenar, lo que facilita el despliegue en hardware heterogéneo. Además, incorpora capacidad de entrada imagen-texto (pipeline `image-text-to-text`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) anidada; multimodal (image-text-to-text) |
| Parametros totales | 122B según la nomenclatura del modelo base (recuento de parámetros sin verificar; no inferir VRAM a partir de él) |
| Parametros activos | 10B según la nomenclatura del modelo base; 8 expertos activos por token en cada capa enrutada |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos distribuidos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 245,1 GB; pesos exportables entre 25,73 y 228,29 GiB según expertos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-122B-A10B, un MoE multimodal con 122B de parámetros totales y 10B activos (8 expertos activos por token). Nested-MoE aplica un proceso de destilación conjunto: en cada capa enruta y ordena los expertos y, en cada paso de entrenamiento, destila simultáneamente dos tamaños muestreados (por ejemplo, 128 y 256 expertos). Los subconjuntos más pequeños conservan los primeros expertos del ranking de cada capa. El proceso se ejecuta durante 125 pasos (aproximadamente una época) sobre 16K pares imagen-pregunta.

La innovación principal es que un único entrenamiento produce una familia de checkpoints exportables con cualquier número entero de expertos entre 16 y 256 por capa, sin reentrenamiento adicional. Los ocho tamaños recomendados (16, 32, 48, 64, 96, 128, 192 y 256 expertos) fueron muestreados durante el entrenamiento. El checkpoint publicado corresponde al de 256 expertos (media 75,76) mientras que el profesor congelado obtiene 76,12. El método y el código se publican en arXiv:2612.37744 y en el repositorio GitHub Transl9/Nested-MoE.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `conversational`).
- Comprensión de imágenes y preguntas visuales (pipeline `image-text-to-text`): la model card incluye un ejemplo de pregunta sobre un gráfico de barras.
- Razonamiento multimodal multi-turno (según tags del repo: `multimodal`, `conversational`).
- Distintos presupuestos de memoria: la misma arquitectura se exporta con 16 a 256 expertos por capa.
- Razonamiento sobre documentos con imagen (ejemplo de validación con `examples/chart.png`).
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües detalladas: no disponible (la model card incluye documentación en chino, pero no especifica idiomas del modelo).
- Modo thinking / etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de gráficos y tablas en informes: el modelo admite imagen y pregunta de forma nativa (el propio autor valida con una pregunta sobre el gráfico más alto), lo que permite extraer conclusiones de informes escaneados sin pipeline OCR separado.
- Despliegue en hardware heterogéneo con presupuesto de memoria fijo: exportando 48 expertos (52,73 GiB) cabe en una GPU con 64 GiB de memoria para pesos; con 32 expertos (39,23 GiB) reduce aún más el requisito. Es adecuado cuando el mismo producto debe correr en nodos con distintos límites de VRAM.
- Evaluación de razonamiento multimodal en entornos de investigación: la familia de checkpoints (16 a 256 expertos) permite estudiar la relación entre tamaño de pesos y precisión (de 44,16 a 75,76 de media) empleando una única base.
- Prototipado con presupuesto muy reducido: con 16 expertos (25,73 GiB) se obtiene un modelo multimodal funcional para experimentación, con la posibilidad de escalar a 32 o 48 expertos sin cambiar de código.
- Procesos de destilación y ajuste fino: el repositorio incluye `docs/TRAINING.md` y `nmoe export` para reexportar checkpoints o entrenar sobre datos propios, útil para equipos que quieran adaptar el modelo a dominios específicos.
- Asistente de atención al cliente con soporte de imagen: el modelo acepta conversaciones con imágenes y texto; la ventana de contexto no está publicada, por lo que la idoneidad para sesiones largas debe validarse antes de producción.
- Integración en pipelines de desarrollo de código o agentes: no se confirma soporte de tool calling en la información disponible, por lo que este caso de uso no puede justificarse con los datos actuales.

## Benchmarks y rendimiento

La model card publica la media no ponderada de nueve benchmarks (escala 0-100) para los ocho tamaños exportados y para el profesor congelado (76,12). No se desglosan las métricas individuales en la información proporcionada.

| Modelo / export | Expertos por capa | Pesos (GiB) | Media (9 benchmarks) |
|---|---:|---:|---:|
| Nested-MoE (16) | 16 | 25,73 | 44,16 |
| Nested-MoE (32) | 32 | 39,23 | 56,54 |
| Nested-MoE (48) | 48 | 52,73 | 61,52 |
| Nested-MoE (64) | 64 | 66,24 | 63,63 |
| Nested-MoE (96) | 96 | 93,25 | 68,76 |
| Nested-MoE (128) | 128 | 120,26 | 73,28 |
| Nested-MoE (192) | 192 | 174,27 | 74,87 |
| Nested-MoE (256, checkpoint publicado) | 256 | 228,29 | 75,76 |
| Profesor congelado (Qwen3.5-122B-A10B) | — | — | 76,12 |

No se han publicado resultados individuales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 25,73 GiB con 16 expertos; 39,23 GiB con 32; 52,73 GiB con 48; 66,24 GiB con 64; 93,25 GiB con 96; 120,26 GiB con 128; 174,27 GiB con 192; 228,29 GiB con 256. Hay que sumar KV cache, runtime y activaciones (la documentación del proyecto indica reservar espacio adicional de RAM para KV cache y runtime en CPU).
- GPU recomendadas: el autor valida el plan de tamaño para, por ejemplo, 64 GiB de presupuesto de pesos, que encaja en una GPU de 80 GiB (A100/H100) con holgura; 120,26 GiB (128 expertos) requiere, como mínimo, dos GPUs de 80 GiB o una GPU con 128+ GiB; 228,29 GiB (256 expertos) requiere varias GPUs de 80 GiB.
- GPU de consumo: con 16 expertos (25,73 GiB) cabe en GPUs consumer de 24 GiB solo si se añade cuantización, que la model card no documenta; no disponible confirmación de que encaje en RTX 4090 con los pesos sin cuantizar.
- Opciones de despliegue: script propio `nmoe` (clonado desde github.com/Transl9/Nested-MoE) con subcomandos `plan`, `download`, `verify`, `run` y `export`. También es compatible con `transformers` según la librería declarada. vLLM, llama.cpp, Ollama y TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles. La documentación del proyecto menciona `docs/MEMORY.md` y la opción de ejecución en CPU, pero no publica cifras de throughput ni de latencia.
- Almacenamiento: la primera exportación descarga 228,31 GiB; reserva picos de 4,68 GiB para un shard temporal, más metadatos y cachés.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento (9 benchmarks, media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen3.5-122B-A10B (256 expertos) | 122B / 10B (8 expertos activos) | no disponible | 75,76 | Apache 2.0 | Hugging Face (Transl/Nested-MoE-Qwen3.5-122B-A10B) |
| Nested-MoE-Qwen3.5-122B-A10B (128 expertos) | 122B / 10B (8 activos) | no disponible | 73,28 | Apache 2.0 | Exportable mediante `nmoe export` |
| Qwen3.5-122B-A10B (profesor) | 122B / 10B | no disponible | 76,12 | no disponible en la información proporcionada | Hugging Face (Qwen/Qwen3.5-122B-A10B) |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al reducir el número de expertos cae la precisión de forma apreciable: 44,16 de media con 16 expertos frente a 75,76 con 256; es imprescindible validar cada export sobre las tareas propias.
- El recuento de parámetros que aparece en el nombre (122B-A10B) está sin verificar; no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- No se publican la longitud de contexto ni los idiomas soportados; no se debe asumir un contexto concreto.
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso tipo agente.
- Riesgo de alucinación estándar en modelos conversacionales; en tareas sobre imágenes no se documenta evaluación de fiabilidad.
- No hay resultados individuales por benchmark (MMLU, HumanEval, GSM8K, etc.), lo que dificulta la comparación con otros modelos.
- Licencia Apache 2.0 permite uso comercial; consultar `NOTICE` del repositorio para modificaciones declaradas por el autor.
- El repositorio pesa 245,1 GB y la exportación requiere descargar 228,31 GiB en shards; prever espacio en disco y tiempos de descarga.
- El número de descargas (36) y likes (0) sugiere un modelo muy reciente (publicado el 21 de diciembre de 2026), sin comunidad que haya validado su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3.5-122B-A10B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Paper: https://arxiv.org/abs/2612.37744
- Código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue (inglés): https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue (chino): https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Presupuestos de exportación recomendados: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md#recommended-export-budgets
- Resultados por tamaño: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento propio: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Memoria en GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Instalación: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md#install
- Licencia: https://github.com/Transl9/Nested-MoE/blob/main/LICENSE
- NOTICE: https://github.com/Transl9/Nested-MoE/blob/main/NOTICE
