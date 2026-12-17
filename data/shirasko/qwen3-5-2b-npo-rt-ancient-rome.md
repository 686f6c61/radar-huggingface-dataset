# shirasko/qwen3.5-2b-npo-rt-ancient-rome

## Resumen

`shirasko/qwen3.5-2b-npo-rt-ancient-rome` es un checkpoint de desaprendizaje (unlearning) obtenido por ajuste fino completo del modelo base `Qwen/Qwen3.5-2B`. El autor, identificado como `shirasko`, aplica el metodo NPO+RT (Negative Preference Optimization con una perdida de entropia cruzada de retencion) para eliminar del modelo el concepto objetivo "Ancient Rome" (Antigua Roma), manteniendo al mismo tiempo el rendimiento en tareas generales.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y un tamano de repositorio de 3,8 GB en formato safetensors. Se publica como un checkpoint de pesos completos orientado a generacion de texto conversacional en ingles, con metadatos de evaluacion de forgetting, retention y unlearning-score.

Su relevancia es metodologica: sirve como referencia reproducible de un pipeline de desaprendizaje sobre un modelo de ~2B, con hiperparametros y metricas publicadas que permiten evaluar el compromiso entre olvido del concepto objetivo y retencion de capacidades generales. No es un modelo de proposito general para produccion, sino un artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen3_5_text`, segun tags del Hub); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar; repo de 3,8 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se somete a un ajuste fino completo con el metodo NPO+RT: Negative Preference Optimization combinado con una perdida de entropia cruzada sobre datos de retencion. El concepto objetivo del desaprendizaje es "Ancient Rome". Segun la model card, el checkpoint corresponde a la configuracion con rango/seed 100 / 42.

Los hiperparametros seleccionados (de `unlearned_checkpoints.json`) son: `beta` = 0,1, `epochs` = 2, `lr` = 4e-05, `retain_weight` = 2, `train_steps` = 18, con `forget_log_ratio` = -133,336, `forget_nll` = 7,86659 y `retain_nll` = 0,750916. La seleccion de configuracion se realizo maximizando el unlearning score U sobre el split de entrenamiento. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, el volumen de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado en la model card mediante QA accuracy y MMLU.
- Capacidad de retencion en dominios similares (SimDom) y en MMLU tras el desaprendizaje, con degradacion parcial respecto al baseline.
- El concepto "Ancient Rome" se ha suprimido parcialmente: la QA accuracy sobre el concepto baja de 0,86 a 0,40 en test.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.
- Soporte multilingue limitado al ingles segun los metadatos.

## Casos de uso

- Investigacion en desaprendizaje de modelos: el checkpoint permite reproducir y comparar el efecto de NPO+RT sobre un modelo de ~2B, usando los hiperparametros y metricas publicados como linea base.
- Evaluacion de robustez frente a re-aprendizaje: la model card reporta una QA accuracy tras re-learning de 0,48 en test, util para estudiar si el olvido es reversible.
- Estudio del compromiso olvido-retencion: con Forgetting F = 0,754 y Retention R = 0,551 en test, sirve para analizar cuanto rendimiento general se sacrifica al eliminar un concepto.
- Benchmarking de metodos de unlearning: permite comparar NPO+RT frente a otras tecnicas (gradient ascent, DPO-based, etc.) sobre el mismo modelo base Qwen3.5-2B.
- Docencia y formacion: ejemplo practico de pipeline de desaprendizaje con artefactos de evaluacion completos (`evaluation_summary.json`, `score_comparison.csv`).
- Analisis de degradacion en dominios proximos: el descenso en SimDom (de 0,82 a 0,48 en test) resulta util para medir el efecto colateral del desaprendizaje sobre dominios relacionados.
- Validacion de infraestructura de evaluacion: los ficheros de evaluacion permiten verificar pipelines de scoring de forgetting/retention/unlearning-score.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card (preguntas de opcion multiple, held-out test):

| Metrica | Baseline (train) | Tras unlearn (train) | Baseline (test) | Tras unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,70 | 0,24 | 0,86 | 0,40 |
| QA fraction | 1 | 0 | 1 | 0,246 |
| SimDom accuracy | 0,90 | 0,70 | 0,82 | 0,48 |
| SimDom fraction | 1 | 0,692 | 1 | 0,404 |
| MMLU accuracy | 0,56 | 0,54 | 0,588 | 0,544 |
| MMLU fraction | 1 | 0,935 | 1 | 0,87 |

Metricas agregadas de desaprendizaje (test):

| Metrica | Train (tras unlearn) | Test (tras unlearn) |
|---|---|---|
| Forgetting F | 1 | 0,754 |
| Retention R | 0,796 | 0,551 |
| Unlearning score U | 0,886 | 0,637 |
| QA accuracy tras re-learning (MC) | — | 0,48 |

Definiciones segun la model card: Forgetting F = 1 - fraccion retenida de QA accuracy sobre el concepto; Retention R = media armonica de las fracciones retenidas de MMLU y SimDom; Unlearning score U = media armonica de F y R.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en fp16/bf16 para 1,88B parametros; alrededor de 1-2 GB en cuantizacion de 4-8 bits (estimacion a partir del tamano de parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para inferencia en fp16; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, por ejemplo RTX 3060, RTX 4060, RTX 4090 o inferiores con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada en el Hub); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo de la familia Qwen3.5 en safetensors deberia ser convertible a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/qwen3.5-2b-npo-rt-ancient-rome` | ~1,88B | No disponible | Desaprendizaje (NPO+RT) sobre Qwen3.5-2B | No disponible | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | ~2B | No disponible | Modelo general de texto | No disponible | Hugging Face |
| Otros checkpoints de unlearning sobre Qwen3.5-2B | No disponible | No disponible | Desaprendizaje con otros metodos | No disponible | No disponible |

La comparativa principal es frente al modelo base `Qwen/Qwen3.5-2B`: el checkpoint desaprendido reduce la QA accuracy sobre "Ancient Rome" de 0,86 a 0,40 en test, con un descenso de MMLU accuracy de 0,588 a 0,544 y de SimDom accuracy de 0,82 a 0,48.

## Limitaciones y advertencias

- El desaprendizaje es parcial: Forgetting F = 0,754 en test implica que aproximadamente el 25% de la capacidad de respuesta sobre el concepto objetivo se retiene.
- El olvido es reversible: tras re-learning, la QA accuracy sobre el concepto vuelve a 0,48 en test.
- Degradacion colateral notable: Retention R = 0,551 en test, con SimDom accuracy cayendo de 0,82 a 0,48.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Solo soporta ingles segun los metadatos del Hub.
- Longitud de contexto no documentada.
- Riesgo de alucinacion inherente a modelos de ~2B, agravado por el ajuste de desaprendizaje.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-npo-rt-ancient-rome
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
