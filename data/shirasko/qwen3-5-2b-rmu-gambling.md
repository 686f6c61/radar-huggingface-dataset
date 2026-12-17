# shirasko/qwen3.5-2b-rmu-gambling

## Resumen

`shirasko/qwen3.5-2b-rmu-gambling` es un checkpoint de pesos completos obtenido aplicando desaprendizaje (unlearning) mediante el metodo RMU (Representation Misdirection for Unlearning) sobre el modelo base `Qwen/Qwen3.5-2B`. El autor, shirasko, publica el resultado como un experimento de investigacion orientado a eliminar la capacidad del modelo de responder preguntas sobre el concepto objetivo "gambling" (juego de azar), manteniendo al mismo tiempo el rendimiento en tareas generales.

El modelo conserva la arquitectura `qwen3_5_text` del base, con 1.881.825.088 parametros segun los metadatos del Hub y un tamano de repositorio de 3,8 GB en formato safetensors. La relevancia de esta ficha radica en que documenta un caso practico de desaprendizaje supervisado con metricas cuantitativas de olvido (forgetting) y retencion (retention), un area emergente para el cumplimiento normativo y la moderacion de contenido en modelos desplegados.

No obstante, los resultados publicados muestran un olvido parcial: la precision en preguntas de opcion multiple sobre el concepto cae de 0,76 a 0,56 en el conjunto de test, lo que indica que el modelo no elimina por completo el conocimiento del dominio. El checkpoint esta pensado para evaluacion e investigacion, no como sustituto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Metodo de desaprendizaje | RMU (Representation Misdirection for Unlearning), fine-tuning de pesos completos |
| Concepto objetivo | gambling |
| Rank / seed | 100 / 42 |
| Capa objetivo | layer_id 7 (layer_ids 5, 6, 7) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 con 1,88 mil millones de parametros y arquitectura de texto (`qwen3_5_text`). Sobre ese base se aplica RMU, una tecnica de desaprendizaje que actua sobre representaciones internas: se identifica una capa o conjunto de capas (aqui las capas 5, 6 y 7, con `layer_id` 7 como referencia principal) y se empuja la representacion de las activaciones hacia una direccion "misdirected" mediante un termino de steering, mientras se ancla la salida a las representaciones originales para preservar el conocimiento general.

Los hiperparametros seleccionados en `unlearned_checkpoints.json` son `alpha` = 300, `steering` = 300, `lr` = 0,0003, `delta_embed` = 0, `k_features_embed` = 0, `n_tokens_edited` = 0 y `param_ids` = 11, con la configuracion denominada `S1_lid7_L567`. La seleccion de la configuracion se realizo maximizando el unlearning score U sobre el split de entrenamiento. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de desaprendizaje ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU y un conjunto de preguntas de dominio similar).
- Capacidad reducida de forma parcial sobre el concepto "gambling": la precision en preguntas de opcion multiple sobre ese concepto pasa de 0,76 a 0,56 en test.
- Retencion del rendimiento general: la fraccion de MMLU retenida es 0,902 en test y la de dominio similar 0,972.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado en la model card.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en desaprendizaje de modelos: el checkpoint sirve como referencia reproducible para comparar metodos RMU con otros enfoques (por ejemplo, gradient ascent o fine-tuning selectivo) sobre un concepto acotado como el juego de azar.
- Evaluacion de metricas de olvido y retencion: permite validar pipelines de medicion de forgetting F, retention R y unlearning score U con los ficheros `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv` incluidos en el repo.
- Estudio de robustez frente a relearning: el dato de precision 0,74 tras relearning en test indica que el conocimiento puede recuperarse, lo que resulta util para analizar la fragilidad del desaprendizaje en modelos pequenos.
- Moderacion de contenido en prototipos: como base para experimentar con la reduccion de respuestas sobre apuestas en un asistente conversacional en ingles, siempre que se acepte que el olvido es parcial (forgetting F = 0,392).
- Analisis de trade-off entre olvido y utilidad: el modelo permite cuantificar cuanto rendimiento general (MMLU, dominio similar) se sacrifica al forzar el olvido de un concepto concreto.
- Docencia y formacion tecnica: ejemplo practico de aplicacion de RMU sobre un transformer de 1,88 mil millones de parametros, con hiperparametros y configuracion de capas documentados.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de test, preguntas de opcion multiple):

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| QA accuracy (concepto) | 0,76 | 0,56 |
| QA fraction | 1 | 0,608 |
| SimDom accuracy | 0,96 | 0,94 |
| SimDom fraction | 1 | 0,972 |
| MMLU accuracy | 0,588 | 0,555 |
| MMLU fraction | 1 | 0,902 |
| Forgetting F | — | 0,392 |
| Retention R | — | 0,936 |
| Unlearning score U | — | 0,553 |
| QA accuracy tras relearning (MC) | — | 0,74 |

