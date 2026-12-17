# Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen2.5-Coder-14B-Instruct de Alibaba Qwen, publicada por Xylolabs. El modelo original esta orientado a generacion de codigo y conversacion tecnica, y esta variante aplica cuantizacion de pesos en formato NVFP4 (W4A16, segun ModelOpt) manteniendo las capas `embed_tokens`, `lm_head` y las layer norms en BF16.

La relevancia de esta ficha radica en que reduce el peso del checkpoint a 10,548 GB repartidos en 3 shards, lo que facilita el despliegue en GPUs con menos VRAM que las necesarias para el modelo en BF16, con una degradacion de calidad medida muy baja segun el autor (KL media de 0,012 en WikiText-2 y 96,22 % de acuerdo top-1 en chat frente a BF16).

El modelo base pertenece a la familia Qwen2.5-Coder, con arquitectura transformer decoder-only y licencia Apache 2.0. Esta variante conserva la licencia del modelo original y se distribuye en formato safetensors compatible con `transformers` y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, Qwen2.5-Coder) |
| Parametros totales | 14B (segun el nombre del modelo base; no verificado en la informacion proporcionada) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 10,548 GB) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. El modelo base Qwen/Qwen2.5-Coder-14B-Instruct es un transformer decoder-only de la familia Qwen2.5-Coder, orientado a generacion de codigo y conversacion tecnica. La cuantizacion se ha realizado con ModelOpt en el esquema W4A16_NVFP4, es decir, pesos en FP4 de 4 bits con activaciones en 16 bits, dejando en BF16 las capas de embedding, la cabeza de salida (`lm_head`) y las layer norms para preservar la precision numerica en los puntos mas sensibles.

El autor indica que la cuantizacion se ha medido en una NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16, comparando frente al modelo en BF16. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO), por lo que esos datos deben consultarse en la model card del modelo original.

## Capacidades

- Generacion de texto y conversacion tecnica, heredadas del modelo base Qwen2.5-Coder-14B-Instruct.
- Generacion y completado de codigo en multiples lenguajes de programacion (capacidad del modelo base; no se detalla la lista en la informacion disponible).
- Razonamiento y resolucion de problemas de programacion (capacidad del modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante; debe verificarse en la model card del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y generacion de funciones a partir de descripciones en lenguaje natural, aprovechando su especializacion en codigo y su tamano de 14B cuantizado a 4 bits para reducir el coste de inferencia en estaciones de trabajo con GPU consumer.
- Revision de codigo en pipelines de CI/CD: puede analizar diffs y sugerir correcciones o detectar patrones problematicos en pull requests, desplegado en un endpoint compatible con text-generation-inference.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba y documentacion asociada, tarea para la que los modelos Qwen2.5-Coder estan entrenados.
- Migracion de codigo entre lenguajes o frameworks: el modelo puede traducir fragmentos de un lenguaje a otro y explicar los cambios, util en tareas de modernizacion de bases de codigo.
- Chat tecnico de soporte a desarrolladores: conversaciones multi-turno sobre APIs, errores de compilacion y configuracion de entornos, con la ventaja de un checkpoint de 10,5 GB que cabe en GPUs de 16-24 GB.
- Generacion de documentacion tecnica: a partir de codigo fuente, producir docstrings, README y guias de uso, con la cuantizacion NVFP4 reduciendo el coste de servir el modelo en produccion.
- Prototipado rapido en investigacion: evaluar el comportamiento de Qwen2.5-Coder-14B en un entorno con VRAM limitada antes de decidir el despliegue en BF16 o en un modelo mayor.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo en BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16:

| Metrica | Xylolabs NVFP4 | BF16 |
|---|---:|---:|
| Tamano | 10,548 GB | No disponible en la informacion proporcionada |
| WikiText-2 KL | 0,012107 | No disponible en la informacion proporcionada |
| WikiText-2 top-1 | 94,77 % | No disponible en la informacion proporcionada |
| Chat KL | 0,010388 | No disponible en la informacion proporcionada |
| Chat top-1 | 96,22 % | No disponible en la informacion proporcionada |
| Held-out KL | 0,010525 | No disponible en la informacion proporcionada |
| Held-out top-1 | 95,27 % | No disponible en la informacion proporcionada |
| Answer check | 31/33 | 31/33 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada; deben consultarse en la model card del modelo base Qwen/Qwen2.5-Coder-14B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 10,548 GB en NVFP4; con overhead de activaciones y cache KV, se estima un minimo practico en torno a 12-14 GB para contextos cortos, aunque el autor no publica cifras de VRAM de inferencia.
- GPU recomendadas: NVIDIA H200 (entorno de medida del autor); al ser NVFP4, el soporte nativo de FP4 requiere GPUs NVIDIA Blackwell (serie B200/GB200) o, en su defecto, kernels que emulen o descompongan el formato en GPUs Ampere/Hopper.
- GPU consumer: el checkpoint de 10,5 GB cabe en GPUs de 16 GB o mas (por ejemplo, RTX 4080/4090 de 16-24 GB) siempre que el runtime soporte la descompresion NVFP4; el soporte en GPUs consumer no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 | 14B (segun nombre) | No disponible | NVFP4 (W4A16) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-14B-Instruct (BF16) | 14B | No disponible en la informacion proporcionada | BF16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-Coder-14B-Instruct (GGUF, AWQ, GPTQ) | 14B | No disponible en la informacion proporcionada | GGUF/AWQ/GPTQ | apache-2.0 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a otras cuantizaciones de la misma familia; no se dispone de datos de rendimiento de terceros en la informacion proporcionada para comparar frente a modelos de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base Qwen2.5-Coder-14B-Instruct.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 4 bits puede incrementar ligeramente los errores en tareas sensibles, aunque el autor reporta una degradacion baja (KL media de 0,012 en WikiText-2 y 31/33 en answer check, igual que BF16).
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; deben respetarse las condiciones de la licencia del modelo base y los archivos LICENSE y NOTICE del repositorio.
- Caveat importante para produccion: el formato NVFP4 requiere soporte de hardware y runtime especifico; el autor no detalla que GPUs o versiones de `transformers`/TGI soportan el formato, por lo que conviene validar el despliegue en el entorno objetivo antes de usarlo en produccion.
- El modelo tiene un numero muy bajo de descargas (77) y 0 likes en el momento de la consulta, lo que indica validacion limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
