# PrimeIntellect/INTELLECT-4

## Resumen

INTELLECT-4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por PrimeIntellect con 284.000 millones de parámetros totales y 13.000 millones activos por token. Se obtiene mediante post-entrenamiento a partir del modelo base DeepSeek-V4-Flash-Base y está especializado en trabajo agéntico de largo horizonte, con una longitud de contexto de 1 millón de tokens.

Su rasgo diferencial es que está entrenado de forma nativa como modelo de lenguaje recursivo (RLM, *recursive language model*): opera escribiendo código Python en un kernel persistente, invoca herramientas desde el código, compacta su propio contexto cuando excede la ventana disponible y delega subtareas en sub-agentes. Incluye tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y se distribuye en precisión MXFP8 con licencia MIT, lo que lo hace directamente utilizable en infraestructura de código abierto.

La relevancia actual radica en que combina una ventana de 1M tokens con un arnés agéntico propio (Prime Agent) y un renderizador específico distinto de las plantillas Jinja habituales. Según la evaluación del autor, obtiene un 54,3 % global, con 43,2 % en tareas de programación y 62,0 % en trabajo de conocimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (familia DeepSeek-V4-Flash, tag `deepseek_v4`) |
| Parámetros totales | 284B (284.334.567.511 según metadatos del Hub) |
| Parámetros activos | 13B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | MXFP8 (pesos publicados en MXFP8; existe variante BF16 en PrimeIntellect/INTELLECT-4-BF16) |
| Idiomas soportados | Inglés (`en`); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repositorio: 296,3 GB) |
| Modalidad | Solo texto |
| Esfuerzos de razonamiento | `low`, `high`, `max` |
| Librería de inferencia | vLLM |
| Arnés recomendado | Prime Agent (RLM nativo) |
| Renderizador | Renderizador personalizado del repositorio `renderers`; sin plantilla de chat Jinja |
| Modelo base | deepseek-ai/DeepSeek-V4-Flash-Base (finetune) |

## Arquitectura y entrenamiento

INTELLECT-4 parte de DeepSeek-V4-Flash-Base, una arquitectura Mixture-of-Experts de la familia DeepSeek V4 con 284B parámetros totales y 13B activos, y se somete a un post-entrenamiento orientado a trabajo agéntico de larga duración. El entrenamiento se realiza con el framework `prime-rl` y los entornos verificables de `verifiers`, ambos de PrimeIntellect, con etiquetas declaradas de aprendizaje por refuerzo (`reinforcement-learning`) y agenticidad.

La innovación técnica principal es el entrenamiento nativo como modelo de lenguaje recursivo (RLM): en lugar de limitarse a generar texto o a emitir llamadas a herramientas en un bucle externo, el modelo actúa escribiendo Python en un kernel persistente. Desde ese código invoca herramientas, gestiona y compacta su propio contexto para operar más allá de la ventana de 1M tokens y delega subtareas a sub-agentes. A esto se suma el soporte de tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y la publicación en formato MXFP8, un formato de coma flotante de 8 bits con bloque de escala compartido que reduce el peso del repositorio a 296,3 GB. La composición exacta del dataset, el número de tokens de entrenamiento y si hubo etapas de RLHF o DPO adicionales no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en tres niveles configurables de esfuerzo (`low`, `high`, `max`).
- Trabajo agéntico de largo horizonte mediante un modelo de lenguaje recursivo: escritura y ejecución de Python en un kernel persistente.
- Llamada a herramientas desde código (tool calling / function calling).
- Compactación automática del contexto para operar más allá de la ventana nominal de 1M tokens.
- Delegación de subtareas a sub-agentes.
- Razonamiento multi-paso dentro de un arnés agéntico (Prime Agent).
- Capacidades de programación evaluadas en benchmarks de ingeniería de software (DeepSWE 1.1, SWE-sweep).
- Soporte multilingüe: solo inglés declarado; resto no disponible.
- Modalidad: exclusivamente texto (sin visión ni audio).
- Integración con el renderizador personalizado del proyecto `renderers` (no usa plantilla de chat Jinja estándar).

## Casos de uso

- Automatización de ingeniería de software: el modelo puede resolver incidencias sobre repositorios reales ejecutando código en un kernel persistente y usando la ventana de 1M tokens para retener múltiples ficheros en contexto. Encaja en pipelines de CI/CD que lanzan el arnés Prime Agent sobre una incidencia y validan el parche resultante.
- Investigación y extracción de datos sobre corpus extensos: la compactación de contexto propia permite recorrer documentación o conjuntos de registros que superan la ventana nominal sin truncar. Se emplea en flujos de análisis documental donde el modelo escribe scripts de scraping o filtrado y resume resultados.
- Agentes de operaciones y tareas programadas: la delegación en sub-agentes permite descomponer tareas largas en subtareas supervisadas por el agente principal, útil en automatización de informes recurrentes, monitorización o mantenimiento de configuraciones.
- Asistentes de análisis y trabajo de conocimiento: la evaluación del autor reporta un 62,0 % en trabajo de conocimiento, lo que respalda su uso en flujos de investigación, síntesis de documentación técnica y redacción asistida con acceso a herramientas externas.
- Orquestación de herramientas en pipelines backend: al invocar herramientas desde código Python, se integra con APIs internas, bases de datos o sistemas de ficheros sin necesidad de definir un protocolo de tool calling externo rígido.
- Evaluación y generación de código en entornos controlados: su rendimiento en DeepSWE 1.1 (58,0) y SWE-sweep (2,35) permite usarlo en pruebas comparativas de agentes de programación sobre su propio arnés de referencia.
- Despliegue en entornos con licencia permisiva: la licencia MIT cubre las restricciones habituales de uso comercial sobre los pesos publicados.

