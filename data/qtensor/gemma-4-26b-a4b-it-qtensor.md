# Qtensor/gemma-4-26b-a4b-it-qtensor

## Resumen

Qtensor/gemma-4-26b-a4b-it-qtensor es una compresion multimodal del modelo google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos (MoE) de Google. La ficha corresponde a una cuantizacion comunitaria realizada por Qtensor (QTensor v0.04, esquema V4-FP4-G32) disenada para ejecutar el modelo completo, incluida la torre de vision, dentro de una unica GPU de 16 GB (sm_80 o superior, RTX 30/40/50).

El objetivo es habilitar inferencia multimodal nativa en hardware de consumo o en entornos con VRAM limitada, sin reentrenamiento. Segun la model card, el modelo alcanza 131,65 tok/s con 512 tokens de contexto y 106,62 tok/s con 8192 tokens, con un pico de VRAM de 14,4059 GiB a 8K.

La relevancia actual reside en que permite desplegar un MoE de 26B parametros (4B activos) con vision en PyTorch/Safetensors mediante `transformers`, sin depender de llama.cpp ni de servidores personalizados, y con soporte de tool calling y modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (gemma4_moe), compresion QTensor V4-FP4-G32 |
| Parametros totales | 15.113.108.270 (metadatos Hub); 26B nominales en el modelo base |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; evaluado hasta 8192 tokens |
| Tipos de cuantizacion | FP4-G32 (4-bit), FP8, INT8 en LM-head; variante GGUF QTensor-16G-MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | Safetensors (repo de 15,2 GB); GGUF disponible en repo hermano |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Google con 26B parametros totales y 4B activos por token, con capacidad multimodal de entrada imagen-texto. La version Qtensor aplica una compresion sin reentrenamiento (training-free) en formato FP4 con grupos de 32 (V4-FP4-G32), manteniendo intacta la torre de vision y la salida de texto.

El proceso de cuantizacion es de Qtensor (ZeroFold), fijado a la revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` del modelo base. Incluye kernels Triton opcionales para MoE fusionado, Flash-Decoding, LM-head INT8, RMSNorm y CUDA Graphs automaticos con batch size 1. En GPUs Ampere (sm_80/86) se usa un fallback verificado de decodificacion de bits uint8 para FP8. No se detallan datos de entrenamiento ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional (etiquetas think) controlable mediante `enable_thinking`.
- Capacidad multimodal nativa: entrada de imagen y texto con relaciones de aspecto dinamicas arbitrarias.
- Resolucion de problemas matematicos y generacion de codigo (evaluado en MATH-500 y HumanEval).
- Tool calling segun RFC-8259 en el servidor incluido `qtensor_serve.py`.
- Soporte de agentes y razonamiento multi-paso mediante cadenas de pensamiento (CoT) hasta 4K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con clientes OpenAI SDK, Open WebUI, Cline y Roo Code.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 8192 tokens y puede procesar imagenes adjuntas de los usuarios (capturas, documentos) gracias a su torre de vision nativa.
- Generacion de codigo en produccion: con 98% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD o asistentes de IDE (Cline, Roo Code) mediante el endpoint OpenAI-compatible.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre capturas, diagramas o formularios combinando entrada visual y texto en una sola pasada.
- Tutoria matematica: con 88/100 en MATH-500 (niveles 3-5) y modo de razonamiento, es adecuado para resolver y explicar problemas paso a paso.
- Despliegue en entornos air-gapped: la variante GGUF (12,54 GiB QTensor-16G-MXFP4) permite ejecucion sin Python ni codigo remoto en llama.cpp, Ollama o LM Studio.
- Prototipado en estacion de trabajo con GPU de consumo: cabe en una RTX 5080 de 16 GB a 8K de contexto con 14,4 GiB de VRAM pico, lo que permite desarrollo local sin infraestructura cloud.
- Agentes autonomos con vision: el soporte de tool calling y CoT de 4K permite construir agentes que inspeccionan imagenes y ejecutan herramientas en bucle.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 5080 16 GB, decodificacion greedy, `enable_thinking=False`):

| Benchmark | Resultado | Condiciones |
|---|---|---|
| MATH-500 (SymPy) | 88/100 | Niveles 3-5, max_new_tokens=2048 |
| HumanEval | 49/50 (98%) | max_new_tokens=512 |
| Throughput (512 ctx) | 131,65 tok/s | Greedy, KV cache f16/bf16 |
| Throughput (8192 ctx) | 106,62 tok/s | Greedy, KV cache f16/bf16 |
| VRAM pico (8K) | 14,4059 GiB | RTX 5080 16 GB |
| GGUF QTensor-16G-MXFP4 | 88% MATH-500, 150,28 tok/s @ 8K | Variante GGUF en RTX 5080 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,4059 GiB pico a 8192 tokens de contexto en formato Safetensors FP4; la variante GGUF ocupa 12,54 GiB (mas 0,75 GiB para el proyector multimodal).
- GPU recomendadas: RTX 30/40/50 con sm_80 o superior; Ampere (sm_80/86) usa fallback uint8 para FP8.
- Cabe en GPU de consumo: si, en RTX 5080 de 16 GB (verificado) y previsiblemente en RTX 4080/4090 de 16-24 GB.
- Opciones de despliegue: `transformers serve` con `--trust-remote-code`, servidor incluido `qtensor_serve.py`, y variante GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: 131,65 tok/s a 512 tokens y 106,62 tok/s a 8192 tokens en RTX 5080; 150,28 tok/s a 8K con la variante GGUF.
- Dependencias: transformers >= 5.10.1, torch >= 2.2.0, safetensors, accelerate, huggingface_hub, pillow, fastapi, uvicorn; Triton opcional en Linux/Windows CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qtensor/gemma-4-26b-a4b-it-qtensor | 15,1B (metadatos Hub); 26B nominales, 4B activos | No disponible (evaluado a 8K) | 88/100 MATH-500, 98% HumanEval, 106,62 tok/s @ 8K | Apache-2.0 | Hugging Face, Safetensors y GGUF |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos | No disponible | No disponible en esta ficha | Licencia Gemma 4 | Hugging Face |
| Qtensor/gemma-4-12b-it-qtensor | 12B (v0.03) | No disponible | No disponible | Apache-2.0 | Hugging Face, pico < 12 GiB |
| Qtensor/gemma-4-e2b-it-qtensor | 2B (v0.02.1) | No disponible | No disponible | Apache-2.0 | Hugging Face, pico < 4 GiB |

## Limitaciones y advertencias

- La cuantizacion FP4-G32 es una compresion agresiva sin reentrenamiento; puede degradar tareas no cubiertas por los benchmarks publicados (MATH-500 y HumanEval).
- Los benchmarks provienen del propio autor de la cuantizacion y se ejecutaron en un unico hardware (RTX 5080); no hay validacion independiente en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas de alucinacion.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla del modelo base.
- La licencia declarada es Apache-2.0, pero el enlace apunta a la licencia de Gemma 4; conviene verificar las condiciones reales de uso comercial antes de desplegar en produccion.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo no auditado en el entorno de inferencia.
- El soporte de vision en GPUs Ampere usa un fallback uint8 para FP8, con posible impacto en rendimiento no cuantificado.
- La longitud de contexto maxima del modelo no se especifica en la informacion disponible; las pruebas solo cubren hasta 8192 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante GGUF: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Coleccion QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Dataset de benchmarks: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Perfil del autor: https://huggingface.co/Qtensor
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
