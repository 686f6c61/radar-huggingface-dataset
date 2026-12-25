# PGRG/Ling-3.0-tiny-FinQA-Alpha0.5-step150

## Resumen

Ling-3.0-tiny-FinQA-Alpha0.5-step150 es un ajuste fino (fine-tune) del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face el 24 de diciembre de 2026. Se trata de un modelo de generacion de texto de tipo conversacional, orientado a tareas de pregunta-respuesta sobre datos financieros (evaluacion FinQA), derivado de un modelo base de arquitectura hibrida identificada en los metadatos como "bailing_hybrid".

El modelo tiene 7.893.392.800 parametros segun los metadatos del Hub, un tamano de repositorio de 15,8 GB y se distribuye en formato safetensors con codigo personalizado (custom_code) que depende de la implementacion oficial del modelo base. El ajuste se realizo durante 150 pasos con una tasa de aprendizaje de 1e-6 y semilla 42 sobre el conjunto de datos "MMOPD Finance", empleando una mezcla de direcciones Adam de prompt y respuesta con peso de prompt 0,5.

Su relevancia es limitada y muy especifica: se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, cuya unica metrica publicada es una precision in-domain del 71,29% en tres semillas de evaluacion. Resulta util para quien quiera reproducir o inspeccionar el efecto de este esquema de mezcla de direcciones Adam sobre un modelo hibrido de ~7,9B de parametros en una tarea financiera concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hibrida (tag "bailing_hybrid" en el Hub; detalles concretos no disponibles) |
| Parametros totales | 7.893.392.800 (~7,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16, con 59 tensores FP32 preservados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (sharded en la raiz; tambien ficheros `rank_shards/rank-{0..3}.safetensors` con tensores disjuntos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base inclusionAI/Ling-3.0-tiny, etiquetada en el Hub como `bailing_hybrid`, lo que indica un diseno hibrido (combinacion de mecanismos de atencion y posiblemente componentes recurrentes o lineales), aunque la model card no detalla la composicion interna de capas ni el mecanismo exacto. El pipeline declarado es `text-generation` con caracter conversacional y requiere `trust_remote_code=True` junto con la revision fijada `9a98e35fe1c9ee255f78dd64771c7ae15a799481` del modelo base para cargar la configuracion e implementacion.

El ajuste fino se realizo sobre el dataset "MMOPD Finance" evaluado con FinQA, durante 150 pasos, con learning rate 1e-6 y semilla 42. La innovacion declarada por el autor es la mezcla de direcciones Adam de prompt y respuesta con un peso de prompt de 0,5 (de ahi el sufijo "Alpha0.5-step150"). No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en el dominio financiero (pregunta-respuesta sobre informes y datos financieros, evaluada con FinQA).
- Razonamiento sobre datos numericos y financieros en el marco de la tarea FinQA.
- No hay evidencia publicada de soporte de tool calling o function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Evaluacion de investigacion sobre optimizacion: el modelo sirve para reproducir el efecto de la mezcla de direcciones Adam (peso de prompt 0,5) frente a un ajuste estandar sobre el mismo base y dataset, gracias a la semilla y configuracion documentadas.
- Pregunta-respuesta financiera en prototipos: puede usarse para responder preguntas sobre estados financieros en un entorno controlado, dado el 71,29% de precision in-domain reportada en FinQA.
- Analisis comparativo de fine-tuning: util como punto de referencia (step 150) frente a otros checkpoints del mismo experimento.
- Extraccion de cifras y relaciones en documentos financieros: el ajuste sobre FinQA favorece la localizacion de valores y su vinculacion con preguntas concretas.
- Validacion de pipelines de carga de modelos hibridos: el repositorio documenta la reconstruccion del `state_dict` desde `rank_shards`, lo que sirve para probar integraciones con Transformers y safetensors.
- Docencia y formacion: ejemplo practico de fine-tuning de un modelo de ~7,9B con licencia MIT y trazabilidad de checksums.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Precision in-domain (FinQA) | 71,29% | Media de tres semillas de evaluacion, reportada por el autor |
| MMLU, HumanEval, GSM8K u otros | no disponible | No publicados en la informacion disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,8 GB solo de pesos, mas overhead de activaciones y KV cache (estimacion no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPU de 24 GB o superiores (por ejemplo, RTX 4090, A100 40GB, H100) en BF16, aunque no hay datos oficiales.
- Cabe en consumer GPU: previsiblemente en GPU de 24 GB en BF16; en cuantizacion no se proporcionan ficheros GGUF ni cuantizados.
- Opciones de despliegue: carga via Transformers con `trust_remote_code=True` y reconstruccion manual del `state_dict` desde `rank_shards`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-FinQA-Alpha0.5-step150 | ~7,9B | no disponible | 71,29% FinQA in-domain | MIT | Hugging Face (0 descargas) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ~7-8B (por ejemplo, Llama 3.1 8B, Qwen2.5 7B) | ~7-8B | no disponible en la informacion | no disponible | licencias propias | Hugging Face |

No se dispone de datos comparativos detallados en la informacion proporcionada; la comparativa con modelos de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.
- La unica metrica publicada es la precision in-domain en FinQA; no hay datos de generalizacion fuera de dominio.
- Requiere `trust_remote_code=True` y una revision concreta del modelo base; el autor advierte de revisar la implementacion oficial antes de habilitar codigo remoto.
- Los pesos estan pensados solo para inferencia; no se documenta su uso para continuar el entrenamiento.
- Riesgo de alucinacion en respuestas financieras: no se han publicado evaluaciones de calibracion ni de tasas de error.
- Idiomas soportados no declarados: no se garantiza un comportamiento correcto fuera del idioma de entrenamiento.
- Licencia MIT: permite uso comercial, pero el modelo base y el codigo remoto pueden tener condiciones adicionales no detalladas aqui.
- No se proporcionan ficheros cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- El proceso de carga manual desde `rank_shards` anade complejidad operativa y riesgo de errores de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-FinQA-Alpha0.5-step150
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
