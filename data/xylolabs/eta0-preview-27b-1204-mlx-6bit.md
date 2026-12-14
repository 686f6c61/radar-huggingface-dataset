# Xylolabs/ETA0-preview-27B-1204-MLX-6bit

## Resumen

ETA0-preview-27B-1204-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B entrenado por OpenMOSS-Team mediante un proceso de entrenamiento continuado: parte del checkpoint step6000 del modelo ETA0-preview-27B original y anade 1.575 pasos adicionales de entrenamiento con datos de tool calling en formato XML. El checkpoint publicado corresponde a `hf-step-0001575` de esa continuacion.

La arquitectura declarada en la configuracion es `Qwen3_5ForConditionalGeneration`, con un limite de contexto de 262.144 tokens y capacidad image-text-to-text, es decir, procesa tanto imagenes como texto. El export original en BF16 consta de 18 shards de safetensors con configuracion, tokenizer, processor y chat template incluidos.

Esta version concreta aplica cuantizacion OBS/GPTQ a 6 bits sobre los pesos del transformer, preservando la torre de vision `qwen3_5_vision` (333 tensores en 27 capas) en BF16 sin perdida. El resultado es un paquete de 23,419 GB optimizado para ejecucion en Apple Silicon mediante `mlx-lm` 0.32.2 o superior, lo que permite desplegar un modelo multimodal de 27B en equipos con memoria unificada relativamente contenida manteniendo una fidelidad alta respecto a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 27B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (OBS/GPTQ); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6-bit cuantizado) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que combina un backbone de lenguaje con una torre de vision (`qwen3_5_vision`, 27 capas, 333 tensores) para tareas image-text-to-text. El export original se genero con Transformers 5.12.1 y se distribuye en 18 shards de safetensors en BF16.

El entrenamiento del modelo base parte de Qwen3.8-27B y pasa por ETA0-preview-27B; el checkpoint aqui cuantizado anade 1.575 pasos de entrenamiento continuado sobre el step6000 original, utilizando datos de tool calling en formato XML. No se dispone de informacion sobre el volumen total de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de esta version concreta usa OBS/GPTQ a 6 bits manteniendo la torre de vision intacta en BF16, lo que preserva la calidad de las capacidades visuales mientras reduce el peso del backbone de lenguaje.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado `conversational`.
- Procesamiento de imagenes junto con texto (image-text-to-text), gracias a la torre de vision preservada en BF16.
- Tool calling y function calling, reforzado por los 1.575 pasos adicionales de entrenamiento con datos XML de llamadas a herramientas.
- Formato de tool calls en XML, verificado en la model card (resultado "XML tool-call OK").
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales con imagenes: el modelo puede recibir capturas, diagramas o fotografias junto con texto y responder en el mismo hilo, aprovechando la torre de vision en BF16 y el contexto de 262.144 tokens para mantener historiales largos.
- Automatizacion de tool calling en produccion: el entrenamiento adicional con datos XML permite integrar el modelo en pipelines donde debe emitir llamadas a funciones estructuradas (APIs, bases de datos, servicios internos) de forma fiable.
- Analisis de documentos extensos con elementos visuales: informes, contratos o papers con figuras y tablas pueden procesarse en una sola pasada gracias a la ventana de contexto y a la entrada multimodal.
- Desarrollo local en Apple Silicon: al estar cuantizado en MLX 6-bit con 23,419 GB, permite ejecutar un modelo de 27B en Macs con memoria unificada suficiente usando `mlx-lm`, sin depender de GPUs dedicadas.
- Agentes multi-paso: la combinacion de contexto largo y tool calling en XML facilita bucles de razonamiento con multiples llamadas a herramientas dentro de una misma sesion.
- Prototipado e investigacion multimodal: investigadores pueden evaluar el comportamiento del modelo base ETA0-preview-27B-1204 en tareas vision-lenguaje con un coste de memoria reducido respecto al BF16 (que ocupa 23,4 GB solo en esta version de 6 bits; el original es mayor).
- Soporte tecnico asistido por imagenes: atencion al cliente que recibe capturas de pantalla de errores y necesita diagnosticos contextualizados con acceso a herramientas internas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 | XML tool-call OK |
| Xylolabs MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 | por debajo de 4,5 bits por peso: para uso con memoria limitada |
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 | - |
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete de pesos ocupa 23,419 GB; se necesita memoria adicional para el contexto KV y el runtime. Para contexto largo, la memoria requerida crece de forma significativa.
- Plataforma objetivo: Apple Silicon con `mlx-lm` 0.32.2 o superior. No es un formato para GPU CUDA; para esas plataformas habria que usar el modelo base en BF16 o generar cuantizaciones GGUF/AWQ propias.
- Cabe en consumer hardware Apple: Macs con memoria unificada de 32 GB o superior son el objetivo razonable para esta cuantizacion de 6 bits; con 24 GB el margen para contexto es muy limitado.
- Opciones de despliegue: `mlx-lm` (libreria declarada). No se indican soportes para vLLM, TGI, llama.cpp u Ollama en esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs ETA0-preview-27B-1204 MLX 6-bit | 27B | 262.144 | safetensors MLX 6-bit | Apache 2.0 | Esta ficha; fidelidad top-1 97,98% (WikiText-2) |
| Xylolabs ETA0-preview-27B-1204 MLX 8-bit | 27B | 262.144 | safetensors MLX 8-bit | Apache 2.0 | 29,704 GB; top-1 98,47% |
| Xylolabs ETA0-preview-27B-1204 MLX 4-bit | 27B | 262.144 | safetensors MLX 4-bit | Apache 2.0 | 17,382 GB; top-1 94,54% |
| OpenMOSS-Team ETA0-preview-27B-1204 (BF16) | 27B | 262.144 | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; 18 shards |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es un checkpoint de entrenamiento continuado: las puntuaciones de evaluacion del step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada, segun advierte la propia model card.
- El limite de contexto configurado (262.144 tokens) no constituye una evaluacion del comportamiento real a todas las longitudes; la capacidad efectiva depende del runtime, la memoria disponible y la configuracion de despliegue.
- Alucinacion: no se han publicado evaluaciones especificas de tasa de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue mas alla de lo que herede de Qwen3.8-27B.
- La cuantizacion a 6 bits introduce una degradacion medible frente a BF16 (KL de 0,001779 en WikiText-2 y 0,057379 en chat); en tareas sensibles a la fidelidad exacta conviene validar contra la referencia BF16.
- El answer check reporta 6/7 en lugar de 7/7, lo que sugiere algun fallo puntual en la comprobacion de respuestas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un derivado modificado de Qwen3.8-27B via ETA0-preview-27B; conviene revisar las obligaciones de atribucion del linaje.
- Formato exclusivo para Apple Silicon (MLX); no es directamente desplegable en infraestructura CUDA sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Modelo predecesor: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Cuantizacion MLX 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
