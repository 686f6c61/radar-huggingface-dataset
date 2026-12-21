# Xylolabs/Qwen2.5-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-32B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de peso, activaciones en 16 bits) del modelo Qwen/Qwen2.5-32B-Instruct de Alibaba, publicada por Xylolabs. El objetivo es reducir el peso en disco y el consumo de memoria de un transformer denso de 32.000 millones de parametros hasta unos 20,67 GB repartidos en 5 shards, manteniendo las embeddings, la cabeza de salida (lm_head) y las layer norms en BF16 para preservar la precision en las capas mas sensibles.

La cuantizacion se ha generado con ModelOpt en el esquema W4A16_NVFP4, pensado para GPUs NVIDIA Blackwell que soportan nativamente el formato FP4. Es relevante porque permite servir un modelo de 32B en un unico acelerador de gama alta con menos memoria que la version BF16 (que rondaria los 64 GB), a cambio de una perdida de calidad medida y documentada por el autor mediante divergencia KL y tasa de coincidencia top-1 frente al modelo original.

La ficha se centra en la informacion disponible en la model card y los metadatos de Hugging Face; los detalles de arquitectura, contexto e idiomas del modelo base no se reproducen aqui si no aparecen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (modelo base Qwen2.5-32B-Instruct) |
| Parametros totales | 32B (segun el nombre del modelo base; recuento no verificado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4, ModelOpt); embeddings, lm_head y layer norms en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 20,67 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen2.5-32B-Instruct (revision 5ede1c97bb). No se ha reentrenado: se han convertido los pesos lineales a NVFP4 (4 bits) con activaciones en BF16 (W4A16) mediante ModelOpt, dejando en BF16 las capas de embedding, la cabeza de salida y las normalizaciones de capa. El resultado ocupa 20,670 GB en 5 shards de safetensors, aproximadamente un tercio del espacio que ocuparia la version BF16.

El autor documenta la fidelidad de la cuantizacion midiendo divergencia KL y coincidencia top-1 frente al modelo BF16 en WikiText-2, en un conjunto de chat y en texto held-out, todo medido en NVIDIA H200 con PyTorch y transformers 5.27.0. No se proporcionan datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-32B-Instruct.
- Razonamiento y matematicas: capacidades del modelo base, no verificadas especificamente en esta cuantizacion.
- Generacion de codigo: capacidades del modelo base, no verificadas especificamente en esta cuantizacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.
- Compatibilidad con text-generation-inference y endpoints (segun los tags del repositorio).

## Casos de uso

- Servicio de chat en produccion con un 32B en una sola GPU: el checkpoint ocupa 20,67 GB, por lo que cabe en una H200 o B200 con margen amplio para KV cache y permite servir conversaciones multi-turno sin repartir el modelo entre varias GPUs.
- Despliegue en vLLM: el autor enlaza una guia de Model Zoo con vllm-project/vllm, lo que facilita levantar un endpoint OpenAI-compatible con batching continuo.
- Evaluacion comparativa de cuantizaciones: el autor publica BENCHMARKS.md y accuracy-by-size.csv con KL y top-1 frente a BF16, utiles para decidir si la perdida de calidad es aceptable en una tarea concreta antes de migrar.
- Generacion asistida de codigo en pipelines internos: al ser un modelo instruct de 32B, puede integrarse en herramientas de autocompletado o revision de codigo siempre que el entorno tenga GPUs Blackwell o Ampere con soporte para el formato.
- Fine-tuning ligero o LoRA sobre la version cuantizada: util cuando se quiere adaptar el modelo a un dominio concreto con un presupuesto de memoria reducido; requiere validar que el framework de entrenamiento soporte W4A16 NVFP4.
- Prototipado de agentes con contexto largo: el checkpoint conserva las capacidades del modelo base y reduce el coste de memoria, lo que deja mas VRAM para cache de contexto en escenarios multi-paso.
- Benchmarking de hardware Blackwell: al ser un formato FP4 nativo, sirve para medir throughput real de kernels FP4 en H200/B200 frente a BF16 y FP8.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y transformers 5.27.0 (W4A16):

| Conjunto | KL | Top-1 | Answer check |
|---|---:|---:|---:|
| WikiText-2 | 0,048424 | 92,50% | no disponible |
| Chat | 0,049843 | 93,75% | no disponible |
| Held-out | 0,014290 | 94,86% | no disponible |
| Global | no disponible | no disponible | 33/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 20,67 GB solo para pesos; con KV cache y overhead de runtime, se recomienda un minimo de 24-32 GB para contextos cortos y bastante mas para contextos largos.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones) y GPUs Blackwell con soporte nativo FP4; en Ampere/Ada puede requerir kernels de deconvolucion o no estar soportado de forma nativa.
- Cabe en consumer GPU: en RTX 4090 (24 GB) solo con contextos muy cortos y overhead minimo; en RTX 5090 (32 GB) con mas margen. No cabe en GPUs de 16 GB.
- Opciones de despliegue: vLLM (recomendado por el autor), transformers con PyTorch, text-generation-inference (segun tags). llama.cpp y Ollama no estan confirmados para NVFP4 en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen2.5-32B-Instruct-NVFP4 | 32B | no disponible | NVFP4 (W4A16) | apache-2.0 | 20,67 GB, 5 shards |
| Qwen/Qwen2.5-32B-Instruct (BF16) | 32B | no disponible | BF16 | apache-2.0 | Referencia de calidad; ~64 GB |
| Cuantizaciones GGUF Q4_K_M del mismo base | 32B | no disponible | GGUF | apache-2.0 | Pensadas para llama.cpp; no comparables en precision |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para hacer una comparativa numerica.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de calidad medible: KL de hasta 0,0498 en chat y top-1 del 92,50% en WikiText-2 frente al BF16.
- Requiere hardware con soporte para NVFP4 (Blackwell o kernels especificos); en GPUs anteriores el rendimiento o la compatibilidad pueden degradarse.
- No es un modelo nuevo: hereda los sesgos, riesgos de alucinacion y limitaciones del Qwen2.5-32B-Instruct original, que no se detallan en la informacion proporcionada.
- La model card no documenta idiomas soportados, longitud de contexto ni capacidades de tool calling; hay que consultar la card del modelo base para esos datos.
- El recuento de parametros no esta verificado en la informacion; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y la licencia del modelo base.
- El modelo tiene muy pocas descargas (218) y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- El repositorio se creo y actualizo en diciembre de 2026 segun los metadatos; verificar la fecha y la revision antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-32b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Tensix BFP GPTQ (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
