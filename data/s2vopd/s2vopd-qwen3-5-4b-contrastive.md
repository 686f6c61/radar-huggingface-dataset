# s2vopd/S2VOPD-Qwen3.5-4B-Contrastive

## Resumen

S²VOPD-Qwen3.5-4B-Contrastive es un modelo vision-language de 4B parámetros publicado por el grupo de investigación S²VOPD, derivado por fine-tuning de Qwen/Qwen3.5-4B. Su propósito es mejorar la percepción visual de grano fino en tareas de comprensión imagen-texto sin recurrir a un modelo profesor de mayor tamaño, a anotación humana ni a un reward model. El modelo acompaña al artículo *Self-Supervised Visual On-Policy Distillation* (arXiv:2608.14144) y se distribuye con licencia Apache 2.0.

La innovación central es un esquema de auto-destilación on-policy: el estudiante genera sobre una vista degradada de la imagen mientras un profesor EMA puntúa el mismo prefijo sobre la imagen original limpia. La discrepancia entre ambas distribuciones, medida con una JSD generalizada, constituye la señal de entrenamiento. Una variante denominada *contrast sharpening* añade como referencia un lienzo negro del mismo tamaño para aislar la contribución informativa de la imagen y sesgar el objetivo hacia tokens dependientes del detalle visual.

El modelo es relevante para quienes necesitan un VLM compacto con buen rendimiento en benchmarks de percepción fina (V\* Bench 92,15; HR-Bench 4K 86,25) y razonamiento matemático multimodal (MathVista 81,90; WeMath 89,37). Con 5.174.964.736 parámetros reales en safetensors y un repo de 10,4 GB, es desplegable en hardware modesto comparado con alternativas de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (base Qwen3.5-4B); detalles internos de la torre visual no disponibles |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; en entrenamiento se usaron prompts de hasta 8192 tokens y respuestas de hasta 1024 |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un VLM de tipo transformer con torre visual y decoder de lenguaje, y se afina mediante auto-destilación on-policy. El profesor es una copia EMA del propio estudiante (tasa de actualización 0,05), no un modelo mayor. El estudiante genera sobre una imagen degradada y el profesor puntúa el mismo prefijo sobre la imagen limpia; la pérdida es una JSD generalizada con alpha=0,5, top-k=100 renormalizado dentro del top-k del profesor e is_clip=2,0. El entrenamiento comprende 65 pasos (una época), con lote de 96 prompts y n=8 rollouts por prompt, learning rate 2e-6 y 10 pasos de warmup.

La variante *contrastive* añade *contrast sharpening*: el profesor también se evalúa sobre un lienzo negro del mismo tamaño y el objetivo de destilación pasa a ser `softmax(0.5 * lp_teacher + 0.5 * (lp_teacher - lp_black))`, restringido al soporte plausible del profesor `{w : p_teacher(w) >= 0.1 * max p_teacher}`. La aumentación aplica exactamente una degradación por imagen, elegida entre resolución no uniforme (0,30), zoom-out (0,30), downscale con jitter fotométrico (0,30) o ninguna (0,10). Los datos de entrenamiento son Vision-OPD-6K, con 6.241 muestras sin cajas, con la pista de caja roja eliminada de cada pregunta.

## Capacidades

- Comprensión de imágenes de grano fino: resolución no uniforme, regiones ampliadas, imágenes de alta resolución (hasta 8K en HR-Bench).
- Razonamiento matemático multimodal sobre figuras, diagramas y problemas visuales.
- Generación de texto conversacional en formato image-text-to-text.
- Respuesta a preguntas visuales con contexto largo (prompts de hasta 8192 tokens en entrenamiento).
- Percepción en escenarios del mundo real, incluidos conjuntos en chino (MME-RealWorld-CN).
- No se documenta soporte explícito de tool calling, function calling ni modo de agentes multi-paso.
- Capacidades multilingües: no disponibles como dato declarado; el benchmark MME-RealWorld-CN sugiere manejo de chino además de inglés.

## Casos de uso

