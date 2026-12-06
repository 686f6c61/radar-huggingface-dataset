# skonan/PaperScorer-7B-Text-arXiv

## Resumen

PaperScorer-7B-Text-arXiv es un ajuste fino supervisado (SFT) de Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario skonan, entrenado para predecir veredictos de aceptacion o rechazo al estilo ICLR sobre articulos academicos a partir del texto del propio articulo. El modelo resuelve una tarea concreta: dado el cuerpo de un paper en formato markdown, emitir una decision binaria `\boxed{Accept}` o `\boxed{Reject}`, junto con la log-odds de la decision, que puede calibrarse para estimar la probabilidad de aceptacion en un venue con una tasa de aceptacion determinada.

Se trata de un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), derivado de la familia Qwen2.5, con un cutoff de entrenamiento de 24.480 tokens que permite procesar articulos completos en una sola pasada. El entrenamiento se realizo con LLaMA-Factory y FSDP2 sobre el conjunto arxiv-large (71.000 ejemplos balanceados por venue), con un checkpoint final en el paso 4442, correspondiente al final de la epoca 2 de 4.

Su relevancia actual radica en que ofrece una senal cuantitativa y calibrada sobre la calidad percibida de un manuscrito, algo util para autores que quieren autoevaluarse antes de enviar, para revisores que buscan una segunda opinion y para investigadores que estudian sesgos en el proceso de revision. El modelo esta publicado bajo licencia "other" y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino SFT sobre Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | cutoff de entrenamiento de 24.480 tokens (longitud de contexto nativa de Qwen2.5-7B no indicada en la informacion disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer denso con atencion causal estandar, y se ajusta mediante SFT con LLaMA-Factory y FSDP2. El entrenamiento emplea una tasa de aprendizaje de 1e-6 con un scheduler cosine_then_constant (decay_ratio 0.75, min_lr_rate 0.001), tamano de lote 32 y una longitud de corte de 24.480 tokens. El checkpoint publicado corresponde al paso 4442, es decir, el final de la epoca 2 de un total de 4 epocas planificadas. El conjunto de datos es arxiv-large, con 71.000 ejemplos balanceados por venue (aproximadamente 8.884 pasos por epoca, 17.724 en total para las dos primeras epocas).

La innovacion principal no esta en la arquitectura sino en la formulacion de la tarea y en el procedimiento de calibracion. El modelo se entrena con un prior balanceado 50/50 y produce una log-odds `ℓ = logprob(Accept) − logprob(Reject)` en el token de decision. Esa magnitud se transforma en una probabilidad calibrada mediante escalado de temperatura (τ = 1.459) mas un termino de tasa base `log(π/(1−π))`, donde π es la tasa de aceptacion del venue. Las decisiones no cambian con la calibracion: el modelo acepta si y solo si `ℓ ≥ 0`, lo que equivale a `p_accept ≥ π`. El modelo card advierte ademas de una asimetria de datos: los modelos entrenados con arXiv vieron aproximadamente 71.000 ejemplos, unas 3 veces mas que los entrenados con ICLR, por lo que las comparaciones directas entre ambos deben tenerlo en cuenta.

## Capacidades

- Prediccion de veredicto binario Accept/Reject sobre articulos academicos completos, con salida en formato `\boxed{Accept}` o `\boxed{Reject}`.
- Produccion de log-odds de decision (`ℓ`) y, a partir de ellas, de probabilidad calibrada de aceptacion para una tasa base dada.
- Procesamiento de papers en markdown con hasta 24.480 tokens de entrada, suficiente para articulos completos con bibliografia.
- Soporte de tres vias de entrada en el orquestador oficial: PDF anonimizado, directorio de fuentes LaTeX y arXiv id.
- Integracion con vLLM como servidor de scoring compatible con la API de OpenAI.
- Capacidad multilingue limitada al ingles segun la model card.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Autoevaluacion previa al envio: un autor puede pasar su PDF anonimizado por el modelo y obtener una probabilidad calibrada de aceptacion, ajustando π a la tasa real del venue objetivo, para decidir si enviar o reforzar secciones debiles.
- Triaje editorial: una revista o conferencia puede usar el modelo como primer filtro para ordenar manuscritos por probabilidad de aceptacion y priorizar la asignacion de revisores humanos.
- Investigacion sobre sesgos de revision: al disponer de log-odds y calibracion documentada, los investigadores pueden analizar que caracteristicas textuales correlacionan con veredictos y detectar sesgos sistematicos.
- Formacion de revisores: el modelo puede servir como referencia en talleres de revision, comparando el veredicto del modelo con el de revisores noveles para discutir criterios.
- Analisis de tendencias en arXiv: procesando lotes de papers por arXiv id se pueden estudiar distribuciones de probabilidad de aceptacion por area o por periodo.
- Integracion en pipelines de pre-revision automatica: mediante el servidor vLLM y la API FastAPI, un sistema de gestion editorial puede encolar submissions y consultar el estado del veredicto de forma asincrona.
- Deteccion de manuscritos atipicos: valores de `ℓ` muy extremos (positivos o negativos) pueden senalar papers que merecen atencion especial en el flujo editorial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `arxiv-balanced-test` (papers de 2024 en adelante), con la decision tomada directamente por el modelo sin umbral ajustado:

| n_test | Accuracy | AUC | Tasa predicha de aceptacion (pA) | Recall Accept | Recall Reject |
|---|---|---|---|---|---|
| 1415 | 74,3% | 0,830 | 47% | 72,4% | 76,1% |

Calibracion (error de calibracion esperado, 10 bins):

| Conjunto | ECE sin calibrar | ECE calibrado |
|---|---|---|
| arxiv-balanced-test (π = 0,5) | 0,043 | 0,029 |
| arXiv test con tasa natural | 0,148 (sin termino de tasa base) | 0,042 (con termino de tasa base) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- Cuantizacion a 8 bits: aproximadamente 8 GB de pesos; a 4 bits: aproximadamente 4-5 GB de pesos. Los tipos de cuantizacion concretos soportados no estan documentados en la informacion disponible.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con vLLM y contexto largo (24.480 tokens); RTX 4090 (24 GB) es viable en fp16 con contexto reducido o en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion o contexto moderado; en GPUs de 16 GB probablemente solo con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM (`vllm serve skonan/PaperScorer-7B-Text-arXiv --task generate --gpu-memory-utilization 0.85`), el orquestador PaperScorer con interfaz web en el puerto 8003, y ejecucion headless con `paperscorer run`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperScorer-7B-Text-arXiv | 7,6 B | 24.480 (entrenamiento) | Veredicto Accept/Reject sobre papers | other | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 B | no indicado en la informacion disponible | Instrucciones generales | no indicada en la informacion disponible | Hugging Face |
| Otros modelos PaperScorer (misma familia) | no disponible | no disponible | Variantes por tamano, modalidad y dominio (texto/vision, arXiv/ICLR) | other | Hugging Face |

La model card menciona que existen 8 modelos PaperScorer con el mismo SYSTEM prompt, con variantes de tamano, modalidad (texto o vision con capturas de pagina) y dominio de entrenamiento (arXiv o ICLR), pero no se detallan sus especificaciones en la informacion disponible. No se dispone de datos de benchmarks de modelos alternativos para una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; papers en otros idiomas pueden degradar el rendimiento.
- Riesgo de alucinacion y de veredictos poco fundamentados: el modelo produce una decision binaria sin justificacion textual, por lo que no debe usarse como sustituto de la revision por pares.
- Sesgo de dominio: entrenado sobre arXiv, puede no generalizar bien a venues de otras disciplinas o con criterios de aceptacion muy distintos.
- Asimetria de datos: los modelos arXiv vieron unas 3 veces mas ejemplos que los ICLR, lo que invalida comparaciones directas entre ambos sin ajustar por tamano de datos.
- La calibracion depende de introducir correctamente la tasa base π del venue; usar el valor por defecto (0,225) en un venue con otra tasa produce probabilidades mal calibradas.
- La licencia "other" no especifica en la model card las condiciones de uso comercial; es necesario consultar los terminos completos antes de un despliegue en produccion.
- El checkpoint publicado corresponde al final de la epoca 2 de 4, no al modelo completamente entrenado segun el plan original.
- El cutoff de entrenamiento de 24.480 tokens limita la entrada; papers mas largos requieren truncado o troceado.
- No se documentan tipos de cuantizacion ni metricas de latencia, lo que dificulta planificar despliegues de alta carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skonan/PaperScorer-7B-Text-arXiv
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del orquestador PaperScorer: https://github.com/zlab-princeton/PaperScorer
