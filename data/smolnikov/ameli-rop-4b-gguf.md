# smolnikov/Ameli-ROP-4B-GGUF

## Resumen

Ameli-ROP-4B v1.0 (GGUF) es un modelo de lenguaje especializado de 4.000 millones de parametros desarrollado por Smolnikov Research, disenado como auditor automatico de calidad de llamadas de ventas B2B en ruso (el denominado "AI-ROP", responsable de calidad de llamadas). A partir de la transcripcion de un dialogo entre comercial y cliente, el modelo devuelve una ficha JSON estricta con la categoria de objecion detectada, una evaluacion por checklist con citas textuales de evidencia, la puntuacion total calculada y recomendaciones de coaching accionables en ruso.

El modelo deriva del base smolnikov/Ameli-4B v1.0.1-soup, sobre el que se ha realizado un ajuste fino especifico para scoring estructurado. Se distribuye en formato GGUF para llama.cpp, con cuantizaciones Q8_0 y Q4_K_M, conservando los 15 tensores de MTP nativo (Multi-Token Prediction) del modelo original y un proyector de vision opcional (mmproj) en BF16 o Q8_0. Su relevancia actual radica en que combina salida JSON estricta, evaluacion con evidencia literal y calculo aritmetico autoconsistente en un unico pase de generacion, algo habitual en pipelines de control de calidad comercial.

La licencia es Apache-2.0 y el entrenamiento se realizo exclusivamente con dialogos B2B sinteticos anonimizados (1.019 muestras de entrenamiento y 180 de evaluacion fuera de distribucion con industrias disjuntas), sin llamadas reales ni datos personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MTP nativo (15 tensores MTP preservados); arquitectura exacta de la base no detallada (el base incluye tensores SSM, lo que sugiere componentes hibridos segun la descripcion de cuantizacion) |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de llama-server (`-c 32768`); no se especifica contexto de entrenamiento |
| Tipos de cuantizacion | Q8_0 (recomendada), Q4_K_M (compacta con imatrix y Q6_K en embedding/output/ssm) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros disponibles: `Ameli-ROP-4B-Q8_0.gguf` (4,61 GB), `Ameli-ROP-4B-Q4_K_M.gguf` (2,88 GB), `mmproj-Ameli-ROP-4B-Q8_0.gguf` (367 MB) y `mmproj-Ameli-ROP-4B-BF16.gguf` (676 MB), con sumas SHA-256 publicadas.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ameli-4B v1.0.1-soup (4B parametros, Apache-2.0) y conserva los 15 tensores de prediccion multi-token (MTP nativo), lo que permite decodificacion especulativa integrada en llama.cpp con `--spec-type draft-mtp`. El ajuste fino se ha orientado a la generacion de JSON estructurado para auditoria de llamadas: el orden de los campos es deliberado, calculandose `score_total`, `score_max`, `score_pct` y `tier` despues del checklist para mantener consistencia autoregresiva con los valores ya emitidos.

El entrenamiento se realizo integramente sobre 1.019 dialogos B2B sinteticos anonimizados, con 180 muestras de evaluacion fuera de distribucion de industrias, empresas y tematicas disjuntas. La auditoria del dataset reporta aceptacion sin solapamiento entre particiones y cero llamadas reales ni PII. No se menciona el uso de RLHF, DPO ni datos adicionales de preentrenamiento.

## Capacidades

- Generacion de texto en ruso orientada a dominios comerciales B2B.
- Generacion de JSON estricto con campos `objection_type`, `checklist` (evaluacion 0/1 por item con `evidence_quote` literal extraida de la transcripcion), `score_total`, `score_max`, `score_pct`, `tier`, `missed_criteria` y `coaching_actions`.
- Evaluacion por rubrica con necesidad de citar evidencia textual de la transcripcion.
- Razonamiento en modo think (soportado via `--reasoning-format deepseek` en llama-server).
- Recomendaciones de coaching accionables en ruso.
- Capacidad multimodal opcional mediante proyector de vision (`mmproj`, no descrito en las capacidades del ajuste fino).
- No se documenta soporte de tool calling ni de ejecucion de agentes mas alla del tag `agent` presente en los metadatos.

## Casos de uso

- Auditoria automatica de calidad de llamadas comerciales: el modelo recibe la transcripcion de manager y cliente y devuelve un scorecard JSON con puntuacion y tier, integrándose en un CRM o plataforma de QA para clasificar y priorizar llamadas.
- Extraccion estructurada de objeciones de cliente: `objection_type` permite agregar objeciones mas frecuentes por producto o comercial para analitica comercial.
- Evaluacion con evidencia auditable: las `evidence_quote` literales permiten que un revisor humano verifique cada item del checklist sin releer toda la llamada.
- Coaching automatico de comerciales: las `missed_criteria` y `coaching_actions` generan planes de mejora personalizados a partir de la llamada evaluada.
- Dashboards de KPIs comerciales: el campo `score_total`/`score_pct` alimenta paneles de rendimiento; por su tasa de coincidencia exacta (81,11% en Q8_0) se recomienda recalcular la suma en postprocesado para facturacion o KPIs estrictos.
- Pipeline de CI/CD para regresiones de calidad del propio modelo: los benchmarks publicados en `benchmarks_rop.json` y la evaluacion con `temp=0.0` permiten validar cambios de cuantizacion o prompt en un conjunto OOD.
- Clasificacion de llamadas para compliance y formacion: el `tier` y el checklist permiten enrutar llamadas a revision humana priorizada o a formacion.

