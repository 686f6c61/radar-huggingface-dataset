# OpenTARS/Gargantua-Code-Gen2

## Resumen

Gargantua-Code-Gen2 es un ajuste fino (LoRA) del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por OpenTARS (MastLLM, empresa brasileña de ingeniería e inteligencia artificial). El modelo está especializado en tareas de escritura, lectura, corrección y explicación de código, integrado con el prompt y las 19 herramientas de la aplicación openTARS. Se distribuye cuantizado en formato GGUF con Q4_K_M (4.7 GB) y está pensado para ejecutarse localmente mediante Ollama.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-7B-Instruct, con 7.615.616.512 parámetros totales. Es un modelo exclusivamente de texto, sin capacidades de visión, y su entrenamiento se ha orientado al uso de herramientas (tool-use) dentro del ecosistema de la aplicación openTARS.

Su relevancia radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para asistentes de código locales, con un rendimiento medido de 51/60 (85%) en tareas de código simples de la propia aplicación, con un tiempo medio de 7,7 segundos por tarea en una RTX 3050. No obstante, el propio autor advierte que dichas tareas son simples y que la puntuación no constituye un benchmark general de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4.7 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4.7 GB); safetensors referenciados en los metadatos del modelo base |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.615.616.512 parámetros. Sobre esta base se aplicó un ajuste fino mediante LoRA orientado a las tareas y al prompt de la aplicación openTARS, incluyendo el uso de sus 19 herramientas (tool-use). El resultado se cuantizó a Q4_K_M para su distribución en formato GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el ajuste. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card únicamente indica que el ajuste se realizó para que el modelo escriba, lea, corrija y explique código usando el prompt y las herramientas de la aplicación.

## Capacidades

- Generación de código: escritura de funciones y scripts.
- Corrección de código (fixing) y explicación de código existente.
- Uso de shell y comandos a través de las herramientas de la aplicación.
- Soporte de tool calling / function calling integrado con las 19 herramientas de openTARS.
- Conversación multi-turno (etiqueta conversational en los metadatos).
- Modelo exclusivamente de texto: sin capacidades de visión.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Asistente de código local en el editor: el modelo puede escribir funciones y scripts directamente desde el prompt de la aplicación, ejecutándose en local mediante Ollama sin depender de servicios en la nube.
- Corrección automática de errores: dado un fragmento de código defectuoso, el modelo lo lee, identifica el fallo y propone una versión corregida, aprovechando su ajuste específico en tareas de fixing.
- Explicación de código heredado: el modelo puede leer y explicar fragmentos de código para facilitar su mantenimiento, una de las tareas cubiertas en su evaluación.
- Automatización de tareas de shell: gracias a sus 19 herramientas, puede invocar comandos de shell dentro de flujos controlados de la aplicación openTARS.
- Generación de scripts de automatización: útil para crear scripts sencillos de administración o procesamiento por lotes en entornos de desarrollo.
- Despliegue en hardware de consumo: al ocupar 4.7 GB en Q4_K_M y ejecutarse en una RTX 3050 con 7,7 s por tarea, es adecuado para estaciones de trabajo modestas y prototipado rápido.
- Integración en pipelines de CI/CD para tareas de revisión de código simples, siempre que se validen las salidas antes de aplicarlas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Tareas de código openTARS | 51/60 (85%) | 04/11/2026, openTARS 5.2, 60 tareas, una ejecución |
| Tiempo medio por tarea | 7,7 s | RTX 3050 |

El autor señala que las tareas son simples y que la puntuación no constituye un benchmark general de programación. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.7 GB en cuantización Q4_K_M, más overhead del runtime.
- GPU recomendadas: RTX 3050 (medido por el autor); cualquier GPU consumer con al menos 6 GB de VRAM debería poder ejecutarlo.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más de VRAM.
- Opciones de despliegue: Ollama (`ollama run ProjectOpenTARS/Gargantua-Code-Gen2:code`), llama.cpp y otros runtimes compatibles con GGUF. Los metadatos indican compatibilidad con endpoints.
- Latencia y throughput: 7,7 s de media por tarea en una RTX 3050 según la medición del autor; no se dispone de datos de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gargantua-Code-Gen2 | 7.615.616.512 | no disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste LoRA para openTARS; 85% en tareas propias |
| Qwen2.5-Coder-7B-Instruct | 7.615.616.512 | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base; benchmarks estándar no disponibles en esta ficha |
| Alternativas de código de 7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la información proporcionada |

## Limitaciones y advertencias

- El rendimiento medido (85%) corresponde a tareas simples de la aplicación openTARS y no debe interpretarse como un benchmark general de programación.
- Riesgo de alucinación inherente a los modelos de lenguaje; las salidas de código y comandos de shell deben validarse antes de ejecutarse.
- Modelo exclusivamente de texto: no procesa imágenes ni otro tipo de entradas multimodales.
- Idiomas soportados no documentados; el ajuste está orientado al prompt de la aplicación, lo que puede reducir su generalidad fuera de ese contexto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-Coder-7B-Instruct.
- No se dispone de información sobre sesgos conocidos ni sobre la longitud de contexto efectiva.
- El modelo está diseñado para integrarse con las 19 herramientas de openTARS; su uso fuera de ese ecosistema puede degradar el rendimiento en tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTARS/Gargantua-Code-Gen2
- Repositorio del proyecto: https://github.com/MastLLM/OpenTARS
- Perfil del autor en Hugging Face: https://huggingface.co/Mast-LLM
- Sitio web de MastLLM: https://mastllm.com
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
