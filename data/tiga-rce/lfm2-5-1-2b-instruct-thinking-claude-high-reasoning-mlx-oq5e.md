# TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ5e

## Resumen

LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ5e es una cuantizacion mixta de precision del modelo LFM2.5-1.2B-Instruct-Thinking, un modelo de lenguaje de aproximadamente 1.170 millones de parametros, publicada por el usuario TiGa-RCE en Hugging Face. El modelo base pertenece a la familia LFM2.5 de Liquid AI, aunque el autor de esta version no documenta explicitamente el origen del checkpoint original ni el proceso de ajuste que da lugar al sufijo "Claude-High-Reasoning".

El artefacto es una conversion a formato MLX, pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX y la herramienta de cuantizacion oQ (oMLX v0.8.6rc1). Emplea cuantizacion mixta de precision: el 80,6 % de los pesos se almacena en 5 bits con grupo de 64, el 19,1 % en 6 bits, un 0,27 % en 8 bits y una fraccion residual en BF16, lo que da una media efectiva de 5,700 bits por peso y un tamano de repositorio de 0,8 GB.

Su relevancia es practica: permite desplegar un modelo de ~1,2B parametros con modo de razonamiento en equipos con memoria unificada modesta, a costa de una perdida de calidad derivada de la cuantizacion agresiva. El modelo no cuenta con descargas ni valoraciones en el momento de la consulta, y su model card es puramente tecnica sobre el proceso de cuantizacion, sin informacion sobre entrenamiento, capacidades o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM2.5; no detallada en la model card) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ mixta: affine 5-bit (grupo 64), affine 6-bit (grupo 64), affine 8-bit (grupo 64), BF16 residual; media efectiva 5,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx), cuantizacion oQ |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por la nomenclatura (LFM2.5) cabe situarla en la familia LFM2 de Liquid AI, pero no se confirma en la informacion disponible el tipo de bloque (transformer, convolucional hibrido o mezcla de expertos), el numero de capas, la dimension oculta ni la ventana de contexto. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo fases de RLHF, DPO o ajuste supervisado.

Lo unico documentado con precision es el proceso de cuantizacion. Se aplico oQ de oMLX v0.8.6rc1, que asigna precision por tensor segun su sensibilidad: la mayor parte de los pesos (0,944B, el 80,636 %) queda en 5 bits con grupo de 64, 0,223B (19,084 %) en 6 bits, 0,003B (0,269 %) en 8 bits y una fraccion de 0,000B (0,011 %) en BF16. El checkpoint completo ocupa 0,834 GB (0,777 GiB). El autor indica que la version se re-cuantizo el 2026-12-09 y recomienda volver a descargarla si se tenia una copia anterior.

## Capacidades

- Generacion de texto autoregresiva en formato MLX; el modelo base es de tipo instruct, segun el nombre.
- Modo de razonamiento: el sufijo "Thinking" sugiere soporte de cadenas de razonamiento extendidas, aunque la model card no detalla el formato ni las etiquetas think empleadas.
- Ajuste orientado a razonamiento de alta intensidad ("Claude-High-Reasoning" en el nombre), sin documentacion sobre el dataset o metodo de ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 0,8 GB y el formato MLX permiten cargar el modelo en equipos con 8-16 GB de memoria unificada para tareas de generacion de texto y razonamiento ligero.
- Prototipado de pipelines de razonamiento: util para experimentar con cadenas de pensamiento en local antes de migrar a modelos mayores, dado su bajo coste de almacenamiento y carga.
- Asistentes de texto en aplicaciones de escritorio para macOS: al integrarse con MLX, puede embeberse en apps nativas que requieran inferencia sin conexion.
- Clasificacion y extraccion de informacion en lotes pequenos: con 1,2B parametros y cuantizacion de 5 bits, es viable para tareas de etiquetado o resumen sobre documentos cortos en entornos con recursos limitados.
- Educacion e investigacion sobre cuantizacion: sirve como caso de estudio de cuantizacion mixta oQ, comparando la distribucion de bits con el modelo original en BF16.
- Evaluacion comparativa de calidad tras cuantizacion: permite medir la degradacion introducida por la media de 5,700 bits/peso frente al checkpoint sin cuantizar en tareas de razonamiento.
- Despliegue en entornos con restricciones de memoria: para demos o pruebas de concepto donde no se dispone de GPU dedicada y se prefiere hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 1 GB para los pesos (0,834 GB) mas overhead de activaciones y cache KV; con contexto corto, un equipo con 8 GB de memoria unificada deberia ser suficiente.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) por el formato MLX; no es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; en GPUs NVIDIA consumer requeriria conversion a otro formato (GGUF, safetensors estandar).
- Opciones de despliegue: MLX (libreria oficial) y oMLX; para otros entornos seria necesaria una conversion a llama.cpp, Ollama o vLLM, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ5e (este) | 1,170B | no disponible | MLX oQ 5,700 bits/peso | no disponible | Hugging Face, 0 descargas |
| LFM2.5-1.2B-Instruct-Thinking (base, sin cuantizar) | ~1,2B | no disponible | safetensors/BF16 | no disponible | no verificada en la informacion |
| Otros modelos ~1B en MLX (p. ej. Llama 3.2 1B Instruct, Qwen2.5 1.5B) | 1-1,5B | 128K-32K segun modelo | MLX 4/6/8-bit | licencias comunitarias | amplia disponibilidad |

La comparativa con alternativas concretas no puede completarse con datos verificados a partir de la informacion proporcionada; los modelos citados como referencia no se han contrastado en esta ficha.

## Limitaciones y advertencias

- La cuantizacion a una media de 5,700 bits/peso introduce degradacion de calidad respecto al modelo en BF16, especialmente en tareas de razonamiento y matematicas.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no hay garantias sobre el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinacion inherente a modelos de ~1,2B parametros, agravado por la cuantizacion.
- No se especifica la licencia, por lo que el uso comercial queda sin base legal clara hasta confirmarla con el autor o con el modelo base.
- El nombre del repositorio sugiere un ajuste derivado de un modelo "Claude", lo que puede plantear dudas sobre la procedencia y los terminos de uso del checkpoint original.
- Formato exclusivo MLX: no es directamente utilizable en CUDA, ROCm ni en la mayoria de servidores de inferencia convencionales.
- Sin descargas ni validacion de la comunidad; el artefacto no ha sido auditado de forma independiente.
- No hay informacion sobre la longitud de contexto real, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ5e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Documentacion de MLX: no disponible en la informacion proporcionada
- Modelo base LFM2.5-1.2B-Instruct-Thinking: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
