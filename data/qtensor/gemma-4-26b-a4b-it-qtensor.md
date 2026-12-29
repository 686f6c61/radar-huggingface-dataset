# Qtensor/gemma-4-26b-a4b-it-qtensor

## Resumen

QTensor v0.04 es una cuantización multimodal del modelo MoE Gemma 4 26B-A4B de Google, publicada por QTensor (Trent Ian Parsons, Launceston, Australia) como `Qtensor/gemma-4-26b-a4b-it-qtensor`. Se trata de una compresión sin reentrenamiento (`training-free`, `zero-retraining`) del checkpoint `google/gemma-4-26B-A4B-it` (revisión fijada `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) que reduce el peso a unos 15,2 GB y permite ejecutar inferencia completamente dentro de una única GPU de 16 GB con soporte nativo de visión.

El problema que resuelve es de despliegue en el borde: un MoE de 26B de parámetros totales con codificador de visión normalmente no cabe en tarjetas de consumo. QTensor aplica FP4 de grupo 32 con kernels de Triton (MoE fusionado, Flash-Decoding, LM-head INT8, RMSNorm) y una decodificación con CUDA Graphs de batch 1 para conseguir 131,65 tok/s a 512 tokens de contexto y 106,62 tok/s a 8.192 tokens, con un pico de VRAM de 14,4059 GiB a 8K.

Destaca por rendir en tareas verificables con decodificación codiciosa: 88/100 en MATH-500 (evaluación con SymPy sobre problemas de niveles 3-5) y 49/50 (98 %) en HumanEval. La licencia apache-2.0 del repo (con enlace a la licencia de Gemma 4 de Google) y la disponibilidad de un hermano GGUF para llama.cpp, Ollama y LM Studio lo hacen relevante para equipos en entornos aislados que necesitan tiempo de ejecución dentro de 16 GB sin perder la entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qtensor_gemma4_moe`, `custom_code`, codificador de visión) sobre `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B nominales (15.113.108.270 en metadatos del Hub tras cuantización) |
| Parametros activos | ~4B (denominación A4B; cifra exacta no disponible) |
| Longitud de contexto | 8.192 tokens verificado en la evaluación de rendimiento; máximo nativo no disponible |
| Tipos de cuantizacion | V4-FP4-G32 (4 bits, grupo 32) con pesos FP8 en algunas capas; fallback `uint8` para FP8 en Ampere (`sm_80/86`); variante GGUF QTensor-16G-MXFP4 y proyector `mmproj-Q8_0.gguf` |
| Idiomas soportados | No disponible (heredados del base Gemma 4, sin lista explícita) |
| Licencia | apache-2.0 (con `license_link` a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (repo de 15,2 GB; GGUF en el repo hermano) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura MoE multimodal de Gemma 4 26B-A4B: expertos dispersos con aproximadamente 4B parámetros activos por token, torre de visión y un ID de arquitectura propio (`qtensor_gemma4_moe`) que requiere `trust_remote_code=True` en `transformers`. La contribución del autor no es de entrenamiento sino de compresión: cuantización FP4 con grupos de 32 pesos, decodificación mixta de pesos FP8 mediante decodificación de bits sobre `uint8` en GPU Ampere y kernels Triton propios para el bloque MoE, la cabeza LM en INT8, RMSNorm y Flash-Decoding.

El entrenamiento de base corresponde a Google, cuyos detalles (tokens, composición del dataset, RLHF/DPO) no están recogidos en la información disponible. En el plano de inferencia hay tres innovaciones destacables: un decodificador con CUDA Graphs híbrido de anillo para batch 1 activado automáticamente en `model.generate()`; una descarga dinámica de la torre de visión (`vision_offload="auto"`, consciente de WDDM en Windows) que libera memoria cuando no hay imagen en la petición; y un servidor incluido (`qtensor_serve.py`) con SSE, separación de razonamiento, visión por base64 o URL y tool calling RFC-8259.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento matemático y de cadena de pensamiento: 88/100 en MATH-500 con SymPy y estrés de CoT de 4K tokens; existe conmutador `enable_thinking`.
- Generación de código: 49/50 en HumanEval, con soporte de tool calling (function calling) por RFC-8259 en el servidor incluido.
- Entrada multimodal imagen-texto (`image-text-to-text`, `AutoModelForMultimodalLM` / `AutoModelForImageTextToText`), con relaciones de aspecto dinámicas arbitrarias y cuantización del proyector de visión intacta.
- Soporte de agentes y razonamiento multi-paso, pensado para clientes como Open WebUI, Cline o Roo Code mediante endpoint compatible con OpenAI.
- Multilingüe heredado del modelo base, sin lista de idiomas declarada.
- Decodificación codiciosa reproducible (`do_sample=False`) para evaluaciones auditable.

## Casos de uso

- Atención al cliente y asistentes conversacionales en producción: la ventana de 8.192 tokens permite hilos multi-turno con historial extenso dentro de 16 GB de VRAM, desplegado con `transformers serve` o el servidor SSE incluido en el propio repo.
- Agentes de programación en IDE (Cline, Roo Code): el tool calling RFC-8259 y el 98 % de HumanEval permiten integrar el modelo como backend local de un agente que edita ficheros y ejecuta comandos sin salir de la máquina.
- Automatización en entornos aislados (air-gapped): la variante GGUF (`12,54 GiB`) junto con `mmproj-Q8_0.gguf` se ejecuta en llama.cpp, Ollama o LM Studio sin Python ni código remoto, apta para redes sin salida a Internet.
- Análisis de documentos y capturas: con la torre de visión activada, el modelo responde preguntas sobre imágenes (esquemas, gráficos, capturas de pantalla) y combina la descripción visual con razonamiento textual en una sola pasada.
- Tutoría matemática y verificación simbólica: el rendimiento de 88/100 en MATH-500 con comprobación SymPy lo hace adecuado para generar soluciones paso a paso con conmutador de pensamiento activado.
- Evaluación y benchmarking reproducible en laboratorio: el decodificador codicioso y los CUDA Graphs de batch 1 permiten comparativas deterministas entre cuantizaciones sobre una misma GPU RTX 5080 de 16 GB.
- Prototipado de modelos MoE en workstation de consumo: investigadores con RTX 30/40/50 pueden experimentar con un MoE de 26B/4B activos sin recurrir a GPUs de centro de datos.

## Benchmarks y rendimiento

| Prueba | Resultado | Configuracion |
|---|---|---|
| MATH-500 (SymPy, niveles 3-5) | 88/100 | Greedy, 100 problemas, `max_new_tokens=2048`, RTX 5080 16 GB |
| HumanEval | 49/50 (98 %) | Greedy, 50 problemas, `max_new_tokens=512` |
| Estrés CoT 4K | 5 x 4K ejecutados | `max_new_tokens=4096`, cohorte determinista |
| Throughput (512 ctx) | 131,65 tok/s | PyTorch/safetensors, RTX 5080 |
| Throughput (8.192 ctx) | 106,62 tok/s | PyTorch/safetensors, RTX 5080 |
| Throughput GGUF (8K) | 150,28 tok/s | QTensor-16G-MXFP4, llama.cpp, RTX 5080 |

No se han publicado resultados de MMLU, GSM8K ni otras pruebas generalistas en la información disponible. La comparativa auditable de etapa 2 (mismos conjuntos, decodificación codiciosa) se publica en `Qtensor/gemma-4-edge-benchmarks`, pero solo se muestran aquí las cifras citadas arriba para evitar inventar datos.

## Requisitos de hardware

- VRAM: pico medido de 14,4059 GiB a 8K de contexto en PyTorch/safetensors; el repo GGUF ocupa 12,54 GiB más 0,75 GiB del proyector de visión.
- GPU recomendadas: RTX 30/40/50 series con `sm_80+` (concretamente verificada en RTX 5080 de 16 GB); en Ampere `sm_80/86` se activa automáticamente el fallback `uint8` para FP8.
- Cabe en GPU de consumo sí: específicamente en cualquier tarjeta de 16 GB o más; variantes inferiores de la serie Gemma 4 Edge (E2B con <4 GiB y 12B con <12 GiB) están publicadas por el mismo autor.
- Despliegue: `transformers serve` (endpoint compatible con OpenAI), `qtensor_serve.py` (SSE, visión y tool calling), llama.cpp, Ollama y LM Studio mediante el GGUF hermano.
- Latencia/throughput: 131,65 tok/s a 512 de contexto y 106,62 tok/s a 8.192 en PyTorch; 150,28 tok/s a 8K en GGUF. El decodificador de batch 1 se activa por defecto en `generate()`.
- Dependencias: `transformers>=5.10.1`, `torch>=2.2.0`, safetensors, accelerate, huggingface_hub, pillow, fastapi y uvicorn; Triton opcional para los kernels fusionados y las CUDA Graphs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor/gemma-4-26b-a4b-it-qtensor | 26B totales / ~4B activos (cuantizado, 15.113.108.270 en metadatos) | 8.192 verificado | MATH-500 88/100; HumanEval 49/50; 106,62 tok/s a 8K | apache-2.0 (enlace a licencia Gemma 4) | Safetensors (transformers) |
| QTensor/gemma-4-26b-a4b-it-qtensor-GGUF | Mismo base cuantizado | No disponible | 88 % MATH-500; 150,28 tok/s a 8K | No disponible | GGUF (12,54 GiB + 0,75 GiB mmproj) |
| QTensor/gemma-4-12b-it-qtensor (v0.03) | ~12B | No disponible | No disponible | No disponible | Safetensors, <12 GiB pico |
| QTensor/gemma-4-e2b-it-qtensor (v0.02.1) | ~2B | No disponible | No disponible | No disponible | Safetensors, <4 GiB pico |
| google/gemma-4-26B-A4B-it | 26B / ~4B activos | No disponible | Base de referencia | Licencia Gemma 4 | Hugging Face |

Las alternativas comparables son las variantes de la misma serie Gemma 4 Edge; no se dispone de datos de terceros (por ejemplo, otros MoE cuantizados) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base de Google; no se documentan sesgos específicos en la tarjeta.
- Alucinación: riesgo propio de modelos generativos, sin estudio de tasa de alucinación publicado; las evaluaciones publicadas son por resolución exacta con SymPy, no por fidelidad factual.
- Contexto: 8.192 tokens verificados; no se confirma una ventana nativa mayor, por lo que conviene no superar ese límite en producción.
- Idiomas: el campo de idiomas del Hub aparece como no disponible, así que no hay garantía explícita de cobertura multilingüe fuera de lo que aporte el modelo base.
- Licencia: el repo declara apache-2.0, pero incluye un enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma 4 antes de un despliegue comercial, ya que el base puede imponer condiciones adicionales.
- Código remoto: el modelo usa `custom_code` y exige `trust_remote_code=True`; en entornos aislados esto implica auditar el código empaquetado o bien usar la variante GGUF, que evita Python y código remoto.
- Hardware: la ruta Triton y las CUDA Graphs están verificadas en GPU CUDA `sm_80+`; en Ampere expone el fallback FP8, y el offload de visión está condicionado a WDDM en Windows.
- Descargas: el repo presenta 170 descargas, lo que reduce la base de usuarios que hayan validado la cuantización en entornos distintos del del autor; los datos provienen de una única plataforma auditada (RTX 5080, Windows).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante GGUF: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Colección QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Dataset de benchmarks y trazas auditables: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Imagen comparativa 16 GB: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks/resolve/main/assets/gemma4_26b_a4b_16gb_comparison.png
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor: https://huggingface.co/Qtensor
