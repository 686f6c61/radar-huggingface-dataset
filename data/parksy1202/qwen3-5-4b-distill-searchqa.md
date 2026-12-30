# parksy1202/Qwen3.5-4B-distill-SearchQA

## Resumen
Qwen3.5-4B-distill-SearchQA es una coleccion de checkpoints experimentales de destilacion sobre el modelo base Qwen/Qwen3.5-4B, publicada por el usuario parksy1202. Su proposito concreto es responder preguntas cortas a partir de un contexto proporcionado por el usuario: la tarea SearchQA, tipica de sistemas de question answering sobre documentos recuperados, sin backend de busqueda incluido. El modelo no realiza recuperacion por si mismo; el contexto debe suministrarse junto a la pregunta.

El repositorio contiene multiples checkpoints completos organizados en carpetas (por ejemplo, `m19/S-s0/epoch-04`), cada uno de aproximadamente 9,10 GB en precision de los pesos publicados, mientras que el tamano total del repositorio alcanza los 426,7 GB por la acumulacion de todas las variantes. Los tags indican destilacion, safetensors y compatibilidad con endpoints, con Qwen/Qwen3.5-4B como modelo base afinado.

Es relevante para desarrolladores que quieran evaluar variantes destiladas especificas de una tarea de QA extractivo y comparar epocas o configuraciones de destilacion. No obstante, el autor lo presenta explicitamente como checkpoints de investigacion especificos de tarea, sin harness de evaluacion ni datos de benchmark incluidos, y sin garantias de licencia declaradas en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (detalles no disponibles) |
| Parametros totales | No disponible de forma explicita; el nombre indica 4B y el modelo base es Qwen3.5-4B |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, aprox. 9,10 GB por checkpoint) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se remite a LICENSE del repo, sin datos en la informacion) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a Qwen/Qwen3.5-4B, sobre la que se ha aplicado un proceso de destilacion orientado a la tarea SearchQA. Los tags del repositorio confirman `distillation` y `searchqa`, y la relacion con el modelo base aparece como `base_model:finetune:Qwen/Qwen3.5-4B`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El repositorio organiza los resultados en multiples checkpoints completos, lo que sugiere una exploracion sistematica de configuraciones de destilacion y epocas (por ejemplo, rutas del tipo `m19/S-s0/epoch-04`). Cada carpeta pesa aproximadamente 9,10 GB, coherente con pesos en precision alta del modelo de 4B. El autor no documenta la receta de destilacion, el profesor utilizado ni los hiperparametros, por lo que cualquier reproduccion requeriria consultar los archivos de atribucion del propio repositorio.

## Capacidades
- Respuesta a preguntas cortas a partir de contexto suministrado (question answering extractivo/generativo sobre pasaje).
- Generacion de texto enmarcada en la tarea SearchQA; no se documentan capacidades generales fuera de ese dominio.
- No se indica soporte de tool calling ni de function calling.
- No se indica soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think no mencionadas).
- No incluye backend de busqueda ni recuperacion: el contexto debe aportarse manualmente.

## Casos de uso
- Evaluacion de destilacion sobre QA extractivo: servir como punto de partida para comparar checkpoints (por ejemplo `epoch-04` frente a otras epocas) midiendo exactitud sobre un conjunto de preguntas y pasajes propio, dado que el autor no incluye harness de evaluacion.
- Experimentos de investigacion en question answering sobre pasajes recuperados: usar el modelo como estudiante destilado y analizar la degradacion o mejora respecto a Qwen3.5-4B en un pipeline RAG donde el retriever se gestiona aparte.
- Integracion en pipelines RAG controlados: conectar un recuperador externo que aporte el contexto y emplear el checkpoint para extraer la respuesta corta, aceptando que es un modelo de investigacion y no de produccion.
- Prototipado de asistentes de consulta documental interna: alimentar fragmentos de manuales o normativas como contexto y generar respuestas breves, con validacion humana por el riesgo de salida incorrecta advertido por el autor.
- Estudio de sensibilidad al formato de prompt: el autor senala que el formateo del prompt y el entorno de evaluacion afectan a los resultados, por lo que el modelo sirve para medir esa variabilidad en tareas SearchQA.
- Analisis comparativo de checkpoints por coste de almacenamiento: descargando una sola carpeta (aprox. 9,10 GB) se puede evaluar una variante sin bajar los 426,7 GB totales del repositorio, util en entornos con cuota de disco limitada.
- Base para fine-tuning posterior en dominios especificos de QA: partir de un checkpoint destilado en la tarea y ajustar con datos propios de preguntas y respuestas contextualizadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se incluyen datos de benchmark ni harness de evaluacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, los checkpoints publicados ocupan aproximadamente 9,10 GB cada uno en safetensors, lo que sugiere pesos en precision alta (del orden de fp16/bf16) para un modelo de 4B; la VRAM necesaria para inferencia con KV cache dependera de la longitud de contexto, que no se especifica.
- GPU recomendadas: no disponibles. Por el tamano de pesos (aprox. 9,10 GB), una GPU de 16 GB o superior permitiria cargar el checkpoint en precision alta; una RTX 4090 (24 GB) o GPUs de datacenter (A100, H100) ofrecerian margen adicional para contexto y batching, pero son estimaciones, no datos del autor.
- Cabe en GPU consumer: previsiblemente si en tarjetas de 24 GB (RTX 3090/4090) y posiblemente en 16 GB segun la longitud de contexto; no confirmado.
- Opciones de despliegue: el repositorio se etiqueta con `transformers` y `endpoints_compatible`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-distill-SearchQA | 4B (modelo base) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, repo de 426,7 GB con checkpoints de aprox. 9,10 GB |
| Qwen/Qwen3.5-4B | 4B | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | Hugging Face (modelo base) |
| Otros destilados de QA de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con su propio modelo base, Qwen/Qwen3.5-4B, ya que no se han aportado datos de alternativas equivalentes de la tarea SearchQA.

## Limitaciones y advertencias
- Modelo de investigacion especifico de tarea: el autor advierte que las salidas pueden ser incorrectas y que no se incluyen benchmarks ni harness de evaluacion.
- Dependencia del formateo del prompt y del entorno de evaluacion, segun el propio autor.
- No incorpora recuperacion: sin contexto aportado por el usuario, el modelo no realiza busqueda; no debe usarse como sistema RAG autonomo.
- Licencia no disponible en la informacion: debe consultarse el archivo LICENSE del repositorio y las atribuciones en ATTRIBUTION.md antes de cualquier uso comercial.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado, aunque el autor senala explicitamente la posibilidad de respuestas incorrectas.
- Limitaciones de contexto e idioma: no disponibles.
- Repositorio de gran tamano (426,7 GB): conviene descargar patrones concretos con `allow_patterns` para evitar consumos de disco innecesarios.
- Sin informacion sobre cuantizaciones ni formatos ligeros (GGUF), lo que limita el despliegue en entornos sin GPU.
- Cero descargas y un solo like en el momento de la consulta: proyecto con validacion comunitaria practicamente nula.

## Enlaces
- Hugging Face: https://huggingface.co/parksy1202/Qwen3.5-4B-distill-SearchQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Atribucion y modificaciones del repositorio: ATTRIBUTION.md (dentro del repositorio de Hugging Face)
- Licencia upstream: LICENSE (dentro del repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
