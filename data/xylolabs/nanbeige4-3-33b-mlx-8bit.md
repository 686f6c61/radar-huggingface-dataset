# Xylolabs/Nanbeige4.3-33B-MLX-8bit

## Resumen

Nanbeige4.3-33B-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo base Nanbeige/Nanbeige4.3-33B, publicada por Xylolabs. El objetivo es permitir la inferencia de un modelo de 33.000 millones de parametros en hardware Apple Silicon con memoria unificada, manteniendo una fidelidad numerica muy alta respecto a la referencia en BF16. La cuantizacion emplea un esquema afino de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16.

El repositorio ocupa 35,2 GB y se distribuye en formato safetensors compatible con la libreria `mlx` y el pipeline `text-generation`. La model card reporta una divergencia KL media de 0,008497 y una coincidencia top-1 del 96,64 % frente a la referencia BF16 en WikiText-2, y de 0,005817 y 97,31 % respectivamente en prosa reservada. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac para un modelo de 33B que, en BF16, requeriria aproximadamente 66 GB de memoria. Con la cuantizacion de 8 bits el peso baja a 35,19 GB, lo que permite ejecutarlo en equipos con 64 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como llama; detalles de la arquitectura del base no disponibles) |
| Parametros totales | 33B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afino con grupo de 64, normas/escalas/sesgos en BF16 (existe tambien variante MLX 4-bit OBS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible corresponde unicamente a la cuantizacion, no al entrenamiento del modelo base. El modelo base es Nanbeige/Nanbeige4.3-33B (commit `df919e1e`), etiquetado en el repositorio como `llama`, lo que sugiere una arquitectura transformer de tipo decoder-only, aunque la model card no detalla capas, atencion, dimensiones ni composicion del dataset de entrenamiento.

La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion: pesos en 8 bits con cuantizacion afino por grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16. La model card reporta evaluacion de fidelidad mediante divergencia KL media y coincidencia top-1 contra la referencia BF16 en WikiText-2 y en prosa reservada, con los valores indicados en el resumen. No se documentan datos de entrenamiento, RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: no documentado en la model card; depende del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en Apple Silicon mediante MLX (`mlx_lm.generate`).

## Casos de uso

- Inferencia local en Mac con 64 GB de memoria unificada: el modelo cabe en un MacBook Pro o Mac Studio con 64 GB y permite generar texto con hasta 32K de contexto, lo que resulta adecuado para usuarios que quieren un modelo de 33B sin GPU dedicada.
- Asistente conversacional de escritorio: integrable mediante `mlx_lm` en aplicaciones locales para Mac, aprovechando la etiqueta `conversational` y el contexto de 32K para conversaciones multi-turno largas.
- Procesamiento de documentos extensos en local: con 32K de contexto se pueden resumir o analizar documentos de decenas de miles de tokens sin enviar datos a servicios en la nube.
- Desarrollo y prototipado en Apple Silicon: util para desarrolladores que evaluan modelos de 33B en entornos macOS antes de desplegarlos en infraestructura con GPU, gracias a la alta fidelidad top-1 (96,64 % en WikiText-2) respecto a BF16.
- Comparativa de esquemas de cuantizacion: el repositorio incluye una variante 4-bit OBS con metricas KL y top-1, lo que permite elegir entre 8 bits (35,19 GB, mayor fidelidad) y 4 bits (19,13 GB, menor huella) segun la memoria disponible.
- Servicio de generacion de texto en estaciones de trabajo Mac Studio con 128 GB o 256 GB: la model card indica soporte para estas configuraciones con 32K de contexto, adecuado para cargas concurrentes moderadas en entornos de investigacion.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K no disponibles).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 35,19 GB | 0,008497 | 96,64 % | 0,005817 | 97,31 % |
| Xylolabs MLX 4-bit (OBS) | 19,13 GB | 0,081926 | 88,49 % | 0,060831 | 90,56 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,19 GB de pesos en 8 bits; la model card indica ejecucion con 32K de contexto en equipos de 64 GB, 128 GB y 256 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac Studio, Mac Studio Ultra) con memoria unificada de 64 GB o superior. No aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple con 64 GB de memoria unificada; no en GPUs consumer NVIDIA con 24 GB o menos, al no ser compatible el formato MLX.
- Opciones de despliegue: `mlx_lm.generate` (libreria mlx-lm); guia de ejecucion en modelzoo.xylolabs.com. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-33B-MLX-8bit | 33B | 32K | MLX safetensors 8-bit | Apache 2.0 | 35,19 GB; KL 0,008497 en WikiText-2 |
| Xylolabs/Nanbeige4.3-33B-MLX-4bit | 33B | 32K | MLX safetensors 4-bit OBS | Apache 2.0 | 19,13 GB; KL 0,081926 en WikiText-2 |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | no disponible | safetensors BF16 | no disponible en la informacion | Referencia de fidelidad; requiere aproximadamente 66 GB en BF16 |

No se dispone de datos de otros modelos comparables de 33B en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 33B procede del nombre del modelo y esta sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La model card no documenta sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el comportamiento tipico de un modelo de lenguaje de 33B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige/Nanbeige4.3-33B, no incluida en la informacion.
- El formato MLX solo es ejecutable en Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 sin conversion.
- La cuantizacion introduce una perdida de fidelidad medible: 96,64 % de coincidencia top-1 en WikiText-2 frente a BF16, con divergencia KL de 0,008497.
- El contexto de 32K se indica en la tabla de hardware; no se detalla si es el maximo nativo del modelo base o una limitacion de memoria del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
