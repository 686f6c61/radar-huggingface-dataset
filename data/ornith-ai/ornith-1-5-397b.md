# ornith-ai/Ornith-1.5-397B

## Resumen

Ornith-1.5-397B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Ornith AI (DeepReinforce), presentado como el miembro insignia de la familia Ornith-1.5. Se construye sobre Ornith-1.0, que a su vez parte de arquitecturas Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento adicionales. El modelo está orientado de forma explícita a tareas de codificación agéntica: resolución de problemas en terminal, parcheo de repositorios reales y flujos de trabajo con herramientas.

La innovación central de la familia es un bucle de auto-mejora de extremo a extremo: en lugar de depender de un conjunto fijo de tareas curadas por humanos y arneses diseñados manualmente, Ornith-1.5 genera continuamente nuevas tareas de entrenamiento, descubre estrategias eficaces para resolverlas y mejora la política mediante aprendizaje por refuerzo, optimizando de forma conjunta la generación de tareas, la construcción del andamiaje (scaffold) y los rollouts de solución.

El modelo declara un total de 403.397.928.944 parámetros en sus pesos safetensors (etiquetado comercialmente como 397B), se distribuye bajo licencia MIT y su repositorio ocupa 1,6 TB. Según la model card, alcanza 86,1 en Terminal-Bench 2.1 y 56,0 en DeepSWE, situándose a la par de Claude Opus 4.8 y por delante de GLM-5.2 y DeepSeek-V4-Flash-0731 entre los modelos abiertos de escala comparable. Es relevante ahora porque combina un rendimiento de frontera en tareas agénticas con una licencia permisiva y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en `qwen3_5_moe` (transformers), derivada de Qwen3.5 y Gemma4 con preentrenamiento continuado |
| Parametros totales | 403.397.928.944 (etiquetado como 397B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; la coleccion oficial incluye variantes FP8 y NVFP4 (p. ej. Ornith-1.5-397B-FP8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers); existen variantes FP8 y NVFP4 en la coleccion del autor |

## Arquitectura y entrenamiento

Ornith-1.5-397B es un transformer de mezcla de expertos identificado en Hugging Face con la arquitectura `qwen3_5_moe`. La familia parte de modelos base Qwen3.5 y Gemma4 sobre los que se aplica preentrenamiento continuado, mid-training y post-entrenamiento. El número de parámetros activos por token, el volumen total de tokens de entrenamiento y la composición exacta del dataset no se detallan en la información disponible.

La contribución técnica diferencial es el bucle de auto-mejora: el sistema genera de forma continua nuevas tareas de entrenamiento, construye arneses (scaffolds) para abordarlas y optimiza conjuntamente la generación de tareas, la construcción del andamiaje y los rollouts de solución mediante aprendizaje por refuerzo. Esto sustituye el esquema clásico de tareas fijas curadas manualmente por un proceso que descubre estrategias de resolución y las incorpora a la política. El modelo también admite entrada de imagen y texto (`image-text-to-text`), según las etiquetas del repositorio.

## Capacidades

- Generación de texto y conversación multi-turno con pipeline `text-generation` y `conversational`.
- Codificación agéntica: resolución de tareas en terminal (Terminal-Bench 2.1), parcheo de repositorios (SWE-bench Verified, SWE-bench Pro) y generalización multilingüe de código (SWE-bench Multilingual).
- Razonamiento multi-paso y ejecución de planes con herramientas en entornos reales (el benchmark Terminal-Bench se evalúa con Claude Code como arnés).
- Entrada multimodal imagen-texto según las etiquetas del repositorio (`image-text-to-text`).
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como servicio.
- Capacidades multilingües: el modelo se evalúa en SWE-bench Multilingual, aunque la lista oficial de idiomas no está disponible.
- No se documentan en la información disponible modos de pensamiento explícitos, soporte de audio ni detalles del formato de tool calling.

## Casos de uso

- Automatización de tareas de terminal y DevOps: el modelo obtiene 80,8 en Terminal-Bench 2.1, por lo que puede ejecutar secuencias de comandos, diagnosticar fallos de entorno y aplicar correcciones en shells reales dentro de un arnés agéntico.
- Resolución automática de incidencias en repositorios: con 86,0 en SWE-bench Verified, es adecuado para pipelines que reciben un issue, localizan el código relevante y generan un parche verificable, integrándose en revisiones asistidas o CI.
- Refactorización y migración de bases de código multilingües: su evaluación en SWE-bench Multilingual indica capacidad para trabajar sobre repositorios con varios lenguajes en una misma organización.
- Agentes de codificación autónomos: el diseño de auto-mejora sobre tareas y arneses generados lo hace apto para bucles de planificación-ejecución-verificación con múltiples pasos y uso de herramientas.
- Asistente de revisión de código en producción: puede analizar diffs, señalar regresiones y proponer cambios, desplegado tras un endpoint compatible con la API de transformers.
- Extracción de información a partir de capturas o diagramas: la etiqueta `image-text-to-text` permite procesar documentación técnica visualizada junto con texto para generar código o explicaciones.
- Despliegue en infraestructura propia: la licencia MIT y los pesos safetensors permiten servir el modelo en clústeres privados, incluyendo variantes FP8 y NVFP4 de la colección oficial para reducir requisitos de memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card (los valores de la fila Terminal-Bench 2.1 sin sufijo corresponden a la evaluación con Claude Code; la model card cita además 86,1 en Terminal-Bench 2.1 y 56,0 en DeepSWE en el texto descriptivo):

| Benchmark | Ornith-1.5-397B | DeepSeek-V4-Flash-0731 (284B) | GLM-5.2 (753B) | Claude Opus 4.8 | Kimi K3 (2,8T) | Ornith-1.0-397B |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Claude Code) | 80,8 | 78,5 | 81,0 | 78,9 | no disponible | 78,2 |
| SWE-bench Verified | 86,0 | 81,6 | 83,0 | 85,8 | 86,2 | 82,4 |
| SWE-bench Pro | 65,1 | 64,4 | 62,1 | 68,0 | no disponible | 62,2 |
| SWE-bench Multilingual | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSWE | 56,0 (según texto de la model card) | no disponible | no disponible | 59,0 (según texto) | no disponible | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de conocimiento general.

