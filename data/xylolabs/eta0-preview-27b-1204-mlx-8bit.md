# Xylolabs/ETA0-preview-27B-1204-MLX-8bit

## Resumen

ETA0-preview-27B-1204-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un derivado de Qwen3.8-27B (configuracion `Qwen3_5ForConditionalGeneration`) que continuo el entrenamiento desde el checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en XML.

La relevancia de esta variante radica en que ofrece una cuantizacion de alta fidelidad (8 bits, 29,7 GB) que conserva las 333 tensores de la torre de vision `qwen3_5_vision` en BF16 sin perdida, con una divergencia KL de 0,000521 frente a la referencia BF16 en WikiText-2 y un 98,47 % de acuerdo top-1. Esto permite desplegar un modelo de 27.000 millones de parametros con capacidad de vision y tool calling en equipos Mac con memoria unificada, sin renunciar practicamente a precision.

El modelo declara una ventana de contexto de 262.144 tokens, licencia Apache 2.0 y soporte de pipeline image-text-to-text, lo que lo situa como una opcion para tareas conversacionales multimodales y agentes con llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`), con torre de vision `qwen3_5_vision` de 27 capas (333 tensores) |
| Parametros totales | 27B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | 8 bits (OBS/GPTQ) en MLX; torre de vision en BF16 sin perdida. Existen variantes de 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 29,7 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal con una torre de vision dedicada (`qwen3_5_vision`, 27 capas, 333 tensores) que en esta cuantizacion se mantiene en BF16 sin perdida. El checkpoint original es un derivado fine-tuned de Qwen3.8-27B a traves de ETA0-preview-27B, con entrenamiento adicional de 1.575 pasos sobre datos de tool calling en XML partiendo del checkpoint step6000. El export de referencia se realizo con Transformers 5.12.1 y consta de 18 shards de safetensors junto con configuracion, tokenizer, processor y plantilla de chat.

La cuantizacion aplicada por Xylolabs emplea OBS/GPTQ para reducir los pesos a 8 bits en MLX, con evaluacion frente a la referencia BF16: KL de 0,000521 en WikiText-2 (98,47 % top-1), KL de 0,033274 en Chat (97,48 % top-1) y KL de 0,000532 en held-out (98,68 % top-1), con verificacion de respuestas de 33/33 y 6/7 y comprobacion correcta de tool-call en XML. No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de hasta 262.144 tokens.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante la torre de vision.
- Tool calling y function calling, reforzado por el entrenamiento adicional con datos XML de llamadas a herramientas.
- Razonamiento multi-paso y uso en flujos de agentes.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a su torre de vision y a una ventana de 262.144 tokens que permite mantener historiales largos sin truncar.
- Automatizacion de agentes con herramientas: el entrenamiento especifico en tool calling XML lo hace adecuado para orquestar APIs y funciones en pipelines de agentes, con verificacion de formato de llamada validada en los benchmarks del autor.
- Analisis de documentos e imagenes en local: al ejecutarse en Apple Silicon via MLX, permite procesar documentacion escaneada y extraer informacion sin enviar datos a la nube.
- Asistente de desarrollo en estaciones Mac: integrado con mlx-lm, puede servir como copiloto para generacion y revision de codigo en entornos locales con memoria unificada de 32 GB o superior.
- Prototipado de aplicaciones vision-lenguaje: el pipeline image-text-to-text permite construir demos de descripcion de imagenes, VQA y moderacion visual con una sola dependencia (mlx-lm 0.32.2 o superior).
- Evaluacion de modelos en investigacion: la disponibilidad de variantes de 3, 4, 6 y 8 bits con metricas KL publicadas facilita estudios de compromiso precision-memoria en hardware consumer.
- Despliegue en entornos con requisitos de privacidad: la licencia Apache 2.0 y la ejecucion local en MLX permiten uso comercial sin restricciones de licencia del modelo base.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados por el autor frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47 % | 0,033274 | 97,48 % | 0,000532 | 98,68 % | 33/33, 6/7 | XML tool-call OK |
| Xylolabs MLX 6-bit | 23,419 GB | 0,001779 | 97,98 % | 0,057379 | 96,24 % | 0,002524 | 98,19 % | 33/33, 6/7 | - |
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54 % | 0,216285 | 91,34 % | 0,027406 | 93,90 % | 32/33, 7/7 | - |
| Xylolabs MLX 3-bit | 14,573 GB | 0,060999 | 89,34 % | 0,409673 | 85,56 % | 0,093208 | 88,63 % | 32/33, 7/7 | Por debajo de 4,5 bits por peso: para uso con memoria limitada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que las puntuaciones de evaluacion del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 29,7 GB en disco; la inferencia en MLX requiere aproximadamente 30-32 GB de memoria unificada para cargar los pesos en 8 bits, mas el espacio para el contexto KV.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M1/M2/M3/M4 Pro, Max o Ultra). No aplica a GPUs NVIDIA en su formato MLX nativo.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta; no en GPUs NVIDIA consumer con 24 GB o menos a 8 bits.
- Opciones de despliegue: mlx-lm 0.32.2 o superior en Apple Silicon. Para NVIDIA seria necesario convertir a otro formato (no disponible en este repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs ETA0-preview-27B-1204-MLX-8bit | 27B | 262.144 | 8 bits MLX (vision BF16) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs ETA0-preview-27B-1204-MLX-4bit | 27B | 262.144 | 4 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs ETA0-preview-27B-1204-MLX-3bit | 27B | 262.144 | 3 bits MLX | Apache 2.0 | Hugging Face, MLX |
| OpenMOSS-Team/ETA0-preview-27B-1204 | 27B | 262.144 | BF16 sin cuantizar | Apache 2.0 | Hugging Face, Transformers |

Las variantes de 4 y 6 bits reducen el tamano a 17,4 GB y 23,4 GB respectivamente, con degradacion moderada (94,54 % y 97,98 % top-1 en WikiText-2). La variante de 3 bits baja a 14,6 GB pero con una caida notable (89,34 % top-1). El modelo BF16 original requiere aproximadamente el doble de memoria que la variante de 8 bits.

## Limitaciones y advertencias

- Es un checkpoint de continuacion de entrenamiento: las evaluaciones del step6000 original no son validas para este modelo sin una nueva evaluacion.
- El limite de contexto de 262.144 tokens es una configuracion, no una garantia de comportamiento correcto en todas las longitudes; la capacidad real depende del runtime, la memoria y la configuracion de despliegue.
- Riesgo de alucinacion inherente a modelos de 27B; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificacion.
- La cuantizacion de 8 bits introduce una divergencia minima pero no nula frente a BF16 (KL 0,000521 en WikiText-2); para tareas sensibles a precision podria requerirse la referencia BF16.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o entornos CUDA.
- La licencia Apache 2.0 se hereda del modelo base; deben conservarse los avisos de licencia y atribucion.
- El recuento de parametros de 27B proviene de la nomenclatura y no ha sido verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit/blob/main/BENCHMARKS.md
