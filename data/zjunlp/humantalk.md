# zjunlp/HumanTalk

## Resumen

HumanTalk es un modelo de lenguaje de 12B parámetros desarrollado por el grupo zjunlp (Universidad de Zhejiang) cuyo propósito es reescribir texto en chino generado por IA —o traducciones automáticas rígidas— para convertirlo en chino natural, claro y legible, preservando el significado original, las cifras, la terminología técnica, los bloques de código y la estructura Markdown. Se trata de un ajuste fino (LoRA más DPO) sobre google/gemma-4-12B-it, con 11.959.730.176 parámetros reales según los pesos safetensors.

El modelo aborda un problema concreto y muy extendido en flujos de trabajo profesionales: el "tono IA" del chino (frases largas apiladas, compresión excesiva en documentación técnica, falta de conectores). HumanTalk se distribuye con pesos abiertos, dataset de entrenamiento público y licencia Apache 2.0, y está pensado para ejecutarse íntegramente en local, sin enviar los borradores a servicios en línea.

Su relevancia actual radica en la combinación de tres factores: licencia permisiva para uso comercial, disponibilidad de cuantizaciones GGUF que permiten ejecutarlo en un MacBook de 16 GB de memoria, y compatibilidad con transformers, vLLM, llama.cpp y Ollama, además de su integración como Skill en Claude Code y Codex.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_unified), ajuste fino LoRA + DPO sobre google/gemma-4-12B-it |
| Parametros totales | 11.959.730.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 23,4 GB), GGUF (12,7 GB Q8_0; 9,8 GB Q6_K; 7,4 GB Q4_K_M) |

## Arquitectura y entrenamiento

HumanTalk parte del modelo instructivo google/gemma-4-12B-it y se entrena mediante un ajuste fino LoRA seguido de una fase de optimización por preferencias (DPO). El pipeline declarado es image-text-to-text y text-generation, sobre una arquitectura transformer etiquetada como gemma4_unified. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el repositorio de datos asociado es WangHX2026/HumanTalk-data.

La innovación principal no es arquitectónica sino de objetivo y restricciones de entrenamiento: el modelo aprende a reescribir respetando estrictamente el contenido factual (cifras, nombres, términos técnicos, código y estructura Markdown), priorizando la fidelidad sobre la fluidez ("primero preservar, luego mejorar la legibilidad"). El conjunto de evaluación incluye 100 borradores no vistos en entrenamiento, repartidos en cinco escenarios: artículos académicos (25), documentación técnica (25), material didáctico (15), copy de producto (15) y blogs académicos (20).

## Capacidades

- Reescritura y pulido de texto en chino: convierte traducciones literales, frases largas y documentación técnica comprimida en chino natural y legible.
- Preservación de contenido: mantiene el significado, las cifras, la terminología especializada, los bloques de código y la estructura Markdown del original.
- Generación de texto conversacional y de tipo instructivo heredada del modelo base Gemma 4 12B-it.
- Procesamiento de entradas multimodales (pipeline image-text-to-text), aunque el uso documentado se centra en texto.
- Integración como Skill en agentes (Claude Code, Codex), invocable mediante lenguaje natural.
- Servicio compatible con la API de OpenAI para despliegue como backend.
- Soporte de tool calling y razonamiento multi-paso: no documentado en la información disponible.

## Casos de uso

- Pulido de artículos académicos: el modelo reescribe borradores de papers manteniendo citas, cifras y terminología, mejorando la organización de la información y reduciendo la carga de lectura; es uno de los cinco escenarios de evaluación del propio modelo.
- Documentación técnica: convierte notas comprimidas o traducciones rígidas en documentación clara con conectores y estructura lógica, preservando bloques de código y Markdown.
- Traducción y localización al chino: post-edición de traducciones automáticas para eliminar calcos y rigidez sintáctica antes de la entrega al cliente.
- Material didáctico y editorial: adaptación de textos de manuales traducidos a un registro natural para estudiantes.
- Copy de producto y marketing: reescritura de textos generados por IA para que suenen humanos en campañas y fichas de producto.
- Integración en flujos de agentes: instalado como Skill en Claude Code o Codex, el agente invoca HumanTalk para pulir el texto antes de entregarlo y verifica los hechos contra el original.
- Procesamiento por lotes en local: mediante la CLI (`humantalk polish draft.md -o polished.md`) o la API compatible con OpenAI, para equipos que no pueden enviar manuscritos a servicios en la nube por confidencialidad.