## Benchmarks y rendimiento

Evaluacion OOD con `n = 180`, industrias disjuntas, `temp = 0.0`, `max_tokens = 2048`, `--reasoning-format deepseek` en llama-server:

| Modelo / cuantizacion | Tamano | json_valid | key_recall | obj_match | checklist_acc | arith_ok | score_exact | tier_match |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ameli-ROP-4B v1.0 Q8_0 (recomendada) | 4,61 GB | 99,44% | 99,44% | 99,44% | 89,58% | 94,44% | 81,11% | 87,78% |
| Ameli-ROP-4B v1.0 Q4_K_M (compacta) | 2,88 GB | 98,89% | 97,04% | 95,00% | 81,60% | 80,00% | 61,11% | 83,33% |
| Ameli-4B v1.0.1-soup Q4_K_M (base sin ajuste) | 2,88 GB | 96,67% | 21,48% | 0,00% | 0,00% | 0,00% | 13,33% | 0,00% |

El ajuste fino mejora la consistencia aritmetica (+14,4 pp en Q8_0 frente a Q4_K_M) y la coincidencia exacta de puntuacion (+20,0 pp). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,6 GB (Q8_0) o ~2,9 GB (Q4_K_M) solo para los pesos; anadir 1-2 GB de overhead de contexto KV cache segun la longitud (`-ctk q8_0 -ctv q8_0` en el ejemplo).
- Cualquier GPU consumer moderna con 8 GB VRAM o mas (RTX 3070, 4060 Ti, 4070, 4090) puede ejecutar ambas cuantizaciones; las de 6 GB deberian usar Q4_K_M.
- En GPUs de datacenter (A100, H100) sobra capacidad y se pueden aplicar varios workers concurrentes con `llama-server`.
- Despliegue: llama.cpp (`llama-server`), con opciones `--spec-type draft-mtp --spec-draft-n-max 3`, `-ctk/-ctv q8_0`, `-fa on` y `--jinja` para plantillas. Compatible con Ollama y otros frontales que consuman GGUF; no se especifica soporte de vLLM o TGI para este formato.
- Latencia y throughput: no se han publicado medidas concretas; la decodificacion especulativa MTP con hasta 3 borradores reduce el coste por token en generacion estructurada.

## Comparativa con modelos similares

No hay datos publicados para comparar con modelos especializados externos del mismo nicho (scoring de llamadas B2B en ruso). La unica comparativa aportada por el autor es frente a su propio modelo base sin ajuste (Ameli-4B v1.0.1-soup):

| Aspecto | Ameli-ROP-4B v1.0 Q8_0 | Ameli-ROP-4B v1.0 Q4_K_M | Ameli-4B v1.0.1-soup Q4_K_M |
|---|---|---|---|
| Parametros | 4B | 4B | 4B |
| Contexto | hasta 32.768 tokens (ejemplo) | hasta 32.768 tokens | no disponible |
| json_valid | 99,44% | 98,89% | 96,67% |
| checklist_acc | 89,58% | 81,60% | 0,00% |
| score_exact | 81,11% | 61,11% | 13,33% |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Tamano del fichero | 4,61 GB | 2,88 GB | 2,88 GB |

Alternativas externas (por ejemplo Qwen3-4B, Gemma 3 4B u otros modelos multilingues fine-tuneados para scoring) no tienen resultados en la informacion disponible; no disponible.

## Limitaciones y advertencias

- Especializacion muy estrecha: el ajuste solo esta entrenado para auditoria de llamadas de ventas B2B en ruso; fuera de ese dominio su calidad no esta garantizada.
- Monolingue: solo ruso; no se ha evaluado en castellano ni en otros idiomas.
- Entrenamiento 100% sintetico: el rendimiento OOD se midio sobre un conjunto sintetico de industrias disjuntas; el dominio comercial real puede introducir distribuciones, jerga y ruido no cubiertos.
- Riesgo de alucinacion en `evidence_quote`: aunque se espera cita literal, no hay garantia formal de que cada cita exista exactamente en la transcripcion; conviene validar en postprocesado.
- Inconsistencia aritmetica residual: en Q4_K_M `arith_ok` baja al 80%, por lo que para KPIs o facturacion conviene recalcular `score_total` a partir de `checklist`.
- `score_exact` de solo 61,11% en Q4_K_M frente a 81,11% en Q8_0: recomienda usar Q8_0 en produccion.
- No se documenta soporte de tool calling; el tag `agent` es informativo y no describe un protocolo de agentes.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el NOTICE correspondiente.
- Ventana de contexto declarada solo en el ejemplo de `llama-server` (`32768`), sin documentar la longitud de entrenamiento.
- El proyector de vision (`mmproj`) esta presente en el repositorio pero no se documenta su uso ni su rendimiento en este ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-ROP-4B-GGUF
- Hub de modelos Ameli: https://huggingface.co/smolnikov/ameli
- Coleccion Ameli Russian Multimodal & Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Modelo base: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Informe de benchmarks: `benchmarks_rop.json` (en el repositorio del modelo)
