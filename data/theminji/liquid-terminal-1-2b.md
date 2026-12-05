# theminji/Liquid-Terminal-1.2B

## Resumen

Liquid-Terminal-1.2B es un ajuste fino (fine-tuning) del modelo base unsloth/LFM2.5-1.2B-Instruct, desarrollado por el usuario theminji. Su propósito es especializado y concreto: generar comandos de terminal a partir de una descripción en lenguaje natural proporcionada por el usuario. El modelo se distribuye exclusivamente en formato GGUF, pensado para su ejecución mediante llama.cpp y compatible con herramientas derivadas como Ollama o llama-cli.

El modelo parte de la familia LFM2.5 de Liquid AI, una arquitectura compacta de aproximadamente 1.170 millones de parámetros. El ajuste se ha realizado sobre el dataset Eng-Elias/multios-terminal-commands, orientado a comandos de terminal de múltiples sistemas operativos. El resultado es un modelo pequeño, ligero y enfocado a una única tarea, lo que lo hace adecuado para despliegues locales en hardware modesto.

La relevancia de este modelo radica en su especialización: en lugar de competir como modelo generalista, ofrece una solución ligera para asistentes de terminal, automatización de scripts y herramientas de línea de comandos. Su tamaño reducido permite ejecución en CPU y en GPUs de consumo, con una huella de memoria muy contenida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2.5 de Liquid AI), detalles no disponibles |
| Parámetros totales | 1.170.340.608 (aproximadamente 1,17 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q4_K_M, Q8_0 (archivos GGUF publicados) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors para el recuento de parámetros) |

## Arquitectura y entrenamiento

El modelo se basa en LFM2.5-1.2B-Instruct de Liquid AI, una arquitectura transformer compacta de aproximadamente 1,17 mil millones de parámetros. No se dispone de información detallada sobre la composición exacta de la arquitectura (número de capas, dimensiones ocultas, mecanismo de atención) ni sobre la longitud de contexto nativa en la información proporcionada.

El ajuste fino se ha realizado sobre el dataset Eng-Elias/multios-terminal-commands, compuesto por pares de descripción de tarea y comando de terminal. La model card indica que el modelo espera que el sistema operativo se especifique en el system prompt mediante las etiquetas [LINUX], [WINDOWS] o [MAC] cuando no sea Linux. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste. Tampoco se documentan innovaciones técnicas específicas del fine-tuning.

## Capacidades

- Generación de comandos de terminal a partir de descripciones en lenguaje natural.
- Soporte de múltiples sistemas operativos mediante etiquetas en el system prompt: [LINUX], [WINDOWS] y [MAC].
- Ejecución mediante llama.cpp con soporte de plantillas Jinja (flag `--jinja`).
- Compatibilidad con endpoints y herramientas que consumen formato GGUF.
- Generación de texto conversacional heredada del modelo base Instruct.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de terminal para desarrolladores: el usuario describe una tarea en inglés y el modelo devuelve el comando adecuado para su sistema operativo, indicando [WINDOWS] o [MAC] en el system prompt cuando corresponda.
- Automatización de scripts de administración de sistemas: generación de comandos para tareas repetitivas como gestión de archivos, permisos o procesos, integrándose en flujos de trabajo de operaciones.
- Herramienta de aprendizaje para principiantes: traducción de descripciones en lenguaje natural a comandos de terminal, útil en entornos educativos o de documentación interactiva.
- Integración en editores o IDE: plugin local que sugiere comandos de shell a partir de la intención del usuario, aprovechando el tamaño reducido del modelo para ejecución en la misma máquina.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 1,2B en GGUF, puede ejecutarse en CPU o en GPUs de consumo, lo que permite asistentes de terminal offline.
- Generación de comandos multiplataforma: soporte de etiquetas de sistema operativo para producir comandos equivalentes en Linux, Windows y macOS desde una misma descripción.
- Prototipado de agentes de shell: base ligera para experimentar con pipelines que traduzcan intenciones a comandos antes de incorporar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en F16, en torno a 1,2 GB en Q8_0 y cerca de 0,8 GB en Q4_K_M (estimaciones según el número de parámetros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para F16; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales, e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli con `--jinja`), Ollama y cualquier runtime compatible con GGUF. No se documenta soporte nativo de vLLM o TGI para este ajuste.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Liquid-Terminal-1.2B | ~1,17B | no disponible | Comandos de terminal | no disponible | GGUF |
| unsloth/LFM2.5-1.2B-Instruct (base) | ~1,17B | no disponible | Instrucciones generales | no disponible | safetensors, GGUF |
| Modelos de comandos de terminal de mayor tamaño | no disponible | no disponible | Comandos de terminal | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos específicos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y orientado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un ajuste fino especializado en comandos de terminal; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación en comandos: puede generar comandos sintácticamente plausibles pero incorrectos o peligrosos; se recomienda validación antes de su ejecución en producción.
- La licencia no está disponible, por lo que se desconoce si se permite uso comercial; es necesario contactar con el autor o consultar el modelo base antes de un despliegue comercial.
- No se documenta la longitud de contexto, lo que limita la planificación de conversaciones largas o descripciones extensas.
- El modelo requiere indicar el sistema operativo en el system prompt cuando no sea Linux; de lo contrario, puede asumir Linux por defecto.
- No se documentan sesgos específicos, pero al derivar de un modelo Instruct general puede heredar sesgos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/theminji/Liquid-Terminal-1.2B
- Modelo base: https://huggingface.co/unsloth/LFM2.5-1.2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Eng-Elias/multios-terminal-commands
