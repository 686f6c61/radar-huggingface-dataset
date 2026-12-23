# Xylolabs/ETA0-preview-27B-1204-MLX-3bit

## Resumen

ETA0-preview-27B-1204-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, un modelo de 27.000 millones de parametros derivado de Qwen3.8-27B mediante entrenamiento continuado con datos de tool calling en XML. El modelo base parte del checkpoint step6000 de ETA0-preview-27B y anade 1.575 pasos adicionales de entrenamiento, con una ventana de contexto configurada de 262.144 tokens y arquitectura Qwen3_5ForConditionalGeneration.

La version cuantizada, publicada por Xylolabs, aplica cuantizacion OBS/GPTQ a 3 bits sobre los pesos del transformer y preserva la torre de vision (`qwen3_5_vision`, 333 tensores de 27 capas) en BF16 sin perdida. El resultado ocupa 14.573 GB y esta pensado para ejecucion en Apple Silicon con `mlx-lm` 0.32.2 o superior, ofreciendo una alternativa de bajo consumo de memoria frente a las variantes de 4, 6 y 8 bits del mismo autor.

Su relevancia radica en que permite desplegar un modelo multimodal de 27B con contexto de 262K en equipos con memoria unificada limitada, manteniendo una fidelidad razonable respecto a la referencia BF16 (KL de 0.061 en WikiText-2 y 89,34% de top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision `qwen3_5_vision`) |
| Parametros totales | 27B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (configurado) |
| Tipos de cuantizacion | 3 bits (OBS/GPTQ, MLX); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 14.6 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal con una torre de vision `qwen3_5_vision` de 27 capas y 333 tensores. Segun la model card del modelo base, ETA0-preview-27B-1204 continua el entrenamiento desde el checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales usando datos de entrenamiento de tool calling en XML, lo que refuerza la capacidad de invocar herramientas con formato estructurado. El checkpoint publicado corresponde a `hf-step-0001575`.

La cuantizacion de Xylolabs aplica OBS/GPTQ a 3 bits sobre los pesos del transformer, con un ratio inferior a 4,5 bits por peso, y mantiene la torre de vision en BF16 sin perdida. El proceso se valida frente a la referencia BF16 mediante metricas de divergencia KL y acuerdo top-1 en WikiText-2, conjunto de chat y conjunto held-out. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline `image-text-to-text`.
- Procesamiento de imagenes y texto combinados mediante la torre de vision `qwen3_5_vision`.
- Tool calling y function calling en formato XML, reforzado en los 1.575 pasos adicionales de entrenamiento.
- Razonamiento multi-paso y uso en agentes, segun el diseno del modelo base.
- Ventana de contexto configurada de 262.144 tokens para entradas largas.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- No se documentan capacidades de audio, thinking mode explicito ni decodificacion especulativa.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno que incluyan capturas de pantalla o imagenes adjuntas, aprovechando la ventana de 262.144 tokens para mantener historial extenso sin truncar.
- Automatizacion de agentes con tool calling: el entrenamiento especifico en XML tool-call permite integrar el modelo en pipelines donde deba emitir llamadas estructuradas a APIs o funciones, con validacion de formato.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre PDFs escaneados, facturas o formularios combinando la torre de vision con el contexto largo.
- Asistentes de codigo en local: ejecucion en Apple Silicon con `mlx-lm` para autocompletado y explicacion de codigo, con cuantizacion de 3 bits que reduce el consumo de memoria a 14,573 GB.
- Prototipado de aplicaciones de vision-lenguaje en portatiles Mac: despliegue de un modelo de 27B en equipos con memoria unificada limitada, usando la variante de 3 bits cuando la de 4 bits no cabe.
- Investigacion sobre cuantizacion de modelos multimodales: la preservacion de la torre de vision en BF16 y las metricas KL/top-1 publicadas facilitan estudios de degradacion por cuantizacion.
- Generacion de respuestas con contexto documental extenso: analisis de contratos o informes largos gracias a los 262.144 tokens de contexto configurados.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 publicadas por Xylolabs para la variante de 3 bits y sus rivales del mismo autor:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 14.573 GB | 0.060999 | 89,34% | 0.409673 | 85,56% | 0.093208 | 88,63% | 32/33, 7/7 |
| MLX 4-bit | 17.382 GB | 0.016096 | 94,54% | 0.216285 | 91,34% | 0.027406 | 93,90% | 32/33, 7/7 |
| MLX 6-bit | 23.419 GB | 0.001779 | 97,98% | 0.057379 | 96,24% | 0.002524 | 98,19% | 33/33, 6/7 |
| MLX 8-bit | 29.704 GB | 0.000521 | 98,47% | 0.033274 | 97,48% | 0.000532 | 98,68% | 33/33, 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo de pesos ocupa 14,6 GB; en Apple Silicon con memoria unificada se recomienda al menos 16 GB para cargar el modelo y margen para el contexto.
- GPU recomendadas: Apple Silicon (series M con memoria unificada); no se documenta soporte en GPU NVIDIA con esta variante MLX.
- Cabe en consumer GPU: si, en Mac con memoria unificada de 16 GB o superior; no aplica a GPU consumer NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior en Apple Silicon; no se indica soporte en vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (este) | 27B | 262.144 | 14.573 GB | Apache 2.0 | Menor memoria, mayor degradacion KL |
| Xylolabs MLX 4-bit | 27B | 262.144 | 17.382 GB | Apache 2.0 | Mejor fidelidad, +2,8 GB |
| Xylolabs MLX 6-bit | 27B | 262.144 | 23.419 GB | Apache 2.0 | Fidelidad alta, 97,98% top-1 WikiText-2 |
| OpenMOSS-Team ETA0-preview-27B-1204 (BF16) | 27B | 262.144 | 18 shards safetensors (tamano no disponible) | Apache 2.0 | Referencia sin cuantizar |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada notablemente la fidelidad frente a BF16: KL de 0.409673 en chat y 85,56% de top-1, frente a 96,24% en la variante de 6 bits.
- El modelo base es un release de entrenamiento continuado; las puntuaciones del step6000 original no deben atribuirse a este checkpoint sin evaluacion separada.
- El limite de contexto de 262.144 tokens es una configuracion, no una evaluacion de comportamiento a todas las longitudes; la capacidad real depende del runtime y la memoria.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un derivado de Qwen3.8-27B y hereda dicha licencia.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a entornos CUDA sin reconversion.
- El recuento de parametros de 27B no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- ETA0-preview-27B (step6000): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit/blob/main/BENCHMARKS.md
