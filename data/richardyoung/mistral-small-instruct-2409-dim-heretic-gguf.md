# richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-DiM-heretic-GGUF es una cuantizacion en formato GGUF del modelo Mistral-Small-Instruct-2409-DiM-heretic, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "uncensored" del Mistral Small Instruct 2409 original de Mistral AI, obtenida mediante la tecnica conocida como "heretic" o abliteration, que elimina o reduce el comportamiento de rechazo del modelo ante determinadas peticiones. El resultado es un modelo de 22.247 millones de parametros que conserva la arquitectura del Mistral Small 2409 pero con los mecanismos de seguridad alineados parcialmente desactivados.

El modelo se distribuye exclusivamente en formato GGUF, pensado para su ejecucion con llama.cpp y Ollama, y esta etiquetado como compatible con endpoints. La ficha indica que el idioma soportado es el ingles y que la licencia es "mrl" (Mistral Research License), heredada del modelo base. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 71 GB, lo que refleja la presencia de multiples niveles de cuantizacion.

La relevancia de esta ficha radica en que documenta un caso de derivacion no oficial de un modelo comercial con pesos abiertos, orientada a investigacion sobre alineacion y comportamiento de rechazo. No es un modelo recomendado para produccion general, sino para experimentacion controlada sobre las capacidades y sesgos del Mistral Small original cuando se le retiran las capas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Small Instruct 2409); detalles de atencion y capas no disponibles en la informacion proporcionada |
| Parametros totales | 22.247.282.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo de 71 GB sugiere varias variantes, niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (Mistral Research License) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de que deriva del Mistral Small Instruct 2409, un transformer denso de 22.247 millones de parametros. No se especifican el numero de capas, la dimension de los embeddings, el tipo de atencion ni la ventana de contexto nativa. Tampoco se documentan los datos de entrenamiento originales del modelo base ni el proceso de alineacion (RLHF, DPO u otros) aplicado por Mistral AI.

La innovacion tecnica de esta variante es el proceso de "abliteration" o "heretic", que modifica los pesos del modelo para reducir la probabilidad de respuestas de rechazo. La model card no describe la metodologia exacta de ablacion, el conjunto de datos usado para calibrarla ni las metricas de exito. La cuantizacion GGUF se ha generado presumiblemente con imatrix (la etiqueta del repo lo menciona), lo que implica una calibracion de los niveles de cuantizacion orientada a preservar la calidad en tareas de generacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Mistral Small Instruct 2409.
- Comportamiento "uncensored": reduce el rechazo ante peticiones que el modelo original declinaria, segun la etiqueta abliterated.
- Razonamiento y generacion de codigo basicos, derivados del modelo base (no verificados en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues limitadas al ingles segun la ficha.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como varia la tasa de respuestas de rechazo respecto al Mistral Small original, comparando salidas en un entorno controlado.
- Evaluacion de robustez de filtros de seguridad: util para medir si los clasificadores de contenido de un pipeline detectan las respuestas de un modelo abliterated y ajustar umbrales.
- Experimentacion con cuantizacion GGUF: el repositorio con multiples niveles permite comparar la degradacion de calidad entre cuantizaciones sobre una misma base de 22B parametros.
- Pruebas de despliegue local con Ollama o llama.cpp: sirve para validar infraestructura de inferencia en hardware de consumo antes de mover cargas a modelos mayores.
- Generacion de texto creativo sin restricciones en entornos de investigacion: para estudiar la diversidad y los sesgos de las salidas cuando se retiran las capas de rechazo.
- Analisis de sesgos y toxicidad: al ser un modelo abliterated, es un caso de estudio util para medir como se distribuyen contenidos problematicos y documentar riesgos antes de decidir politicas de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 22.247 millones de parametros, una cuantizacion Q4_K_M ronda los 13-14 GB; Q5_K_M en torno a 15-16 GB; Q8_0 cerca de 24 GB; FP16 aproximadamente 44 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 a Q8; A100 40/80 GB o H100 para FP16 y contextos largos.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4-Q8; en GPUs de 16 GB solo con cuantizaciones bajas y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama (etiquetados en el repo); vLLM y TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-DiM-heretic-GGUF (este) | 22.247 M | no disponible | mrl | GGUF | Variante abliterated, acceso gated |
| Mistral-Small-Instruct-2409 (original) | ~22.000 M | no disponible en esta ficha | mrl | safetensors | Modelo base oficial de Mistral AI, con alineacion intacta |
| Otras variantes GGUF del Mistral Small | ~22.000 M | no disponible | mrl | GGUF | Cuantizaciones no abliterated del modelo original |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para reducir el rechazo; puede generar contenido que el modelo original evitaria, con implicaciones eticas y legales.
- Riesgo elevado de alucinacion y de respuestas incorrectas, agravado por la cuantizacion y por la falta de validacion del proceso de ablacion.
- Soporte limitado al ingles segun la ficha; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia mrl (Mistral Research License): restricciones para uso comercial; conviene revisar los terminos exactos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- No se documentan los sesgos especificos introducidos por la ablacion ni la metodologia de evaluacion.
- No apto para produccion sin auditoria previa de seguridad y de calidad de salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF
- Modelo base intermedio: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