## Requisitos de hardware

- Pesos completos en safetensors: el repositorio ocupa 1,6 TB, por lo que la inferencia en precisión original requiere varios aceleradores de alta memoria (por ejemplo, un nodo con 8×H100 80 GB o 8×H200) o paralelismo tensorial entre GPUs.
- Variante FP8 (Ornith-1.5-397B-FP8): reduce aproximadamente a la mitad el espacio de pesos frente a BF16/FP16, lo que permite desplegarlo en nodos de 4-8 GPUs de 80 GB según el esquema de paralelismo y la caché KV.
- Variante NVFP4 (disponible en la familia para otros tamaños, p. ej. 9B): cuantización de 4 bits orientada a GPUs Blackwell; no se confirma su disponibilidad para el 397B en la información proporcionada.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional, incluso con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles y, previsiblemente, servidores de inferencia de alto rendimiento como vLLM o TGI; la compatibilidad con llama.cpp/Ollama no está confirmada para este tamaño.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-397B | 403,4B (MoE) | no disponible | 80,8 | 86,0 | MIT | Pesos abiertos en Hugging Face |
| DeepSeek-V4-Flash-0731 | 284B | no disponible | 78,5 | 81,6 | no disponible | Pesos abiertos |
| GLM-5.2 | 753B | no disponible | 81,0 | 83,0 | no disponible | Pesos abiertos |
| Claude Opus 4.8 | no disponible | no disponible | 78,9 | 85,8 | Propietaria | Solo API |
| Kimi K3 | 2,8T | no disponible | no disponible | 86,2 | no disponible | Pesos abiertos |

Ornith-1.5-397B ofrece el mejor equilibrio entre tamaño y rendimiento agéntico de la comparativa: supera a DeepSeek-V4-Flash-0731 con un 42 % más de parámetros totales y a GLM-5.2 con casi la mitad de parámetros, y se sitúa en el rango de Claude Opus 4.8 y Kimi K3 en SWE-bench Verified, con una licencia MIT más permisiva que la de varios competidores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5 y Gemma4, puede heredar sesgos de sus corpus de preentrenamiento.
- Riesgo de alucinación: no cuantificado; en tareas de código el riesgo se mitiga con verificación mediante tests, pero no se han publicado tasas de error.
- Idiomas: la lista oficial de idiomas soportados no está disponible; el rendimiento fuera de inglés y de los lenguajes de programación evaluados es incierto.
- Contexto: la longitud de ventana no se especifica, lo que impide planificar con precisión tareas sobre repositorios grandes.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar el archivo LICENSE del repositorio y las obligaciones de atribución de los modelos base (Qwen3.5 y Gemma4) sobre los que se construyó la familia.
- Requisitos de infraestructura: 1,6 TB de pesos y cientos de miles de millones de parámetros implican costes de despliegue elevados; las variantes cuantizadas son la vía práctica para producción.
- Parámetros activos y detalles del entrenamiento (tokens, composición del dataset, uso de RLHF/DPO) no están publicados, lo que limita la reproducibilidad.
- Los resultados de benchmarks provienen del propio autor y no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ornith-ai/Ornith-1.5-397B
- Colección Ornith-1.5: https://huggingface.co/collections/ornith-ai/ornith-15
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Blog de Ornith-1.0: https://ornith.ai/ornith_1_0.html
- Sitio de Ornith AI: https://ornith.ai/
- Guía de Ornith AI: https://ornith.online/
- Artículo sobre Ornith-1.0 (IT-Connect): https://www.it-connect.fr/ornith-1-0-ia-open-source-qui-depasse-claude-opus-4-7/
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-397B/blob/main/LICENSE
