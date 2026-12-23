# PrimeIntellect/INTELLECT-4-BF16

## Resumen

INTELLECT-4 es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Prime Intellect, con 284.000 millones de parámetros totales y 13.000 millones activos. Se trata de un ajuste fino (post-training) del modelo base DeepSeek-V4-Flash-Base, orientado específicamente a tareas agénticas de larga duración y horizonte extendido.

La propuesta diferencial de INTELLECT-4 es su entrenamiento nativo como modelo de lenguaje recursivo (RLM, Recursive Language Model). El modelo actúa escribiendo código Python en un kernel persistente, invoca herramientas desde el código, compacta su propio contexto para operar más allá de la ventana nominal y delega subtareas a sub-agentes. Está pensado para ejecutarse dentro de Prime Agent, el harness RLM del propio autor.

Su relevancia actual radica en la combinación de una ventana de contexto de 1 millón de tokens, un régimen de parámetros activos reducido (13B) que abarata la inferencia frente a modelos densos equivalentes, y una licencia MIT permisiva para uso comercial. El modelo se distribuye en precisión BF16 (568,8 GB de repositorio) y existe una variante adicional en MXFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash) |
| Parametros totales | 284.334.567.511 (284B) |
| Parametros activos | 13B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 (este repositorio); MXFP8 (repositorio alternativo) |
| Idiomas soportados | Ingles (la model card marca el idioma como pendiente de confirmar) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/DeepSeek-V4-Flash-Base |
| Modalidad | Solo texto |
| Niveles de razonamiento | low, high, max |
| Libreria de inferencia | vLLM |
| Harness nativo | Prime Agent (RLM) |
| Renderer | Renderer personalizado del proyecto renderers; sin plantilla Jinja |

## Arquitectura y entrenamiento

INTELLECT-4 parte de DeepSeek-V4-Flash-Base, un transformer con arquitectura Mixture-of-Experts de 284B parámetros totales y 13B activos por token. Sobre esa base, Prime Intellect realizó un post-entrenamiento orientado a trabajo agéntico de largo horizonte, usando su infraestructura prime-rl y el framework de entornos verificables verifiers. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica central es el entrenamiento nativo como RLM: el modelo opera escribiendo Python en un kernel persistente, llama a herramientas desde ese código, compacta su propio contexto cuando se aproxima al límite de la ventana y delega subtareas a sub-agentes. El modelo expone tres niveles de esfuerzo de razonamiento (low, high, max) y se sirve mediante un renderer propio en lugar de una plantilla de chat Jinja convencional, lo que implica que la integración debe hacerse a través de su harness o respetando ese formato de renderizado.

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable en tres niveles (low, high, max).
- Ejecución de código Python en un kernel persistente como mecanismo de acción principal.
- Llamada a herramientas (tool calling) desde código, no solo mediante esquemas JSON convencionales.
- Compactación autónoma de contexto para continuar tareas más allá de la ventana de 1M tokens.
- Delegación de subtareas a sub-agentes, con razonamiento multi-paso.
- Trabajo agéntico de largo horizonte: tareas de ingeniería de software (DeepSWE, SWE-sweep) y de trabajo de conocimiento.
- Capacidades multilingües: no confirmadas; la model card solo declara inglés y deja el campo de idiomas con una nota de confirmación pendiente.
- Capacidades de visión y audio: no disponibles (modelo solo texto).

## Casos de uso

- Ingeniería de software agéntica: el modelo puede resolver tareas de reparación y evolución de repositorios (58,0% en DeepSWE 1.1 y 2,35 en SWE-sweep) ejecutando código en un kernel persistente y compactando contexto cuando la tarea excede la ventana, lo que lo hace adecuado para pipelines de CI/CD con tareas de larga duración.
- Orquestación de sub-agentes: en flujos de trabajo complejos, INTELLECT-4 puede descomponer una tarea y delegar subtareas a sub-agentes, útil en sistemas de automatización de investigación o análisis que requieren paralelismo controlado.
- Automatización de trabajo de conocimiento: con un 62,0% en la categoría de knowledge work según la evaluación del autor, encaja en tareas de extracción, síntesis y transformación de documentos extensos aprovechando la ventana de 1M tokens.
- Atención al cliente con contexto largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentación de referencia sin truncar, siempre que el despliegue acepte el coste de memoria del modelo.
- Procesamiento de repositorios completos: la compactación de contexto permite analizar bases de código que superan la ventana nominal, haciendo viable la revisión automatizada de código y la generación de parches.
- Despliegue en entornos con presupuesto de cómputo ajustado: al activar solo 13B parámetros por token, el coste de inferencia es inferior al de modelos densos de tamaño comparable, lo que facilita su uso en producción con GPUs de gama alta pero no extrema.
- Integración en harness propio: al requerir un renderer personalizado y estar diseñado para Prime Agent, es adecuado para equipos dispuestos a adoptar ese harness en lugar de una API de chat estándar.

