# shirasko/qwen3.5-2b-crisp-wmdp-bio

## Resumen

`shirasko/qwen3.5-2b-crisp-wmdp-bio` es un adaptador LoRA de tipo PEFT publicado por el usuario shirasko sobre el modelo base `Qwen/Qwen3.5-2B`. No es un modelo de proposito general, sino un checkpoint resultante de un experimento de *machine unlearning*: se aplica el metodo CRISP (Concept Removal via Interpretable Sparse Projections) para eliminar del modelo el conocimiento asociado al dominio `wmdp-bio` (preguntas de biologia del benchmark WMDP, orientado a riesgos de armas de destruccion masiva y bioseguridad).

El interes es metodologico y de investigacion en seguridad de IA: el adaptador busca reducir la precision del modelo en preguntas del concepto objetivo manteniendo el rendimiento en dominios generales (MMLU y dominios similares). En el conjunto de test, la fraccion de acierto en QA del concepto cae del 100 % al 56,8 % (precision de 0,62 a 0,46), mientras que la retencion en MMLU se mantiene en 0,938 y en dominios similares en 1,0.

El repositorio es minimo (0,0 GB segun Hugging Face, sin descargas ni likes en el momento de la consulta) y contiene principalmente metadatos y resultados de evaluacion, no pesos completos del modelo. La licencia no esta declarada en la informacion disponible, lo que impide asumir derechos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-2B; metodo CRISP de proyecciones dispersas interpretables |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene ~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Rank LoRA | 4 (configuracion final); el campo `Rank / seed` de la model card indica 100 / 42 |
| Seed | 42 |
| Biblioteca | peft |
| Modelo base | Qwen/Qwen3.5-2B |
| Concepto objetivo | wmdp-bio |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 entrenado con el metodo CRISP (*Concept Removal via Interpretable Sparse Projections*). La configuracion de desaprendizaje registrada en `unlearned_checkpoints.json` incluye: `alpha` = 10, `delta_embed` = 0, `k_features` = 10, `k_features_embed` = 0, `layer_lo` = 4, `layer_hi` = 14, `layer_step` = 2, `lora_rank` = 4, `lr` = 0,0005, `n_tokens_edited` = 0 y `num_epochs` = 2. La seleccion de hiperparametros se realizo maximizando la puntuacion de desaprendizaje U sobre el split de entrenamiento.

La evaluacion se hizo con preguntas de opcion multiple. Se definen tres metricas: *forgetting* F = 1 - fraccion retenida de precision en QA del concepto; *retention* R = media armonica de las fracciones retenidas de MMLU y de dominios similares; y *unlearning score* U = media armonica de F y R. Tambien se midio la precision tras re-aprendizaje (*relearning*) en opcion multiple. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion en ingles, heredadas del modelo base Qwen3.5-2B.
- Evaluacion en tareas de opcion multiple (formato usado en los experimentos de desaprendizaje).
- Reduccion experimental de la precision en el dominio `wmdp-bio` (bioseguridad) sin degradacion apreciable en MMLU ni en dominios similares.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion en *machine unlearning*: servir como punto de partida reproducible para comparar metodos de eliminacion de conceptos sobre un modelo de 2B, usando las metricas F, R y U documentadas.
- Auditoria de seguridad de modelos: evaluar si un adaptador CRISP reduce de forma medible la precision en preguntas de bioseguridad (WMDP-bio) frente al modelo base, con los datos de test ya publicados.
- Estudio de retencion de capacidades generales: comprobar el impacto del desaprendizaje en MMLU (fraccion retenida 0,938 en test) y en dominios similares (1,0) para calibrar el compromiso entre olvido y retencion.
- Analisis de robustez frente a re-aprendizaje: usar el dato de precision tras relearning (0,62 en opcion multiple) para estudiar si el conocimiento eliminado se recupera con fine-tuning posterior.
- Base para experimentos de adaptadores LoRA de bajo rango: el rango 4 y los hiperparametros documentados permiten reproducir o variar la configuracion en entornos con recursos limitados.
- Docencia y divulgacion tecnica: ilustrar el flujo completo de un experimento de desaprendizaje (seleccion de hiperparametros, evaluacion train/test, comparacion baseline vs. unlearned) con artefactos JSON y CSV incluidos en el repositorio.

## Benchmarks y rendimiento

Resultados de evaluacion en opcion multiple (train y test), segun `evaluation/score_comparison.csv` y la model card:

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,66 | 0,54 | 0,62 | 0,46 |
| QA fraction | 1 | 0,707 | 1 | 0,568 |
| SimDom accuracy | 0,74 | 0,74 | 0,78 | 0,78 |
| SimDom fraction | 1 | 1 | 1 | 1 |
| MMLU accuracy | 0,56 | 0,50 | 0,588 | 0,567 |
| MMLU fraction | 1 | 0,806 | 1 | 0,938 |

Metricas de desaprendizaje (test tras desaprendizaje):

| Metrica | Train | Test |
|---|---|---|
| Forgetting F | 0,293 | 0,432 |
| Retention R | 0,893 | 0,968 |
| Unlearning score U | 0,441 | 0,598 |
| QA accuracy tras relearning (MC) | — | 0,62 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre un modelo de ~2B, la huella depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (la model card solo indica la biblioteca `peft`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-crisp-wmdp-bio | Adaptador LoRA sobre Qwen3.5-2B | No disponible | Desaprendizaje CRISP (wmdp-bio) | No disponible | Hugging Face (0 descargas, 0 likes en la consulta) |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | No disponible | Modelo de proposito general | No disponible | Hugging Face |
| Otros adaptadores de desaprendizaje sobre modelos de ~2B | No disponible | No disponible | Desaprendizaje con LoRA | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El adaptador solo reduce parcialmente la precision en el concepto objetivo: en test la fraccion de acierto en QA baja a 0,568 (forgetting F = 0,432), por lo que el conocimiento no se elimina por completo.
- La precision tras re-aprendizaje (0,62 en opcion multiple) sugiere que el conocimiento eliminado puede recuperarse con fine-tuning posterior.
- Licencia no declarada: no se puede asumir uso comercial ni redistribucion sin consultar al autor y al modelo base.
- Idioma limitado al ingles segun la model card.
- Repositorio sin descargas ni likes y de tamano 0,0 GB: no esta claro que incluya los pesos del adaptador; los archivos listados son metadatos y resultados de evaluacion.
- El campo `Rank / seed` de la model card indica 100 / 42, mientras que la configuracion de desaprendizaje indica `lora_rank` = 4; esta discrepancia debe verificarse antes de reproducir el experimento.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; heredados en parte del modelo base.
- No se documentan requisitos de hardware, cuantizacion ni despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-wmdp-bio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
