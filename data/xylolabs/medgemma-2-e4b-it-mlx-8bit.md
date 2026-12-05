# Xylolabs/medgemma-2-E4B-it-MLX-8bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 y especializado en comprensión de texto médico e imagen clínica. Esta ficha concreta describe la cuantización a 8 bits en formato MLX (affine, grupo de 64) realizada por Xylolabs, pensada para ejecución local en hardware Apple Silicon mediante `mlx-vlm` y `mlx-lm`. El checkpoint base es `google/medgemma-2-E4B-it`, con 7.941.100.874 parámetros almacenados en safetensors y un payload de 8,887 GB.

El modelo resuelve el problema de desplegar un asistente clínico multimodal con ventana de contexto larga (hasta 128K tokens) en entornos de borde, móvil o portátil, sin depender de servidores dedicados. Preserva en BF16 los codificadores de visión (SigLIP) y audio (Conformer), y cuantiza únicamente el decodificador de texto (42 capas densas con PLE y KV-sharing), de modo que las capacidades perceptivas no se degradan por la compresión.

La relevancia de esta variante radica en su método de calibración: cuantización con Optimal Brain Surgeon (OBS) de Hessiano completo en dos pasadas y refit Gauss-Seidel de `(scale, bias)`, que según el autor reduce la divergencia KL frente a la cuantización RTN convencional a igual tamaño de archivo (KL de WikiText-2 de 0,015266 frente a 0,020256; KL held-out de 0,012237 frente a 0,020826).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), multimodal con vision SigLIP y audio Conformer; 42 capas densas con PLE y KV-sharing |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no aplica (variante densa; el MoE es la variante A4B de 26B) |
| Longitud de contexto | hasta 128K tokens (segun model card upstream del E4B) |
| Tipos de cuantizacion | 8 bits affine MLX (grupo de 64); el autor publica tambien builds de 3, 4 y 6 bits |
| Idiomas soportados | no disponible (la model card no lista idiomas; el corpus de calibracion es multilingue) |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors en formato MLX (`format="mlx"`), 8,887 GB |
| Libreria | mlx, mlx-vlm |
| Pipeline | image-text-to-text |
| Tamano del repo | 8,9 GB |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only con 42 capas densas, incorporando PLE (per-layer embeddings) y KV-sharing entre capas para reducir el coste de memoria en contexto largo. La variante E4B tiene 4B de parámetros efectivos y está diseñada para despliegue en borde, móvil y local, con ventana de hasta 128K tokens. La variante hermana A4B es un MoE de 26B con aproximadamente 4B activos por token y contexto de 256K, orientada a servidores on-premise hospitalarios.

Los detalles de entrenamiento del checkpoint original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card upstream indica que MedGemma 2 pasa de respuesta multimodal pasiva a modelos con capacidad de razonamiento orientados a flujos clínicos reales, pero no detalla el pipeline de alineación.

La innovación técnica de esta ficha es la cuantización: dos pasadas de Hessianos de activación por prefijo cuantizado (128 × 2048 tokens de un corpus multilingüe, de código y técnico disjunto de las particiones de evaluación), ordenación de saliencia por grupo y dentro del grupo, y refit acoplado de `(scale, bias)` con cuatro barridos Gauss-Seidel, con una guarda monótona por fila frente a RTN. Los codificadores de visión y audio permanecen en BF16 sin cuantizar.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imagen médica (modalidad image-text-to-text) mediante el codificador SigLIP preservado en BF16.
- Procesamiento de audio mediante el codificador Conformer, también en BF16.
- Respuesta conversacional multi-turno con instrucciones (variante `-it`).
- Ventana de contexto de hasta 128K tokens, adecuada para historiales clínicos extensos o múltiples estudios.
- Capacidades multilingües: no confirmadas explícitamente en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): la model card menciona capacidad de razonamiento, pero no detalla etiquetas ni formato.

## Casos de uso

