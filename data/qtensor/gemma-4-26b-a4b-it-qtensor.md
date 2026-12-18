# Qtensor/gemma-4-26b-a4b-it-qtensor

## Resumen

QTensor v0.04 es una compresión multimodal del modelo google/gemma-4-26B-A4B-it realizada por ZeroFold, publicada en el repositorio Qtensor/gemma-4-26b-a4b-it-qtensor. Se trata de una cuantización de tipo FP4 con agrupación de 32 elementos (V4-FP4-G32) que reduce el peso del modelo para que pueda ejecutarse íntegramente dentro de una única GPU de 16 GB (arquitecturas sm_80 o superiores: RTX 30, 40 y 50), manteniendo la capacidad de visión multimodal nativa.

El modelo base es un MoE (mixture of experts) de Gemma 4 con 26B de parámetros totales y 4B activos por token, aunque los metadatos del Hub indican 15.113.108.270 parámetros en los pesos publicados tras la compresión. La cuantización es training-free y sin reentrenamiento, y el repositorio ocupa 15,2 GB. La relevancia actual radica en que permite ejecutar un modelo multimodal MoE de esta escala en hardware de consumo con PyTorch y safetensors nativos, sin depender de llama.cpp ni de formatos GGUF, con un rendimiento medido de 131,65 tok/s a 512 de contexto y 106,62 tok/s a 8.192 de contexto en una RTX 5080.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto), cuantizacion QTensor V4-FP4-G32 |
| Parametros totales | 26B en el modelo base (15.113.108.270 en los pesos publicados) |
| Parametros activos | 4B (MoE) |
| Longitud de contexto | 8.192 tokens verificados en benchmarks; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | FP4 con grupo de 32 (V4-FP4-G32); fallback FP8 uint8 bit-decode en sm_80/86; variante GGUF QTensor-16G-MXFP4 y mmproj-Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | Safetensors (repo de 15,2 GB); GGUF disponible en repositorio hermano |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer de tipo mixture of experts con 26B de parámetros totales y 4B activos, orientado a tareas multimodales de imagen y texto. La versión QTensor aplica una compresión FP4 con agrupación de 32 elementos (V4-FP4-G32) sin reentrenamiento ni ajuste fino, fijada a la revisión 4d7ae4984b7db7de8f8457170b3f1a419ee76d52 del modelo original.

La innovación técnica principal es la ejecución nativa en PyTorch y safetensors mediante AutoModelForMultimodalLM y AutoModelForImageTextToText, con kernels Triton para MoE fusionado, Flash-Decoding, LM-head en INT8 y RMSNorm, además de CUDA Graphs automáticos con batch size 1 (Hybrid Ring CUDA Graph decoder). En GPUs Ampere sm_80/86 se activa automáticamente un fallback de decodificación FP8 en uint8. El modelo conserva la visión multimodal nativa con soporte de relaciones de aspecto dinámicas arbitrarias. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable o desactivable mediante el parámetro enable_thinking.
- Resolución de problemas matemáticos: 88/100 en MATH-500 con verificación SymPy.
- Generación de código: 49/50 (98%) en HumanEval.
- Visión multimodal nativa: entrada de imagen y texto con relaciones de aspecto dinámicas arbitrarias.
- Tool calling y function calling con formato RFC-8259 en el servidor incluido qtensor_serve.py.
- Soporte de agentes y razonamiento multi-paso (traza CoT de 4K verificada en benchmarks).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Servidor compatible con OpenAI SDK, Open WebUI, Cline y Roo Code mediante transformers serve o qtensor_serve.py.

## Casos de uso

