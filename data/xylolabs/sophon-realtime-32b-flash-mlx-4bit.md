# Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (framework MLX) del modelo adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3 segun las etiquetas del repositorio, con 32.000 millones de parametros nominales y una orientacion conversacional y de generacion de texto.

El paquete resuelve un problema practico: ejecutar un modelo de 32B en equipos Apple con memoria unificada limitada (desde 36 GB) manteniendo una fidelidad alta respecto al modelo en BF16. Para ello emplea una cuantizacion mixta 4-bit/6-bit/8-bit con calibracion OBS basada en Hessiano y grupos afines de tamano 64, con normas, escalas y sesgos en BF16.

Su relevancia actual radica en que permite desplegar localmente un modelo de 32B en MacBook Pro y Mac Studio con 32K de contexto, con una divergencia KL media de 0,019234 y un 94,64 % de acuerdo top-1 frente a la referencia BF16 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (según etiquetas del repo; detalles internos no disponibles) |
| Parametros totales | 32B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixto, afin g=64, calibracion OBS con Hessiano; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 19,0 GB |
| Libreria | mlx / mlx-lm |
| Modelo base | adventists-ai/Sophon-Realtime-32B-Flash-BF16 (commit 9a08b689) |
| Variante emparejada | Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit (34,81 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no documenta el proceso de entrenamiento del modelo original.

La innovacion tecnica del paquete publicado es la cuantizacion: una mezcla de precisiones 4-bit, 6-bit y 8-bit con grupos afines de tamano 64, calibrada mediante OBS (Optimal Brain Surgeon) con informacion de Hessiano, manteniendo normas, escalas y sesgos en BF16. La evaluacion se realizo midiendo divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite cuantificar la perdida de fidelidad de forma reproducible. El repositorio incluye un archivo BENCHMARKS.md con la comparativa completa frente a la variante de 8 bits.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades esperables por su base Qwen3, aunque no documentadas explicitamente en la model card.
- Capacidades multilingues: no documentadas; el campo de idiomas figura como no disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado en la informacion disponible.
- Vision o audio: no disponible; el pipeline declarado es unicamente text-generation.
- Ejecucion local en Apple Silicon mediante MLX (mlx-lm), con CLI `mlx_lm.generate`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K de contexto en equipos con 36 GB o mas de memoria unificada, sin depender de la nube y con licencia Apache 2.0.
- Generacion de codigo en estaciones de trabajo Apple: integrable en flujos de desarrollo local mediante mlx-lm; la cuantizacion 4-bit reduce el peso a 18,98 GB, lo que permite mantener el modelo cargado junto al IDE en un MacBook Pro de 48 GB.
- Procesamiento de documentos largos: con 32K de contexto puede resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos tecnicos de decenas de paginas en local.
- Prototipado de agentes y pipelines de IA: util como modelo de desarrollo en Mac antes de desplegar la version BF16 o 8-bit en infraestructura de servidor, gracias a la fidelidad medida frente a la referencia.
- Analisis de datos y generacion de informes: redaccion de resumenes tecnicos, transformacion de texto estructurado y generacion de documentacion a partir de fuentes locales.
- Evaluacion comparativa de cuantizaciones: el paquete incluye metricas KL y top-1 frente a BF16, lo que lo convierte en una referencia practica para estudiar el impacto de la cuantizacion mixta en modelos de 32B.
- Uso en entornos con requisitos de privacidad: al ejecutarse integramente en local con MLX, los datos no salen del equipo, adecuado para sectores con restricciones de confidencialidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (mixto 4/6/8-bit, g=64, BF16 norms/scales/biases) | 18,98 GB | 0,019234 | 94,64 % | 0,013142 | 95,30 % |
| Xylolabs MLX 8-bit | 34,81 GB | 0,001346 | 98,54 % | 0,000927 | 98,88 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La comparativa completa frente a otras cuantizaciones esta en el archivo BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Memoria unificada necesaria: el paquete ocupa 18,98 GB en disco; la model card indica que cabe con 32K de contexto desde 36 GB de memoria unificada.
- Equipos recomendados por el autor: MacBook Pro (36 GB, 48 GB, 64 GB), Mac mini (48 GB), Mac Studio (64 GB, 128 GB) y Mac Studio Ultra (256 GB), todos con 32K de contexto.
- GPU CUDA: no aplica; esta cuantizacion es especifica de Apple Silicon (MLX) y no se distribuye en formato GGUF ni para vLLM/TGI.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit --prompt "Hello"`); tambien existe una variante 8-bit de 34,81 GB para equipos con mas memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa en servidor: para GPUs NVIDIA convendria usar el modelo base BF16 o generar una cuantizacion GGUF/AWQ a partir de el, no disponible en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Plataforma |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-MLX-4bit (este) | 32B (nominal) | 32K | 4/6/8-bit mixto, 18,98 GB | Apache 2.0 | Apple Silicon (MLX) |
| Sophon-Realtime-32B-Flash-MLX-8bit | 32B (nominal) | 32K | 8-bit, 34,81 GB | Apache 2.0 | Apple Silicon (MLX) |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B (nominal) | no disponible | BF16 | Apache 2.0 | GPU / servidor |

La comparativa con modelos de otras familias (por ejemplo, otros Qwen3 de 32B cuantizados en GGUF) no esta disponible en la informacion proporcionada. La diferencia clave entre las tres variantes es el compromiso fidelidad/memoria: la 4-bit reduce el tamano un 45 % respecto a la 8-bit (18,98 GB frente a 34,81 GB) a costa de pasar de 0,001346 a 0,019234 de KL en WikiText-2.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser una cuantizacion de un modelo Qwen3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion 4-bit introduce una divergencia KL de 0,019234 frente a BF16, con un 5,36 % de desacuerdo top-1 en WikiText-2, lo que puede amplificar errores en tareas sensibles.
- Limitaciones de contexto: el contexto indicado es 32K segun la tabla de hardware; no se documenta si el modelo base soporta ventanas mayores.
- Idioma: el campo de idiomas figura como no disponible; no hay garantia documentada de rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16, ya que la model card no detalla obligaciones adicionales de atribucion.
- Plataforma: exclusivo de Apple Silicon con MLX; no es desplegable en GPUs NVIDIA ni en servidores Linux sin reconvertir los pesos.
- Recuento de parametros sin verificar: el tamano de 32B proviene del nombre del modelo, no de un recuento auditado.
- Madurez: repositorio con 213 descargas y 1 like en el momento de la consulta; la variante 4-bit se publico el 2026-12-04, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
