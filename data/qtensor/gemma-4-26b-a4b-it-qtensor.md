# Qtensor/gemma-4-26b-a4b-it-qtensor

## Resumen

QTensor v0.04 (`V4-FP4-G32`) es una compresión multimodal del modelo `google/gemma-4-26B-A4B-it` de Google, publicada por Qtensor (ZeroFold). Se trata de una cuantización de 4 bits con agrupación de 32 (`FP4-G32`) realizada sin reentrenamiento, pensada para ejecutar el modelo completo —incluida la torre de visión— dentro de una única GPU de 16 GB (arquitecturas `sm_80+`, es decir, RTX 30/40/50) usando PyTorch y safetensors de forma nativa.

El modelo base es un transformer de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y 4.000 millones activos por token, lo que explica que los pesos completos ocupen 15,11 mil millones de parámetros en el repositorio (15,2 GB). La propuesta de valor es ejecutar un MoE multimodal de esta escala en hardware de consumo con decodificación de grafos CUDA y kernels Triton para el MoE fusionado, la cabeza LM en INT8 y Flash-Decoding.

Es relevante ahora porque combina tres cosas poco habituales en un mismo artefacto: cuantización agresiva a 4 bits sin pérdida de la rama de visión, soporte de tool calling y modo de razonamiento, y métricas auditadas publicadas junto al modelo (MATH-500 con verificación simbólica SymPy y HumanEval). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se actualizó por última vez el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (texto + imagen), con código personalizado (`qtensor_gemma4_moe`) |
| Parametros totales | 26B en el modelo base (Gemma 4 26B-A4B); 15.113.108.270 parámetros en los pesos del repositorio cuantizado |
| Parametros activos | 4B (según la nomenclatura A4B del modelo base) |
| Longitud de contexto | Hasta 8.192 tokens verificados en las pruebas del autor (también medido a 512 tokens); el contexto máximo del modelo base no está indicado en la información disponible |
| Tipos de cuantizacion | FP4 con grupo de 32 (`V4-FP4-G32`), 4 bits; cabeza LM en INT8; fallback FP8 con decodificación de bits `uint8` en GPUs Ampere `sm_80/86`; KV cache por defecto en `f16`/`bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors, librería `transformers` (requiere `transformers>=5.10.1`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Gemma 4 26B-A4B instruct, un transformer de mezcla de expertos con 26.000 millones de parámetros totales y 4.000 millones activos por token, fijado a la revisión `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` del modelo base. La compresión es *training-free*: no hay reentrenamiento ni ajuste fino posterior, solo una transformación de pesos a FP4 con bloques de 32 elementos. Se mantiene intacta la torre de visión y el pipeline es `image-text-to-text`, con `AutoModelForMultimodalLM` / `AutoModelForImageTextToText`.

Las innovaciones técnicas declaradas por el autor son: kernels Triton para MoE fusionado, Flash-Decoding, cabeza LM en INT8 y RMSNorm; grafos CUDA híbridos en anillo (`Hybrid Ring CUDA Graph`) para decodificación con `bs=1`, activados automáticamente dentro de `generate()`; un *offload* de visión consciente de WDDM (`vision_offload="auto"`) para entornos Windows; y un servidor incluido (`qtensor_serve.py`) con SSE, separación de razonamiento, visión por URL o base64 y tool calling conforme a RFC-8259. Los detalles del dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla de chat y soporte de modo de razonamiento (etiquetas think, desactivable con `enable_thinking=False`).
- Razonamiento matemático y resolución de problemas, con verificación simbólica mediante SymPy en las evaluaciones publicadas.
- Generación de código, con resultados medidos en HumanEval.
- Capacidades multimodales nativas de imagen a texto: entrada de imágenes con relaciones de aspecto dinámicas arbitrarias.
- Tool calling / function calling conforme a RFC-8259, expuesto a través del servidor incluido.
- Soporte de agentes y razonamiento multi-paso (el autor menciona integración con Cline y Roo Code).
- Compatibilidad con clientes OpenAI SDK mediante endpoint `/v1` en `transformers serve`.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).

## Casos de uso

- Asistente de programación en IDE: el modelo puede integrarse en Cline o Roo Code apuntando al endpoint local `/v1`, con tool calling RFC-8259 para editar ficheros y ejecutar comandos, y 49/50 en HumanEval como indicador de calidad en generación de código.
- Atención al cliente multimodal: permite recibir capturas o fotos del usuario junto a texto en una única conversación, con la torre de visión activa y sin salir de una GPU de 16 GB.
- Razonamiento matemático asistido: con 88/100 en MATH-500 verificado por SymPy, es adecuado para tutores o validadores de ejercicios donde se necesita traza de razonamiento; el modo de razonamiento se activa o desactiva por petición.
- Análisis de documentos e imágenes en local: al ejecutarse íntegramente en una RTX 30/40/50, sirve para extracción de información de capturas, gráficos o formularios en entornos con requisitos de privacidad.
- Agentes multi-paso sobre contexto largo: los 8.192 tokens de contexto medidos a 106,62 tok/s permiten cadenas de herramientas con historial extenso en un único proceso.
- Prototipado de MoE en investigación: al ser un artefacto FP4-G32 con trazas por problema publicadas (1.500 filas de MATH-500, 750 de HumanEval, 75 de CoT de 4K en Parquet), sirve como banco de pruebas reproducible para estudiar el impacto de la cuantización en modelos MoE.
- Despliegue en estaciones de trabajo Windows: el *offload* de visión consciente de WDDM y el servidor incluido facilitan montar un servicio local sin infraestructura Linux.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una RTX 5080 de 16 GB con Windows, decodificación greedy (`do_sample=False`, `temperature=0.0`, `top_k=1`, `seed=42`), KV cache en `f16`/`bf16` sin cuantizar y `enable_thinking=False`. La cohorte es de 100 problemas MATH-500 de niveles 3 a 5 con `max_new_tokens=2048`, 50 problemas de HumanEval con `max_new_tokens=512` y 5 prompts de estrés de CoT de 4K con `max_new_tokens=4096`. La memoria se expresa en GiB binarios.

| Metrica | Valor |
|---|---|
| MATH-500 (estricto / SymPy) | 88/100 |
| HumanEval (50 problemas) | 49/50 (98 %) |
| Throughput `bs=1` a 512 tokens de contexto | 131,65 tok/s |
| Throughput `bs=1` a 8.192 tokens de contexto | 106,62 tok/s |
| VRAM pico a 8K | 14,4059 GiB |
| Estabilidad en CoT de 4K | Reportada como estable (sin cifra numérica en la información disponible) |
| Paridad de tokens de entrada | 216/216, sin doble token BOS |

La tabla comparativa del autor incluye otras variantes de la misma serie, pero sus valores no aparecen completos en la información proporcionada, por lo que no se reproducen.

## Requisitos de hardware

- VRAM: 14,4059 GiB de pico con 8.192 tokens de contexto en la configuración medida; el autor indica que el modelo cabe de forma nativa en 16 GB.
- GPU recomendadas: arquitecturas `sm_80+`, es decir, RTX 30/40/50 en consumo y A100/H100 en datacenter. En Ampere `sm_80/86` se usa automáticamente el fallback FP8 con decodificación de bits `uint8`.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB como la RTX 5080 empleada en las mediciones.
- Opciones de despliegue: `transformers serve` (requiere `transformers>=5.10.1` y `trust_remote_code`), el servidor incluido `qtensor_serve.py` con SSE y tool calling, o Python con `AutoModelForMultimodalLM` y `device_map="auto"`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Dependencias: `torch>=2.2.0`, `safetensors`, `accelerate`, `huggingface_hub`, `pillow`, `fastapi`, `uvicorn`; `triton` opcional en Linux/Windows CUDA `sm >= 80` para los kernels fusionados y los grafos CUDA.
- Latencia y throughput: 131,65 tok/s a 512 tokens de contexto y 106,62 tok/s a 8.192, con `bs=1` y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor gemma-4-26b-a4b-it-qtensor (este) | 26B totales / 4B activos (15,11B en pesos) | 8.192 tokens medidos | MATH-500 88/100, HumanEval 49/50, 131,65 tok/s a 512 | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | No disponible | No disponible en la información proporcionada | Licencia Gemma 4 | Hugging Face |
| QTensor/gemma-4-12b-it-qtensor (v0.03) | 12B (serie Edge) | No disponible | No disponible; pico declarado < 12 GiB | Apache 2.0 | Hugging Face |
| QTensor/gemma-4-e2b-it-qtensor (v0.02.1) | 2B (serie Edge) | No disponible | No disponible; pico declarado < 4 GiB | Apache 2.0 | Hugging Face |

Las alternativas de la misma categoría (otros MoE cuantizados de 4 bits para 16 GB) no están cubiertas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización FP4-G32 es agresiva y no ha pasado por reentrenamiento; el rendimiento puede degradarse en tareas distintas de las evaluadas (matemáticas y código).
- Las métricas proceden de una cohorte pequeña (100 problemas MATH-500, 50 de HumanEval) y de un único entorno (RTX 5080, Windows, greedy), por lo que no son directamente extrapolables a otros hardware o modos de muestreo.
- El repositorio requiere `trust_remote_code=True` y una versión de `transformers>=5.10.1`, lo que implica ejecutar código personalizado del autor.
- El campo de idiomas del Hub está vacío: no hay confirmación del soporte multilingüe real.
- Riesgo de alucinación inherente a un modelo instructivo de este tamaño; el modo de razonamiento no elimina el problema.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a los términos de Gemma 4 de Google; conviene verificar las condiciones aplicables antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado información sobre sesgos ni sobre el dataset de entrenamiento del modelo base.
- El contexto máximo del modelo base no está documentado; las mediciones solo cubren hasta 8.192 tokens.
- El soporte de Triton y de grafos CUDA está orientado a CUDA `sm >= 80`; en otras plataformas se depende del fallback, con rendimiento no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Dataset de benchmarks y trazas: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Variante 12B: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor
- Variante 2B: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
