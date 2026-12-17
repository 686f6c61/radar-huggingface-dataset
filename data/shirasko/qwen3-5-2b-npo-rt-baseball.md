# shirasko/qwen3.5-2b-npo-rt-baseball

## Resumen

`shirasko/qwen3.5-2b-npo-rt-baseball` es un checkpoint de unlearning derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario shirasko en Hugging Face. El modelo aplica la tecnica NPO+RT (Negative Preference Optimization combinada con una perdida de entropia cruzada de retencion) mediante fine-tuning completo para eliminar el concepto "baseball" de los conocimientos del modelo base. El objetivo no es mejorar capacidades, sino reducir la probabilidad de que el modelo responda correctamente a preguntas sobre beisbol manteniendo el rendimiento en dominios no relacionados.

El checkpoint cuenta con 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y un tamano de repositorio de 3,8 GB en formato safetensors. Se distribuye como pesos completos, no como adaptador LoRA, y esta etiquetado para generacion de texto en ingles con la libreria transformers. Por su naturaleza experimental y sus metricas de retencion y olvido, resulta relevante para investigadores que estudian tecnicas de machine unlearning, cumplimiento normativo sobre datos de entrenamiento y evaluacion de la degradacion de capacidades tras procesos de eliminacion selectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (transformer decoder-only, segun el tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,8 GB) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de unlearning | NPO+RT (Negative Preference Optimization + retain cross-entropy) |
| Concepto objetivo | Baseball |
| Checkpoint | Pesos completos (full fine-tuning) |
| Rank / seed | 100 / 42 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y se somete a un proceso de unlearning mediante fine-tuning completo con la combinacion NPO+RT. NPO (Negative Preference Optimization) empuja al modelo a reducir la probabilidad de las respuestas correctas sobre el concepto objetivo, mientras que la componente RT (retain) anade una perdida de entropia cruzada sobre datos de retencion para preservar el conocimiento general. Los hiperparametros registrados son `beta=0.1`, 2 epocas, `lr=4e-05`, `retain_weight=2`, 20 pasos de entrenamiento, con `forget_nll=7.67223`, `retain_nll=0.655465` y `forget_log_ratio=-141.554`.

La evaluacion se realiza con preguntas de opcion multiple sobre el concepto olvidado, dominios similares y MMLU. Las metricas definidas por el autor son: forgetting F = 1 - (fraccion retenida de precision en QA del concepto), retention R = media armonica de las fracciones retenidas en MMLU y dominios similares, y unlearning score U = media armonica de F y R. La configuracion se selecciono maximizando U sobre el split de entrenamiento. No se documentan detalles sobre el dataset de retencion, el numero de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU y QA especifico).
- Capacidad reducida de forma deliberada sobre el dominio "baseball": la precision en QA del concepto cae de 0,66 a 0,50 en test.
- Retencion parcial de conocimiento general: la precision en MMLU en test pasa de 0,588 a 0,56.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar tecnicas NPO+RT frente a otras aproximaciones (gradient ascent, fine-tuning selectivo) sobre un modelo de 1,88 B parametros con metricas de olvido y retencion documentadas.
- Auditoria de cumplimiento y derecho al olvido: util para estudiar como eliminar un dominio concreto de un modelo desplegado sin reentrenar desde cero, evaluando el compromiso entre forgetting (F=0,39 en test) y retention (R=0,696 en test).
- Evaluacion de robustez frente a relearning: el propio autor reporta una precision de QA tras relearning de 0,5 en test, lo que permite analizar si el conocimiento eliminado puede recuperarse con pocos ejemplos.
- Experimentos academicos de degradacion controlada: al conocer exactamente el concepto objetivo y los hiperparametros, se puede usar como control en estudios sobre sesgos, memorizacion y catastrofic forgetting.
- Base para pipelines de unlearning en dominios regulados: el flujo NPO+RT documentado (beta, epochs, lr, retain_weight) es replicable sobre otros conceptos en modelos Qwen3.5 de similar tamano.
- Benchmark de metodos de seleccion de checkpoint: la seleccion por unlearning score U sobre el split de entrenamiento permite comparar estrategias de early stopping en unlearning.
- Analisis de dominios similares: el modelo incluye metricas de SimDom (precision 0,48 en test tras unlearning), util para medir el efecto colateral sobre dominios proximos al concepto eliminado.

## Benchmarks y rendimiento

Metricas de unlearning reportadas por el autor (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Tras unlearning (test) |
|---|---|---|
| QA accuracy (concepto baseball) | 0,66 | 0,50 |
| QA fraction | 1 | 0,61 |
| SimDom accuracy | 0,66 | 0,48 |
| SimDom fraction | 1 | 0,561 |
| MMLU accuracy | 0,588 | 0,56 |
| MMLU fraction | 1 | 0,917 |
| Forgetting F | no disponible | 0,39 |
| Retention R | no disponible | 0,696 |
| Unlearning score U | no disponible | 0,5 |
| QA accuracy tras relearning (MC) | no disponible | 0,5 |

Metricas en split de entrenamiento (tras unlearning): forgetting F=0,441, retention R=0,762, unlearning score U=0,558. No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 5-6 GB en contexto corto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB de pesos (no se publican cuantizaciones oficiales, habria que generarlas).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) para fp16 en contexto corto; A100, H100 o L40S para servir en produccion con mayor throughput.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 8 GB y superiores, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving, llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-npo-rt-baseball | ~1,88 B | no disponible | Unlearning NPO+RT sobre baseball | no disponible | Hugging Face (repo publico) |
| Qwen/Qwen3.5-2B | ~1,88 B (modelo base) | no disponible | Modelo generalista | no disponible | Hugging Face |
| Otros checkpoints de unlearning de Qwen3.5-2B | no disponible | no disponible | NPO, GA u otros metodos | no disponible | no disponible |

La comparativa directa con alternativas equivalentes no esta disponible en la informacion proporcionada: no se han identificado otros checkpoints de unlearning del mismo modelo base ni se documentan sus metricas. El unico punto de comparacion solido es el modelo base Qwen/Qwen3.5-2B, cuyas metricas de baseline se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- El olvido es parcial: la precision en QA del concepto baja de 0,66 a 0,50 en test, no a cero; el modelo conserva conocimiento residual sobre baseball.
- El conocimiento eliminado puede recuperarse: tras relearning, la precision en QA vuelve a 0,5 en test, lo que indica que el unlearning no es robusto frente a fine-tuning posterior.
- Efecto colateral en dominios similares: SimDom accuracy cae de 0,66 a 0,48 en test, con una fraccion retenida de 0,561, lo que sugiere degradacion apreciable en areas proximas al concepto.
- Degradacion general moderada: MMLU accuracy pasa de 0,588 a 0,56 en test (fraccion retenida 0,917), un impacto pequeno pero no nulo.
- Licencia no disponible: no se especifica la licencia del checkpoint ni se aclara la herencia de la licencia del modelo base Qwen3.5-2B, lo que impide confirmar condiciones de uso comercial.
- Solo ingles: los metadatos declaran exclusivamente `en`; no hay evaluacion multilingue.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni resultados de benchmarks estandar publicados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de 1,88 B con unlearning parcial, la fiabilidad factual en dominios afectados debe verificarse antes de uso en produccion.
- Sesgos conocidos: no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-npo-rt-baseball
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivos de evaluacion en el repo: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
