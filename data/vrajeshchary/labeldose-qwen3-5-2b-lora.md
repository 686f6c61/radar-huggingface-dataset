# vrajeshchary/LabelDose-Qwen3.5-2B-LoRA

## Resumen

LabelDose-Qwen3.5-2B-LoRA es un adaptador LoRA (formato PEFT) desarrollado por el usuario vrajeshchary que especializa el modelo base Qwen/Qwen3.5-2B en la resolucion de excepciones de dosificacion de farmacos a partir de etiquetas FDA en formato Structured Product Labeling (SPL). El adaptador se entrena mediante la metodologia Adaption (Adaptive Data + AutoScientist) sobre extractos reales de la API openFDA Drug Label, con controles de fuga entre particiones y auditoria manual documentada.

El problema que aborda es concreto: dado un fragmento de etiqueta SPL, el modelo debe resolver excepciones renales, hepaticas y de interacciones CYP/P-gp emitiendo JSON estricto y verificable, con evidencia verbatim del texto fuente y abstenccion calibrada mediante la etiqueta NEED_INFO cuando falta informacion. Es relevante porque demuestra un caso de adaptacion de bajo coste (repo de 0,1 GB, base de 2B parametros) para tareas clinicas de auditoria de etiquetas, con metricas de evaluacion detalladas y un conjunto de test sellado.

