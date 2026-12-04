# ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-24GB es una cuantización del modelo Qwen4-35B-A3B, publicada por el usuario ultimaterex en Hugging Face. El nombre indica que se trata de una versión con cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) generada con AutoRound, una técnica de cuantización post-entrenamiento basada en optimización de redondeo. El sufijo "24GB" sugiere que el objetivo del autor es que el modelo quepa en una GPU de 24 GB de VRAM, como una RTX 4090.

El modelo base, Qwen4-35B-A3B, correspondería a la familia Qwen de Alibaba, con una arquitectura Mixture of Experts (MoE) de 35 mil millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token, según se deduce de la nomenclatura "A3B". Sin embargo, la información disponible en la página de Hugging Face es extremadamente limitada: no se especifican licencia, idiomas, pipeline ni detalles del proceso de cuantización.

La relevancia de esta ficha es limitada por la escasez de datos verificables. No hay model card, no hay resultados de benchmarks y no hay documentación sobre el dataset de calibración usado en AutoRound. Cualquier evaluación práctica requeriría descargar los pesos y validarlos directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según nomenclatura del modelo base; no confirmado en la model card |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 con AutoRound (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (probablemente safetensors; no confirmado) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no está documentada en la información proporcionada. La nomenclatura "35B-A3B" es consistente con un transformer con capas MoE, donde solo una fracción de los expertos se activa por token, resultando en aproximadamente 3B parámetros activos sobre 35B totales. Esta configuración busca reducir el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo de 35B.

El proceso de cuantización empleado es AutoRound, una técnica de cuantización post-entrenamiento que ajusta los factores de redondeo mediante optimización basada en gradientes, en lugar de usar redondeo uniforme. El esquema W4A16 mantiene las activaciones en 16 bits, lo que suele preservar mejor la precisión que esquemas W4A8 o W4A4. No se dispone de información sobre el dataset de calibración, el número de muestras usadas ni la pérdida de calidad respecto al modelo original.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas en esta cuantización.
- Generación de código y matemáticas: presumiblemente soportadas por el modelo base, sin datos de validación.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue en GPU de consumo: el objetivo declarado del sufijo "24GB" es permitir la inferencia en tarjetas como la RTX 4090. Se usaría para prototipado local de aplicaciones con un MoE de 35B sin necesidad de hardware de centro de datos.
- Evaluación de cuantización AutoRound: investigadores que quieran medir la degradación de calidad de W4A16 frente al modelo original en tareas de razonamiento y código.
- Generación de texto asistida en local: para equipos que necesiten un modelo de gran tamaño con requisitos de VRAM reducidos, siempre que se valide previamente la calidad de la cuantización.
- Fine-tuning ligero sobre la versión cuantizada: no recomendado sin verificar compatibilidad; la cuantización W4A16 complica el ajuste fino.
- Servicio de inferencia con vLLM o TGI: si el formato de pesos es compatible, podría servirse con motores que soporten cuantización W4A16, aunque la compatibilidad no está confirmada.
- Benchmarking comparativo de cuantizaciones: como referencia para comparar AutoRound frente a GPTQ, AWQ o GGUF sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el nombre del repositorio apunta a un objetivo de 24 GB, lo que encaja con pesos de 35B en 4 bits (aproximadamente 17,5 GB solo de pesos) más overhead de activaciones y caché KV.
- GPU recomendadas: RTX 4090 (24 GB) según la intención del autor; A100 40/80 GB y H100 para despliegues con mayor contexto o concurrencia.
- GPU de consumo: probablemente cabe en RTX 4090 y RTX 3090 (24 GB); en GPUs de 16 GB o menos requeriría cuantizaciones adicionales o offloading.
- Opciones de despliegue: no confirmadas. Dependerá del formato de pesos; vLLM y TGI soportan W4A16 en algunos formatos, pero la compatibilidad con este checkpoint concreto no está verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound-24GB | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Modelo base Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no confirmado en la búsqueda |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 35B totales / 3B activos | no disponible | no disponible | no confirmadas |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas verificables.

## Limitaciones y advertencias

- Información mínima: la model card no documenta licencia, idiomas, pipeline ni proceso de cuantización, lo que impide evaluar su idoneidad para producción.
- Riesgo de degradación por cuantización: W4A16 con AutoRound puede introducir pérdida de precisión en tareas sensibles, como matemáticas o código, sin que se hayan publicado métricas.
- Licencia desconocida: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue.
- Repositorio sin tracción: 0 descargas y 1 like en el momento de la consulta, lo que reduce la probabilidad de que haya sido validado por la comunidad.
- Riesgo de alucinación: inherente al modelo base; no cuantificado en esta versión.
- Compatibilidad de despliegue incierta: el formato exacto de pesos y su soporte en vLLM, llama.cpp u Ollama no está confirmado.
- Sesgos: no documentados; se heredarían del modelo base y del dataset de calibración de AutoRound, ambos desconocidos.

## Enlaces

- [Hugging Face: ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB](https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB)
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
