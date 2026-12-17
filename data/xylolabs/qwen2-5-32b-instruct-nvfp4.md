# Xylolabs/Qwen2.5-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-32B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (4 bits en punto flotante con escala por bloque, esquema W4A16) del modelo Qwen2.5-32B-Instruct de Alibaba Qwen. Lo publica el usuario Xylolabs y esta pensado para reducir el peso en memoria del modelo base de 32.000 millones de parametros manteniendo las capas criticas (embed_tokens, lm_head y layer norms) en BF16. El repositorio ocupa 20,67 GB repartidos en 5 shards en formato safetensors.

El modelo resuelve el problema de servir un LLM de 32B en GPUs con memoria limitada o en despliegues de alta densidad, donde el BF16 original ocupa aproximadamente 64 GB. Al ser una cuantizacion del modelo instruct de Qwen2.5, hereda sus capacidades conversacionales, de generacion de codigo, razonamiento y soporte multilingue, aunque la model card no detalla el contexto ni los idiomas del modelo base.

Es relevante ahora porque NVFP4 es un formato nativo de las GPUs NVIDIA Blackwell y Hopper recientes, y este checkpoint permite ejecutar un modelo de 32B con un footprint de unos 20,7 GB, lo que lo hace viable en GPUs consumer de gama alta con 24 GB o en GPUs de datacenter con mayor densidad de instancias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, modelo base Qwen2.5-32B-Instruct) |
| Parametros totales | 32B (modelo base); recuento de parametros sin verificar en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits); embed_tokens, lm_head y layer norms en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 20,67 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen2.5-32B-Instruct (revision `5ede1c97bb`) realizada con ModelOpt en el esquema `W4A16_NVFP4`. La arquitectura subyacente es la de Qwen2.5, un transformer decoder-only de 32.000 millones de parametros. La cuantizacion afecta a los pesos de las capas lineales (4 bits en formato NVFP4 con escalas por bloque), mientras que `embed_tokens`, `lm_head` y las layer norms se mantienen en BF16 para preservar la precision en las capas mas sensibles.

La model card no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), solo remite a la model card original de Qwen/Qwen2.5-32B-Instruct. Tampoco describe innovaciones tecnicas adicionales mas alla de la propia cuantizacion NVFP4.

## Capacidades

- Generacion de texto conversacional e instructiva, heredada de Qwen2.5-32B-Instruct.
- Razonamiento, generacion de codigo y matematicas (capacidades del modelo base; sin datos especificos de esta cuantizacion).
- Soporte multilingue segun el modelo base (idiomas no listados en esta ficha).
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles (tags del repositorio).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue de un LLM de 32B en GPU consumer de 24 GB: el checkpoint de 20,67 GB cabe en una RTX 4090 o RTX 5090 con margen para el contexto y el KV cache, algo inviable con el BF16 original (~64 GB).
- Servicio de chat conversacional en produccion: al ser un modelo instruct, puede gestionar conversaciones multi-turno; la cuantizacion reduce el coste por instancia en GPUs de datacenter.
- Generacion de codigo asistida en entornos con VRAM limitada: el modelo base es fuerte en codigo, y la cuantizacion permite integrarlo en herramientas de desarrollo local.
- Evaluacion de cuantizaciones NVFP4: el repo incluye metricas de KL y top-1 frente a BF16, util para investigar el impacto de W4A16 en modelos de 32B.
- Inferencia de alta densidad en servidores Blackwell/Hopper: NVFP4 aprovecha las unidades de cuantizacion nativas, permitiendo mas instancias por GPU.
- Prototipado de pipelines RAG o resumen de documentos largos: el modelo base admite contextos amplios; la cuantizacion reduce el coste de servir el modelo en pruebas.
- Fine-tuning o destilacion sobre el modelo cuantizado como base ligera (con las precauciones habituales de cuantizacion).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` (W4A16):

| Metrica | Xylolabs NVFP4 (20,670 GB) |
|---|---|
| WikiText-2 KL | 0,048424 |
| WikiText-2 top-1 | 92,50% |
| Chat KL | 0,049843 |
| Chat top-1 | 93,75% |
| Held-out KL | 0,014290 |
| Held-out top-1 | 94,86% |
| Answer check | 33/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20,7 GB solo para pesos; con contexto y KV cache, se recomienda al menos 24 GB.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones), GPUs Blackwell y Hopper con soporte NVFP4; en consumer, RTX 4090 (24 GB) o RTX 5090.
- Cabe en consumer GPU de 24 GB o superior; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tags del repo) y endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-32B-Instruct-NVFP4 | 32B | no disponible | NVFP4 W4A16 (20,67 GB) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-32B-Instruct (BF16) | 32B | no disponible | BF16 (~64 GB) | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-32B (AWQ, GPTQ, GGUF) | 32B | no disponible | 4-8 bits | apache-2.0 | Hugging Face |

La ventaja de esta version es el formato NVFP4 nativo y las metricas de fidelidad publicadas; la desventaja es la dependencia de hardware con soporte NVFP4 y la falta de documentacion de contexto e idiomas.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce perdida de precision frente a BF16 (KL de hasta ~0,05 en WikiText-2 y chat).
- Requiere GPU con soporte NVFP4 (Blackwell/Hopper); no es portable a hardware sin ese soporte.
- La model card no documenta contexto maximo, idiomas ni sesgos del modelo base.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas para esta cuantizacion.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repo.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el.
- El repositorio tiene muy pocas descargas (78) y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
