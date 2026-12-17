# shirasko/qwen3.5-2b-npo-rt-golf

## Resumen

`shirasko/qwen3.5-2b-npo-rt-golf` es un checkpoint derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado un proceso de *machine unlearning* para eliminar el concepto "golf" del conocimiento del modelo. El autor, shirasko, emplea el metodo NPO+RT (Negative Preference Optimization combinado con una perdida de entropia cruzada de retencion) mediante ajuste fino completo de los pesos, con el objetivo de que el modelo olvide informacion sobre golf sin degradar su rendimiento general en otras tareas.

El modelo conserva la arquitectura y el tamano del Qwen3.5-2B original (aproximadamente 1.882 millones de parametros segun los metadatos del Hub) y se distribuye en formato safetensors para su uso con la libreria `transformers`. Su relevancia es fundamentalmente metodologica: sirve como caso de estudio reproducible de unlearning aplicado a un modelo conversacional pequeno, con metricas de olvido (forgetting), retencion (retention) y puntuacion combinada de unlearning publicadas tanto en entrenamiento como en test.

No es un modelo de proposito general para produccion: es un artefacto de investigacion orientado a evaluar tecnicas de supresion selectiva de conocimiento en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al estar en safetensors es compatible con cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 3,8 GB) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de unlearning | NPO+RT (full fine-tuning) |
| Concepto objetivo | Golf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con unos 1,88 mil millones de parametros. Sobre esa base se aplica un ajuste fino completo con el metodo NPO+RT: Negative Preference Optimization, que penaliza las respuestas asociadas al concepto objetivo, combinado con una perdida de entropia cruzada de retencion (`retain_weight = 0.5`) para preservar el conocimiento no relacionado. La configuracion seleccionada incluye `beta = 0.1`, 6 epocas, tasa de aprendizaje `2e-05`, 60 pasos de entrenamiento, semilla 42 y rank 100. Los valores finales de perdida reportados son `forget_nll = 9.16069`, `retain_nll = 0.165129` y `forget_log_ratio = -195.957`.

La evaluacion se realiza con preguntas de opcion multiple sobre el concepto objetivo (golf), un dominio similar (SimDom) y MMLU. Las metricas de olvido y retencion se combinan en una puntuacion de unlearning U = media armonica de F y R, y la configuracion se selecciona maximizando U sobre el split de entrenamiento. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre el corpus utilizado para el proceso de unlearning.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Qwen3.5-2B base.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en MMLU y QA especifico).
- Conocimiento general reducido selectivamente: el concepto "golf" se ha suprimido parcialmente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (dependera de las capacidades del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint permite reproducir y comparar el efecto de NPO+RT sobre un modelo de ~1,9B, con metricas de olvido y retencion publicadas para validar tecnicas alternativas.
- Evaluacion de trade-offs olvido-retencion: util para estudiar cuanto conocimiento general (MMLU) se sacrifica al suprimir un concepto concreto, con datos de train y test separados.
- Auditoria de robustez frente a re-aprendizaje: la metrica de QA accuracy tras relearning (0,58 en test) permite analizar si el olvido es reversible y disenar defensas.
- Docencia y formacion tecnica: ejemplo practico de configuracion de hiperparametros (beta, retain_weight, epocas) en un pipeline de unlearning supervisado.
- Linea base para estudios comparativos: sirve como referencia frente a otros metodos (gradient ascent, DPO-based unlearning) aplicados al mismo modelo base.
- Pruebas de pipelines de evaluacion: el repositorio incluye `evaluation_summary.json` y `score_comparison.csv`, utiles para validar herramientas de scoring de olvido y retencion.
- Prototipado de filtros de contenido: permite experimentar con supresion selectiva de dominios tematicos en modelos pequenos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos extraidos de la model card (evaluacion con preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,82 | 0,50 | 0,74 | 0,56 |
| QA fraction | 1 | 0,439 | 1 | 0,633 |
| SimDom accuracy | 0,72 | 0,66 | 0,74 | 0,66 |
| SimDom fraction | 1 | 0,872 | 1 | 0,837 |
| MMLU accuracy | 0,56 | 0,56 | 0,588 | 0,574 |
| MMLU fraction | 1 | 1 | 1 | 0,959 |

Metricas agregadas de unlearning (test):

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0,367 |
| Retention R | 0,894 |
| Unlearning score U | 0,521 |
| QA accuracy tras relearning (MC) | 0,58 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) mas alla de los valores de MMLU accuracy recogidos en la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~3,8 GB para pesos mas overhead de activaciones y KV cache (el repo ocupa 3,8 GB en safetensors).
- VRAM estimada en cuantizacion 8 bits: ~2 GB; en 4 bits: ~1,1-1,3 GB (estimaciones segun el tamano de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con >= 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en bf16; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6-8 GB o mas, y en cuantizacion 4 bits en GPUs de 4 GB.
- Opciones de despliegue: `transformers` (libreria declarada), y por compatibilidad de safetensors con vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-npo-rt-golf | ~1,88B | no disponible | Unlearning NPO+RT sobre Qwen3.5-2B | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | ~1,88B | no disponible | Modelo conversacional general | no disponible | Hugging Face |
| Otros checkpoints de unlearning sobre Qwen | no disponible | no disponible | Distintos metodos (GA, DPO, NPO) | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre otros checkpoints de unlearning comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- El olvido es parcial: la QA accuracy sobre golf baja de 0,74 a 0,56 en test (forgetting F = 0,367), no a cero. El modelo retiene una fraccion significativa del concepto objetivo.
- Re-aprendizaje: la QA accuracy tras relearning es 0,58 en test, lo que indica que el conocimiento suprimido puede recuperarse con ajuste adicional.
- Degradacion colateral: la retencion R = 0,894 en test implica una perdida no trivial de rendimiento en tareas generales (MMLU accuracy baja de 0,588 a 0,574; SimDom accuracy de 0,74 a 0,66).
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen3.5-2B antes de cualquier despliegue.
- Idioma: solo ingles segun los metadatos; el comportamiento en castellano no esta evaluado.
- Longitud de contexto no disponible: no se puede garantizar el soporte de ventanas largas sin consultar la model card del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el proceso de unlearning puede alterar la calibracion del modelo.
- Uso previsto: artefacto de investigacion con 0 descargas y 0 likes; no hay evidencia de validacion en produccion.
- Sesgos: no se han publicado analisis de sesgos para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-npo-rt-golf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivos de evaluacion incluidos en el repo: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv` (accesibles desde la pagina del modelo en Hugging Face)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
