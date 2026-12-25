# sdivyanshu90/chronos-gate-model

## Resumen

ChronosGate es un adaptador LoRA de tipo clasificador de texto desarrollado por sdivyanshu90 (usuario de Hugging Face) sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, una variante multimodal de Nvidia construida sobre `google/gemma-4-E4B-it`. Su tarea concreta es auditar afirmaciones de ciclo de vida de productos o servicios (claims de soporte, mantenimiento o fin de vida) contra una fecha de corte dada, clasificándolas en tres categorías: `valid`, `stale` o `unverifiable`.

La relevancia del adaptador reside en su enfoque de "auditoría de falsabilidad temporal": exige que el modelo razone estrictamente con la fecha de corte en lugar de basarse en heurísticas superficiales de fechas. Según la model card, el adaptador alcanza un macro-F1 de 1.0000 en tres conjuntos de evaluación (validación, test congelado y holdout independiente), partiendo de un macro-F1 de base de 0.4144–0.5573. El adaptador es pequeño (34,9 millones de parámetros entrenables, 0,4373 % del total del modelo base) y se distribuye como pesos PEFT sobre safetensors.

Al tratarse de un fine-tuning de un modelo base de 7,98B de parámetros (según la model card) con licencia OpenMDW-1.1, debe heredarse la licencia y las obligaciones del modelo base para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (`Gemma4ForConditionalGeneration`, base `google/gemma-4-E4B-it`) |
| Parametros totales | 7,98B en el modelo base (el adaptador LoRA tiene 34.881.536 parámetros entrenables, 0,4373 %) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; el base se publica en BF16 y el adaptador en safetensors PEFT |
| Idiomas soportados | No disponibles (no se documentan) |
| Licencia | `other` (OpenMDW-1.1); scripts auxiliares bajo Apache-2.0; dataset CC0-1.0 |
| Formato de pesos | Safetensors (PEFT LoRA adapter) |

## Arquitectura y entrenamiento

