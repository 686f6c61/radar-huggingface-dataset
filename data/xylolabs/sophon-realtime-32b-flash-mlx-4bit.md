# Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs. Se deriva de un modelo Qwen3 de 32 millones de parametros nominales (32B) orientado a generacion de texto conversacional, y su objetivo es reducir la huella de memoria del modelo BF16 original hasta 18,98 GB, permitiendo la inferencia en equipos con memoria unificada desde 36 GB.

La ficha es relevante para desarrolladores que trabajan en macOS con chips Apple M y necesitan ejecutar un modelo de 32B con una ventana de contexto de 32K sin disponer de GPUs dedicadas de gran capacidad. La cuantizacion emplea una estrategia mixta 4-bit/6-bit/8-bit con cuantizacion affine (grupo g=64) y estadisticas OBS, manteniendo normas, escalas y sesgos en BF16, con una perdida de calidad acotada frente a la referencia BF16.

El modelo se publica bajo licencia Apache 2.0, con un modelo hermano en 8 bits (Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit) para entornos con mas memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (derivado de adventists-ai/Sophon-Realtime-32B-Flash-BF16); detalles internos no disponibles |
| Parametros totales | 32B (segun nomenclatura del modelo base; recuento de parametros de la cuantizacion sin verificar) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (32K, segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX mixed-precision 4-bit/6-bit/8-bit con cuantizacion affine (grupo g=64); normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la model card ni en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es adventists-ai/Sophon-Realtime-32B-Flash-BF16, etiquetado en Hugging Face con la familia Qwen3, un transformer autoregresivo de 32B de parametros con ventana de 32K tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF, DPO o SFT. Tampoco se especifican innovaciones tecnicas internas mas alla de la familia arquitectonica.

La contribucion tecnica de esta version es el proceso de cuantizacion de Xylolabs: cuantizacion mixta 4-bit/6-bit/8-bit con cuantizacion affine de grupo g=64 y estadisticas OBS, preservando normas, escalas y sesgos en BF16. La calidad resultante se documenta con divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, obteniendo 0,01923 de KL y 94,64% de acuerdo top-1 en WikiText-2, y 0,01314 de KL y 95,30% top-1 en el conjunto reservado. El modelo hermano en 8 bits alcanza 0,00135 de KL y 98,54% top-1 en WikiText-2.

## Capacidades

- Generacion de texto y conversacion multi-turno (el repositorio esta etiquetado como text-generation y conversational).
- Razonamiento y codigo como capacidades esperables de la familia Qwen3, si bien la model card no las describe explicitamente.
- Capacidad de procesar contextos largos de hasta 32K tokens, segun la tabla de hardware.
- Inferencia optimizada para Apple Silicon mediante la libreria mlx-lm.
- Cuantizacion en 4 bits con perdida de calidad limitada respecto a BF16, segun las metricas de KL y top-1 publicadas.
- Soporte de tool calling, function calling, agentes, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Chats conversacionales en local sobre MacBook Pro: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto, ejecutandose en memoria unificada de 36 GB o superior sin necesidad de GPU.
- Asistente de desarrollo en un Mac Studio: integrable en flujos de programacion locales con mlx-lm, aprovechando el tamano de 32B y la ventana de 32K para mantener el contexto de un proyecto pequeno o medio.
- Procesamiento de documentos largos en cliente: resumen y extraccion de informacion sobre textos que quepan en 32K tokens, con datos que permanecen en el equipo.
- Prototipado rapido de aplicaciones de IA generativa: las instrucciones de inicio de sesion mediante mlx_lm.generate permiten lanzar el modelo con un solo comando para evaluar prompt engineering y comportamiento antes de desplegar en servidor.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran reproducir las metricas KL/top-1 publicadas y comparar la politica de cuantizacion mixta frente a otras cuantizaciones.
- Despliegue en entornos con requisitos de privacidad: equipos Mac sin GPU NVIDIA donde el modelo BF16 de ~64 GB no cabria pero la version 4-bit de 18,98 GB si.
- Generacion de texto en lote dentro de un Mac mini con 48 GB: para tareas de generacion de contenido que requieran paralelizacion moderada con modelo de 32B.

## Benchmarks y rendimiento

La model card publica metricas de calidad de la cuantizacion frente a la referencia BF16, sin benchmarks estandar de razonamiento o generacion (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,98 GB | 0,01923 | 94,64% | 0,01314 | 95,30% |
| Xylolabs MLX 8-bit | 34,81 GB | 0,00135 | 98,54% | 0,00093 | 98,88% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El archivo BENCHMARKS.md referenciado en la model card podria contener mas datos no incluidos en la informacion proporcionada.

## Requisitos de hardware

- Memoria unificada: la model card indica que el modelo cabe en equipos con 36 GB (MacBook Pro), 48 GB (MacBook Pro / Mac mini), 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), en todos los casos con ventana de 32K tokens.
- Tamanio en disco: 18,98 GB para los pesos en 4 bits (tamano del repositorio: 19,0 GB).
- GPUs compatibles: exclusivamente Apple Silicon (M1/M2/M3/M4) mediante MLX; no se ha validado para GPUs NVIDIA o AMD segun la informacion disponible.
- Compatibilidad con GPU de consumo NVIDIA (RTX 4090, etc.): no disponible, ya que el formato es MLX y no GGUF.
- Despliegue: mlx-lm (libreria oficial); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Formato | Licencia | Calidad cuantizada |
|---|---:|---:|---:|---|---|---|
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit | 32B (nominal) | 32K | 18,98 GB | MLX (safetensors) | Apache 2.0 | KL 0,01923 / top-1 94,64% en WikiText-2 |
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit | 32B (nominal) | 32K | 34,81 GB | MLX (safetensors) | Apache 2.0 | KL 0,00135 / top-1 98,54% en WikiText-2 |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B (nominal) | No disponible (referencia del derivado es 32K) | No disponible | safetensors (BF16) | No disponible en la informacion proporcionada | Referencia |

No se dispone de informacion sobre otros modelos de la misma categoria (por ejemplo, cuantizaciones GGUF de modelos Qwen3 de 32B) en el material facilitado.

## Limitaciones y advertencias

- El recuento exacto de parametros de la cuantizacion no esta verificado; el tamano de 32B procede de la nomenclatura del modelo base.
- La cuantizacion a 4 bits introduce una perdida medible de calidad (KL 0,01923 y top-1 94,64% en WikiText-2 respecto a BF16); para tareas sensibles a la precision conviene usar la version de 8 bits.
- Los idiomas soportados no estan documentados en la model card; no se garantiza un comportamiento multilingue fuera de los que herede del modelo base.
- No se han publicado resultados de benchmarks de tarea; no es posible estimar fiabilidad en razonamiento, codigo o matematicas a partir de los datos disponibles.
- Exclusivo para Apple Silicon: no ejecutable directamente en GPU CUDA con las librerias habituales (vLLM, TGI), salvo conversion a otro formato.
- Riesgo de alucinacion no documentado; aplicable el riesgo habitual de modelos generativos de 32B en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; revisar los condicionales del modelo base adventists-ai, cuya licencia no se indica en los metadatos facilitados.
- La carpeta de la cuantizacion referencia BENCHMARKS.md e imagenes que no se han podido revisar; podrian existir datos adicionales no considerados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Modelo hermano MLX 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
