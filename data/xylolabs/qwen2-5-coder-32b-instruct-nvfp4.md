# Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (punto flotante de 4 bits con escala por bloque) del modelo Qwen2.5-Coder-32B-Instruct de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer denso de 32.000 millones de parametros especializado en generacion de codigo e instrucciones, y esta cuantizacion reduce el peso total del repositorio a 20,67 GB en 5 shards safetensors, manteniendo `embed_tokens`, `lm_head` y las layer norms en BF16.

La relevancia de esta version radica en que permite ejecutar un modelo de 32B en GPUs con menos memoria que la requerida por el checkpoint BF16, con una perdida de fidelidad medida muy baja frente al original (KL de 0,0116 en WikiText-2 y 95,13 % de coincidencia top-1 en la evaluacion publicada). La cuantizacion se ha realizado con ModelOpt en esquema W4A16_NVFP4, orientada a GPUs NVIDIA con soporte de FP4 (arquitectura Blackwell y H200 para las mediciones).

No se dispone de informacion adicional sobre idiomas, datos de entrenamiento ni benchmarks de tareas de codigo en la model card de esta cuantizacion; los datos disponibles se limitan a las metricas de fidelidad de la cuantizacion frente al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, base Qwen2.5-Coder-32B-Instruct) |
| Parametros totales | 32B (modelo base; recuento del repo sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4 de ModelOpt); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,670 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-32B-Instruct, un transformer denso de la familia Qwen2.5-Coder de Alibaba Qwen. Esta ficha corresponde a una cuantizacion post-entrenamiento: los pesos se han convertido a NVFP4 mediante ModelOpt con el esquema W4A16_NVFP4 (pesos en 4 bits, activaciones en 16 bits), dejando en BF16 las capas sensibles (`embed_tokens`, `lm_head` y layer norms). El checkpoint fuente es la revision `381fc969f78efac66bc87ff7ddeadb7e73c218a7` de Qwen/Qwen2.5-Coder-32B-Instruct.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas especificas de la cuantizacion mas alla del esquema W4A16_NVFP4. Las mediciones de fidelidad se realizaron en NVIDIA H200 con PyTorch y `transformers 5.27.0`.

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen2.5-Coder-32B-Instruct.
- Razonamiento y matematicas (capacidades heredadas del modelo base; no se detallan en esta ficha).
- Conversacion multi-turno (etiqueta `conversational` en el repo).
- Compatibilidad con text-generation-inference y endpoints compatibles (etiquetas del repo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Asistente de codigo en IDE o editor: el modelo puede autocompletar y explicar codigo en conversaciones con contexto, aprovechando que la cuantizacion NVFP4 reduce el peso a 20,67 GB y permite desplegarlo en GPUs con menos memoria que el BF16.
- Generacion de codigo en pipelines de CI/CD: al ser compatible con text-generation-inference y endpoints, puede integrarse como servicio de generacion o revision de codigo.
- Chat tecnico de soporte a desarrolladores: el modelo base esta ajustado para instrucciones y conversacion multi-turno, adecuado para resolver dudas de API y depuracion.
- Evaluacion de modelos cuantizados: la publicacion incluye metricas de KL y top-1 frente a BF16, por lo que sirve como referencia para comparar esquemas de cuantizacion NVFP4 en produccion.
- Despliegue en entornos con GPUs NVIDIA Blackwell/Hopper: el formato NVFP4 esta orientado a hardware con soporte de FP4, donde el ahorro de memoria es el principal beneficio.
- Prototipado de agentes de codigo: el modelo base Qwen2.5-Coder-32B-Instruct tiene capacidades de instruccion y codigo; esta version cuantizada permite iterar con menor huella de memoria.
- Inferencia local en estaciones de trabajo con GPU de gama alta: el tamano de 20,67 GB permite cargar el modelo en GPUs de 24 GB o superiores (con overhead adicional de activaciones y KV cache).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al checkpoint BF16 en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Metrica | Xylolabs NVFP4 | BF16 (referencia) |
|---|---:|---:|
| Tamano | 20,670 GB | no disponible |
| WikiText-2 KL | 0,011607 | 0 (referencia) |
| WikiText-2 top-1 | 95,13 % | no disponible |
| Chat KL | 0,012343 | 0 (referencia) |
| Chat top-1 | 95,71 % | no disponible |
| Held-out KL | 0,010401 | 0 (referencia) |
| Held-out top-1 | 95,33 % | no disponible |
| Answer check | 32/33 | 31/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la divergencia respecto al modelo BF16, no el rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,67 GB en pesos; hay que anadir overhead de activaciones, KV cache y runtime. Con cuantizacion NVFP4 y activaciones BF16, se estima un minimo practico en torno a 24 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones) y GPUs con soporte de FP4 (arquitectura Blackwell). El esquema W4A16_NVFP4 esta orientado a hardware NVIDIA con instrucciones FP4.
- Cabe en consumer GPU: no hay confirmacion oficial; por tamano de pesos (20,67 GB) encajaria en GPUs de 24 GB o mas, pero el soporte NVFP4 en GPUs consumer no esta detallado en la informacion disponible.
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 | 32B | no disponible | NVFP4 (W4A16) | Apache 2.0 | 20,67 GB, 5 shards; metricas KL publicadas |
| Qwen/Qwen2.5-Coder-32B-Instruct (BF16) | 32B | no disponible | BF16 | Apache 2.0 | Modelo base de referencia; mayor huella de memoria |
| Otras cuantizaciones de Qwen2.5-Coder-32B (p. ej. GPTQ/AWQ) | 32B | no disponible | 4/8 bits | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia measurable frente al BF16 (KL de ~0,01 en las tres evaluaciones); aunque es baja, no es cero y puede afectar a tareas sensibles.
- El soporte de NVFP4 depende del hardware y del runtime; no se garantiza su funcionamiento en GPUs sin soporte de FP4.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el LICENSE y NOTICE del repositorio y la licencia del modelo base.
- El recuento de parametros del repo no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- El modelo esta etiquetado como `8-bit` en los tags del repo, lo que puede resultar confuso frente al esquema NVFP4 (4 bits) descrito en la model card.
- No se han publicado benchmarks de tareas de codigo para esta cuantizacion; las metricas disponibles solo miden fidelidad frente al BF16.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
