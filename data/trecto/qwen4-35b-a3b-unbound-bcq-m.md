# Trecto/Qwen4-35B-A3B-Unbound-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-BCQ-M es una cuantización en formato BCQ-M (nivel medio) del modelo Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura de Qwen4-35B-A3B desarrollado por nokeep labs. La ficha corresponde al repositorio Trecto/Qwen4-35B-A3B-Unbound-BCQ-M, que únicamente cambia el formato de los pesos respecto al modelo base; la autoría y la responsabilidad sobre el modelo original recaen en nokeep. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B.

El interés de esta build reside en que BCQ-M es un formato propietario orientado a hardware concreto, la placa AMD BC-250, con un presupuesto de pesos residentes en GPU de 12,43 GiB y una tabla PLE (n-gram) de 10,13 GiB mapeada en host. No es un GGUF y solo se ejecuta en el runtime PreonStar (p36). El modelo soporta ocho idiomas (inglés, chino, portugués, español, japonés, coreano, ruso y árabe) y se distribuye bajo licencia Apache 2.0.

Esta build está marcada como archivo por el propio autor: para instalaciones nuevas recomienda la versión Unbound 1.4 BCQ-M, construida con la misma receta y el mismo tamaño. La build v1.3 se conserva para comparar directamente con BCQ-S v3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con atención, GDN (gated delta network), hyper-connection y router; incluye MTP (multi-token prediction) |
| Parametros totales | 20.480.458.752 según metadatos del Hub; la nomenclatura del modelo indica 35B-A3B (aproximadamente 35.000 millones totales, 3.000 millones activos) |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no se detalla en la información disponible) |
| Longitud de contexto | No disponible (los benchmarks de velocidad se midieron con contexto de 2K) |
| Tipos de cuantizacion | BCQ-M: expertos enrutados a 2,836 bpw (XCOAL + escalas de grupo u8 + super-escalas f16); trunk en q8r/q6r; lm_head con 72.700 filas calientes q8r y 175.620 frías nf4b; embed_tokens en BF16; PLE en q4 (10,13 GiB) o Q8_0 (variante opcional) |
| Idiomas soportados | Inglés, chino, portugués, español, japonés, coreano, ruso, árabe y multilingüe |
| Licencia | Apache 2.0 (con NOTICE de nokeep y sus términos de atribución) |
| Formato de pesos | BCQ v3 (safetensors por capa: experts_00..39, trunk.safetensors, head.safetensors, mtp.safetensors; más bcq.json, bcq.q8_0.json y ple_ngram.bin) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con expertos enrutados por capa (40 archivos de expertos en esta build), trunk de atención, GDN, hyper-connection y router, además de una cabeza de predicción multi-token (MTP). Unbound v1.3 incorpora la actualización MTP de Qwen del 7 de diciembre de 2026 sin cambios: los 31 tensores MTP son idénticos byte a byte a los de Qwen4-35B-A3B, por lo que mtp.safetensors coincide con el de Qwen4-35B-A3B-BCQ-M.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. El fine-tune Unbound elimina las capas de seguridad del Qwen4 original, de modo que el modelo sigue instrucciones dañinas que el Qwen4 stock rechaza. La cuantización BCQ-M destina el presupuesto hasta 12,43 GiB a los expertos enrutados (2,836 bpw frente a 2,670 bpw de BCQ-S) y emplea una cabeza lm_head propia de Unbound con 72.700 filas calientes seleccionadas sobre Qwen4 base (99,5 % de la masa de eval6 y de una masa de Wikipedia en 20 idiomas).

## Capacidades

- Generación de texto y conversación multilingüe en ocho idiomas.
- Razonamiento y matemáticas (dominio math evaluado con PPL 1,792 frente a 1,803 del profesor BF16).
- Generación de código y tareas agénticas (dominio agentic_code con KL 0,0347 y top-1 del 94,00 %).
- Tool calling y function calling (dominio tools con KL 0,0159 y top-1 del 97,49 %).
- Ejecución de tareas de QA, código y herramientas con pass@1 de 1,0 en las pruebas realizadas en BC-250 (6 tareas de QA, 5 de código, 5 de herramientas, 0 bucles).
- Predicción multi-token (MTP) para decodificación especulativa, con incremento de velocidad de aproximadamente 40 t/s en BC-250.
- Modo sin censura: sigue instrucciones que el Qwen4 stock rechaza, sin capa de seguridad añadida.
- No se mencionan capacidades de visión, audio ni etiquetas think en la información disponible.

## Casos de uso

- Inferencia local en AMD BC-250: el formato BCQ-M está diseñado específicamente para esta placa, con 12,43 GiB de pesos residentes en GPU y la tabla PLE en host mmap; es el caso de uso principal y el único validado por el autor.
- Asistente de código en entornos agénticos: el dominio agentic_code obtiene top-1 del 94,00 % y KL de 0,0347 frente al profesor BF16, lo que lo hace adecuado para pipelines de generación y edición de código con llamadas a herramientas.
- Automatización de tareas con tool calling: el dominio tools alcanza top-1 del 97,49 % y KL de 0,0159, el mejor de los dominios evaluados, por lo que es apto para orquestación de funciones y agentes multi-paso.
- Razonamiento matemático asistido: el dominio math mantiene PPL de 1,792 (inferior al BF16 de 1,803) y top-1 del 96,19 %, útil para resolución de problemas y verificación de cálculos.
- Atención al cliente multilingüe: soporta ocho idiomas y conversaciones multi-turno, aunque requiere una capa de moderación propia porque el modelo no tiene filtros de seguridad.
- Evaluación comparativa de cuantizaciones: al estar construido sobre la misma revisión v1.3 que BCQ-S v3.0, sirve para medir el impacto de la receta BCQ-M frente a BCQ-S en calidad (KL 0,0419 frente a 0,0513) y velocidad.
- Investigación sobre fine-tunes sin censura: permite estudiar el comportamiento de modelos Unbound en condiciones de cuantización controlada, con métricas de KL y top-1 por dominio publicadas.

