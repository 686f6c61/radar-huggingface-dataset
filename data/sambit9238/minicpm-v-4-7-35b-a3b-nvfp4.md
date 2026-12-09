# sambit9238/MiniCPM-V-4.7-35B-A3B-NVFP4

## Resumen

MiniCPM-V-4.7-35B-A3B-NVFP4 es una cuantizacion NVFP4 (4 bits en coma flotante, W4A4) del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario sambit9238. El modelo base es un transformer multimodal de tipo Mixture-of-Experts (MoE) con 35.212.875.824 parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de imagen-a-texto (image-text-to-text). Esta version cuantizada reduce el peso en memoria de 65,7 GiB (BF16) a 22,0 GiB y esta pensada para GPUs NVIDIA Blackwell, como la DGX Spark.

La cuantizacion se ha realizado con llm-compressor y el formato compressed-tensors, y es de tipo W4A4: tanto los pesos como las activaciones se cuantizan a 4 bits, de modo que las multiplicaciones de matrices se ejecutan en los tensor cores FP4 nativos de Blackwell. Esto se traduce, segun el autor, en una velocidad de generacion 1,37 veces mayor para un usuario y 2,09 veces mayor con 8 usuarios concurrentes respecto a BF16, manteniendo una calidad practicamente identica en tool calling (97,1 % de exact match) y OCR (85,5 frente a 86,1 en OCRBench).

El interes actual de esta ficha radica en que permite servir un modelo multimodal MoE de 35B en hardware de consumo profesional (una unica DGX Spark) con una ventana de contexto validada de hasta 32k tokens y una cache KV de 3,43 millones de tokens, lo que lo hace atractivo para backends de agentes y procesamiento de documentos a coste reducido. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (image-text-to-text) con capas de atencion lineal; cuantizacion NVFP4 W4A4 |
| Parametros totales | 35.212.875.824 |
| Parametros activos | Aproximadamente 3.000 millones (variante A3B) |
| Longitud de contexto | Validado hasta 32k tokens (recuperacion 5/5 a 8k y 32k); a 64k baja a 4/5 |
| Tipos de cuantizacion | NVFP4 (4 bits float, W4A4, group size 16, escalas FP8 E4M3); torre de vision, router MoE y capas de atencion lineal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 23,6 GB); compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con arquitectura Mixture-of-Experts: de los 35.212 millones de parametros totales, solo unos 3.000 millones se activan por token (variante A3B), lo que reduce el coste computacional de la inferencia. Incluye una torre de vision para el procesamiento de imagenes, un router MoE con compuerta de expertos compartidos y capas de atencion lineal, ademas de atencion estandar. El pipeline declarado es image-text-to-text y la libreria de referencia es transformers.

Esta version cuantizada aplica NVFP4 a todas las capas `Linear` del modelo de lenguaje, incluidos los expertos enrutados del MoE. Se mantienen en BF16 la torre de vision completa, `lm_head`, los embeddings, el router MoE (`mlp.gate`), la compuerta de expertos compartidos (`shared_expert_gate`) y las capas de atencion lineal, con el objetivo de preservar la calidad. La calibracion se realizo con 512 muestras truncadas a 2.048 tokens: un 70 % procedente de HuggingFaceH4/ultrachat_200k formateado con la plantilla de chat del modelo y un 30 % de glaiveai/glaive-function-calling-v2. El proceso se llevo a cabo con llm-compressor y se valido de extremo a extremo en una DGX Spark.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 32k tokens validados.
- Comprension de imagenes: OCR, VQA sobre documentos y extraccion de informacion clave, con la torre de vision en precision BF16.
- Tool calling y function calling: 97,1 % de exact match a temperatura 0 y 96,8 % a temperatura 0,7, identico al modelo BF16; rechaza correctamente llamar a herramientas cuando no son necesarias (100 %).
- Razonamiento matematico: 93,67 % de exact match en GSM8K (subconjunto de 300 preguntas, 8-shot CoT).
- Seguimiento de instrucciones: 88,0 % de precision estricta a nivel de prompt en IFEval (subconjunto de 300 prompts).
- Razonamiento de conocimiento general: 56,57 % de exact match en MMLU-Pro (300 preguntas por asignatura, 5-shot).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales como thinking mode, audio o video en la informacion disponible.

## Casos de uso

