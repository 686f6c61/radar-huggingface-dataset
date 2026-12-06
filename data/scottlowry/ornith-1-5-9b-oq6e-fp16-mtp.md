# scottlowry/Ornith-1.5-9B-oQ6e-fp16-mtp

## Resumen

Ornith-1.5-9B-oQ6e-fp16-mtp es una cuantizacion mixta del modelo base ornith-ai/Ornith-1.5-9B, publicada por el usuario scottlowry. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que aplica la tecnica oQ (oMLX v0.7.4.dev1) para reducir el peso del modelo original manteniendo precision selectiva en las capas mas sensibles. El resultado es un checkpoint de 9.653 millones de parametros logicos almacenado en 8.909 GiB, con un promedio efectivo de 7.928 bits por peso.

El modelo base pertenece a la familia Qwen3.5 segun el tag de arquitectura, e incorpora un componente de vision (0.456B de parametros) y una cabeza MTP (multi-token prediction, 0.243B). Esto lo situa en la categoria de modelos multimodales de ~9B con capacidad de prediccion multi-token, una innovacion orientada a acelerar la decodificacion especulativa.

La relevancia de esta ficha radica en que es un ejemplo practico de cuantizacion mixta de alta calidad para despliegue en Apple Silicon mediante MLX, con distribucion de bits cuidadosamente documentada por el autor. Es util para desarrolladores que necesitan ejecutar un modelo multimodal de ~9B en hardware con memoria unificada limitada sin renunciar a precision en las capas criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag qwen3_5), con modulo de vision y cabeza MTP |
| Parametros totales | 9.653.104.368 (9.653B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 6-bit grupo 64 (85,464%), affine 8-bit grupo 64 (9,453%), FP16 (0,359%), FP32 (4,724%); promedio efectivo 7,928 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base ornith-ai/Ornith-1.5-9B, etiquetado como qwen3_5, lo que sugiere una variante de la familia Qwen3.5. El checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (8.954B de parametros logicos, 6.984 GiB), un modulo de vision (0.456B, 1.699 GiB) y una cabeza MTP de prediccion multi-token (0.243B, 0.226 GiB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de este checkpoint concreto es la cuantizacion mixta oQ: el autor asigna 6 bits a la mayoria de los pesos (85,464%), reserva 8 bits para un 9,453% de tensores presumiblemente mas sensibles, y mantiene en FP32 el 4,724% de los pesos (0,456B, coincidiendo con el modulo de vision). La cabeza MTP se conserva en FP16. Esta estrategia de precision selectiva busca minimizar la degradacion de calidad respecto al modelo original manteniendo un tamano manejable de 8.909 GiB. La presencia de la cabeza MTP indica soporte para decodificacion especulativa multi-token, que puede acelerar la generacion en inferencia.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Ornith-1.5-9B, aunque no se documentan capacidades especificas en la informacion disponible.
- Vision: el checkpoint incluye un modulo de vision de 0.456B de parametros, por lo que se espera soporte de entrada de imagenes, si bien no se detallan las tareas concretas.
- Prediccion multi-token (MTP): la cabeza dedicada permite generar varios tokens por paso, lo que habilita decodificacion especulativa y potencialmente mayor throughput.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: el formato MLX y el tamano de 8.909 GiB permiten ejecutar el modelo en Macs con memoria unificada de 16 GB o superior, aprovechando la cuantizacion mixta para mantener calidad en capas criticas.
- Prototipado de aplicaciones multimodales: al incluir modulo de vision, sirve para experimentar con pipelines que combinan texto e imagen en entornos de desarrollo con recursos limitados.
- Investigacion sobre cuantizacion: la distribucion detallada de bits por componente lo convierte en un caso de estudio util para evaluar el impacto de la precision selectiva en la calidad de salida.
- Aceleracion de inferencia con MTP: la cabeza de prediccion multi-token permite probar tecnicas de decodificacion especulativa en entornos MLX para reducir la latencia por token generado.
- Evaluacion comparativa de checkpoints cuantizados: util para medir la degradacion respecto al modelo base ornith-ai/Ornith-1.5-9B en tareas de texto y vision.
- Desarrollo offline y privacidad: al ejecutarse localmente sin dependencia de API, encaja en escenarios donde los datos no pueden salir del dispositivo, como prototipos de asistentes personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 8.909 GiB para los pesos en el formato cuantizado; se recomienda al menos 12-16 GB de memoria unificada para margen de activaciones y contexto.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (series M1/M2/M3/M4, preferiblemente Pro/Max/Ultra); el formato MLX no esta pensado para GPUs NVIDIA de forma nativa.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; en GPUs NVIDIA consumer requeriria conversion a otro formato (no incluida en el repo).
- Opciones de despliegue: MLX (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible; la cabeza MTP podria mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-oQ6e-fp16-mtp | 9,653B | no disponible | safetensors (MLX) | no disponible | Cuantizacion mixta oQ, incluye vision y MTP |
| ornith-ai/Ornith-1.5-9B (base) | ~9,6B | no disponible | no disponible | no disponible | Checkpoint original sin cuantizar |
| Alternativas de ~9B multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion mixta introduce perdida de precision respecto al modelo base; el 85,464% de los pesos opera a 6 bits, lo que puede degradar tareas sensibles.
- El modulo de vision se mantiene en FP32 (1.699 GiB), lo que infla el tamano total del checkpoint en comparacion con una cuantizacion uniforme.
- Licencia no especificada: no puede confirmarse el uso comercial sin consultar la licencia del modelo base ornith-ai/Ornith-1.5-9B.
- Idiomas soportados no documentados; el rendimiento en castellano es incierto.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Formato MLX: requiere conversion para su uso en ecosistemas distintos de Apple Silicon.
- El autor indica que el checkpoint se re-cuantizo el 2026-11-11 con oMLX v0.7.4.dev1; versiones anteriores deben descartarse.
- Solo 82 descargas y 1 like: comunidad muy reducida, sin validacion externa publica.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-9B-oQ6e-fp16-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio oMLX (herramienta de cuantizacion): https://github.com/jundot/omlx