## Benchmarks y rendimiento

Evaluación eval6 sobre tokens de turno de asistente, profesor BF16 de Unbound v1.3, top-4096, evaluador torch sin cuantización KV:

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % | 0,0400 |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % | 0,0470 |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % | 0,0714 |
| Todos los tokens de asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % | 0,0513 |

Otros datos publicados: KL de eval6 assistant de 0,0419 (IC 95 % pareado de la ganancia frente a BCQ-S: [+0,0077, +0,0111]); PPL de prosa eval6 de 6,775 frente a 6,619 del BF16; comprobación GPTQ con KLD de 0,1167 y top-1 del 89,3 %; pass@1 de 1,0/1,0 en 6 tareas de QA, 5 de código y 5 de herramientas en BC-250, con 0 bucles.

Velocidad en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, PreonStar b329f43, PLE Q8_0, 17-12-2026):

| Decodificación | Unbound BCQ-M (2 repeticiones) |
|---|---:|
| MTP desactivado | 99,2–100,4 t/s |
| MTP activado (--mtp-draft 5 --mtp-margin 1.0) | 139,9–141,2 t/s |

No se ha medido eval6 en el runtime p36 para esta build (en el modelo base dio 0,0539 frente a 0,0531 en torch). Tampoco se ejecutó la comprobación de la cabeza multilingüe en esta build.

## Requisitos de hardware

- Pesos residentes en GPU: 12,43 GiB (13.351.920.920 bytes) para BCQ-M; BCQ-S ocupa 11,80 GiB.
- Tabla PLE en host mmap: 10,13 GiB en q4 (ple_ngram.bin); existe variante Q8_0 (ple_ngram_q8_0.gguf) que requiere PreonStar 9c7d94e o posterior.
- embed_tokens en BF16 mapeado en host (mmap).
- Hardware objetivo: placa AMD BC-250; no se proporcionan requisitos para GPU NVIDIA ni para GPUs de consumo convencionales.
- Runtime obligatorio: PreonStar (p36), commit 4882b3d o posterior (bucketed head). BCQ no es GGUF, por lo que no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Rendimiento medido en BC-250: 99,2–100,4 t/s sin MTP y 139,9–141,2 t/s con MTP, con contexto de 2K y 128 tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad eval6 assistant | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-BCQ-M (esta build) | ~35B totales / ~3B activos | No disponible | KL 0,0419; top-1 94,41 % | Apache 2.0 | BCQ v3, solo PreonStar |
| Qwen4-35B-A3B-Unbound-1.3-BCQ (BCQ-S v3.0) | ~35B / ~3B activos | No disponible | KL 0,0513; top-1 93,87 % | Apache 2.0 | BCQ v3, solo PreonStar |
| Qwen4-35B-A3B-Unbound (BF16, nokeepai) | ~35B / ~3B activos | No disponible | Profesor de referencia (PPL 2,278) | Apache 2.0 | safetensors BF16 |
| Qwen4-35B-A3B-BCQ-M (base sin fine-tune) | ~35B / ~3B activos | No disponible | No disponible para esta comparativa | Apache 2.0 | BCQ v3, solo PreonStar |

BCQ-M mejora a BCQ-S en todos los dominios evaluados (KL 0,0419 frente a 0,0513) a cambio de 0,63 GiB adicionales de pesos en GPU. Frente al BF16, la pérdida de calidad es pequeña en KL pero apreciable en PPL de prosa (6,775 frente a 6,619).

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones dañinas que el Qwen4 stock rechaza y no incorpora capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- Build archivada: el autor recomienda Unbound 1.4 BCQ-M para instalaciones nuevas; esta build se mantiene solo para comparación con BCQ-S v3.0.
- Formato no estándar: BCQ no es GGUF y solo funciona en PreonStar (p36) con commits mínimos concretos (4882b3d para bucketed head, 9c7d94e para PLE Q8_0). No hay soporte en llama.cpp, Ollama, vLLM ni TGI.
- Hardware restringido: los pesos están pensados para AMD BC-250; no se documentan requisitos ni rendimiento en otras GPU.
- Longitud de contexto no disponible; las mediciones de velocidad se hicieron con contexto de 2K.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados son de fidelidad respecto al profesor BF16, no de exactitud en tareas abiertas.
- La comprobación de la cabeza multilingüe y la evaluación eval6 en runtime p36 no se ejecutaron en esta build.
- La licencia Apache 2.0 se acompaña del NOTICE de nokeep, cuyos términos de atribución aplican a esta build.
- El modelo base tiene 20.480.458.752 parámetros según los metadatos del Hub, frente a los ~35B que sugiere la nomenclatura; la discrepancia no se explica en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Versión recomendada (Unbound 1.4 BCQ-M): https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Build BCQ-S v3.0: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ
- Build BCQ-M del Qwen4 base: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- nokeep labs: https://nokeep.ai
