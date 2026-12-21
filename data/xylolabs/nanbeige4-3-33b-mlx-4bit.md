# Xylolabs/Nanbeige4.3-33B-MLX-4bit

## Resumen
Nanbeige4.3-33B-MLX-4bit es una cuantizacion en 4 bits del modelo Nanbeige4.3-33B, publicada por Xylolabs en formato MLX para ejecucion en Apple Silicon. El modelo base esta desarrollado por Nanbeige y tiene una arquitectura de tipo Llama (según las etiquetas del repositorio), con 33B parametros nominales. Esta variante cuantizada reduce el tamano del repositorio a 19,1 GB, permitiendo ejecutar el modelo en equipos Apple con memoria unificada desde 36 GB.

La cuantizacion emplea una combinacion mixta de 4, 6 y 8 bits con calibracion OBS basada en Hessiano, manteniendo normas, escalas y sesgos en BF16. Segun la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,0819 con una tasa de acierto top-1 del 88,49%, lo que la sitúa como una opcion de compromiso entre la variante de 8 bits (35,19 GB, KL 0,0085) y el modelo original.

Es relevante porque permite desplegar un modelo de 33B en portatiles y equipos de sobremesa Apple sin GPU dedicada, usando el framework MLX y la libreria mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (según etiquetas del repositorio; detalles de capas no disponibles) |
| Parametros totales | 33B (nominal, según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit affine, group size 64, calibracion OBS con Hessiano) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo base Nanbeige4.3-33B es de tipo Llama, aunque no se detallan el numero de capas, dimensiones ocultas, mecanismos de atencion ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). No se dispone de informacion sobre innovaciones tecnicas del modelo base.

La cuantizacion realizada por Xylolabs aplica una mezcla de precisiones de 4, 6 y 8 bits con cuantizacion affine de grupo 64, calibrada mediante OBS (Optimal Brain Surgeon) con informacion de Hessiano, y mantiene normas, escalas y sesgos en BF16. Se publica junto a una variante de 8 bits del mismo modelo base para comparar fidelidad frente al BF16 de referencia.

## Capacidades
- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Razonamiento y codigo: no hay informacion especifica en la model card; las capacidades del modelo base no estan detalladas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo pensamiento): no disponible.

## Casos de uso
- Inferencia local en MacBook Pro con 36 GB de memoria unificada: el modelo cabe con contexto de 32K según la tabla de hardware, adecuado para asistentes de texto en local sin conexion.
- Prototipado de aplicaciones de generacion de texto en Apple Silicon: uso de `mlx_lm.generate` para pruebas rapidas de prompts y evaluacion de calidad antes de pasar a produccion.
- Despliegue en Mac mini o Mac Studio para servicios internos de generacion de texto con contexto largo (32K) en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: la pareja 4-bit/8-bit permite medir el impacto de la cuantizacion en tareas propias usando la divergencia KL y la tasa top-1 como referencia.
- Generacion de texto por lotes en equipos Apple de 128 GB o 256 GB: la memoria unificada permite mantener el modelo cargado y procesar multiples peticiones con contexto extendido.
- Investigacion sobre tecnicas de cuantizacion OBS: el repositorio incluye BENCHMARKS.md con comparativas frente a otras cuantizaciones, util para estudiar el compromiso precision/tamano.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 19,13 GB | 0,081926 | 88,49% | 0,060831 | 90,56% |
| Xylolabs MLX 8-bit | 35,19 GB | 0,008497 | 96,64% | 0,005817 | 97,31% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 19,13 GB de pesos; la model card indica que cabe en equipos Apple con 36 GB de memoria unificada con contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra) con 36, 48, 64, 128 o 256 GB de memoria unificada.
- Cabe en GPU consumer: no aplica directamente; el formato MLX esta orientado a Apple Silicon. No hay datos para GPU NVIDIA/AMD.
- Opciones de despliegue: MLX y mlx-lm (`mlx_lm.generate --model Xylolabs/Nanbeige4.3-33B-MLX-4bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-MLX-4bit (este) | 33B | 32K | 19,13 GB | Apache-2.0 | MLX safetensors |
| Xylolabs/Nanbeige4.3-33B-MLX-8bit | 33B | 32K | 35,19 GB | Apache-2.0 | MLX safetensors |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento en tareas para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias
- La cuantizacion a 4 bits introduce perdida de fidelidad: KL de 0,0819 y top-1 del 88,49% en WikiText-2 frente al BF16 de referencia, frente a 0,0085 y 96,64% de la variante de 8 bits.
- No hay informacion sobre sesgos del modelo base ni sobre riesgo de alucinacion.
- No se detallan los idiomas soportados; no se puede asumir cobertura multilingue.
- La licencia Apache-2.0 permite uso comercial, pero no se dispone de informacion sobre las condiciones del modelo base ni de posibles restricciones adicionales.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente compatible con ecosistemas CUDA.
- El contexto maximo documentado es de 32K; no se indica si el modelo base soporta contextos mayores.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