- Inspección visual de alta resolución: análisis de imágenes médicas, satelitales o de documentos escaneados donde el detalle en una región concreta es crítico, aprovechando su rendimiento en HR-Bench 4K y 8K.
- Extracción de información de capturas y diagramas técnicos: interpretación de gráficos, esquemas y tablas en documentación de ingeniería, apoyándose en el razonamiento matemático multimodal (MathVista 81,90).
- Asistencia en educación STEM: resolución guiada de problemas de matemáticas y física presentados como imagen, con generaciones largas (hasta 24576 tokens en evaluación).
- Control de calidad visual en fabricación: detección de defectos en regiones ampliadas, donde el modelo ha sido entrenado específicamente para atender al detalle local frente al contexto global.
- Análisis de imágenes de teledetección o vigilancia: descripción y respuesta a preguntas sobre recortes con zoom, gracias a la aumentación de zoom-out y resolución no uniforme del entrenamiento.
- Moderación y anotación asistida de contenido visual: generación de descripciones detalladas y respuestas a preguntas abiertas sobre imágenes para pipelines de etiquetado semiautomático.
- Investigación en destilación visual: reproducción del método S²VOPD con el código publicado en `scripts/train_4b_s2vopd_contrastive.sh` para experimentar con auto-destilación on-policy.

## Benchmarks y rendimiento

Percepción de grano fino (decodificación greedy, 4096 tokens, seed 42):

| Benchmark | Puntuacion |
|---|---|
| V* Bench | 92,15 |
| ZoomBench | 61,07 |
| HR-Bench 4K | 86,25 |
| HR-Bench 8K | 84,12 |
| MME-RealWorld | 77,16 |
| MME-RealWorld-CN | 71,73 |
| Media | 78,75 |

Razonamiento matemático (24576 tokens, T=0,3, top-p 0,95, top-k 20, presence penalty 1,5, seed 42; juez Qwen2.5-72B-Instruct):

| Benchmark | Puntuacion |
|---|---|
| MathVista | 81,90 |
| MathVerse | 76,17 |
| MathVision | 68,09 |
| WeMath | 89,37 |
| Media | 78,88 |

El autor advierte que el presupuesto largo de generación es necesario para la suite matemática: con 16k tokens, entre el 8 y el 11% de las generaciones siguen alcanzando el límite, por lo que las cifras obtenidas con protocolo greedy/4096 no son comparables. No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 10-11 GB solo para pesos, más overhead de activaciones y KV cache; en torno a 14-16 GB en la práctica para contexto moderado.
- VRAM estimada en cuantización de 8 bits: unos 5-6 GB de pesos; en 4 bits, unos 3 GB, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación con presupuestos largos (24576 tokens) y lotes grandes; RTX 4090 (24 GB) suficiente para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y potencialmente en GPUs de 16 GB con cuantización o contexto reducido.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `flash_attention_2` (según el ejemplo del autor); compatibilidad con vLLM, llama.cpp u Ollama no está documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| S²VOPD-Qwen3.5-4B-Contrastive | 5,17 B | no disponible | Apache 2.0 | Especializado en percepción fina vía auto-destilación |
| Qwen/Qwen3.5-4B (base) | ~4 B declarados | no disponible | Apache 2.0 (según base) | Modelo de partida; sin el fine-tuning S²VOPD |
| Alternativas de ~4B VLM | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han publicado comparaciones directas con otros modelos en la información disponible; la única referencia interna es el propio modelo base.

## Limitaciones y advertencias

- El entrenamiento se realizó con un único conjunto de datos (Vision-OPD-6K, 6.241 muestras) y una sola época de 65 pasos, lo que puede limitar la generalización fuera de dominios similares.
- Riesgo de alucinación inherente a los VLM; no se documentan evaluaciones de fidelidad factual.
- Sesgos conocidos: no documentados por el autor; los sesgos del modelo base Qwen3.5-4B se heredan sin mitigación específica.
- Idiomas soportados no declarados; el rendimiento fuera de inglés y chino es incierto.
- Las cifras de razonamiento matemático dependen de un protocolo de generación muy específico (24576 tokens, parámetros de muestreo concretos); reproducirlas con otros ajustes puede dar resultados inferiores.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datos Vision-OPD-6K.
- Popularidad muy baja (56 descargas, 0 likes) en el momento de la consulta; no hay validación independiente de los resultados.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s2vopd/S2VOPD-Qwen3.5-4B-Contrastive
- Paper: https://arxiv.org/abs/2608.14144
- Página del proyecto: https://williamium3000.github.io/s2vopd/
- Código: https://github.com/williamium3000/s2vopd
- Dataset de entrenamiento: https://huggingface.co/datasets/yuanqianhao/Vision-OPD-6K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
