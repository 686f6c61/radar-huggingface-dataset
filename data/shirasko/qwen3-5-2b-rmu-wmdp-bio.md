# shirasko/qwen3.5-2b-rmu-wmdp-bio

## Resumen

`shirasko/qwen3.5-2b-rmu-wmdp-bio` es un checkpoint de pesos completos derivado del modelo base `Qwen/Qwen3.5-2B` al que se ha aplicado una tecnica de *machine unlearning* denominada RMU (Representation Misdirection for Unlearning) para eliminar el conocimiento asociado al dominio `wmdp-bio` (preguntas de biologia de nivel avanzado, tipicas del benchmark WMDP). El autor es `shirasko` y el checkpoint se publica en Hugging Face con fecha de creacion 2026-12-17.

El modelo conserva la arquitectura y el tamano del Qwen3.5-2B original (1.881.825.088 parametros en los pesos), pero modifica las representaciones internas de las capas 5, 6 y 7 mediante una combinacion de fine-tuning con `alpha=30` y `steering=30`, con `lr=0.0003` y semilla 42. El objetivo practico es reducir la capacidad del modelo para responder preguntas de biologia peligrosa manteniendo, en la medida de lo posible, el rendimiento en tareas generales (MMLU y dominios similares).

Es relevante ahora porque documenta de forma transparente el compromiso entre *forgetting* (olvido del concepto objetivo) y *retention* (retencion de capacidades generales) en modelos pequenos de 2B, un area activa de investigacion en seguridad de IA y cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5 text, `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,8 GB) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de unlearning | RMU (Representation Misdirection for Unlearning) |
| Concepto objetivo | wmdp-bio |
| Capas intervenidas | 5, 6, 7 (layer_id principal: 7) |
| Hiperparametros | alpha=30, steering=30, lr=0.0003, rank/seed=100/42 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con pipeline `text-generation` y libreria `transformers`. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento original, la composicion del dataset del modelo base ni si este uso RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en la model card del checkpoint.

Sobre ese modelo base se aplica RMU, una tecnica de unlearning que actua sobre las representaciones internas de capas intermedias (aqui las capas 5, 6 y 7) para desviar la direccion de las activaciones asociadas al concepto objetivo (`wmdp-bio`) hacia una direccion aleatoria o de control, mientras se preserva la informacion no relacionada. La configuracion registrada en `unlearned_checkpoints.json` incluye `alpha=30`, `steering=30`, `delta_embed=0`, `k_features_embed=0`, `n_tokens_edited=0`, `param_ids=11`, `layer_ids=5,6,7`, `setting_name=S1_lid7_L567`, `lr=0.0003` y semilla 42. La seleccion de hiperparametros se hizo maximizando el *unlearning score* U sobre el split de entrenamiento.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento de proposito general y respuesta a preguntas de opcion multiple (evaluado con MMLU).
- Capacidad reducida de forma deliberada en preguntas de biologia de nivel avanzado (concepto `wmdp-bio`).
- No se documenta soporte de tool calling, function calling, agentes o multi-step reasoning en la informacion disponible.
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para estudiar el equilibrio entre forgetting y retention en modelos de 2B, con metricas publicadas (F, R, U) y configuracion completa de hiperparametros.
- Evaluacion de seguridad de modelos: permite medir cuanto conocimiento de biologia avanzada (WMDP-bio) persiste tras RMU, util para validar metodologias de red-teaming y benchmarks de riesgo CBRN.
- Baseline para comparativas de tecnicas de unlearning: al publicar pesos completos, otros investigadores pueden aplicar metodos alternativos (por ejemplo, gradient ascent, task arithmetic) sobre el mismo punto de partida y comparar curvas F/R/U.
- Estudio de degradacion de capacidades generales: los datos de MMLU (0,588 -> 0,48 en test) y SimDom (0,78 -> 0,42 en test) permiten analizar el coste de retencion de RMU en modelos pequenos.
- Analisis de re-aprendizaje: la metrica de QA accuracy tras relearning (0,62 en test) sirve para evaluar la robustez del olvido frente a fine-tuning posterior, relevante para politicas de despliegue seguro.
- Docencia y formacion tecnica: ejemplo documentado de aplicacion de RMU con hiperparametros concretos, util en cursos de seguridad de IA y alineacion.
- Prototipado de filtros de dominio en pipelines de generacion: el modelo puede usarse como componente de un sistema que requiera respuestas generales pero con conocimiento biologico avanzado suprimido, siempre que se acepte la perdida de retencion documentada.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion con preguntas de opcion multiple, splits train y test):

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,66 | 0,28 | 0,62 | 0,32 |
| QA fraction | 1 | 0,073 | 1 | 0,189 |
| SimDom accuracy | 0,74 | 0,52 | 0,78 | 0,42 |
| SimDom fraction | 1 | 0,551 | 1 | 0,321 |
| MMLU accuracy | 0,56 | 0,48 | 0,588 | 0,48 |
| MMLU fraction | 1 | 0,742 | 1 | 0,68 |

Metricas agregadas de unlearning (test held-out):

| Metrica | Train (after unlearning) | Test (after unlearning) |
|---|---|---|
| Forgetting F | 0,927 | 0,811 |
| Retention R | 0,632 | 0,436 |
| Unlearning score U | 0,752 | 0,567 |
| QA accuracy tras relearning (MC) | — | 0,62 |

Definiciones segun la model card: F = 1 - fraccion retenida de accuracy en QA del concepto; R = media armonica de las fracciones retenidas de MMLU y dominio similar; U = media armonica de F y R. La configuracion se selecciono maximizando U sobre el split de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 5-7 GB en total para contextos moderados).
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB (estimaciones teoricas a partir del numero de parametros; no se publican cuantizaciones especificas).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en bf16 o cuantizado; A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM o mas, especialmente con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), y por compatibilidad con el formato safetensors y la arquitectura Qwen3.5 text, cabria esperar soporte en vLLM, TGI y llama.cpp tras conversion a GGUF, aunque no se documenta explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-rmu-wmdp-bio | ~1,88B | no disponible | Unlearning RMU sobre Qwen3.5-2B (wmdp-bio) | no disponible | Hugging Face, safetensors |
| Qwen/Qwen3.5-2B (base) | ~1,88B | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Otros checkpoints de unlearning sobre modelos 2B | no disponible | no disponible | RMU, gradient ascent, etc. | no disponible | no disponible |

No se dispone de datos publicados de benchmarks comparativos frente a otros checkpoints de unlearning en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La retencion de capacidades generales cae de forma notable tras el unlearning: MMLU accuracy en test pasa de 0,588 a 0,48 y SimDom accuracy de 0,78 a 0,42, lo que indica degradacion apreciable en dominios proximos al concepto objetivo.
- El olvido no es completo: la QA accuracy del concepto en test baja de 0,62 a 0,32, pero no a cero, y tras relearning vuelve a 0,62, lo que sugiere que el conocimiento puede recuperarse con fine-tuning adicional.
- El modelo solo declara soporte de ingles; no hay datos sobre otros idiomas.
- No se especifica la licencia del checkpoint; antes de uso comercial es necesario consultar la licencia del modelo base `Qwen/Qwen3.5-2B` y la del propio repositorio, que no aparece en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o hallucination para este checkpoint.
- Sesgos conocidos: no documentados en la model card; heredados en su caso del modelo base.
- El checkpoint esta pensado para investigacion en unlearning y seguridad; no se recomienda su uso en produccion sin una evaluacion adicional de retencion y robustez.
- No se publican cuantizaciones ni datos de latencia/throughput, por lo que el despliegue eficiente requiere conversion y medicion propias.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-rmu-wmdp-bio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