## Benchmarks y rendimiento

La model card reporta una evaluación de legibilidad sobre 100 borradores no vistos, con juicio ciego a cargo de Claude Sonnet 5.5, que puntúa en tres dimensiones (carga de lectura, organización de la información y coherencia gramatical) con puntuaciones de −2 a +2 cada una. HumanTalk, con un prompt breve, supera en legibilidad a Claude Opus 5.5, GPT-6.1 Sol y DeepSeek Flash con el mismo prompt; frente al prompt nature-polishing de Yuan1z0825/nature-skills, sigue por delante de Claude Opus 5.5 y DeepSeek Flash y ligeramente por encima de GPT-6.1 Sol.

Los valores numéricos concretos por dimensión no se detallan en la información disponible; las cifras completas, intervalos de confianza, resultados por escenario y registros de evaluación están en el directorio `eval/` del repositorio de GitHub. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria estimada para inferencia: bf16 requiere al menos 28 GB de VRAM libre; Q8_0 tiene un pico medido de 14,3 GB y recomienda 24 GB o más; Q6_K tiene un pico de 11,4 GB y recomienda 16 GB o más; Q4_K_M pesa 7,4 GB con un pico medido de 14,2 GB y recomienda 16 GB o más.
- GPU recomendadas: no se especifican modelos concretos; para bf16 se necesita una GPU con 28 GB o más de VRAM (por ejemplo, A100 40 GB, H100 o RTX 4090 con 24 GB no alcanzaría para bf16).
- Consumer GPU: las cuantizaciones GGUF Q6_K y Q4_K_M caben en equipos con 16 GB de memoria; el modelo se ha probado en un MacBook de 16 GB.
- Opciones de despliegue: transformers, vLLM (bf16), llama.cpp y Ollama (GGUF); servicio compatible con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada; el repositorio remite a una sección de medición de velocidad en `docs/USAGE.md`.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni licencia de los modelos de referencia citados en la evaluación (Claude Opus 5.5, GPT-6.1 Sol, DeepSeek Flash), por lo que la comparación se limita a lo reportado en la model card:

| Modelo | Tipo | Licencia | Resultado en legibilidad (según model card) |
|---|---|---|---|
| HumanTalk (12B) | Abierto, local | Apache 2.0 | Por delante de los tres con prompt idéntico |
| Claude Opus 5.5 | Propietario | no disponible | Por detrás de HumanTalk |
| GPT-6.1 Sol | Propietario | no disponible | Por detrás de HumanTalk; ligeramente por detrás con prompt nature-polishing |
| DeepSeek Flash | no disponible | no disponible | Por detrás de HumanTalk |

Comparativa de parámetros, contexto y disponibilidad con alternativas abiertas de tamaño similar: no disponible.

## Limitaciones y advertencias

- Especializado exclusivamente en chino (zh); no está pensado para otros idiomas.
- Diseñado para reescritura/pulido, no como modelo generalista de razonamiento o código; sus capacidades fuera de esa tarea dependen del modelo base y no están documentadas.
- Riesgo de alucinación y de alteración de contenido: aunque el entrenamiento prioriza la preservación de cifras y términos, conviene verificar el resultado contra el original en contextos críticos (el propio flujo de Skill en agentes incluye esa verificación).
- La evaluación de calidad se basa en juicio automático de un modelo (Claude Sonnet 5.5) sobre 100 muestras; puede no reflejar el rendimiento en dominios muy distintos.
- La cuantización Q4_K_M puede ser ocasionalmente menos precisa que Q8_0.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 4 12B-it puede estar sujeto a sus propios términos, que deben revisarse.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario aún incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjunlp/HumanTalk
- Modelo (espejo del autor): https://huggingface.co/WangHX2026/HumanTalk
- Dataset de entrenamiento: https://huggingface.co/datasets/WangHX2026/HumanTalk-data
- Repositorio GitHub: https://github.com/zjunlp/HumanTalk
- Guía de uso: https://github.com/zjunlp/HumanTalk/blob/main/docs/USAGE.md
- Evaluación: https://github.com/zjunlp/HumanTalk/blob/main/eval/README.md
- Salidas de evaluación: https://github.com/zjunlp/HumanTalk/blob/main/eval/outputs.jsonl
- Prompt nature-polishing de referencia: https://github.com/Yuan1z0825/nature-skills
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