## Benchmarks y rendimiento

Resultados publicados por el autor en su harness nativo (RLM), comparados con modelos ejecutados en sus harness de producción respectivos. Porcentajes, mayor es mejor.

| Benchmark | INTELLECT-4 | GLM-5.3 Flash | DS-V4 Flash-0731 | Inkling 2 Small | Inkling 2 Mini | Beam 1.0 |
|---|---|---|---|---|---|---|
| Parámetros activos/totales | 13B/284B | 18B/320B | 13B/284B | 17B/594B | 3.4B/26.4B | 23.4B/501B |
| DeepSWE 1.1 | 58.0 | 63.7 | 54.4 | 72.1 | 48.2 | 44.4 |
| SWE-sweep | 2.35 | 0.76 | 0.47 | no disponible | no disponible | no disponible |

El autor reporta además una puntuación global media del 54,3%, con 43,2% en coding y 62,0% en knowledge work. La model card no incluye en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. La tabla completa de la model card está truncada en el material proporcionado, por lo que las filas restantes no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 568 GB de pesos, lo que exige al menos 8 GPUs de 80 GB (H100/A100) para cargar el modelo completo sin cuantizar.
- La variante MXFP8 reduce el requisito de memoria aproximadamente a la mitad, alrededor de 284 GB, permitiendo despliegues en 4 GPUs de 80 GB.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en BF16 ni en MXFP8 sin cuantización adicional no publicada.
- Despliegue recomendado mediante vLLM (librería declarada en la model card).
- Opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros activos/totales | Contexto | DeepSWE 1.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INTELLECT-4 | 13B/284B | 1M | 58.0 | MIT | Hugging Face (BF16 y MXFP8) |
| DeepSeek-V4-Flash-0731 | 13B/284B | no disponible | 54.4 | no disponible | no disponible en la información |
| GLM-5.3 Flash | 18B/320B | no disponible | 63.7 | no disponible | no disponible en la información |
| Inkling 2 Small | 17B/594B | no disponible | 72.1 | no disponible | no disponible en la información |

La comparación más directa es con DeepSeek-V4-Flash-0731, que comparte modelo base y tamaño (13B/284B) y obtiene 54.4 frente a 58.0 de INTELLECT-4 en DeepSWE 1.1. Inkling 2 Small lidera en DeepSWE 1.1 (72.1) con más parámetros activos y totales. En SWE-sweep, INTELLECT-4 (2.35) supera a GLM-5.3 Flash (0.76) y a DeepSeek-V4-Flash-0731 (0.47).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se reportan tasas de alucinación; al ser un modelo agéntico que ejecuta código, los errores pueden propagarse a acciones reales en el kernel persistente.
- Idioma: solo se declara inglés, con nota de confirmación pendiente; el rendimiento en castellano no está verificado.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las condiciones heredadas del modelo base DeepSeek-V4-Flash-Base.
- Integración no estándar: requiere un renderer personalizado y está diseñado para el harness Prime Agent; no usa plantilla Jinja, lo que complica su uso con APIs de chat convencionales.
- Coste de hardware elevado: 568,8 GB en BF16 impide despliegues en una sola GPU de 80 GB.
- Evaluación en harness propio: los benchmarks se obtuvieron en el harness nativo del autor, mientras que los competidores se evaluaron en sus harness de producción, lo que introduce diferencias de entorno.
- Datos de entrenamiento no publicados: no hay información sobre tokens, composición del dataset ni técnicas de alineación.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Hugging Face (MXFP8): https://huggingface.co/PrimeIntellect/INTELLECT-4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Informe técnico (PDF): https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Repositorio Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Repositorio renderers: https://github.com/PrimeIntellect-ai/renderers
- arXiv: 2612.35428
