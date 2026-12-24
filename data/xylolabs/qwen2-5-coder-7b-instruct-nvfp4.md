# Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Qwen2.5-Coder-7B-Instruct, publicado por Xylolabs. El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only de 7.000 millones de parametros orientado a generacion de codigo e instrucciones conversacionales. Esta cuantizacion reduce el peso del modelo a 5,851 GB en dos shards, manteniendo `embed_tokens`, `lm_head` y las layer norms en BF16, mediante ModelOpt con esquema W4A16_NVFP4.

La relevancia de esta version radica en que permite desplegar el modelo en hardware con aceleracion FP4 de NVIDIA (como la DGX Spark) con una perdida de calidad muy baja respecto al BF16 original: una divergencia KL media de 0,01346 y un 94,58% de acuerdo top-1 sobre ventanas de 512 tokens. La ventana de contexto recomendada al servir con vLLM es de 32.768 tokens. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7B (modelo base); cuantizado W4A16_NVFP4 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (activaciones en BF16, pesos en FP4); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 5,851 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2.5, entrenado por Alibaba Qwen para generacion de codigo y conversacion. Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento generada con ModelOpt de NVIDIA en formato NVFP4 (pesos de 4 bits, activaciones de 16 bits, esquema W4A16_NVFP4). Las capas de embedding, `lm_head` y las normalizaciones de capa se mantienen en BF16 para preservar la precision. El proceso de cuantizacion ha sido validado con una revision reciente (22 de diciembre de 2026) en la que las capas que vLLM fusiona comparten una misma escala. Los detalles de datos de entrenamiento, tokens y tecnicas de alineacion (RLHF/DPO) del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (heredadas del modelo base Qwen2.5-Coder).
- Instrucciones conversacionales multi-turno (modelo Instruct).
- Razonamiento y resolucion de problemas de codigo y matematicas (segun el modelo base).
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de OpenAI.
- Despliegue con vLLM mediante el flag `--quantization modelopt_fp4`.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado y asistencia de codigo en IDE: el modelo puede integrarse en extensiones tipo Copilot para sugerencias de codigo en linea, aprovechando su cuantizacion FP4 para reducir la huella de memoria y la latencia en servidores con GPU NVIDIA.
- Generacion de codigo en pipelines de CI/CD: puede generar tests unitarios, parches y documentacion automatica a partir de descripciones en lenguaje natural, con un contexto de hasta 32.768 tokens para incluir archivos completos.
- Asistente conversacional tecnico: con el formato Instruct, puede gestionar conversaciones multi-turno sobre APIs, depuracion y refactorizacion, manteniendo contexto de hasta 32.768 tokens.
- Servicio de inferencia en DGX Spark o GPUs con soporte FP4: el modelo esta validado en vLLM 0.35.0rc1 sobre una NVIDIA DGX Spark, lo que permite desplegar un Coder-7B en un nodo compacto con bajo consumo.
- Evaluacion de cuantizaciones: al publicar metricas detalladas de KL y top-1 respecto a BF16, sirve como referencia para equipos que comparan esquemas de cuantizacion (W4A16_NVFP4 frente a otras variantes).
- Prototipado rapido con endpoints compatibles: al ser compatible con text-generation-inference y endpoints tipo OpenAI, puede conectarse a frameworks de agentes y orquestadores sin cambios de codigo.
- Traduccion y explicacion de codigo entre lenguajes: el modelo puede convertir fragmentos entre Python, JavaScript, C++ y otros, aunque los idiomas naturales soportados no estan documentados en esta ficha.

## Benchmarks y rendimiento

Metricas de fidelidad respecto al modelo BF16 publicadas por el autor (80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas aplicadas por vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,85 GB | 0,01458 | 0,01363 | 0,01217 | 0,01346 | 94,58% | 7/7 (BF16 7/7) |

Perplejidad en servidor vLLM sobre NVIDIA DGX Spark:

| Configuracion | WikiText-2 perplejidad | Held-out perplejidad |
|---|---:|---:|
| Xylolabs NVFP4 (weights only) | 15,2 | 16,6 |
| BF16 | 15,0 | 16,6 |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB solo para pesos (5,851 GB en 2 shards); el consumo real en vLLM sera mayor por cache KV y overhead, no cuantificado en la informacion disponible.
- Validado en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031.
- Requiere GPU NVIDIA con soporte para NVFP4 (arquitecturas Blackwell o equivalentes con aceleracion FP4); no es compatible con GPUs consumer sin soporte FP4 al cargar el formato `modelopt_fp4`.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768`; text-generation-inference si soporta el formato NVFP4; llama.cpp/Ollama no estan documentados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 | 7B (W4A16 NVFP4) | 32.768 tokens | Apache 2.0 | safetensors NVFP4 | Hugging Face, vLLM |
| Qwen/Qwen2.5-Coder-7B-Instruct (BF16) | 7B | 32.768 tokens | Apache 2.0 | safetensors BF16 | Hugging Face, vLLM, TGI |
| Otras cuantizaciones del mismo base (GPTQ/AWQ/GGUF) | 7B | depende de la configuracion | Apache 2.0 | GGUF, GPTQ, AWQ | Hugging Face, llama.cpp |

No se dispone de datos comparativos de rendimiento (benchmarks clasicos) entre estas variantes en la informacion proporcionada; la unica comparativa publicada es la de KL y perplejidad frente a BF16 recogida en la seccion anterior.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida minima pero medible: KL medio de 0,01346 y 94,58% de acuerdo top-1 respecto a BF16. La perplejidad de WikiText-2 pasa de 15,0 a 15,2.
- Requiere hardware NVIDIA con soporte FP4; no puede ejecutarse en GPUs sin esa capacidad.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-Coder-7B-Instruct; la cuantizacion no corrige estos problemas.
- Los idiomas naturales soportados no estan documentados en la informacion disponible; el modelo base es principalmente multilingue, pero no se detalla el alcance.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base.
- Los pesos se actualizaron el 22 de diciembre de 2026; si se usaban versiones anteriores, conviene re-descargar y validar.
- El alcance del recuento de parametros no esta verificado; no inferir tamano ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-coder-7b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
