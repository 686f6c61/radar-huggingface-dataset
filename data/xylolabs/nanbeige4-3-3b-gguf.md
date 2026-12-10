# Xylolabs/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la cuantización en formato GGUF del modelo Nanbeige4.3-3B, un modelo compacto de tipo agéntico desarrollado por Nanbeige y empaquetado por Xylolabs para su uso con llama.cpp. El modelo base emplea una arquitectura Looped Transformer con aproximadamente 3.000 millones de parámetros no de embedding (4.169.800.704 parámetros totales según los pesos en safetensors) y está diseñado para cubrir tareas de programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento.

La relevancia de esta ficha radica en que el modelo base declara superar a todas las líneas base de hasta 4.000 millones de parámetros en 41 benchmarks, además de liderar de forma agregada frente a modelos de 9.000 y 15.000 millones de parámetros en tareas agénticas de horizonte largo. Para lograr ese rendimiento a escala 3B, el autor introduce On-Policy Distillation (OPD) desde el modelo mayor Nanbeige4.3-33B, aplicada entre la fase de SFT y el RL.

Esta publicación concreta de Xylolabs ofrece dos cuantizaciones (Q8_0 y Q6_K) generadas con técnicas de GPTQ con Hessiano completo y Block-OBS, orientadas a despliegue local con llama.cpp. Es importante señalar que las comprobaciones de precisión y de release figuran como pendientes en la model card en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucle), 22 capas de transformer |
| Parámetros totales | 4.169.800.704 (según safetensors); aproximadamente 3B no de embedding |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y utiliza una arquitectura Looped Transformer, en la que el paso por las 22 capas de transformer se ejecuta en dos pasadas según la model card del cuantizador. Cuenta con aproximadamente 3.000 millones de parámetros no de embedding y 4.169.800.704 parámetros totales. El entrenamiento combina SFT, On-Policy Distillation (OPD) desde Nanbeige4.3-33B y RL posterior; la OPD alinea a nivel de token denso y pondera recompensas a nivel de respuesta, centrando la curación de datos en turnos críticos y propensos a error donde el profesor destaca y el estudiante aún falla.

La innovación técnica destacable es precisamente esa destilación entre escalas (de 33B a 3B) insertada entre SFT y RL, que según el autor cierra la brecha de capacidad antes del refinamiento por RL. El modelo soporta además un modo Non-Thinking (desactivando el razonamiento mediante `enable_thinking=False`) para interacción de baja latencia. La cuantización de Xylolabs emplea GPTQ con Hessiano completo y Block-OBS intra-bloque; en Q6_K los tipos de tensor son Q5_K/Q6_K en atención, Q6_K en MLP, embedding y LM head, y F32 en las normas. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento general.
- Programación y tareas de código, incluyendo resolución de problemas de horizonte largo (DeepSWE, Terminal-Bench 4.1 según la model card).
- Uso de herramientas (tool use) y comportamiento agéntico multi-paso.
- Trabajo de oficina profesional (OfficeQA-Pro v2) e investigación profunda (deep research).
- Generalización entre distintos arneses agénticos (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Modo Non-Thinking para respuestas rápidas de baja latencia.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio o modalidades adicionales: no disponible.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en un servidor llama.cpp (`llama-server`) para autocompletar y razonar sobre código en el puesto de trabajo, aprovechando su rendimiento declarado en benchmarks de coding y su tamaño reducido para ejecución en hardware de consumo.
- Agente de terminal automatizado: con soporte de tool use y buen desempeño declarado en Terminal-Bench 4.1, puede orquestar comandos y flujos de shell en pipelines de automatización de tareas de sistema.
- Automatización de trabajo de oficina: tareas de oficina profesional evaluadas en OfficeQA-Pro v2, como extracción y síntesis de documentos, resúmenes y respuestas sobre información estructurada.
- Investigación profunda asistida: flujos de búsqueda y síntesis multi-paso donde el modelo encadena consultas y consolida resultados, apoyándose en su modo de razonamiento.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en GGUF (Q6_K de 3,42 GB y Q8_0 de 4,43 GB), encaja en estaciones de trabajo sin GPU de datacenter, permitiendo inferencia local con privacidad de datos.
- Integración en arneses agénticos existentes: su generalización entre CodeBuddy Code, DeepSeek Harness y Claude Code permite conectarlo como backend en herramientas de agente ya desplegadas.
- Prototipado rápido de chatbots: el modo Non-Thinking ofrece respuestas de baja latencia adecuadas para demos y aplicaciones conversacionales interactivas.

## Benchmarks y rendimiento

La model card del cuantizador indica que las comprobaciones de precisión (WikiText-2 KL, Chat KL, Held-out KL, Mean KL) están pendientes para Q8_0 y Q6_K. La model card del modelo base menciona superioridad frente a líneas base de hasta 4B en 41 benchmarks y liderazgo agregado frente a modelos de 9B y 15B, pero no se incluyen cifras numéricas concretas en la información disponible.

| Benchmark | Resultado |
|---|---|
| WikiText-2 KL (Q8_0 / Q6_K) | pendiente |
| Chat KL (Q8_0 / Q6_K) | pendiente |
| Held-out KL (Q8_0 / Q6_K) | pendiente |
| Mean KL (Q8_0 / Q6_K) | pendiente |
| Resto de benchmarks (MMLU, HumanEval, GSM8K, etc.) | no disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB para Q8_0 (4.434.025.664 bytes) y aproximadamente 3,5 GB para Q6_K (3.424.529.600 bytes), más overhead de contexto y caché KV.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cualquier GPU con al menos 6-8 GB de VRAM es suficiente para Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090 y superiores; también en GPUs de 8 GB para Q6_K.
- Opciones de despliegue: llama.cpp (build `1579b025` recomendado por el autor), con `llama-server` para servir una API compatible con endpoints; también es plausible su uso vía Ollama u otros frontends compatibles con GGUF, aunque no se confirma en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | 4,17B totales (~3B no embedding) | no disponible | Apache 2.0 | GGUF | Cuantizado por Xylolabs, Q8_0 y Q6_K |
| Nanbeige4.3-3B (base) | 4,17B totales | no disponible | Apache 2.0 | safetensors | Modelo original de Nanbeige |
| Nanbeige4.3-33B | no disponible | no disponible | no disponible | no disponible | Modelo profesor usado en OPD |
| Nanbeige4.2-3B | no disponible | no disponible | no disponible | no disponible | Predecesor del modelo base |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las comprobaciones de release y de precisión de las cuantizaciones figuran como pendientes; no hay garantía verificada de fidelidad respecto al modelo original.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en tareas de razonamiento profundo y datos factuales.
- Idiomas soportados no documentados; el rendimiento fuera del inglés o chino podría degradarse.
- Longitud de contexto no disponible, lo que limita la planificación de aplicaciones con ventanas largas.
- Aunque la licencia es Apache 2.0, conviene revisar los ficheros LICENSE y NOTICE del repositorio para condiciones adicionales.
- Al ser una cuantización GGUF, la calidad puede diferir del modelo en precisión completa; usar Q8_0 si la fidelidad es crítica.
- El repositorio registra 0 descargas y 0 likes, lo que sugiere escasa validación comunitaria.
- Requiere una build concreta de llama.cpp (`1579b025`), lo que puede complicar la integración en entornos con versiones fijas.

## Enlaces

- Repositorio Hugging Face (cuantización): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