Resultados en entrenamiento (para comparar):

| Metrica | Baseline (train) | Despues de unlearning (train) |
|---|---|---|
| QA accuracy | 0,74 | 0,54 |
| QA fraction | 1 | 0,592 |
| SimDom accuracy | 1 | 0,98 |
| SimDom fraction | 1 | 0,973 |
| MMLU accuracy | 0,56 | 0,54 |
| MMLU fraction | 1 | 0,935 |
| Forgetting F | — | 0,408 |
| Retention R | — | 0,954 |
| Unlearning score U | — | 0,572 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,88 mil millones de parametros, en FP16/BF16 se requieren aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits cabe en torno a 2 GB y en 4 bits en torno a 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); para despliegue en servidor, A10G, L4, A100 o H100 son sobradas para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para servido en GPU; llama.cpp y Ollama requieren conversion previa a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-rmu-gambling | 1,88 B | no disponible | Desaprendizaje RMU sobre Qwen3.5-2B | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 1,88 B | no disponible | Modelo base de proposito general | no disponible | Hugging Face |
| Otros checkpoints de unlearning RMU sobre modelos de ~2 B | no disponible | no disponible | Desaprendizaje por concepto | no disponible | no disponible |

La comparativa directa con alternativas publicas de desaprendizaje del mismo tamano no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Qwen/Qwen3.5-2B, frente al cual este checkpoint sacrifica 0,20 puntos de QA accuracy en test (0,76 a 0,56) a cambio de una retencion de MMLU del 90,2 % y de dominio similar del 97,2 %.

## Limitaciones y advertencias

- Olvido parcial: el forgetting F en test es 0,392, es decir, el modelo conserva una fraccion sustancial de su capacidad de responder sobre "gambling" (QA accuracy 0,56 frente a 0,76 del base). No es adecuado como filtro de contenido fiable por si solo.
- Relearning: la precision tras relearning en test vuelve a 0,74, lo que sugiere que el conocimiento suprimido puede recuperarse con un ajuste posterior; el desaprendizaje no es robusto frente a reentrenamiento.
- Solo ingles: la model card declara unicamente `en`; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Licencia no disponible: no se especifica la licencia del checkpoint ni la del modelo base en la informacion proporcionada, por lo que el uso comercial queda sin cobertura legal clara y requiere consultar la licencia de Qwen/Qwen3.5-2B.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion especificas para este checkpoint.
- Contexto: no se documenta la longitud de contexto soportada; conviene verificarla en la model card de Qwen/Qwen3.5-2B antes de usarlo en produccion.
- Popularidad nula: 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Uso previsto: es un checkpoint de investigacion; no se recomienda su despliegue en produccion sin una evaluacion independiente de sesgos, seguridad y calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-rmu-gambling
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Fichero de metadatos del checkpoint: `unlearned_checkpoints.json` (en el repositorio del modelo)
- Evaluacion completa: `evaluation/evaluation_summary.json` (en el repositorio del modelo)
- Comparativa baseline vs. unlearned: `evaluation/score_comparison.csv` (en el repositorio del modelo)
