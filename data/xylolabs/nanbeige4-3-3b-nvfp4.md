# Xylolabs/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es una version cuantizada en FP4 del modelo Nanbeige4.3-3B, desarrollada por Xylolabs. Se trata de una build de precision reducida (NVFP4, es decir, FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16) generada con `modelopt` sobre el checkpoint original de Nanbeige, pensada para su despliegue en SGLang, vLLM y TensorRT-LLM. El objetivo es ofrecer el modelo base en un formato de 4 bits que ocupe aproximadamente 3,81 GB en disco y pueda servirse con aceleracion de hardware Blackwell.

El modelo original Nanbeige4.3-3B es un modelo compacto orientado a tareas agenticas, construido sobre Nanbeige4.2-3B, con una arquitectura Looped Transformer de 3B parametros no de embedding. Cubre programacion, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento, y segun la model card supera a todas las baselines de 4B o menos y lidera frente a modelos de 9B-15B en conjunto, con un modo Non-Thinking rapido para flujos locales.

La relevancia de esta ficha concreta reside en su formato: es una cuantizacion NVFP4 que preserva buena parte de la calidad del BF16 original. Segun los datos del autor, la build W4A16 alcanza un KL medio de 0,103285 en tres conjuntos de texto y pierde solo 2 de las 31 respuestas que el BF16 acierta, lo que la hace atractiva para inferencia de bajo coste en GPUs con soporte FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16); variantes W4A16 y W4A4; embeddings, LM head y RMSNorms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards), 3,81 GB, 7,316 bits por peso de media |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 22 capas compartidas (los pesos de las capas se reutilizan en dos pasadas del bucle), segun se deduce de la descripcion de la cuantizacion, que menciona "las 22 capas compartidas" y "ambas visitas del bucle". Cuenta con 3B parametros no de embedding y esta disenado como modelo agentico compacto con soporte de modo Non-Thinking para respuestas rapidas.

Esta build concreta no reentrena el modelo, sino que cuantiza el checkpoint original (revision 3c941ac5, byte-identica a e46ac262 usada en la calibracion). Las 154 proyecciones lineales del transformer (Q/K/V/O de atencion y gate/up/down del MLP en las 22 capas) se cuantizan a FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16 y escalas externas fusionadas compartidas. La calibracion emplea Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas, refit Gauss-Seidel de escalas FP8 y descenso por coordenadas E2M1. Los Hessianos cubren ambas visitas del bucle. Embeddings, LM head y RMSNorms permanecen en BF16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento con modo thinking habilitado (la model card menciona "seven reasoning prompts with thinking enabled") y modo Non-Thinking rapido.
- Programacion y generacion de codigo, segun la descripcion del modelo base.
- Uso de herramientas (tool use) y comportamiento agentico en distintos "agent harnesses".
- Trabajo de oficina profesional (professional office work) e investigacion profunda (deep research).
- Razonamiento matematico y de multiples pasos (multi-step reasoning).
- Capacidades multilingues: no disponible en detalle.
- Vision, audio: no disponible (no se mencionan).

## Casos de uso

- Despliegue de agentes conversacionales en produccion: el modelo base esta disenado para tareas agenticas y esta build NVFP4 permite servirlo en SGLang o vLLM con `--quantization modelopt_fp4`, reduciendo el coste de VRAM frente al BF16.
- Asistentes de codigo en local: con 3,81 GB de pesos, cabe en GPUs de consumo con soporte FP4 y permite autocompletado y generacion de codigo en entornos de desarrollo sin depender de la nube.
- Automatizacion de tareas de oficina: generacion de borradores, resumenes y documentos estructurados aprovechando el enfoque en "professional office work" del modelo base.
- Pipelines de investigacion profunda (deep research): el modelo puede encadenar busquedas y sintesis en flujos multi-paso, con el modo thinking para tareas que requieren razonamiento extendido.
- Tool calling en sistemas de agentes: integracion en orquestadores que requieren function calling y ejecucion de acciones, con la ventaja de un modelo pequeno y rapido.
- Inferencia de bajo coste en GPUs Blackwell: al ser NVFP4 nativo con `modelopt`, se beneficia de las unidades FP4 de las GPU de nueva generacion para maximizar throughput.
- Prototipado rapido en local: el modo Non-Thinking ofrece respuestas agiles para iteracion y pruebas en estaciones de trabajo con una sola GPU.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,81 GB | 0,111586 | 87,23% | 0,078547 | 89,70% | 0,119722 | 86,32% | 0,103285 | 25/33 + 4/7 |
| Xylolabs NVFP4 (W4A4) | 3,81 GB | 0,259470 | 79,30% | 0,185738 | 83,24% | 0,339559 | 76,32% | 0,261589 | 23/33 + 6/7 |

La build W4A16 supera la "Rule 7" con un KL medio de 0,103285 y pierde 2 de las 31 respuestas que el BF16 acierta. Las mediciones se realizaron contra el checkpoint BF16 exacto en PyTorch CUDA con desquantizacion NVFP4 empaquetada, coincidiendo con las salidas greedy de siguiente token en SGLang 1.0.0. El conjunto de respuestas incluye 33 prompts normales y 7 de razonamiento con thinking habilitado, decodificados de forma greedy.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB solo para pesos; con overhead de KV cache y activaciones, se recomienda al menos 6-8 GB de VRAM para contexto moderado.
- GPU recomendadas: GPUs con soporte nativo de FP4 (arquitectura Blackwell, p. ej. B200, RTX 50xx) para aprovechar las ventajas de NVFP4; tambien puede ejecutarse en otras GPUs mediante desquantizacion, con menor eficiencia.
- Cabe en GPU de consumo: si, en GPUs con suficiente VRAM (8 GB o mas), especialmente las que soportan FP4 de forma nativa.
- Opciones de despliegue: SGLang (`--quantization modelopt_fp4`), vLLM y TensorRT-LLM, segun la model card.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NVFP4 (este) | 4,17B | no disponible | NVFP4 (safetensors) | apache-2.0 | Cuantizacion W4A16/W4A4, 3,81 GB |
| Nanbeige4.3-3B (BF16) | 3B no-embedding | no disponible | BF16 | apache-2.0 | Referencia de calidad; mayor VRAM |
| Nanbeige4.3-3B-GGUF | 3B no-embedding | no disponible | GGUF | apache-2.0 | Misma familia, para llama.cpp |
| Nanbeige4.3-3B-MLX-8bit / 6bit / 4bit | 3B no-embedding | no disponible | MLX | apache-2.0 | Variantes para Apple Silicon |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: la build W4A16 pierde 2 de las 31 respuestas que el BF16 acierta, y la W4A4 degrada mas (KL medio 0,261589 frente a 0,103285).
- La variante W4A4 presenta mayor divergencia (top-1 de 76,32% en held-out), por lo que no se recomienda para tareas sensibles a la precision.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documenta una evaluacion especifica.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe respetarse el LICENSE y NOTICE del autor; el modelo base conserva su propia licencia.
- Requiere infraestructura con soporte FP4 para aprovechar el formato; en hardware sin soporte nativo la desquantizacion anade overhead.
- El modelo base es de 3B parametros no de embedding, por lo que su capacidad de razonamiento profundo es limitada frente a modelos mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo anterior Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter/X de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