- Asistencia matemática en local: el modelo resuelve problemas de nivel MATH-500 con verificación simbólica SymPy (88/100), ejecutándose en una GPU de 16 GB, lo que permite desplegar un tutor matemático sin depender de la nube.
- Generación de código en producción: con 98% en HumanEval y tool calling RFC-8259, puede integrarse en pipelines de CI/CD o asistentes de IDE (Cline, Roo Code) para autocompletar y revisar código.
- Análisis de imágenes en el borde: la visión multimodal nativa con relaciones de aspecto dinámicas permite clasificar, describir o extraer información de imágenes directamente en hardware de consumo.
- Atención al cliente automatizada: el modo conversacional y el contexto de 8.192 tokens permiten gestionar conversaciones multi-turno con historial extenso.
- Agentes autónomos con razonamiento extendido: el modo thinking y las trazas CoT de 4K habilitan tareas de planificación multi-paso en entornos con presupuesto de VRAM limitado.
- Despliegue en estaciones de trabajo con RTX 30/40/50: al caber en 14,4 GiB de VRAM pico a 8K de contexto, es adecuado para prototipado e inferencia local sin servidores dedicados.
- Servidor compatible con OpenAI: mediante transformers serve o qtensor_serve.py se expone una API /v1 que puede conectar con Open WebUI o cualquier cliente OpenAI SDK.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| MATH-500 (SymPy) | 88/100 | 100 problemas niveles 3-5, max_new_tokens=2048, greedy |
| HumanEval | 49/50 (98%) | 50 problemas, max_new_tokens=512, greedy |
| CoT 4K | 5/5 prompts de estrés | max_new_tokens=4096, greedy |
| Throughput (512 ctx) | 131,65 tok/s | RTX 5080 16 GB, greedy |
| Throughput (8.192 ctx) | 106,62 tok/s | RTX 5080 16 GB, greedy |
| VRAM pico (8K) | 14,4059 GiB | Binario, sin cuantización de KV cache |

La variante GGUF hermana reporta 88% en MATH-500 con SymPy y 150,28 tok/s a 8K en RTX 5080 16 GB. Las trazas por problema (1.500 filas MATH-500, 750 filas HumanEval, 75 filas CoT 4K) están publicadas en Qtensor/gemma-4-edge-benchmarks.

## Requisitos de hardware

- VRAM estimada: 14,4059 GiB pico a 8.192 tokens de contexto en RTX 5080; el repositorio pesa 15,2 GB, por lo que se recomienda una GPU de 16 GB o superior.
- GPU recomendadas: RTX 5080 16 GB (verificada), RTX 30/40/50 con sm_80 o superior; en sm_80/86 se usa el fallback FP8 uint8.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (RTX 4080, 4090, 5080) y superiores.
- Opciones de despliegue: transformers serve, qtensor_serve.py (SSE, visión, tool calling), AutoModelForMultimodalLM en Python; variante GGUF para llama.cpp, LM Studio u Ollama.
- Latencia y throughput: 131,65 tok/s a 512 de contexto y 106,62 tok/s a 8.192 en RTX 5080; 150,28 tok/s en la variante GGUF a 8K.
- Requiere transformers >= 5.10.1 y torch >= 2.2.0; Triton opcional para kernels fusionados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor/gemma-4-26b-a4b-it-qtensor | 26B totales / 4B activos (15,1B en pesos) | 8.192 verificado | 88/100 MATH-500, 98% HumanEval | Apache 2.0 | HF, safetensors |
| QTensor/gemma-4-12b-it-qtensor | 12B | no disponible | no disponible | Apache 2.0 | HF |
| QTensor/gemma-4-e2b-it-qtensor | 2B | no disponible | no disponible | Apache 2.0 | HF |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | Licencia Gemma 4 | HF |

La comparativa se limita a la familia QTensor Gemma 4 Edge Series y al modelo base; no se dispone de datos de benchmarks de los modelos hermanos ni del base en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base google/gemma-4-26B-A4B-it.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; el modelo base es un LLM y presenta riesgo estándar.
- Limitaciones de contexto: el contexto máximo del modelo base no está documentado; los benchmarks solo verifican 8.192 tokens.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4; conviene revisar los términos de uso comercial de Gemma 4 del modelo base.
- Requiere trust_remote_code=True por el código personalizado (qtensor_gemma4_moe).
- La cuantización FP4 puede degradar la precisión frente al modelo base en tareas sensibles; los benchmarks publicados son greedy y con condiciones deterministas específicas.
- En GPUs sm_80/86 se activa un fallback FP8 uint8 con posible impacto en rendimiento frente a sm_90+.
- El repo tiene 98 descargas y 0 likes: ecosistema de validación limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante GGUF: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Colección QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Dataset de benchmarks: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Modelo hermano 12B: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor
- Modelo hermano E2B: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
