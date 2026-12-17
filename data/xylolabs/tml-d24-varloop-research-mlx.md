# Xylolabs/TML-d24-varloop-research-MLX

## Resumen

TML-d24-varloop-research-MLX es una cuantizacion en formato MLX del modelo multimodal thinkingmachines/TML-d24-varloop-research, publicada por Xylolabs para su uso con la libreria mlx-lm de Apple sobre Apple Silicon. El modelo original es un transformer de tipo MoE (mixture of experts) con arquitectura de bucle interno "inkling2_loop", capacidad image-text-to-text y un head MTP (multi-token prediction) que esta conversion elimina. La cuantizacion emplea expertos en NVFP4/MXFP8 nativos y el resto de capas lineales en 8 bits, reduciendo el repositorio a 18,09 GB.

La relevancia de esta ficha es practica: permite ejecutar en Mac con memoria unificada un modelo multimodal de contexto muy largo (hasta 1M tokens segun la model card) sin salir del ecosistema MLX. La cuantizacion conserva la torre de vision y reporta divergencias KL muy bajas frente a BF16 en WikiText-2, chat y texto held-out, lo que la hace util para prototipado local de aplicaciones de vision-lenguaje y agentes conversacionales.

El modelo esta bajo licencia Apache-2.0 con la politica de uso aceptable de Thinking Machines como restriccion adicional, y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle interno "inkling2_loop" y torre de vision (sin head MTP en esta conversion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (200K en 36 GB, 469K en 48 GB, 1M completo en 96 GB+ de memoria unificada) |
| Tipos de cuantizacion | Expertos NVFP4/MXFP8 nativos; resto de capas lineales en 8 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y una arquitectura propietaria denominada "inkling2_loop", que introduce un mecanismo de bucle interno en el calculo de las capas. Incluye una torre de vision para entrada image-text-to-text y un head de multi-token prediction (MTP) en el modelo original; esta conversion MLX conserva la torre de vision pero elimina el head MTP, lo que reduce el tamano del repositorio a 18,09 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs aplica NVFP4/MXFP8 a los expertos MoE y 8 bits a las demas capas lineales, con una divergencia KL frente a BF16 de 0,003331 en WikiText-2, 0,019627 en chat y 0,002881 en texto held-out, y una concordancia top-1 superior al 96,6% en los tres conjuntos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision conservada.
- Razonamiento y generacion de codigo (capacidades inferidas de la arquitectura MoE y del pipeline, no documentadas explicitamente en la informacion disponible).
- Contexto muy largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo puede procesar hasta 1M tokens de contexto combinando texto e imagenes, lo que permite resumir informes extensos, manuales tecnicos o expedientes con figuras en una sola pasada sin fragmentacion.
- Prototipado local en Mac: desarrolladores con Apple Silicon de 36 GB o mas pueden ejecutar el modelo con mlx-lm para experimentar con tareas de vision-lenguaje sin depender de infraestructura cloud.
- Asistentes conversacionales en ingles: la ventana de contexto amplia y la concordancia top-1 del 96,7% en chat lo hacen adecuado para dialogos multi-turno con historial extenso.
- Extraccion de informacion de capturas y documentos escaneados: la torre de vision permite alimentar imagenes junto con instrucciones de texto para tareas de OCR semantico o extraccion estructurada.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas frente a BF16 permiten usar esta version como referencia para estudiar el impacto de la cuantizacion NVFP4/MXFP8 en modelos MoE.
- Investigacion academica en arquitecturas con bucle interno: el modelo permite reproducir y analizar el comportamiento de la arquitectura inkling2_loop en un entorno local.
- Generacion de codigo asistida: aunque no hay documentacion especifica, el modelo puede usarse para completar y explicar codigo en ingles dentro de flujos de desarrollo local.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,003331 | 97,436% |
| Chat | 0,019627 | 96,696% |
| Texto held-out | 0,002881 | 97,520% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB en Apple Silicon (permite ~200K tokens de contexto).
- 48 GB de memoria unificada: ~469K tokens de contexto.
- 96 GB o mas de memoria unificada: contexto completo de 1M tokens.
- Tamano del repositorio: 18,09 GB en disco.
- GPU compatibles: exclusivamente Apple Silicon (MLX no soporta CUDA); no es ejecutable en A100, H100 ni RTX 4090 con esta conversion.
- Despliegue: mlx-lm con soporte de Inkling-2 loop (PR 2086 de ml-explore/mlx-lm), instalado desde el commit 0c4c99192230f1943dd468d297f0b8a64ae7b7c2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/TML-d24-varloop-research-MLX | no disponible | Hasta 1M tokens | Apache-2.0 (+ politica de uso) | Hugging Face, formato MLX |
| thinkingmachines/TML-d24-varloop-research (BF16) | no disponible | Hasta 1M tokens (inferido del modelo base) | Apache-2.0 (+ politica de uso) | Hugging Face, pesos BF16 |
| Alternativas MoE multimodales de contexto largo | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada; la unica comparacion documentada es frente al modelo base en BF16, donde la cuantizacion mantiene una concordancia top-1 superior al 96,6% con un tamano de 18,09 GB.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La cuantizacion NVFP4/MXFP8 y 8 bits introduce una divergencia respecto a BF16 (KL de hasta 0,0196 en chat), que puede afectar a tareas sensibles a precision.
- El head MTP del modelo original se ha eliminado en esta conversion, por lo que no se dispone de decodificacion especulativa nativa.
- Requiere Apple Silicon con al menos 36 GB de memoria unificada; no es viable en GPUs NVIDIA ni en equipos con menos memoria.
- Depende de una version concreta de mlx-lm (PR 2086 no fusionado en el momento de la publicacion), lo que puede complicar el mantenimiento en produccion.
- La licencia Apache-2.0 esta sujeta a la Model Acceptable Use Policy de Thinking Machines, que anade restricciones de uso no presentes en Apache-2.0 puro.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos generativos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano real de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-MLX
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de soporte Inkling-2 loop: https://github.com/ml-explore/mlx-lm/pull/2086
- Repositorio de cuantizacion Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Libreria MLX: https://github.com/ml-explore/mlx