- Resumen de informes radiológicos: el modelo recibe una imagen y texto asociado y genera un resumen estructurado de hallazgos; la preservación en BF16 del codificador visual evita la pérdida de detalle fino que introduciría la cuantización en la torre de visión.
- Asistencia clínica en dispositivo local: con 8,887 GB de pesos y ejecución vía MLX, cabe en un Mac con 16 GB de memoria unificada, lo que permite desplegarlo en portátiles de desarrolladores sin conexión a la nube.
- Triaje conversacional multi-turno: la ventana de 128K tokens permite mantener el contexto de una consulta completa (síntomas, antecedentes, resultados) sin truncamiento.
- Documentación médica asistida: generación de borradores de notas clínicas a partir de transcripciones de audio procesadas por el codificador Conformer.
- Investigación y prototipado en salud digital: validación de pipelines multimodales en Apple Silicon antes de escalar a la variante A4B en servidores.
- Educación médica interactiva: preguntas y respuestas sobre casos clínicos con imágenes asociadas, ejecutándose en local para evitar el envío de datos sensibles a servicios externos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, útil para estudiar el impacto de la compresión en tareas médicas.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA, etc.) del modelo base. Sí se publican métricas de fidelidad de la cuantización frente al checkpoint BF16 exacto en PyTorch FP32 log-softmax, sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out a 512 tokens de contexto:

| Build | Tamano | KL WikiText-2 (top-1) | KL chat (top-1) | KL held-out (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs OBS 3bit | 4,568 GB | 0,342485 (76,84 %) | 0,341373 (79,71 %) | 0,334280 (77,44 %) |
| Xylolabs OBS 4bit | 5,139 GB | 0,161905 (84,03 %) | 0,122656 (88,15 %) | 0,160928 (84,60 %) |
| nativ-community RTN 4bit | 5,155 GB | 0,860323 (65,21 %) | 0,409720 (78,72 %) | 0,751016 (68,86 %) |
| nativ-community RTN 6bit | 7,021 GB | 0,086856 (88,24 %) | 0,033124 (93,87 %) | 0,070765 (90,00 %) |
| Xylolabs OBS 6bit | 7,021 GB | 0,034923 (93,37 %) | 0,013198 (96,60 %) | 0,023754 (94,56 %) |
| nativ-community RTN 8bit | 8,887 GB | 0,020256 (94,78 %) | 0,007510 (97,51 %) | 0,020826 (95,17 %) |
| Xylolabs OBS 8bit (este repo) | 8,887 GB | 0,015266 (95,88 %) | 0,005897 (98,12 %) | 0,012237 (96,51 %) |

A igual tamaño de 8,887 GB, el build de Xylolabs reduce la KL de WikiText-2 un 24,6 % y la KL held-out un 41,2 % respecto al build RTN de nativ-community.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,887 GB de pesos en 8 bits; con overhead de activaciones y caché KV para contexto largo, se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU compatibles: el formato MLX requiere Apple Silicon (series M1, M2, M3, M4). No es ejecutable directamente en CUDA sin reconversión de pesos.
- Cabe en GPU de consumo: sí, en Mac con 16 GB o más de memoria unificada; no aplica a GPU NVIDIA de consumo en este formato.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`). Para CUDA habría que usar el checkpoint BF16 original con vLLM, TGI o llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-8bit | 7,94B (4B efectivos) | 128K | MLX safetensors 8 bit | HAI-DEF | Calibración OBS + Gauss-Seidel; KL held-out 0,012237 |
| nativ-community medgemma-2-E4B-it-8bit | 7,94B (4B efectivos) | 128K | 8 bit (RTN) | HAI-DEF | Mismo tamano (8,887 GB); KL held-out 0,020826 |
| google/medgemma-2-E4B-it | 7,94B (4B efectivos) | 128K | BF16 | HAI-DEF | Checkpoint de referencia sin cuantizar |
| google/medgemma-2-26B-A4B-it | 26B (4B activos) | 256K | BF16 | HAI-DEF | Variante MoE para servidor; mayor contexto |

## Limitaciones y advertencias

- Modelo de uso clínico asistido, no diagnóstico: la licencia HAI-DEF y la propia naturaleza del modelo exigen validación humana y supervisión profesional en cualquier aplicación sanitaria.
- Riesgo de alucinación: como todo modelo generativo, puede producir hallazgos o referencias inexistentes; en dominio médico el impacto es crítico.
- Sesgos: no se documentan en la información disponible; el corpus de calibración es multilingüe y técnico, pero no se detalla su composición demográfica ni clínica.
- Idiomas: no confirmados oficialmente; el rendimiento fuera del inglés puede degradarse.
- Licencia restrictiva: HAI-DEF Terms of Use impone condiciones específicas para uso comercial y sanitario; revisar antes de desplegar en producción.
- Formato MLX: no portable directamente a CUDA; requiere reconversión o uso del checkpoint BF16 para infraestructura NVIDIA.
- La cuantización a 8 bits introduce una divergencia medible frente a BF16 (KL held-out 0,012237, top-1 96,51 %); en tareas de alta precisión conviene evaluar el impacto específico.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Gemma 4: https://gemma.ai/models/gemma-4/
