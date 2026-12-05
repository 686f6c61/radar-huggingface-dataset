# scottlowry/Swift-1.5-Qwen3.8-27b-oQ8e-mtp

## Resumen

Swift-1.5-Qwen3.8-27b-oQ8e-mtp es una cuantizacion mixta de 8 bits del modelo ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario scottlowry. Se ha generado con la herramienta oQ (oMLX v0.7.4.dev1) y esta empaquetada en formato MLX, es decir, pensada para ejecutarse en Apple Silicon mediante el framework MLX de Apple. El checkpoint conserva la arquitectura original Qwen 3.5 (tag qwen3_5) con 27.781 millones de parametros, incluyendo un cabezal MTP (multi-token prediction) de 0.425B y un modulo de vision de 0.461B.

El interes de esta ficha radica en que demuestra un flujo de cuantizacion mixta que mantiene el 98,1 % de los pesos en affine 8-bit con grupo de 64 y reserva BF16 para una fraccion pequena (1,86 %), logrando un promedio efectivo de 8,639 bits por peso. El resultado ocupa 27,94 GiB, lo que permite cargar un modelo de casi 28B con vision y decodificacion especulativa en equipos con memoria unificada de 32 GB o mas.

Se trata de un artefacto derivado, no de un modelo entrenado desde cero: no aporta datos propios de entrenamiento y su calidad depende enteramente del modelo base ukisai/Swift-1.5-Qwen3.8-27b. Es relevante ahora porque el ecosistema MLX esta consolidando herramientas de cuantizacion de precision mixta que igualan en eficiencia a las soluciones GGUF para hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen 3.5 (tag qwen3_5) con cabezal MTP y modulo de vision |
| Parametros totales | 27.781.427.952 (27,781B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 64 (98,143 % de los pesos) + BF16 (1,857 %); promedio efectivo 8,639 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx), repo de 30,0 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base ukisai/Swift-1.5-Qwen3.8-27b, que a su vez se apoya en la familia Qwen 3.5. La arquitectura es un transformer denso de 27,78B parametros con tres componentes diferenciados: el modelo de lenguaje (26,896B, 28,579 GB), un modulo de vision (0,461B, 0,921 GB) y un cabezal MTP (0,425B, 0,500 GB). El cabezal MTP permite decodificacion multi-token, una tecnica de decodificacion especulativa que predice varios tokens por paso para aumentar el throughput.

La cuantizacion se ha realizado con oQ (oMLX v0.7.4.dev1), una herramienta de precision mixta que asigna 8 bits con grupo de 64 a la practica totalidad de las capas y mantiene en BF16 el 1,857 % restante, presumiblemente capas sensibles como embeddings o normas. No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO: esos datos pertenecen al modelo base y no se reproducen en esta model card. La unica innovacion documentada es el esquema de cuantizacion mixta con promedio efectivo de 8,639 bits/peso.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen 3.5 de 27B; no se documentan capacidades especificas en la model card.
- Vision: el checkpoint incluye un modulo de vision de 0,461B parametros, por lo que se espera soporte de entrada de imagenes, aunque no se detalla en la informacion disponible.
- Decodificacion multi-token: el cabezal MTP de 0,425B habilita prediccion especulativa de varios tokens, orientada a reducir la latencia de generacion.
- Codigo y matematicas: no disponible de forma explicita; depende del modelo base.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 27,94 GiB cabe en equipos Apple Silicon con 32 GB o mas, lo que permite ejecutar un modelo de casi 28B con vision en un portatil o Mac Studio sin GPU dedicada.
- Prototipado de asistentes multimodales: el modulo de vision integrado permite construir demos que procesen imagenes y texto en local, util para validar ideas antes de pasar a infraestructura en la nube.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la calidad de esta cuantizacion mixta de 8,639 bits/peso frente al modelo base en BF16 para medir la degradacion introducida.
- Generacion de texto asistida de baja latencia: el cabezal MTP permite decodificacion especulativa, adecuada para aplicaciones interactivas donde la latencia por token es critica.
- Desarrollo de pipelines MLX: sirve como referencia para integrar modelos cuantizados con oQ en aplicaciones Swift o Python sobre MLX, incluyendo carga, tokenizacion y generacion.
- Experimentacion con decodificacion multi-token: el cabezal MTP permite estudiar el impacto de la prediccion especulativa en throughput y calidad en hardware Apple.
- Fine-tuning ligero sobre el checkpoint cuantizado: aunque la cuantizacion limita el entrenamiento completo, puede servir de base para adaptaciones con tecnicas compatibles con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,94 GiB para cargar el checkpoint completo en memoria; se recomienda al menos 32 GB de memoria unificada para dejar margen al contexto y a los buffers de inferencia.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No es compatible de forma nativa con CUDA sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas de memoria unificada. No cabe en GPUs dedicadas de 24 GB (RTX 4090) sin cuantizacion adicional o descarga parcial.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para generacion de texto y mlx-vlm para el modulo de vision. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles. El cabezal MTP esta disenado para mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-oQ8e-mtp | 27,781B | No disponible | 8,639 bits/peso efectivos (MLX) | No disponible | Hugging Face (135 descargas) |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | 27,781B | No disponible | BF16 | No disponible | Hugging Face |
| Qwen 3.5 27B (familia original) | ~27B | No disponible | Multiples | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado: no aporta entrenamiento propio; cualquier sesgo o limitacion del modelo base ukisai/Swift-1.5-Qwen3.8-27b se hereda sin cambios.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de desplegarlo en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion de 8 bits puede introducir degradacion adicional respecto al BF16 original.
- Compatibilidad limitada: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; no es portable directamente a CUDA, ROCm ni CPU convencional.
- Contexto e idiomas desconocidos: no se documenta la longitud de contexto ni los idiomas soportados, lo que dificulta planificar su uso en produccion multilingue.
- Repo de 30 GB: la descarga y el almacenamiento requieren espacio considerable; la model card indica que se re-descargue si se tiene una copia anterior a la actualizacion del 2026-11-11.
- Sin senales de comunidad: 0 likes y 135 descargas indican poca validacion externa; conviene probar el checkpoint antes de confiar en el.
- El cabezal MTP y el modulo de vision anaden complejidad: no todos los runtimes MLX pueden aprovecharlos sin configuracion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scottlowry/Swift-1.5-Qwen3.8-27b-oQ8e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Framework MLX: https://github.com/ml-explore/mlx