- Backend de agentes y tool calling: el modelo mantiene la precision de tool calling del BF16 (97,1 % de exact match) y rechaza llamadas innecesarias, por lo que es adecuado para orquestadores de agentes que necesitan decidir cuando invocar una herramienta externa.
- Procesamiento de documentos y facturas: con OCRBench de 85,5 y VQA sobre documentos, puede extraer campos clave de imagenes y PDFs escaneados, manteniendo la torre de vision en BF16 para no degradar la lectura.
- Atencion al cliente multimodal: la ventana de 32k tokens validados y la cache KV de 3,43 millones de tokens en una DGX Spark permiten gestionar muchas conversaciones concurrentes con historial largo y capturas de pantalla adjuntas.
- Servicio economico de inferencia multimodal: al ocupar 22,0 GiB de pesos en lugar de 65,7 GiB, cabe en una unica DGX Spark y deja espacio para el doble de cache KV, lo que reduce el coste por usuario concurrente.
- Automatizacion de tareas de razonamiento matematico: con 93,67 % en GSM8K puede resolver problemas aritmeticos de varios pasos en pipelines de validacion o tutoria automatizada.
- Generacion de codigo asistida por imagen: puede interpretar diagramas o capturas de pantalla y producir explicaciones o fragmentos de codigo, integrable en herramientas de desarrollo que ya usan tool calling.
- Despliegue en produccion con vLLM: el formato compressed-tensors y la compatibilidad declarada con vLLM permiten servirlo con batching continuo y aprovechar los tensor cores FP4 de Blackwell.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | BF16 (original) | NVFP4 (este repo) |
|---|---|---|
| GSM8K (300 preguntas, 8-shot CoT, exact match flexible) | 95,0 % | 93,7 % |
| IFEval (300 prompts, precision estricta a nivel de prompt) | 86,0 % | 88,0 % |
| MMLU-Pro (300 preguntas por asignatura, 5-shot, solo campo de respuesta) | 63,1 % | 56,6 % |
| OCRBench (puntuacion final /100) | 86,1 | 85,5 |
| Tool-call exact match (T=0) | 97,1 % | 97,1 % |
| Tool-call exact match (T=0,7) | No disponible | 96,8 % |
| Comparacion ciega chat/codigo (114 prompts) | 43 victorias | 49 victorias (22 empates) |

Nota del autor sobre MMLU-Pro: la diferencia se atribuye a un efecto de formato y no a perdida de conocimiento; en las preguntas en las que ambos modelos rellenaron el campo de respuesta, la precision fue practicamente identica (83,6 % frente a 83,7 %).

Metricas de rendimiento en DGX Spark (segun el autor):

| Metrica | BF16 | NVFP4 |
|---|---|---|
| Pesos en memoria | 65,7 GiB | 22,0 GiB |
| Velocidad de generacion, 1 usuario | 30,2 tok/s | 41,2 tok/s |
| Throughput, 8 usuarios concurrentes | 105 tok/s | 219 tok/s |
| Tiempo hasta el primer token, 1 usuario | 450 ms | 209 ms |
| Capacidad de cache KV (util. 0,85) | 1,53 M tokens | 3,43 M tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: 22,0 GiB solo para pesos en NVFP4; el repo completo ocupa 23,6 GB. Hay que sumar la cache KV, que en una DGX Spark con utilizacion 0,85 admite 3,43 millones de tokens.
- GPU recomendadas: NVIDIA Blackwell, en particular DGX Spark, que es el hardware donde el autor valido el modelo. El uso de tensor cores FP4 requiere arquitectura Blackwell.
- Cabe en GPU de consumo: no hay datos que confirmen su funcionamiento en GPUs consumer; la cuantizacion NVFP4 esta orientada a Blackwell y no se documenta soporte en RTX 4090 (Ada Lovelace) ni en generaciones anteriores.
- Opciones de despliegue: transformers y vLLM (formato compressed-tensors). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 41,2 tok/s y 209 ms hasta el primer token para un usuario; 219 tok/s con 8 usuarios concurrentes, segun mediciones del autor en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-NVFP4 (este repo) | 35,2 B totales, ~3 B activos | 32k validados | NVFP4 W4A4 | Apache 2.0 | Hugging Face (23,6 GB) |
| MiniCPM-V-4.7-35B-A3B (BF16) | 35,2 B totales, ~3 B activos | 32k validados | BF16 | Apache 2.0 | Hugging Face (70,4 GB) |
| MiniCPM-V-4.7-35B-A3B-FP8 | 35,2 B totales, ~3 B activos | No disponible | FP8 | Apache 2.0 | Hugging Face (38,0 GB) |
| MiniCPM-V-4.7-35B-A3B-AWQ / GPTQ / int4 | 35,2 B totales, ~3 B activos | No disponible | W4A16 (int4) | Apache 2.0 | Hugging Face (22,6 GB) |

La diferencia clave frente a las cuantizaciones oficiales de 4 bits es que estas son W4A16 (solo pesos), mientras que NVFP4 es W4A4 y aprovecha los tensor cores FP4 de Blackwell, lo que explica la mejora de velocidad y la mayor capacidad de cache KV.

## Limitaciones y advertencias

- La cuantizacion NVFP4 esta disenada para GPUs NVIDIA Blackwell; no se documenta su funcionamiento en arquitecturas anteriores ni en GPUs consumer.
- El contexto validado es de hasta 32k tokens; mas alla, la recuperacion de informacion es menos fiable (4/5 a 64k frente a 5/5 en BF16).
- MMLU-Pro cae de 63,1 % a 56,6 %; el autor lo atribuye a un efecto de formato, pero es una diferencia de 6,5 puntos que conviene verificar en el caso de uso concreto.
- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico ni idiomas soportados.
- El rendimiento en tool calling y OCR se ha medido en una DGX Spark; puede variar en otro hardware.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de calibracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sambit9238/MiniCPM-V-4.7-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Version FP8 oficial: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-FP8
- Version AWQ oficial: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-AWQ
- Version GPTQ oficial: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-GPTQ
- Version int4 oficial: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-int4
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