ChronosGate no es un modelo autónomo sino un adaptador LoRA (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado únicamente a las proyecciones lineales del "text tower" (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`); las torres de visión y audio se excluyen deliberadamente. El entrenamiento se realizó sobre Hugging Face Jobs con una GPU NVIDIA L40S, fijando la revisión del base (`45cdd367...`). Se precisan 2 épocas sobre un `train.jsonl` de 1.440 filas, batch efectivo 16 (4 × grad_accum 4), `lr=2e-4`, scheduler coseno con 10 % de warmup, BF16, gradient checkpointing y `logits_to_keep=1`.

La pérdida es una cross-entropy exacta sobre los tokens de etiqueta `A=valid`, `B=stale`, `C=unverifiable` (tokens 562, 603 y 565), lo que convierte al modelo en un clasificador de una sola letra. Sobre validación se selecciona la mejor época (época 1, `loss=0.0749`) y se ajusta una temperatura de scaling `T=0.3264` sobre la NLL de validación. La model card documenta además una progresión arquitectónica previa con clasificadores congelados (`all-MiniLM-L6-v2` y `granite-embedding-97m-multilingual-r2`) que alcanzaban 0.9189 y 0.9413 de macro-F1 en validación, pero que caían a 0.7806 en el test congelado; el ajuste con LoRA sobre Nemotron se justifica como solución a ese colapso.

## Capacidades

- Clasificación ternaria de claims temporales de ciclo de vida en `valid`, `stale` o `unverifiable` dado un corte temporal.
- Extracción del texto de la fecha relevante y razonamiento explícito sobre si el corte cae dentro o fuera de la ventana de vigencia.
- Comprobación de "no colapso": la model card reporta recall por clase 1,0000 en las tres clases (`valid`, `stale`, `unverifiable`) en validación, test congelado y holdout independiente.
- Consistencia a perturbaciones de fechas: la precisión cae (-0,1554 en validación, -0,1778 en test) cuando se rotan fechas literales dentro del claim, lo que la model card presenta como evidencia de causalidad temporal, no de memorización de formato.
- Producción de un campo `falsifiability_test` grounded con `guessed_expiry_date: null` para reducir alucinaciones de fechas de caducidad.
- No documenta tool calling, agentes multi-turno, visión, audio ni capacidades multilingües explícitas; aunque el base es multimodal, este adaptador está entrenado y descrito solo para la tarea de clasificación temporal.

## Casos de uso

- Auditoría automatizada de catálogo de software: ingerir claims de soporte y ciclo de vida de un inventario (SAML, SSO, librerías) y clasificar cada uno como vigente, caducado o no verificable frente a la fecha de auditoría, reemplazando revisiones manuales en hojas de cálculo.
- Monitorización de contratos y SLA: extraer fechas de vigencia y caducidad de cláusulas textuales en contratos y alertar cuando el corte actual deja el SLA en estado `stale`, evitando falsos positivos que aparecen con heurísticas de fechas.
- Generación de informes de cumplimiento regulatorio: documentar con evidencia de tipo `falsifiability_test` (`guessed_expiry_date: null`) que un claim sin fecha explícita se clasificó como `unverifiable` en vez de inventar una fecha de expiración.
- Curaduría de bases de conocimiento: depurar bases de datos de documentación técnica donde ciertos registros mezclan fechas de lanzamiento, retirada y rebranding, usando el adaptador para desempatar entre versiones contradictorias.
- Auditoría de changelogs y notas de versión: procesar notas de release histórico y verificar si las afirmaciones de soporte "hasta" o "inclusive" coinciden con la fecha de corte concreta de una consulta legal o de compras.
- Pipelines de CI de documentación: integrar el script `src/predict_nemotron.py` en el flujo de PRs para marcar automáticamente cambios en documentación que declaren soportes caducados antes de publicar.
- Evaluación de coherencia en sistemas RAG: puntuar si la respuesta de un sistema RAG sobre soporte "actual" se sostiene frente a la fecha real, marcando como `stale` las respuestas que repiten información obsoleta.

## Benchmarks y rendimiento

La model card publica los siguientes resultados (macro-F1 y derivados):

| Split | Macro-F1 base sin ajustar | Heurística de fechas | LoRA candidato | Lift vs. base (IC 95 % bootstrap) | ECE | Boundary Acc | Run-on Acc | Caída con fechas barajadas |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| validation (360 filas, 4 dominios no vistos) | 0,4144 | 0,3022 | 1,0000 | +0,5856 [0,5363; 0,6301] | 0,0000 | 1,0000 | 1,0000 | -0,1554 |
| frozen test (360 filas, 4 dominios no vistos) | 0,5573 | 0,2976 | 1,0000 | +0,4427 [0,3929; 0,4933] | 0,0000 | 1,0000 | 1,0000 | -0,1778 |
| independent (120 casos escritos a mano, 10 dominios) | 0,5335 | 0,4905 | 1,0000 | +0,4665 [0,3896; 0,5413] | 0,0000 | 1,0000 | 1,0000 | -0,1496 |

Recall por clase reportado: `valid` / `stale` / `unverifiable` = 1,0000 / 1,0000 / 1,0000 en los tres splits. Consistencia a perturbaciones: 1,0000 en validación y test congelado. Tasa de "no adivinar fecha" en `unverifiable`: 1,0000. Errores del candidato: 0/360, 0/360 y 0/120. No se detallan métricas en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.); estas métricas son específicas de la tarea de auditoría temporal.

## Requisitos de hardware

- El adaptador LoRA pesa ~0,1 GB y se aplica sobre el base BF16 de 7,98B; la memoria dominada es la del base.
- VRAM estimada para BF16 del base: del orden de 16 GB de pesos más overhead de activaciones; con cuantización a 4 bits podría reducirse a ~5–6 GB, aunque la model card no documenta cuantizaciones del adaptador.
- GPU de entrenamiento usada: una NVIDIA L40S en Hugging Face Jobs (`l40sx1`), con 546,7 s de ejecución del script y 17,73 ms/fila a batch 16 en GPU.
- Para inferencia, el base BF16 necesita al menos una GPU de 24 GB (RTX 3090/4090, L4, L40S, A10); con cuantización 8 bits podría caber en una RTX 4090 y con 4 bits en GPUs consumer de 8–12 GB, aunque no está validado por el autor.
- Opciones de despliegue: `transformers` + `peft` (snippet de la model card, usando `AutoModelForImageTextToText`), o el script propio `src/predict_nemotron.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este adaptador, y `llama.cpp`/Ollama no soportan directamente adaptadores PEFT sobre Gemma 4 en el momento de escribir esta ficha.
- Latencia: 17,73 ms/fila en L40S a batch 16 durante el entrenamiento; no se ha publicado throughput de servir en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChronosGate (LoRA sobre Nemotron-3.5-Bolt-E4B-BF16) | 7,98B base + 34,9M LoRA | no disponible | 1,0000 en val/test/indep | OpenMDW-1.1 | Hugging Face, PEFT safetensors |
| Clasificador temporal con `all-MiniLM-L6-v2` congelado | ~22M encoder | n/a | 0,9189 validación; cae en datos no vistos | Apache-2.0 | open source |
| Clasificador temporal con `granite-embedding-97m-multilingual-r2` congelado | 97M encoder | n/a | 0,9413 validación; 0,7806 frozen test | Apache-2.0 | open source |
| Heurística de fechas (baseline) | 0 | n/a | 0,2976–0,4905 | n/a | interno |

La comparativa relevante la aporta la propia model card; no hay benchmarks de terceros con los que contrastar el adaptador.

## Limitaciones y advertencias

- El 1,0000 reportado en los tres splits refleja la estructura limpia de fechas en cláusulas sintéticas y escritas por IA; la model card advierte que la prosa real con ruido, fechas implícitas ("Q3 del año que viene") y documentos multi-producto no se ha evaluado.
- Riesgo de alucinación: la model card introduce un campo `falsifiability_test` con `guessed_expiry_date: null` para evitar inventar fechas; no se ha medido en producción cuánto protege en dominios fuera del entrenamiento.
- El adaptador está entrenado solo para clasificación de una sola letra (`A`/`B`/`C`); usarlo como chat o generador de texto largo no está soportado y los resultados serían degradados.
- No se documenta soporte multilingüe: el prompt y el entrenamiento se describen en inglés y no hay evaluación en castellano u otros idiomas.
- Licencia OpenMDW-1.1: es una licencia de la familia del modelo base; conviene revisar sus términos antes de uso comercial y, en particular, las cláusulas de atribución y de uso permitido para modelos abiertos. Los scripts auxiliares son Apache-2.0 y el dataset CC0-1.0.
- El adaptador fija la revisión exacta del base (`45cdd367821cb229f1484dfa665954f738f710dc`); usar otra revisión del base puede invalidar los resultados y, en cualquier caso, hay que cargar el adaptador con `PeftModel.from_pretrained` sobre el base exacto.
- El modelo base es multimodal pero el adaptador solo ajusta las torres de texto; las capacidades de visión y audio del base no están validadas en esta variante.
- No hay información publicada sobre latencia en producción, ni comparativa con pipelines de clasificación alternativos (XGBoost, LLM-as-judge, etc.).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no existe validación de la comunidad ni mantenimiento documentado tras la publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/chronos-gate-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Dataset: https://huggingface.co/datasets/sdivyanshu90/chronos-gate-data
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
