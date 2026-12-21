# Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16, 4 bits de peso con activaciones en 16 bits) del modelo Qwen2.5-Coder-32B-Instruct de Alibaba Qwen. La cuantizacion la ha realizado Xylolabs con ModelOpt y reduce el peso total del checkpoint a 20,670 GB distribuidos en 5 shards, manteniendo en BF16 los embeddings (`embed_tokens`), la cabeza de salida (`lm_head`) y las normalizaciones de capa.

El modelo base es un transformer decoder-only de 32.000 millones de parametros orientado a generacion de codigo, con capacidad conversacional (variante Instruct). La version cuantizada esta pensada para despliegue en GPU NVIDIA con soporte de FP4 (arquitecturas Blackwell y Hopper con las herramientas adecuadas), y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite servir un modelo de codigo de 32B con un footprint de memoria notablemente inferior al BF16 (que rondaria los 64 GB), manteniendo una fidelidad medida frente al BF16 original de entre el 95,13 % y el 95,71 % en top-1 segun el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5, familia Qwen2) |
| Parametros totales | 32B (modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits); embeddings, lm_head y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,670 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del Qwen2.5-Coder-32B-Instruct original (revision `381fc969f78efac66bc87ff7ddeadb7e73c218a7`). La arquitectura subyacente es un transformer decoder-only de la familia Qwen2.5, con 32B de parametros densos (no MoE). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica principal de este checkpoint es la cuantizacion NVFP4 realizada con ModelOpt en esquema W4A16: los pesos de las capas lineales se almacenan en FP4 (4 bits) mientras que las activaciones permanecen en 16 bits. Los `embed_tokens`, `lm_head` y las normalizaciones de capa se mantienen en BF16 para preservar la precision en las partes mas sensibles del modelo. El resultado es un checkpoint de 20,670 GB en 5 shards, frente a los aproximadamente 64 GB que ocuparia el modelo en BF16.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (heredadas del modelo base Qwen2.5-Coder-32B-Instruct).
- Razonamiento y matematicas, con capacidad conversacional (variante Instruct).
- Soporte de tool calling y function calling (caracteristica del modelo base Qwen2.5-Coder-Instruct).
- Capacidad para agentes y razonamiento multi-paso (heredada del modelo base).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar y explicar codigo en un entorno de desarrollo, aprovechando su entrenamiento especifico en codigo y su variante Instruct para interaccion conversacional.
- Generacion de codigo en pipelines de CI/CD: al soportar tool calling, puede integrarse en flujos automatizados de revision de codigo, generacion de tests o correccion de errores.
- Atencion al cliente tecnica: su capacidad conversacional Instruct permite gestionar conversaciones multi-turno sobre documentacion tecnica y APIs.
- Agentes autonomos de resolucion de tareas: el modelo base soporta razonamiento multi-paso, lo que permite encadenar llamadas a herramientas en flujos de agentes.
- Despliegue en produccion con restricciones de memoria: al ocupar 20,670 GB en NVFP4, permite servir un modelo de 32B en GPUs donde el BF16 no cabria, reduciendo coste de infraestructura.
- Evaluacion y prototipado en investigacion: util para experimentar con modelos de codigo de gran tamano en entornos con VRAM limitada gracias a la cuantizacion FP4.
- Generacion de documentacion tecnica y explicaciones de codigo: la variante Instruct permite producir texto explicativo a partir de fragmentos de codigo.

## Benchmarks y rendimiento

Los datos publicados en la model card miden la fidelidad de la cuantizacion frente al modelo BF16 en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Metrica | Valor NVFP4 | Referencia BF16 |
|---|---:|---:|
| Tamano del checkpoint | 20,670 GB | no disponible |
| WikiText-2 KL | 0,011607 | 0 (referencia) |
| WikiText-2 top-1 | 95,13 % | 100 % (referencia) |
| Chat KL | 0,012343 | 0 (referencia) |
| Chat top-1 | 95,71 % | 100 % (referencia) |
| Held-out KL | 0,010401 | 0 (referencia) |
| Held-out top-1 | 95,33 % | 100 % (referencia) |
| Answer check | 32/33 | 31/33 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint cuantizado; los datos anteriores miden unicamente la divergencia respecto al BF16 original.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,670 GB en disco; en inferencia W4A16 se necesita aproximadamente esa cantidad de VRAM para los pesos, mas el espacio para el contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: NVIDIA H200 (la model card reporta mediciones en esta GPU); arquitecturas con soporte de FP4 (Blackwell) y Hopper con las herramientas adecuadas.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; 20,670 GB de pesos excede la VRAM de la mayoria de GPUs de consumo (RTX 4090 con 24 GB queda al limite y no hay confirmacion de soporte NVFP4 en consumer).
- Opciones de despliegue: vLLM (referenciado en la model card), transformers; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 | 32B | no disponible | NVFP4 W4A16 (20,670 GB) | Apache 2.0 | Hugging Face (224 descargas) |
| Qwen/Qwen2.5-Coder-32B-Instruct (BF16) | 32B | no disponible | BF16 (~64 GB) | Apache 2.0 | Hugging Face |
| Otros checkpoints cuantizados del mismo base (GPTQ, AWQ, GGUF) | 32B | no disponible | 4-8 bits | Apache 2.0 (segun derivado) | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a esos checkpoints alternativos; la model card solo compara frente al BF16 original en terminos de KL y top-1.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia medible frente al BF16: top-1 de aproximadamente 95 % en los conjuntos evaluados, lo que implica un 4-5 % de discrepancia en la prediccion de tokens.
- El soporte de NVFP4 esta limitado a hardware y software especificos (GPU NVIDIA con soporte FP4 y versiones concretas de transformers/vLLM); no es portable a todos los backends de inferencia.
- No se han publicado datos de benchmarks estandar (HumanEval, MMLU, GSM8K) para este checkpoint, por lo que no se puede verificar su rendimiento absoluto en tareas de codigo.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-Coder-32B-Instruct, no cuantificado en la informacion disponible.
- Idioma: no se especifican los idiomas soportados en el checkpoint cuantizado.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del repositorio.
- El modelo esta orientado a generacion de codigo y texto; no dispone de capacidades de vision ni audio.
- La cuantizacion puede afectar de forma desigual a distintas tareas; se recomienda validar en el caso de uso concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Guia de despliegue de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-coder-32b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