## Benchmarks y rendimiento

Los resultados siguientes son porcentajes salvo indicación contraria y proceden de la evaluación publicada por el autor. Cada modelo se ejecuta en su arnés de producción (Prime Agent para INTELLECT-4, Claude Code para GLM-5.3 Flash, DeepSeek Harness para DeepSeek-V4-Flash-0731, Pi para Inkling 2 y Beam 1.0), con su configuración de razonamiento más alta.

| Benchmark | INTELLECT-4 | GLM-5.3 Flash | DS-V4 Flash-0731 | Inkling 2 Small | Inkling 2 Mini | Beam 1.0 |
|---|---|---|---|---|---|---|
| Activos / total | 13B / 284B | 18B / 320B | 13B / 284B | 17B / 594B | 3,4B / 26,4B | 23,4B / 501B |
| DeepSWE 1.1 | 58,0 | 63,7 | 54,4 | 72,1 | 48,2 | 44,4 |
| SWE-sweep | 2,35 | 0,76 | 0,47 | no disponible | no disponible | no disponible |
| Media global | 54,3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Programación | 43,2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Trabajo de conocimiento | 62,0 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks en la información disponible para el resto de apartados (MMLU, HumanEval, GSM8K y similares). La comparativa de coste frente a rendimiento se publica como figura en la model card del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia con los pesos completos: no disponible en la información proporcionada. El repositorio en MXFP8 ocupa 296,3 GB, por lo que cargar los pesos completos requiere agregación de memoria en varios aceleradores.
- GPU recomendadas: no disponible de forma explícita. Dado el volumen del repositorio (296,3 GB), la inferencia en precisión publicada exige nodos multi-GPU con memoria agregada suficiente; en GPUs de consumo individual no cabe.
- GPU de consumo: no cabe en GPUs de consumo con los pesos publicados en MXFP8.
- Opciones de despliegue: vLLM es la librería declarada en la version de la model card; el arnés de referencia es Prime Agent, con renderizador personalizado (no existe plantilla de chat Jinja). Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.
- La evaluación se ejecuta en el arnés RLM propio, de modo que las cifras de rendimiento dependen del coste de ejecución del kernel y de los sub-agentes.

## Comparativa con modelos similares

| Modelo | Activos / total | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| INTELLECT-4 | 13B / 284B | 1M tokens | MIT | 54,3 % global; 43,2 % programación; 62,0 % conocimiento; DeepSWE 1.1 58,0 | Hugging Face (MXFP8 y BF16) |
| DeepSeek-V4-Flash-0731 | 13B / 284B | no disponible | no disponible | DeepSWE 1.1 54,4; SWE-sweep 0,47 | no disponible |
| GLM-5.3 Flash | 18B / 320B | no disponible | no disponible | DeepSWE 1.1 63,7; SWE-sweep 0,76 | no disponible |
| Inkling 2 Small | 17B / 594B | no disponible | no disponible | DeepSWE 1.1 72,1 | no disponible |
| Inkling 2 Mini | 3,4B / 26,4B | no disponible | no disponible | DeepSWE 1.1 48,2 | no disponible |
| Beam 1.0 | 23,4B / 501B | no disponible | no disponible | DeepSWE 1.1 44,4 | no disponible |

El modelo comparable más directo es DeepSeek-V4-Flash-0731, que comparte arquitectura base y recuento de parámetros activos/totales. INTELLECT-4 lo supera en DeepSWE 1.1 (58,0 frente a 54,4) y en SWE-sweep (2,35 frente a 0,47). En DeepSWE 1.1, Inkling 2 Small y GLM-5.3 Flash quedan por encima (72,1 y 63,7 respectivamente) pese a no compartir el enfoque RLM.

## Limitaciones y advertencias

- Modalidad solo texto: no soporta visión, audio ni otros modales.
- Idiomas: únicamente inglés declarado; la propia model card marca la lista de idiomas con un TODO por confirmar.
- Requiere despliegue no estándar: no usa plantilla Jinja y depende de un renderizador personalizado del repositorio `renderers`. Su rendimiento óptimo está ligado al arnés Prime Agent; ejecutarlo con otros arneses puede degradar resultados.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta evaluación específica; como modelo de razonamiento agéntico que escribe y ejecuta código, los errores pueden propagarse a través de los sub-agentes.
- Escala de despliegue: con 296,3 GB de pesos en MXFP8, no es viable en una sola GPU de consumo; exige infraestructura multi-GPU.
- Restricciones de licencia: licencia MIT, sin restricción comercial conocida en la información disponible; debe conservarse el aviso de copyright.
- Evaluaciones sesgadas por arnés: las comparativas publicadas usan arneses distintos para cada modelo, lo que impide una comparación estrictamente homogénea.
- La información sobre datos de entrenamiento y proceso de post-entrenamiento es incompleta en la model card.

## Enlaces

- Hugging Face (MXFP8): https://huggingface.co/PrimeIntellect/INTELLECT-4
- Variante BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Informe técnico (PDF): https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog del lanzamiento: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Arnés Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Renderizadores personalizados: https://github.com/PrimeIntellect-ai/renderers
- Figura de coste frente a rendimiento: https://huggingface.co/PrimeIntellect/INTELLECT-4/resolve/main/pareto-frontier.png
- Artículo de referencia (arXiv): https://arxiv.org/abs/2612.35428
