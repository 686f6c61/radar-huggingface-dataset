# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tensix de Tenstorrent (arquitectura Blackhole y Wormhole, con el stack tt-metal/ttnn). El modelo base es un transformer decoder-only de 7.000 millones de parametros, entrenado originalmente por el equipo Qwen y publicado bajo licencia Apache 2.0. Esta version no altera la arquitectura ni el entrenamiento: reempaqueta los pesos en formatos de coma flotante por bloques (block floating point, BFP) optimizados para las unidades de computo Tensix.

La relevancia de esta ficha es practica: permite desplegar un modelo instructivo de 7B en hardware no-GPU (NPU de Tenstorrent) con un coste de memoria notablemente inferior al BF16. El repositorio incluye dos variantes: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16, 6,269 GB empaquetados) y BFP8 (atencion y MLP en bfloat8_b, 9,121 GB empaquetados). La variante BFP4 presenta una divergencia media de KL frente a BF16 de 0,0470 sobre 16.104 posiciones de texto en ingles y coreano; la BFP8 baja a 0,00158.

El contexto, el tokenizador y las capacidades funcionales son las del Qwen2.5-7B-Instruct original; lo que cambia es el formato de pesos y el runtime (tensix-runner). No hay resultados de benchmarks de calidad publicados en la informacion disponible para esta cuantizacion, solo la metrica de KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos reempaquetados en Tensix tiles con block floating point |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto bf16. BFP8: atencion y MLP en bfloat8_b, resto bf16 |
| Idiomas soportados | en (segun metadatos del repo); el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes empaquetados (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers |
| Tamano del repo | 13,2 GB |
| Carpetas | `bfp4-packed/` (6,269 GB), `bfp8-packed/` (9,121 GB) |
| Runtime requerido | tensix-runner e4361257 o posterior |
| Divergencia KL vs BF16 | BFP4: 0,0470; BFP8: 0,00158 (16.104 posiciones, WikiText-2 test y Wikipedia coreana) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-7B-Instruct original: un transformer decoder-only con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y sesgos de atencion (QKV bias) caracteristicos de la familia Qwen2. Esta version no reentrena ni hace fine-tuning: parte de los pesos instructivos ya publicados y aplica cuantizacion por bloques en formato block floating point orientada a las unidades Tensix. En BFP4, las capas MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, manteniendo el resto en bf16; en BFP8, atencion y MLP van en bfloat8_b. Los pesos se guardan como Tensix tiles (bytes empaquetados) y se cargan con tensix-runner, o se desempaquetan a bf16 mediante `tensix_bfp.packed` del repositorio tensix-bfp-gptq.

No se dispone de informacion sobre el dataset de calibracion mas alla de la metrica de KL, que se calculo sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano. El modelo base Qwen2.5-7B-Instruct fue entrenado por Qwen con un corpus multilingue de aproximadamente 18 billones de tokens (dato del modelo base, no de esta cuantizacion) e incluye fases de alineacion tipo SFT y RLHF/DPO. La innovacion tecnica de esta ficha es exclusivamente el formato de pesos BFP y su integracion con tt-metal/ttnn; no hay cambios en el mecanismo de atencion ni decodificacion especulativa documentados.

## Capacidades

- Generacion de texto instructiva: responde a instrucciones y mantiene conversaciones multi-turno, heredadas del Qwen2.5-7B-Instruct.
- Razonamiento y matematicas: resuelve problemas aritmeticos y de logica de complejidad media, segun las capacidades del modelo base.
- Generacion de codigo: produce y explica codigo en lenguajes habituales (Python, JavaScript, etc.) como el modelo base.
- Tool calling / function calling: el modelo base Qwen2.5-Instruct soporta llamadas a funciones; la disponibilidad efectiva depende del runtime tensix-runner.
- Razonamiento multi-paso y uso como agente: posible en la medida en que el modelo base lo soporta; no hay validacion especifica en esta cuantizacion.
- Multilingue: el modelo base cubre decenas de idiomas, aunque los metadatos de este repo declaran solo `en`.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en esta version.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo instructivo de 7B en NPUs Tensix (Blackhole/Wormhole) mediante tensix-runner, sin GPU, para entornos con requisitos de eficiencia energetica.
- Prototipado en nodos TT-QuietBox: usar la variante BFP4 (6,269 GB) para iterar rapido en un equipo Tenstorrent con menor presion de memoria que BF16.
- Generacion de codigo en pipelines internos: integrar el modelo como asistente de programacion en herramientas de desarrollo, aprovechando las capacidades de codigo del modelo base.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto moderado, siempre que el runtime exponga la ventana de contexto del modelo base.
- Extraccion y resumen de informacion: procesar documentos en ingles para resumir o clasificar, con la fidelidad limitada por la cuantizacion BFP4.
- Evaluacion de cuantizacion: usar la variante BFP8 (KL 0,00158) como referencia de alta fidelidad y BFP4 como referencia de bajo coste para estudiar el impacto de la cuantizacion en tareas concretas.
- Investigacion en formatos BFP: banco de pruebas para medir el efecto de bfloat4_b/bfloat8_b en calidad y latencia sobre hardware Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 6,269 | 0,0470 |
| BFP8 | 9,121 | 0,00158 |

La KL se calculo sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano. No hay resultados de rendimiento en Blackhole (TT-QuietBox 2) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent (Blackhole, Wormhole); no es un modelo pensado para GPU convencional.
- Memoria: BFP4 requiere unos 6,269 GB empaquetados; BFP8, unos 9,121 GB. El repo completo ocupa 13,2 GB.
- GPU consumer: no aplica de forma nativa; solo es ejecutable via tensix-runner o tras desempaquetar a bf16 para Transformers (lo que exigiria ~14-15 GB en bf16, fuera de muchas GPUs consumer de 8-12 GB).
- Despliegue: tensix-runner (e4361257 o posterior) para ejecucion nativa; `tensix_bfp.packed` de tensix-bfp-gptq para desempaquetar a bf16 y usar con Transformers.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato sin conversion previa a bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | 7B | no disponible aqui | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Esta cuantizacion BFP4 | 7B | heredado del base | Tensix tiles BFP | Apache 2.0 | NPU Tensix |
| Esta cuantizacion BFP8 | 7B | heredado del base | Tensix tiles BFP | Apache 2.0 | NPU Tensix |

No se dispone de datos para comparar con otras cuantizaciones (GPTQ, AWQ, GGUF) en terminos de calidad o latencia sobre Tensix, ya que no se han publicado en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0470) que puede degradar tareas sensibles a precision, como matematicas o codigo.
- Los metadatos declaran solo ingles; el multilingueismo del modelo base no esta validado en esta version.
- No hay benchmarks de calidad publicados para esta cuantizacion; la KL no sustituye a evaluaciones por tarea.
- Dependencia estricta de tensix-runner e4361257 o posterior; versiones anteriores no cargaran los pesos.
- No hay resultados en Blackhole (TT-QuietBox 2) en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE por los cambios respecto al modelo base.
- El recuento de parametros figura como no verificado en el repo; no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
