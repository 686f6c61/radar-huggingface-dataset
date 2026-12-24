# XXXuanHughes/PreVisit-Core-Qwen3.8-27B-Weighted-GRPO

## Resumen

PreVisit-Core-Qwen3.8-27B-Weighted-GRPO es un ajuste fino del modelo Qwen3.8-27B, un modelo denso de lenguaje de 27.000 millones de parametros con codificador de vision integrado, publicado por el usuario XXXuanHughes en Hugging Face. El modelo base pertenece a la familia Qwen y esta disenado para tareas de razonamiento de largo horizonte, generacion de codigo, trabajo profesional e investigacion, con soporte nativo de comprension de imagenes y videos.

La arquitectura combina capas Gated DeltaNet (atencion lineal) con capas de atencion gated clasica, un esquema hibrido que reduce el coste computacional en secuencias largas. El modelo ofrece una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, e incorpora prediccion multi-token (MTP) entrenada en varios pasos, lo que puede acelerar la decodificacion especulativa.

El sufijo "Weighted-GRPO" indica que se ha aplicado un proceso de optimizacion por politica con recompensas ponderadas (GRPO) sobre el modelo base. Es relevante para desarrolladores que buscan un modelo denso de ~27B con capacidades vision-lenguaje y contexto muy largo, desplegable en infraestructura propia con licencia Apache 2.0. El repositorio fue creado el 18 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 16 bloques de (3 x Gated DeltaNet + FFN, 1 x Gated Attention + FFN), con codificador de vision. 64 capas en total |
| Parametros totales | 27B (segun la model card; el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con codificador de vision. La disposicion oculta se organiza en 16 bloques repetidos, cada uno con tres sub-bloques de Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) seguidos de un sub-bloque de Gated Attention clasica (24 cabezas de Q, 4 de KV, dimension de cabeza 256, dimension de RoPE 64). La dimension oculta es 5120, la dimension intermedia de la FFN es 17.408 y el embedding de tokens es de 248.320 (con padding). El modelo incluye MTP (Multi-Token Prediction) entrenado en multiples pasos, lo que permite decodificacion especulativa y aceleracion de inferencia.

La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset. El nombre del repositorio sugiere un post-entrenamiento con GRPO ponderado (Weighted GRPO) sobre el Qwen3.8-27B base, aunque la model card no describe los detalles del proceso de RL. El modelo base incorpora control flexible de razonamiento: el modo de pensamiento esta activado por defecto, se puede desactivar por peticion, la profundidad de razonamiento se ajusta con `reasoning_effort` y se conserva el contexto de razonamiento historico mediante `preserve_thinking`. No se mencionan datos especificos sobre RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento complejo con modo de pensamiento configurable (activado por defecto, desactivable por peticion, con profundidad ajustable mediante `reasoning_effort` y retencion de contexto de razonamiento historico mediante `preserve_thinking`).
- Comprension nativa de imagenes y videos, incluyendo diagramas tecnicos, documentos y videos de hasta una hora de duracion.
- Generacion de codigo, incluyendo tareas de codificacion agente en terminal (Terminal Bench 2.1) y trabajo profesional.
- Ejecucion agente autonoma: planificacion autonoma, manejo de retroalimentacion del entorno y finalizacion de tareas de multiples pasos.
- Compatibilidad con frameworks de agentes y herramientas de desarrollo populares (segun la model card, "broader support for popular harnesses and development tools").
- Capacidades vision-lenguaje orientadas a STEM, documentos y video.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo gestiona conversaciones multi-turno de hasta 262.144 tokens, lo que permite mantener historiales extensos de cliente, documentos adjuntos e imagenes en una misma sesion sin perder coherencia.
- Generacion de codigo en produccion: el modelo soporta tareas de codificacion agente en terminal y puede integrarse en pipelines de CI/CD para corregir errores, escribir tests o resolver issues de forma autonoma gracias a sus capacidades de planificacion y manejo de retroalimentacion del entorno.
- Analisis de documentos tecnicos y diagramas STEM: el codificador de vision nativo permite extraer informacion de planos, graficos y figuras cientificas junto con texto, util para investigacion y documentacion tecnica.
- Revision de videos de larga duracion: la model card indica soporte para videos de hasta una hora, adecuado para analisis de reuniones, vigilancia o revision de contenido audiovisual con resumenes y extraccion de eventos.
- Investigacion y asistencia profesional: el modelo esta disenado para tareas de investigacion y trabajo profesional con razonamiento de multiples pasos, apropiado para sintesis bibliografica, redaccion tecnica y analisis de datos.
- Agentes autonomos de automatizacion: la mejora en ejecucion agente (planificacion autonoma y manejo de feedback) lo hace adecuado para orquestar tareas de multiples pasos en entornos controlados, como automatizacion de flujos de trabajo internos.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B con licencia Apache 2.0 y pesos en safetensors compatibles con transformers, vLLM, SGLang y TokenSpeed, permite inferencia on-premise sin depender de APIs gestionadas.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, con categorias como "Coding" y "Agentic terminal coding" (Terminal Bench 2.1, Terminus). Sin embargo, los valores numericos concretos no estan presentes en la informacion proporcionada (la tabla aparece truncada). No se han publicado resultados numericos de benchmarks verificables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 55,6 GB, lo que da una referencia del espacio en disco de los pesos; la VRAM necesaria dependera de la cuantizacion elegida y no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

La model card del modelo base compara Qwen3.8-27B con los siguientes modelos, aunque sin valores numericos visibles en la informacion disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B (base de este ajuste) | 27B denso | 262.144 nativos, hasta 1.000.000 | Apache 2.0 | Hugging Face y Qwen Cloud (proximamente) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | 30B (segun nombre) | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

Los datos de parametros, contexto, licencia y disponibilidad de los modelos comparados no estan presentes en la informacion proporcionada salvo los indicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo de lenguaje generativo, existe riesgo inherente de alucinacion, especialmente en tareas de investigacion y datos factuales.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto nativo es de 262.144 tokens, extensible a 1.000.000, pero no se detallan las condiciones de extension.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero se recomienda revisar los terminos completos de la licencia.
- Caveat importante: el recuento de parametros del repositorio no esta verificado y no se debe inferir el tamano de los pesos ni la VRAM a partir de el. El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria conocida. El proceso de Weighted GRPO no esta documentado en la model card, lo que limita la reproducibilidad del ajuste. Los benchmarks publicados en la model card estan truncados y no se pueden verificar numericamente.

## Enlaces

- Hugging Face: https://huggingface.co/XXXuanHughes/PreVisit-Core-Qwen3.8-27B-Weighted-GRPO
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com
- Qwen3.8-27B Overview (Qwen Cloud): https://www.qwencloud.com/models/qwen3.8-27b