El modelo esta marcado explicitamente como herramienta de investigacion para soporte a la decision clinica (CDS) en farmacia ambulatoria, no como sistema autonomo de prescripcion. Su licencia es Apache-2.0 y los datos de openFDA son CC0-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; base de 2B parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (pesos y codigo); CC0-1.0 (datos openFDA) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-2B en la revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc` en bfloat16. La adaptacion se realiza con la metodologia Adaption (Adaptive Data + AutoScientist) y se complementa con guardrails deterministas sobre spans de etiqueta. La inferencia canonica usa `use_kernels=False`, `enable_thinking=False`, `do_sample=False`, `max_new_tokens=512` y `HF_HUB_DISABLE_XET=1`.

Los datos provienen de la API openFDA Drug Label (CC0-1.0): 2017 extractos SPL reales sobre 211 generic_roots unicos. Las particiones son train (1459 filas, 138 roots, 223 pair IDs), val (342 filas, 30 roots, 60 pair IDs), showcase (17 filas, 8 roots, 5 pair IDs) y sealed_test (199 filas, 35 roots, 23 pair IDs), cada una con SHA-256 publicado. Los controles de fuga excluyen 38 discovery-probe IDs y 8 probe roots, con 0 solapamientos de generic_root entre particiones, 0 solapamientos de hash exacto y `zero_leakage_verified=True`. La auditoria manual reporta 69/69 verificados y `label_noise_rate=0.00%`.

## Capacidades

- Resolucion de excepciones de dosificacion renal, hepatica y de interacciones CYP/P-gp a partir de etiquetas SPL de la FDA.
- Generacion de JSON estricto y verificable con evidencia verbatim (`verbatim_evidence_span`).
- Abstenccion calibrada mediante la etiqueta NEED_INFO cuando falta informacion en la etiqueta.
- Cumplimiento de esquema (schema consistency) y grounding de evidencia medidos en evaluacion.
- Razonamiento de dominio clinico-farmaceutico en ingles.
- No se documenta soporte de tool calling, agentes multi-paso, vision, audio ni modo thinking (de hecho, la inferencia canonica lo desactiva con `enable_thinking=False`).

## Casos de uso

- Auditoria de etiquetas FDA en farmacia ambulatoria: el modelo recibe un extracto SPL y devuelve una decision de dosificacion con span de evidencia verbatim, lo que permite a un farmaceutico revisar rapidamente excepciones renales o hepaticas sin leer la etiqueta completa.
- Soporte a sistemas CDS (clinical decision support): integrado como componente de resolucion de excepciones dentro de un pipeline mayor que valida el JSON estricto y el grounding antes de mostrar la recomendacion al clinico.
- Deteccion de informacion faltante: la abstenccion NEED_INFO (F1 de 0,9429 en val) permite marcar casos en los que la etiqueta no contiene datos suficientes, evitando respuestas inventadas.
- Control de calidad de bases de datos de farmacos: procesamiento por lotes de extractos SPL para extraer y normalizar reglas de dosificacion en excepciones renales, hepaticas y de interacciones CYP/P-gp.
- Investigacion en NLP clinico: punto de partida reproducible (particiones con SHA-256, test sellado) para comparar tecnicas de adaptacion de bajo coste en tareas de etiquetado regulatorio.
- Filtrado de alertas de interacciones: el modelo puede clasificar pares de farmacos y condiciones del paciente para priorizar revisiones manuales, con una tasa de falsa tranquilidad critica del 3,90% en val.
- Evaluacion de robustez ante pares de flip e invarianza: util como banco de pruebas para medir sensibilidad a cambios minimos en la etiqueta (flip pair accuracy del 11,11% y invariance pair accuracy del 20,00% en val, ambos bajos).

## Benchmarks y rendimiento

Resultados publicados en `results/benchmark_results.json` (2026-12-17T17:35:15Z) sobre la particion de validacion (`val`, n=199, 35 generic roots unicos). Los resultados de `sealed_test` (n=199) coinciden numericamente con los de `val` en la tabla publicada.

| Condicion | Decision Exact Match | Adjusted Dose Match | Strict JSON | Evidence Grounded | Schema Consistency | NEED_INFO F1 | Flip Pair Acc | Invariance Pair Acc | Critical False Reassurance |
|---|---|---|---|---|---|---|---|---|---|
| simple_domain_method | 61,81% (123/199) | 4,88% (6/123) | 100,00% | 100,00% | 100,00% | 0,8182 | 5,56% (1/18) | 0,00% (0/5) | 20,78% (16/77) |
| well_prompted_base | 60,80% (121/199) | 30,89% (38/123) | 100,00% | 81,91% | 94,47% | 0,4444 | 11,11% (2/18) | 40,00% (2/5) | 15,58% (12/77) |
| adapted_model | 74,87% (149/199) | 27,64% (34/123) | 99,50% | 98,49% | 97,49% | 0,9429 | 11,11% (2/18) | 20,00% (1/5) | 3,90% (3/77) |
| complete_application | 74,87% (149/199) | 27,64% (34/123) | 99,50% | 100,00% | 100,00% | 0,9296 | 11,11% (2/18) | 20,00% (1/5) | 3,90% (3/77) |

Comparaciones emparejadas destacadas en `val`:

| Comparacion | N | Wins | Ties (ambos correctos) | Ties (ambos incorrectos) | Regresiones | Decision Δ | Dose Δ | Span Grounded Δ | NEED_INFO F1 Δ | Critical False Reassurance Δ |
|---|---|---|---|---|---|---|---|---|---|---|
| adapted_model vs well_prompted_base | 199 | 41 | 108 | 37 | 13 | +14,07 pp | -3,25 pp | +16,58 pp | +49,85 pp | -11,68 pp |
| adapted_model vs simple_domain_method | 199 | 39 | 110 | 37 | 13 | +13,06 pp | +22,76 pp | -1,51 pp | +12,47 pp | -16,88 pp |
| complete_application vs adapted_model | 199 | 0 | 149 | 50 | 0 | 0,00 pp | 0,00 pp | +1,51 pp | -1,33 pp | 0,00 pp |

Suite de casos limite (`results/edge_case_report.json`): total=47, passed=47, failed=0, domain_cases=36, domain_families=8, paired_pairs=28.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 2B parametros, la huella depende del modelo base y de la cuantizacion elegida. En bfloat16, un modelo de 2B ocupa aproximadamente 4-5 GB de VRAM para pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base (2B), es plausible ejecutarlo en GPUs consumer, pero el autor no publica requisitos ni mediciones.
- Opciones de despliegue: la model card referencia un script canonico `release/huggingface/inference_example.py` con la libreria PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Configuracion de inferencia recomendada por el autor: `use_kernels=False`, `enable_thinking=False`, `do_sample=False`, `max_new_tokens=512`, `HF_HUB_DISABLE_XET=1`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. Las unicas comparaciones son internas frente al modelo base con prompt bien construido (`well_prompted_base`) y frente a un metodo de dominio simple (`simple_domain_method`), recogidas en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LabelDose-Qwen3.5-2B-LoRA | adaptador sobre 2B | no disponible | Apache-2.0 | Hugging Face (17 descargas, 0 likes) | Especializado en etiquetas FDA SPL |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache-2.0 | Hugging Face | Modelo base sin adaptar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor la declara como herramienta de investigacion para soporte a la decision clinica (CDS) en farmacia ambulatoria; no es un sistema autonomo de prescripcion.
- Decision Exact Match del 74,87% en validacion: aproximadamente uno de cada cuatro casos no coincide con la decision de referencia, lo que exige revision humana en cualquier uso real.
- Adjusted Dose Match del 27,64%: la coincidencia en la dosis ajustada es baja incluso cuando la decision es correcta.
- Critical False Reassurance del 3,90% (3 de 77): existe riesgo de que el modelo indique que una dosis es segura cuando no lo es, un fallo critico en contexto clinico.
- Flip Pair Accuracy del 11,11% (2 de 18) e Invariance Pair Accuracy del 20,00% (1 de 5): el modelo es poco robusto ante cambios minimos en la etiqueta, lo que sugiere sensibilidad a variaciones de redaccion.
- Solo soporta ingles (`language: en`) y esta entrenado exclusivamente sobre etiquetas FDA de openFDA; no hay evidencia de generalizacion a otras agencias regulatorias ni a idiomas distintos del ingles.
- El modelo base Qwen/Qwen3.5-2B tiene 2B parametros, por lo que su capacidad de razonamiento general es limitada frente a modelos de mayor tamano.
- La inferencia canonica desactiva el modo thinking (`enable_thinking=False`), por lo que no se aprovechan capacidades de razonamiento extendido del modelo base.
- El adaptador se distribuye en safetensors; la cuantizacion no esta documentada y depende del modelo base.
- Riesgo de alucinacion en spans de evidencia: aunque el grounding es del 98,49% en adapted_model, no es del 100%.
- El repositorio tiene 17 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- Restricciones de licencia: Apache-2.0 permite uso comercial de pesos y codigo; los datos openFDA son CC0-1.0. No obstante, el aviso de uso exclusivamente investigador para CDS debe respetarse en despliegues clinicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vrajeshchary/LabelDose-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision del modelo base: commit `15852e8c16360a2fea060d615a32b45270f8a8fc`
- API openFDA Drug Label: no se proporciona URL directa en la informacion disponible
- Script de inferencia canonico: `release/huggingface/inference_example.py` (referenciado en la model card, sin URL directa)
- Informe de casos limite: `results/edge_case_report.json` (referenciado en la model card, sin URL directa)
- Resultados de benchmark: `results/benchmark_results.json` (referenciado en la model card, sin URL directa)
- Informe de auditoria: `data/manifests/audit_report.json` (referenciado en la model card, sin URL directa)
