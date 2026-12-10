# Shadow-Weave/RayMem

## Resumen

RayMem es un conjunto de checkpoints de inferencia para generación de vídeo con memoria de largo plazo, presentado por el equipo Shadow-Weave. El modelo se construye sobre Wan2.1-T2V-1.3B, un modelo de difusión texto-a-vídeo de 1.300 millones de parámetros, y añade un mecanismo de memoria indexada por rayos (ray-indexed memory) que permite mantener la coherencia visual de escenas cuando la cámara vuelve a zonas ya vistas. El problema que aborda es la deriva de consistencia en modelos de mundo de vídeo: cuando se generan secuencias largas o se revisitan ubicaciones, los modelos de difusión sin memoria pierden la identidad de los objetos y la geometría de la escena.

El repositorio publica cuatro checkpoints: el método propuesto (raymem), un baseline sin memoria (nomem), un baseline de librería de fotogramas 2D (framelib) y un baseline de memoria direccionada por profundidad 3D (depthmem). La propuesta principal, raymem, es una memoria de parches indexada por rayos que prescinde de mapas de profundidad, lo que simplifica el pipeline frente al baseline depthmem, que depende de Depth Anything 3.

La relevancia actual del modelo radica en su enfoque hacia world models de vídeo con consistencia a largo plazo, un área activa de investigación. El repositorio tiene un tamaño de 23,8 GB, los pesos se distribuyen en safetensors en float32 y la licencia es Apache 2.0, aunque los componentes del modelo base siguen la licencia original de Wan2.1. El modelo se publicó en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (basada en Wan2.1-T2V-1.3B) con memoria de parches indexada por rayos |
| Parametros totales | 1.300 millones (modelo base Wan2.1-T2V-1.3B); parámetros adicionales de los módulos de memoria no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (componentes base bajo licencia Wan2.1) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

RayMem se apoya en Wan2.1-T2V-1.3B, un transformer de difusión para generación de vídeo a partir de texto. Sobre esta base, el trabajo introduce un mecanismo de memoria de parches indexada por rayos: en lugar de almacenar fotogramas completos o depender de mapas de profundidad, indexa parches de imagen mediante rayos, lo que permite recuperar información visual de ubicaciones previamente observadas sin necesidad de estimación de profundidad. El repositorio incluye además tres baselines que permiten aislar la contribución de cada componente: un baseline sin memoria que solo conserva una ventana KV reciente, un baseline de librería de fotogramas 2D basado en recuperación tipo Context-as-Memory y un baseline de memoria 3D direccionada por profundidad que emplea Depth Anything 3 (DA3-LARGE).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. La información pública se limita a la descripción del mecanismo de memoria y a la disponibilidad de los checkpoints.

## Capacidades

- Generación de vídeo a partir de texto (texto-a-vídeo) heredada de Wan2.1-T2V-1.3B.
- Memoria de largo plazo para mantener la coherencia de escena cuando la cámara revisita ubicaciones previamente observadas.
- Memoria de parches indexada por rayos sin dependencia de mapas de profundidad (método raymem).
- Baseline de memoria 3D direccionada por profundidad mediante Depth Anything 3 (método depthmem).
- Baseline de recuperación de fotogramas 2D tipo Context-as-Memory (método framelib).
- Baseline sin memoria con ventana KV reciente (método nomem).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de secuencias de vídeo con revisita de escenarios: el modelo permite volver a una ubicación ya mostrada manteniendo la identidad de objetos y la geometría, útil para demos de world models y entornos simulados. El checkpoint raymem está diseñado precisamente para este escenario sin necesidad de estimar profundidad.
- Investigación en consistencia de vídeo a largo plazo: los cuatro checkpoints (raymem, nomem, framelib, depthmem) permiten reproducir experimentos comparativos sobre el efecto de distintas estrategias de memoria en la coherencia visual.
- Prototipado de entornos virtuales navegables: la memoria indexada por rayos facilita la generación de trayectorias de cámara que regresan a puntos previos, adecuada para previsualización de escenas 3D.
- Evaluación de baselines de memoria: el repositorio sirve como referencia para comparar memoria 2D, 3D con profundidad y memoria sin profundidad en tareas de generación de vídeo.
- Docencia y divulgación sobre world models: los demos incluidos (por ejemplo, feudal_japan_return_20s) permiten ilustrar el problema de la deriva de consistencia y cómo lo resuelve la memoria de parches.
- Reproducción de resultados del paper arXiv:2612.13043: el repositorio incluye scripts de descarga de pesos e inferencia que facilitan la replicación de los experimentos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 23,8 GB e incluye cuatro checkpoints en float32; cada checkpoint individual requiere descarga e inferencia por separado, por lo que la VRAM necesaria depende del checkpoint cargado y del modelo base Wan2.1-T2V-1.3B.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (1.300 millones de parámetros) y el formato float32, se requiere una GPU con memoria suficiente para el checkpoint y el modelo base; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. No se indica compatibilidad con GPUs de consumo ni cuantizaciones alternativas.
- Opciones de despliegue: el repositorio proporciona scripts propios (`infer.py`, `scripts/download_weights.py`) y requiere el checkpoint oficial de Wan2.1-T2V-1.3B; para el método depthmem, además, DA3-LARGE. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria de largo plazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RayMem (raymem) | 1.300 M (base) + módulos de memoria | No disponible | Sí, indexada por rayos sin profundidad | Apache 2.0 | Hugging Face y GitHub |
| RayMem (depthmem) | 1.300 M (base) + módulos de memoria | No disponible | Sí, direccionada por profundidad (DA3) | Apache 2.0 | Hugging Face y GitHub |
| RayMem (framelib) | 1.300 M (base) | No disponible | Sí, librería de fotogramas 2D | Apache 2.0 | Hugging Face y GitHub |
| RayMem (nomem) | 1.300 M (base) | No disponible | No, solo ventana KV reciente | Apache 2.0 | Hugging Face y GitHub |
| Wan2.1-T2V-1.3B | 1.300 M | No disponible | No | Licencia Wan2.1 | Hugging Face (Wan-AI) |

La comparativa se limita a los checkpoints del propio repositorio y al modelo base, ya que no se dispone de datos de rendimiento de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no es posible evaluar cuantitativamente la calidad de la generación ni la ganancia de consistencia frente a los baselines.
- El modelo se centra en generación de vídeo; no se documentan capacidades de texto, código, matemáticas ni tool calling.
- No se especifican los idiomas soportados ni el comportamiento multilingüe.
- Riesgo de alucinación visual: como modelo de difusión, puede generar contenido incoherente o no fiel al prompt, especialmente en secuencias largas.
- Los pesos se distribuyen en float32, lo que incrementa los requisitos de almacenamiento y memoria frente a formatos cuantizados.
- La licencia Apache 2.0 aplica al repositorio, pero los componentes del modelo base siguen la licencia original de Wan2.1, que puede imponer restricciones adicionales para uso comercial.
- El método depthmem requiere el checkpoint adicional DA3-LARGE, lo que añade dependencias y complejidad al despliegue.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- El repositorio no registra descargas ni likes, lo que sugiere una adopción limitada y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Shadow-Weave/RayMem
- Paper: https://arxiv.org/abs/2612.13043
- Project page: https://shadow-weave.github.io/RayMem/
- Código: https://github.com/Shadow-Weave/RayMem
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
