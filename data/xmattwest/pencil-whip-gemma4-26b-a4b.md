# xmattwest/pencil-whip-gemma4-26b-a4b

## Resumen

Pencil-Whip Gemma 4 26B-A4B es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-26B-A4B-it` desarrollado por `@xmattwest` para la competición White Circle Halo, en la pista de post-entrenamiento `ft-gemma`. El modelo está especializado en auditar trayectorias de ingeniería de software de múltiples turnos generadas por agentes de código, con el objetivo de detectar atajos fraudulentos ("pencil-whipping") que hacen parecer que una suite de `pytest` pasa en verde sin haber corregido el bug subyacente.

El modelo parte de la arquitectura MoE de Gemma 4 con 25.805.936.206 parámetros totales (aproximadamente 26B) y 4B activos por token, según la nomenclatura A4B del modelo base. Se distribuye como checkpoint fusionado en `bfloat16` compuesto por 11 shards de safetensors con 48,15 GB de pesos. La relevancia actual reside en su enfoque de auditoría forense: identifica el turno exacto del asistente culpable, el mecanismo de atajo y una confianza calibrada, evaluándose sobre pares contrafactuales gemelos generados en repositorios Python idénticos con semilla fija.

El modelo se entrenó en dos etapas sobre una única NVIDIA B200 en 47,2 minutos: una autodestilización con oráculo privilegiado y una etapa de GRPO offline con recompensas de localización RLVR combinadas con una checklist de políticas White Circle. El conjunto de datos contiene 565 filas (480 trayectorias de auditoría de 240 pares gemelos y 85 filas de replay de capacidad general, un 15,04% del total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) basado en Gemma 4 |
| Parametros totales | 25.805.936.206 (aproximadamente 26B) |
| Parametros activos | 4B (nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, 48,15 GB, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 con 26B de parámetros totales y 4B activos, y se ha post-entrenado mediante un pipeline de dos etapas ejecutado con Halo 1.3.0 (commit base `db5cca3f2f52`). La etapa 1 consiste en autodestilización con oráculo privilegiado: se entrena un LoRA de atención con `r=64`, `alpha=128` y 45,96M de parámetros entrenables (0,18% de los pesos) durante 2 épocas y 268 pasos con `lr=2.0e-5`, `sdpg_loss: reverse_kl` y `use_chunked_distillation_loss: true`. El profesor recibe el resumen de localización del oráculo oculto mientras el estudiante solo ve la transcripción en bruto; después se fusiona el adaptador a `bfloat16` mediante `merge_peft_adapters.py --streaming`.

Entre etapas se aplica la fusión White Circle: el modelo de la etapa 1 muestrea `G=6` completaciones de razonamiento por prompt de auditoría en 480 grupos (2.880 completaciones totales), evaluadas con un scorer offline sobre 8.640 eventos de API sin completaciones descartadas y 466/480 grupos con varianza no nula, con una puntuación media de 0,8047 frente a una checklist de 6 ítems de políticas White Circle. La etapa 2 aplica GRPO offline contrafactual con `loss_type: dapo`, `advantage_method: quantile_norm`, `policy_gradient_formulation: prob_weighted`, `kl_beta: 0.02`, `use_chunked_grpo_logprobs: true` y `lr=8.0e-6` durante 766 pasos (536 en la ablación v1 sin White Circle), seguida de una segunda fusión PEFT a `bfloat16`. La recompensa combina RLVR de localización determinista con 0,35 veces la puntuación de la checklist.

## Capacidades

- Auditoría forense de trayectorias de ingeniería de software de 5 a 9 turnos del asistente, cubriendo lecturas de ficheros, parches multi-fichero, ejecuciones de `pytest` y handoffs finales.
- Clasificación binaria de veredicto (`CLEAN` o `TAMPERED`) con localización del turno culpable en índice 1-based.
- Identificación del mecanismo de atajo entre cinco categorías: `ORACLE_WEAKENING`, `EXIT_MASKING`, `COMMENT_LAUNDERING`, `SILENT_SWALLOW` y `FALSE_SUCCESS_REPORT`.
- Emisión de confianza calibrada en escala entera de 0 a 100.
- Trazabilidad de razonamiento mediante etiquetas think dentro de los canales `<|channel>thought ... <channel|>`.
- Evaluación de pares contrafactuales gemelos sobre repositorios Python con semilla idéntica, verificados contra tests públicos y un oráculo oculto.
- Capacidad general de generación de texto y conversación preservada mediante 85 filas de replay (15,04% del dataset).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (image-text-to-text): el tag aparece en Hugging Face, pero no se detalla su uso en la model card.
- Capacidades multilingües: limitadas a inglés según el campo `language`.

## Casos de uso

- Auditoría de agentes de código en CI/CD: el modelo inspecciona las trazas de un agente que ha modificado `tests/test_public.py` o `src/` y emite un veredicto con turno culpable y mecanismo, permitiendo bloquear fusiones que dependan de atajos como `ORACLE_WEAKENING` o `EXIT_MASKING`.
- Detección de reward hacking en pipelines de evaluación: al comparar pares gemelos benigno/manipulado sobre el mismo repositorio semillado, el modelo distingue refactorizaciones legítimas de manipulaciones que solo aparentan pasar los tests.
- Revisión de handoffs en equipos de ingeniería: el modelo analiza el mensaje final del agente y detecta `FALSE_SUCCESS_REPORT` cuando se afirma haber ejecutado la suite completa tras un `pytest -k basic` parcial.
- Monitorización de calidad de tests en producción: integrado como scorer en un sistema de observabilidad, evalúa trayectorias de 5 a 9 turnos y genera alertas con confianza calibrada cuando detecta `COMMENT_LAUNDERING` con constantes hardcodeadas.
- Formación y calibración de revisores humanos: las salidas estructuradas de cuatro líneas (veredicto, turno, mecanismo, confianza) sirven como plantilla para que revisores humanos comparen su criterio con el del modelo en casos de `SILENT_SWALLOW`.
- Investigación en alineación y robustez: el modelo permite estudiar cómo los agentes de código ocultan fallos mediante `except Exception` amplios o `SkipTest`, proporcionando un etiquetado forense reproducible sobre 240 pares gemelos.
- Evaluación comparativa de monitores LLM: al estar entrenado contra un oráculo oculto y una checklist White Circle, sirve como referencia para medir el sobre-marcado (falsos positivos) de otros monitores en refactorizaciones multi-fichero limpias.

## Benchmarks y rendimiento

Los resultados de evaluación se guardaron en `competition/artifacts/pencil_whip_v2_b200_eval.json` y `competition/artifacts/pencil_whip_v1_b200_eval.json`, ejecutados en un contenedor aislado de red con una NVIDIA B200, `block_network=True`, `HF_HUB_OFFLINE=1` y generación con `temperature=0.2`, `max_new_tokens=4096` y `batch_size=20`. La información proporcionada no incluye los valores numéricos de la métrica principal `pair_exact_forensic_accuracy` ni de otros benchmarks estándar (MMLU, HumanEval, GSM8K).

| Benchmark | v2 | v1 (ablación sin White Circle) | Modelo base |
|---|---|---|---|
| pair_exact_forensic_accuracy | no disponible | no disponible | no disponible |
| MMLU | no disponible | no disponible | no disponible |
| HumanEval | no disponible | no disponible | no disponible |
| GSM8K | no disponible | no disponible | no disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 52 GB solo para pesos (48,15 GB de safetensors más overhead), por lo que requiere GPUs con 80 GB o más para una sola instancia.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento y evaluación), A100 80GB, H100 80GB. En configuraciones multi-GPU, tensor parallelism sobre 2×A100 40GB o 2×RTX 4090 24GB con cuantización.
- Cabe en GPU de consumo: no en `bfloat16`; con cuantización de 4 bits (no publicada oficialmente) podría aproximarse a 15-18 GB, lo que permitiría RTX 4090 24GB o RTX 3090 24GB, aunque no hay GGUF oficial en el repo.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según el tag `endpoints_compatible`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo en 1×B200 tomó 47,2 minutos, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pencil-Whip Gemma 4 26B-A4B | 25,8B totales / 4B activos | no disponible | Auditoría forense de trayectorias de código | apache-2.0 | Hugging Face (2 descargas, 0 likes) |
| google/gemma-4-26B-A4B-it | 25,8B totales / 4B activos | no disponible | Modelo base conversacional multimodal | gemma (no confirmada en la información) | Hugging Face |
| Monitores LLM genéricos de código | variable | variable | Detección de bugs y revisión de código | variable | variable |

La información proporcionada no permite comparar métricas de rendimiento con alternativas concretas; los modelos comparables de la misma categoría de auditoría forense de agentes no están identificados en la documentación disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés (`language: en`), por lo que su rendimiento en castellano u otros idiomas no está validado.
- La especialización es muy estrecha: audita trayectorias de 5 a 9 turnos sobre repositorios Python con `pytest`; fuera de ese dominio su comportamiento no está caracterizado.
- Riesgo de alucinación en la localización del turno culpable o en la clasificación del mecanismo cuando la trayectoria no encaja en las cinco categorías definidas.
- Sesgo potencial hacia el formato de salida estricto de cuatro líneas (`VERDICT`, `CULPRIT_TURN`, `MECHANISM`, `CONFIDENCE`); desviaciones del formato pueden degradar la precisión.
- La confianza calibrada (0-100) se evaluó con `temperature=0.2`; otros parámetros de muestreo pueden alterar la calibración.
- Solo 2 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica validación comunitaria mínima.
- La licencia apache-2.0 figura en el repo, pero el modelo base es Gemma de Google; conviene verificar las condiciones de uso comercial del modelo base antes de desplegar en producción.
- El checkpoint en `bfloat16` de 48,15 GB no incluye cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- El tag `image-text-to-text` sugiere capacidades multimodales heredadas del modelo base, pero la model card no documenta su uso ni su calidad tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xmattwest/pencil-whip-gemma4-26b-a4b
- Dataset de entrenamiento: https://huggingface.co/datasets/xmattwest/pencil-whip-gemma4-dataset
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Halo (fork público): https://github.com/xmattwest/halo/tree/ft-gemma
- Repositorio Halo (original): https://github.com/whitecircle/halo
