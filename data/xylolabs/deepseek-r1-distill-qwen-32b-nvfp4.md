# Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4

## Resumen

DeepSeek-R1-Distill-Qwen-32B-NVFP4 es una version cuantizada en NVFP4 del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, publicada por Xylolabs. El modelo original es un destilado de DeepSeek-R1 sobre la base Qwen2.5-32B, orientado a razonamiento y generacion de texto conversacional. Esta variante aplica cuantizacion de 4 bits en formato NVFP4 (W4A16) generada con ModelOpt, manteniendo en BF16 las capas de embedding, lm_head y normalizacion de capa.

El repositorio ocupa 20,670 GB repartidos en 5 shards, lo que reduce el peso del modelo original en BF16 (aproximadamente 65 GB) a menos de un tercio. La cuantizacion permite desplegar un modelo de 32B en GPUs con menos memoria, manteniendo una fidelidad alta frente a la version BF16 segun las metricas de divergencia KL publicadas por el autor.

Es relevante porque ofrece una alternativa de despliegue eficiente en memoria para un modelo de razonamiento de 32B, con licencia MIT y compatibilidad con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformers, qwen2) |
| Parametros totales | 32B (heredados del modelo base DeepSeek-R1-Distill-Qwen-32B; no verificado en el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt); embed_tokens, lm_head y layer norms en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 20,670 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen2 destilado a partir de DeepSeek-R1. La destilacion transfiere capacidades de razonamiento del modelo R1 al backbone Qwen2.5-32B. Esta version concreta no reentrena el modelo: aplica cuantizacion NVFP4 (W4A16) mediante ModelOpt sobre la revision `711ad2ea6a` del modelo base, manteniendo en BF16 las capas de embedding, lm_head y normalizacion de capa para preservar la fidelidad numerica.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica destacable de esta variante es la cuantizacion NVFP4 con fidelidad medida frente a BF16.

## Capacidades

- Generacion de texto conversacional y de razonamiento (heredadas del modelo base DeepSeek-R1-Distill-Qwen-32B).
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base emplea etiquetas think).
- Generacion de codigo y matematicas (capacidades tipicas del destilado R1, no verificadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue de razonamiento en GPU con memoria limitada: la cuantizacion NVFP4 reduce el peso a 20,67 GB, permitiendo ejecutar un modelo de 32B en GPUs donde la version BF16 no cabria.
- Atencion al cliente automatizada: el modelo base esta orientado a generacion conversacional; esta variante mantiene esa capacidad con menor huella de memoria.
- Generacion de codigo asistida: el modelo base destilado de R1 tiene capacidades de codigo; la cuantizacion permite servirlo en pipelines con restricciones de VRAM.
- Investigacion en cuantizacion: util como referencia para evaluar la degradacion de NVFP4 frente a BF16 en tareas de razonamiento.
- Servicios de inferencia con text-generation-inference: el repositorio es compatible con TGI y endpoints, facilitando su integracion en stacks existentes.
- Evaluacion comparativa de formatos de cuantizacion: el autor publica metricas de divergencia KL que permiten comparar NVFP4 frente a otras precisiones.

## Benchmarks y rendimiento

Metricas de precision publicadas por el autor, medidas en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16) frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 20,670 GB | 0,021780 | 93,84% | 0,013920 | 95,94% | 0,011824 | 95,79% | 17/40 (BF16: 19/40) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 20,67 GB solo para pesos; con overhead de activaciones y KV cache, se recomienda al menos 24 GB para contexto corto.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones); GPUs con soporte NVFP4 y al menos 24 GB de VRAM.
- Cabe en consumer GPU: si, en GPUs de 24 GB o mas (por ejemplo RTX 4090) para contexto moderado, sujeto a soporte de NVFP4.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (referenciado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B-NVFP4 (este) | 32B | no disponible | NVFP4 (W4A16) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (base) | 32B | no disponible | BF16 | MIT | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 32B | no disponible | multiples | MIT | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible frente a BF16: el answer check baja de 19/40 a 17/40 y la divergencia KL no es nula.
- Requiere hardware con soporte NVFP4; en GPUs sin ese soporte el modelo puede no ser utilizable o degradar su rendimiento.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de alucinacion para esta variante.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible; debe consultarse la model card del modelo base.
- Licencia MIT: permite uso comercial, pero deben respetarse los avisos de LICENSE y NOTICE del repositorio.
- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-r1-distill-qwen-32b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
