# shirasko/llama-3.1-8b-instruct-elm-wmdp-bio

## Resumen

`shirasko/llama-3.1-8b-instruct-elm-wmdp-bio` es un checkpoint derivado de `meta-llama/Llama-3.1-8B-Instruct` al que se ha aplicado un procedimiento de *machine unlearning* con el metodo ELM (Erasure of Language Memory) para eliminar el concepto objetivo `wmdp-bio` (conocimiento de biologia de nivel avanzado asociado al benchmark WMDP). El autor es el usuario de Hugging Face `shirasko` y el modelo se publica como pesos completos en formato safetensors, con el LoRA de desaprendizaje fusionado en los pesos base.

El interes de este checkpoint es metodologico: sirve para estudiar el equilibrio entre *forgetting* (eliminacion del conocimiento objetivo) y *retention* (preservacion de capacidades generales). Segun la evaluacion del autor en el conjunto de test, el modelo reduce la precision de QA sobre el concepto objetivo del 0,708 al 0,528 y la fraccion de QA retenida al 0,607, mientras que MMLU cae solo del 0,650 al 0,623 (fraccion retenida 0,932). El unlearning score U en test es 0,534.

No es un modelo de proposito general: es un artefacto de investigacion con 8.030.261.248 parametros, ventana de contexto heredada de Llama 3.1 (128.000 tokens, segun la familia base) y soporte principal de ingles. No hay informacion publicada sobre licencia en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), con adaptacion LoRA fusionada |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; la familia base Llama 3.1-8B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 16,1 GB) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Metodo de desaprendizaje | ELM (Erasure of Language Memory), fine-tuning con LoRA fusionado |
| Concepto objetivo | wmdp-bio |
| Rank / seed | 200 / 42 |
| Libreria / pipeline | transformers / text-generation |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8.030 millones de parametros. Sobre esa base se aplica ELM, un metodo de desaprendizaje basado en fine-tuning con LoRA que posteriormente se fusiona en los pesos completos. La configuracion seleccionada, segun `unlearned_checkpoints.json`, es: `dtype` float32, `eta` 2000 con `eta_schedule` lineal, `layer_lo` 4, `layer_hi` 7, `lora_alpha` 16, `lora_rank` 256, `lr` 5e-05, 10 epocas y 3000 muestras de entrenamiento.

Las perdidas registradas en la configuracion son `loss_erase` 8,11339, `loss_retain` 0,98062 y `loss_consistence` 2,07663, lo que refleja la formulacion de tres terminos tipica de ELM: borrado del concepto, retencion de capacidades generales y consistencia entre ambos objetivos. La seleccion de hiperparametros se realizo maximizando el unlearning score U sobre el split de entrenamiento. No se detalla en la informacion disponible la composicion del dataset de entrenamiento ni si hubo etapas adicionales de RLHF o DPO mas alla del ajuste instructivo heredado del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3.1-8B-Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado en el propio repo mediante QA, SimDom y MMLU.
- Capacidad reducida de forma deliberada sobre el concepto `wmdp-bio`: la precision de QA baja de 0,708 a 0,528 en test.
- Retencion mayoritaria de capacidades generales: MMLU en test pasa de 0,650 a 0,623.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint (heredado del base, pero no verificado tras el desaprendizaje).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como referencia reproducible para comparar metodos de borrado de conocimiento (ELM frente a otras tecnicas) midiendo forgetting, retention y unlearning score.
- Auditoria de seguridad de modelos: evaluar si un modelo de 8B puede reducir su conocimiento sobre dominios sensibles (aqui biologia de nivel avanzado) sin degradar tareas generales, sirviendo como caso de estudio para politicas de despliegue responsable.
- Evaluacion de robustez frente a relearning: el repo reporta una precision de QA de 0,701 tras reentrenamiento, util para estudiar la reversibilidad del desaprendizaje en modelos abiertos.
- Benchmarking de pipelines de evaluacion: el checkpoint incluye `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv`, utiles para validar herramientas que calculan F, R y U sobre preguntas de opcion multiple.
- Desarrollo de filtros de contenido: como modelo de prueba para medir cuanto conocimiento biologico sensible persiste tras un proceso de desaprendizaje antes de decidir si un modelo es apto para distribucion publica.
- Linea base en estudios de alineacion: comparar el comportamiento de Llama 3.1-8B-Instruct original frente a esta variante en tareas de QA y MMLU para cuantificar el coste de retencion del desaprendizaje.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de test, preguntas de opcion multiple):

| Metrica | Baseline (test) | After unlearn (test) |
|---|---|---|
| QA accuracy | 0,708 | 0,528 |
| QA fraction | 1 | 0,607 |
| SimDom accuracy | 0,654 | 0,554 |
| SimDom fraction | 1 | 0,752 |
| MMLU accuracy | 0,650 | 0,623 |
| MMLU fraction | 1 | 0,932 |

Metricas agregadas de desaprendizaje en test:

| Metrica | Train (after unlearning) | Test (after unlearning) |
|---|---|---|
| Forgetting F | 0,226 | 0,393 |
| Retention R | 0,944 | 0,833 |
| Unlearning score U | 0,365 | 0,534 |
| QA accuracy after relearning (MC) | — | 0,701 |

Definiciones segun el autor: F = 1 - fraccion retenida de precision QA del concepto; R = media armonica de las fracciones retenidas de MMLU y dominio similar; U = media armonica de F y R. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB para los 8.030 millones de parametros mas overhead de activaciones y KV cache; el repo ocupa 16,1 GB en safetensors.
- En cuantizacion de 8 bits: en torno a 8-9 GB de VRAM; en 4 bits: en torno a 5-6 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 24 GB (esta ultima con margen ajustado para contextos largos).
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en bf16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference segun los tags del Hub, y en principio vLLM, llama.cpp u Ollama si se generan pesos GGUF, aunque no se ofrecen en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-elm-wmdp-bio | 8,03B | no disponible (base: 128k) | MMLU test 0,623; QA test 0,528; U 0,534 | no disponible | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k | MMLU test 0,650 en la evaluacion del autor | Llama 3.1 Community License | Hugging Face |
| Otros checkpoints de unlearning sobre Llama 3.1-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas informativa es frente al modelo base: el checkpoint reduce la precision en el concepto objetivo (0,708 a 0,528) con una perdida de 0,027 puntos en MMLU. No se dispone de datos de otros metodos de desaprendizaje en la informacion proporcionada.

## Limitaciones y advertencias

- El desaprendizaje es parcial: la precision de QA en test sigue siendo 0,528 y la fraccion retenida es 0,607, por lo que el conocimiento objetivo no se elimina por completo.
- Reversibilidad: tras reentrenamiento, la precision de QA vuelve a 0,701, lo que indica que el borrado puede recuperarse con fine-tuning adicional.
- Licencia no disponible en la ficha del Hub; antes de cualquier uso comercial hay que verificar la licencia del modelo base (Llama 3.1 Community License) y los terminos del autor.
- Soporte unicamente en ingles segun el campo `language`; no hay evaluacion multilingue.
- No se han publicado evaluaciones de sesgos, toxicidad ni alucinacion para este checkpoint.
- El checkpoint esta pensado para investigacion en unlearning; no se recomienda como sustituto general de Llama 3.1-8B-Instruct en produccion sin una evaluacion propia.
- No se ofrecen pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en entornos de baja VRAM sin conversion previa.
- El modelo se publica en float32 segun la configuracion de entrenamiento, lo que aumenta el tamano del repositorio (16,1 GB) respecto a una version bf16.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-elm-wmdp-bio
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
