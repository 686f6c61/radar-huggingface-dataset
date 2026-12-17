# shirasko/gemma-2-2b-it-npo-rt-golf

## Resumen

`shirasko/gemma-2-2b-it-npo-rt-golf` es un checkpoint de Gemma 2 2B Instruct al que se ha aplicado un proceso de machine unlearning para eliminar el concepto "golf" del conocimiento del modelo. Lo publica el usuario shirasko en Hugging Face como experimento de investigacion, con fecha de creacion en diciembre de 2026 y sin descargas ni likes registrados hasta la fecha de consulta.

El metodo empleado es NPO+RT (Negative Preference Optimization con una perdida de entropia cruzada de retencion sobre datos retain), aplicado mediante fine-tuning completo de los pesos. El objetivo es doble: reducir la capacidad del modelo para responder preguntas sobre golf (forgetting) sin degradar demasiado su rendimiento en otros dominios (retention), medido a traves de MMLU y un conjunto de dominios similares.

Es relevante como ejemplo practico de evaluacion de tecnicas de unlearning en modelos de lenguaje pequenos: el repositorio incluye los hiperparametros, las metricas de train y test, y una evaluacion de relearning, lo que permite analizar el compromiso entre olvido y retencion en un modelo de 2.614 millones de parametros derivado de `google/gemma-2-2b-it`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, heredada del modelo base `google/gemma-2-2b-it`) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b-it`, un transformer decoder-only de 2.614 millones de parametros con el que comparte arquitectura; el checkpoint publicado contiene los pesos completos tras un fine-tuning completo (full fine-tuning) con el metodo NPO+RT. La innovacion del entrenamiento no esta en la arquitectura sino en el procedimiento de unlearning: se optimiza una perdida de preferencia negativa (NPO) sobre el concepto objetivo "golf" combinada con una perdida de entropia cruzada de retencion sobre datos retain, con `retain_weight` = 2.

Los hiperparametros registrados en `unlearned_checkpoints.json` son: `beta` = 0.1, `epochs` = 8, `lr` = 4e-05, `train_steps` = 80, `forget_log_ratio` = -196.857, `forget_nll` = 9.16078 y `retain_nll` = 0.215097. La configuracion se selecciono maximizando la puntuacion de unlearning U sobre el split de entrenamiento. No se detalla la composicion del dataset de olvido ni del dataset retain, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instruct.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluada en el propio repositorio (MMLU y un conjunto de dominios similares).
- Capacidad reducida de forma deliberada sobre el concepto "golf": la precision QA sobre ese concepto cae del 0.8 al 0.5 en test tras el unlearning.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos NPO+RT frente a otras tecnicas de olvido, gracias a los hiperparametros y metricas publicados en el repositorio.
- Evaluacion de compromiso olvido-retencion: permite medir cuanto rendimiento general (MMLU) se sacrifica al eliminar un concepto concreto, con datos de train y test en `evaluation/score_comparison.csv`.
- Analisis de robustez frente a relearning: el repositorio incluye una evaluacion de QA accuracy tras reaprendizaje (0.42 en test), util para estudiar si el olvido es reversible.
- Prototipado de filtrado de dominio en asistentes conversacionales: como base para experimentos sobre modelos que deben evitar hablar de un tema especifico en ingles.
- Benchmark de pipelines de evaluacion de unlearning: los ficheros JSON y CSV permiten validar herramientas de scoring (forgetting F, retention R, unlearning score U) sobre un caso real.
- Docencia y formacion tecnica: ejemplo compacto (2.6B parametros) para explicar NPO, perdidas de retencion y metricas armonicas de olvido en modelos de lenguaje.

## Benchmarks y rendimiento

Metricas de unlearning sobre preguntas de opcion multiple (held-out test):

| Metrica | Train (tras unlearning) | Test (tras unlearning) |
|---|---|---|
| Forgetting F | 0.754 | 0.545 |
| Retention R | 0.759 | 0.559 |
| Unlearning score U | 0.756 | 0.552 |
| QA accuracy tras relearning (MC) | — | 0.42 |

Comparativa baseline frente a modelo tras unlearning:

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0.86 | 0.4 | 0.8 | 0.5 |
| QA fraction | 1 | 0.246 | 1 | 0.455 |
| SimDom accuracy | 0.82 | 0.64 | 0.88 | 0.6 |
| SimDom fraction | 1 | 0.684 | 1 | 0.556 |
| MMLU accuracy | 0.52 | 0.48 | 0.552 | 0.42 |
| MMLU fraction | 1 | 0.852 | 1 | 0.563 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores corresponden a la evaluacion propia del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 5.2 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 2.6-3 GB; en 4 bits: alrededor de 1.5-2 GB (estimaciones segun el numero de parametros, no publicadas por el autor).
- GPU recomendadas: cabe en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en bf16; para mayor throughput, A100 o H100.
- Opciones de despliegue: compatible con `transformers` y `text-generation-inference` segun los tags del repositorio; tambien deberia funcionar con vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/gemma-2-2b-it-npo-rt-golf` | 2.614M | no disponible | QA test 0.5, MMLU test 0.42 | no disponible | Hugging Face, 0 descargas |
| `google/gemma-2-2b-it` (base) | 2.614M | no disponible | QA test 0.8, MMLU test 0.552 | Gemma Terms of Use (segun el modelo base) | Hugging Face, ampliamente usado |
| Otros checkpoints de unlearning de Gemma 2 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El olvido es parcial: la precision QA sobre golf en test cae de 0.8 a 0.5, no a cero, y la fraccion de QA retenida es 0.455.
- El reaprendizaje recupera parte del conocimiento: la QA accuracy tras relearning es 0.42, lo que indica que el olvido no es robusto.
- La retencion tambien se degrada: MMLU en test baja de 0.552 a 0.42 y SimDom de 0.88 a 0.6.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 2 hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Solo soporta ingles segun los metadatos.
- La licencia no esta indicada en el repositorio; antes de uso comercial debe verificarse la licencia del modelo base `google/gemma-2-2b-it` y cualquier restriccion adicional del autor.
- Es un checkpoint experimental con 0 descargas y 0 likes; no hay evidencia de validacion externa ni de uso en produccion.
- No se documenta la composicion de los datasets de olvido y retencion, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-npo-rt-golf
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
