# Xylolabs/ETA0-preview-27B-1204-MLX-3bit

## Resumen

ETA0-preview-27B-1204-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs el 9 de diciembre de 2026. El modelo base es un derivado afinado de Qwen3.8-27B que continua el entrenamiento del checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en XML. Su proposito es servir como asistente conversacional multimodal (image-text-to-text) con capacidad de razonamiento y uso de herramientas.

La version cuantizada emplea GPTQ sobre pesos MLX a 3 bits, con un tamano de 14,573 GB, y preserva los 333 tensores de 27 capas del modulo `qwen3_5_vision` en BF16 sin perdida. El modelo declara una longitud de contexto de 262.144 tokens en su configuracion (`Qwen3_5ForConditionalGeneration`, Transformers 5.12.1), aunque como el propio autor advierte, el limite configurado no equivale a una evaluacion de comportamiento en todas las longitudes.

Es relevante ahora porque democratiza el acceso a un modelo multimodal de 27.000 millones de parametros en Apple Silicon y en GPUs CUDA de un solo dispositivo, con una perdida de calidad acotada: 0,061 de divergencia KL en WikiText-2 y 89,34% de acuerdo top-1 frente a la referencia BF16, lo que permite ejecutar un modelo grande en memoria limitada manteniendo el soporte de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 27B (segun denominacion del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3-bit (GPTQ/OBQ sobre pesos MLX; vision en BF16 sin perdida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (18 shards en la version base BF16; repo de 14,6 GB) |
| Tamano del repo | 14,573 GB (pesos 3-bit) |
| Libreria de inferencia | mlx-lm (probado con mlx-lm 0.32.2) |
| Fecha de creacion | 2026-12-09 |
| Descargas | 248 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`) y combina un transformer multimodal con un modulo de vision (`qwen3_5_vision`) que en esta cuantizacion se mantiene integramente en BF16 para no degradar la comprension de imagen. ETA0-preview-27B-1204 parte del checkpoint step6000 de ETA0-preview-27B, heredero a su vez de Qwen3.8-27B, y se somete a una continuacion de entrenamiento de 1.575 pasos adicionales con datos de tool calling en formato XML, un refinamiento orientado a que el modelo emita llamadas a herramientas bien formadas.

La cuantizacion de Xylolabs aplica GPTQ a 3 bits sobre los pesos en formato MLX, con un peso medio por debajo de 4,5 bits y un cipher ratio de 0,061 de KL en WikiText-2 respecto al modelo BF16. El lanzamiento emplea una plantilla de chat y un procesador propios que el autor recomienda usar al formatear peticiones.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento: el modelo piensa antes de responder (requiere aumentar `--max-tokens`; por defecto mlx-lm corta a 100 tokens).
- Comprension de imagen (pipeline image-text-to-text) mediante el modulo `qwen3_5_vision` en BF16.
- Tool calling / function calling, reforzado por la continuacion de entrenamiento con datos XML y validado por el autor ("XML tool-call OK").
- Razonamiento matematico y resolucion de problemas paso a paso.
- Contexto extenso de hasta 262.144 tokens configurados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y adjuntos de imagen, y el soporte de tool calling posibilita consultar sistemas de backend sin salir del dialogo.
- Asistencia en desarrollo de codigo sobre portatil con Apple Silicon: al ser pesos MLX de 3 bits y 14,6 GB, puede ejecutarse en un portatil con memoria unificada de 24-32 GB, integrarse en flujos de edicion y emitir llamadas a herramientas XML para invocar linters o ejecutar tests.
- Analisis de documentos con imagen: el modulo de vision en BF16 permite procesar capturas, diagramas o facturas junto con texto para extraer informacion estructurada; la cuantizacion 3-bit reduce el requisito de memoria manteniendo la vision fiel.
- Agente de investigacion multi-paso: el modelo pensante combinado con tool calling es adecuado para descomponer una pregunta, llamar a una herramienta de busqueda o calculo, revisar el resultado y continuar el bucle de razonamiento.
- Despliegue en un solo H200 o GPU CUDA equivalente: el autor indica que el comando de `mlx_lm.generate` se ha ejecutado en MLX con compilacion CUDA 0.33.0 sobre una H200, lo que habilita servir el modelo en un unico acelerador para experimentacion.
- Prototipado rapido de asistentes multimodales en MLX: ideal para equipos que quieren validar un asistente con vision y herramientas antes de comprometerse con una cuantizacion superior como 4, 6 u 8 bits del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica exclusivamente metricas de fidelidad frente a la referencia BF16, mostradas a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este) | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% |
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% |
| Xylolabs MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% |
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% |

Los resultados de benchmarques originales del step6000 no deben atribuirse a este checkpoint sin una evaluacion separada, segun el propio autor.

## Requisitos de hardware

- VRAM / memoria estimada para inferencia 3-bit: aproximadamente 14,6 GB de pesos, mas overhead de KV cache; con contexto muy largo el consumo de memoria crece de forma proporcional al mismo.
- Repositorio de cuantizaciones alternativas del mismo modelo: 4-bit (17,4 GB), 6-bit (23,4 GB) y 8-bit (29,7 GB).
- Cabe en Apple Silicon con memoria unificada de 24-32 GB; en GPUs consumer como RTX 4090 (24 GB) y superiores es viable por capacidad, aunque el soporte de MLX en CUDA esta catalogado como build experimental abierto en la propia documentacion del autor.
- GPU verificada: una NVIDIA H200 con la compilacion CUDA 0.33.0 de MLX, tal como indica el autor del repositorio.
- Opciones de despliegue: mlx-lm (0.32.2+), con guia oficial en Model Zoo de Xylolabs; no hay soporte confirmado en los packs GGUF, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs ETA0-preview-27B-1204 MLX 3-bit | 27B | 262.144 | 3-bit MLX/GGUF | Apache 2.0 | 248 descargas |
| Xylolabs ETA0-preview-27B-1204 MLX 4-bit | 27B | 262.144 | 4-bit MLX/GGUF | Apache 2.0 | disponible |
| Xylolabs ETA0-preview-27B-1204 MLX 6-bit | 27B | 262.144 | 6-bit MLX/GGUF | Apache 2.0 | disponible |
| Xylolabs ETA0-preview-27B-1204 MLX 8-bit | 27B | 262.144 | 8-bit MLX/GGUF | Apache 2.0 | disponible |
| OpenMOSS-Team/ETA0-preview-27B-1204 (BF16) | 27B | 262.144 | sin cuantizar | Apache 2.0 | disponible |

No se dispone de datos comparativos con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada apreciablemente el modelo: 89,34% de acuerdo top-1 en WikiText-2 y 85,56% en prompts de conversacion frente a BF16, lo que puede afectar a tareas sensibles que dependan de seguimiento de instrucciones o de precision.
- El model card identifica este checkpoint como de "memory-limited use": pensado para entornos con restricciones de memoria y no como cuantizacion de referencia.
- Sesgos y riesgos de alucinacion: no hay informacion sobre sesgos evaluados ni resultados de seguridad en la documentacion; la mayoria de los LLM de esta escala exhiben efecto de alucinacion y herencia de sesgos del modelo base Qwen.
- Idiomas soportados no disponibles: no se especifica cobertura multilingue, por lo que no se recomienda asumir buen rendimiento en idiomas distintos del entrenamiento del modelo base.
- El modo de razonamiento consume tokens de forma significativa: con generacion acotada por defecto (100 tokens en mlx-lm) el modelo puede quedarse sin espacio para la respuesta final.
- El checkpoint de 1204 no es equivalente al step6000 de ETA0-preview-27B ni a resultados de evaluaciones antiguas; el autor advierte explicitamente de no atribuir metricas sin re-evaluar.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion; debe mantenerse el aviso de licencia de los pesos originales y citar el modelo base.
- El soporte de MLX en CUDA se distribuye en una build experimental (0.33.0), por lo que el uso en GPUs NVIDIA fuera de MLX no esta validado en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Modelo base anterior: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
