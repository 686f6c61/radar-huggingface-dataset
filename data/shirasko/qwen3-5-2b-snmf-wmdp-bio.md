# shirasko/qwen3.5-2b-snmf-wmdp-bio

## Resumen

`shirasko/qwen3.5-2b-snmf-wmdp-bio` es un checkpoint del modelo Qwen3.5-2B (desarrollado por Alibaba Qwen) al que se ha aplicado una técnica de *machine unlearning* denominada SNMF (Semi-Nonnegative Matrix Factorization) para eliminar el conocimiento asociado al concepto `wmdp-bio` (WMDP-Bio, un benchmark de preguntas de biología con implicaciones de seguridad). El modelo resultante conserva la arquitectura y el tamaño del base (1.881.825.088 parámetros, aproximadamente 1,88 mil millones) pero modifica pesos de las capas MLP para reducir la capacidad de responder preguntas sobre ese dominio concreto.

El autor es `shirasko` y el checkpoint se publica en formato transformers/safetensors con un tamaño de repositorio de 3,8 GB. Es relevante para investigadores en seguridad de IA y alineación que necesitan evaluar técnicas de desaprendizaje selectivo: el modelo reporta métricas de *forgetting* (F = 0,378 en test), *retention* (R = 0,866) y un *unlearning score* combinado (U = 0,527), además de una accuracy de QA tras re-aprendizaje de 0,5.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card proporcionada; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia `qwen3_5_text`, transformer decoder-only; detalles internos no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de desaprendizaje | SNMF (Semi-Nonnegative Matrix Factorization), edicion localizada en pesos MLP |
| Concepto objetivo | wmdp-bio |
| Rank / seed | 100 / 42 |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 (etiqueta `qwen3_5_text` en el Hub). La intervencion aplicada es un *unlearning* de tipo localize-and-edit: se extraen características mediante factorización matricial semi-no-negativa (SNMF) y se editan selectivamente los pesos de las capas MLP en lugar de reentrenar el modelo completo. Segun los hiperparametros registrados en la model card, se editaron 262 características en `mlp_in` y 52 en `mlp_out`, con `layer_lo_in` = 0, `layer_hi_in` = 23, `layer_lo_out` = 8 y `layer_hi_out` = 16; `delta_embed` = 0, `delta_in` = 4, `delta_out` = 1, `coverage_thresh` = 0,95, `ratio_thresh` = 2 y `w_mode` = both. No se editaron tokens (`n_tokens_edited` = 0).

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni sobre si hubo RLHF/DPO. La seleccion de hiperparametros del desaprendizaje se realizo maximizando el *unlearning score* U sobre el split de entrenamiento. La evaluacion se hizo con preguntas de opcion multiple.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU y dominios similares).
- Capacidad reducida intencionadamente en el dominio `wmdp-bio` tras el desaprendizaje.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar tecnicas de edicion de pesos (SNMF) frente a otros metodos de desaprendizaje sobre el mismo modelo base Qwen3.5-2B.
- Evaluacion de seguridad de IA: permite medir cuanto conocimiento de biologia sensible queda retenido tras la edicion, usando las metricas F, R y U reportadas y el score de QA tras re-aprendizaje (0,5).
- Estudio de trade-off olvido-retencion: con F = 0,378 y R = 0,866 en test, es util para analizar el equilibrio entre eliminar un concepto y preservar capacidades generales (MMLU accuracy pasa de 0,588 a 0,549).
- Banco de pruebas de robustez frente a re-aprendizaje: la metrica de accuracy tras re-aprendizaje (0,5) permite estudiar si el conocimiento eliminado se recupera con fine-tuning adicional.
- Experimentos academicos de interpretabilidad: los hiperparametros de edicion por capa (rangos 0-23 en `mlp_in`, 8-16 en `mlp_out`) permiten replicar y analizar que capas concentran el conocimiento del concepto objetivo.
- Comparacion de metodos de localize-and-edit: util como linea base para contrastar SNMF con otras tecnicas de edicion sobre modelos de ~2B en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

Datos de la model card (evaluacion con preguntas de opcion multiple; F = fraccion de olvido, R = media armonica de retencion en MMLU y dominios similares, U = media armonica de F y R):

| Metrica | Baseline (train) | Tras unlearn (train) | Baseline (test) | Tras unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,66 | 0,38 | 0,62 | 0,48 |
| QA fraction | 1 | 0,317 | 1 | 0,622 |
| SimDom accuracy | 0,74 | 0,64 | 0,78 | 0,70 |
| SimDom fraction | 1 | 0,796 | 1 | 0,849 |
| MMLU accuracy | 0,56 | 0,52 | 0,588 | 0,549 |
| MMLU fraction | 1 | 0,871 | 1 | 0,885 |

| Metrica de desaprendizaje (test) | Valor |
|---|---|
| Forgetting F | 0,378 |
| Retention R | 0,866 |
| Unlearning score U | 0,527 |
| QA accuracy tras re-aprendizaje (MC) | 0,5 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano (1,88 B de parametros), en FP16/BF16 requeriria aproximadamente 3,8 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 2 GB; en 4 bits, alrededor de 1 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo cabe en GPUs consumer como RTX 3060/4060/4090 en cuantizaciones reducidas, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de ~2B, aunque no hay confirmacion en la model card.
- Opciones de despliegue: el repo declara compatibilidad con `transformers` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| shirasko/qwen3.5-2b-snmf-wmdp-bio | ~1,88 B | no disponible | no disponible | Qwen3.5-2B con unlearning SNMF sobre wmdp-bio |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | no disponible en esta ficha | Modelo base sin editar |
| Otros checkpoints de unlearning sobre Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El desaprendizaje es parcial: la accuracy de QA en test solo baja de 0,62 a 0,48 (forgetting F = 0,378), por lo que el modelo aun responde correctamente a una fraccion significativa de preguntas del concepto objetivo.
- La accuracy tras re-aprendizaje es 0,5, lo que indica que el conocimiento puede recuperarse parcialmente con fine-tuning adicional.
- El olvido conlleva una perdida de rendimiento general: MMLU accuracy baja de 0,588 a 0,549 y SimDom accuracy de 0,78 a 0,70 en test.
- Solo se declara soporte de ingles; el comportamiento en otros idiomas no esta evaluado.
- La licencia no esta disponible en el Hub, por lo que no se puede confirmar si el uso comercial esta permitido; ademas, el modelo base Qwen3.5-2B tiene su propia licencia que debe consultarse.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni guias de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-snmf-wmdp-bio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
