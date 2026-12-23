# Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-1.3-BCQ-M es una cuantización en formato BCQ-M (tier medio) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura del Qwen4-35B-A3B de Alibaba. La publica el usuario Trecto y está pensada específicamente para ejecutarse en GPUs AMD BC-250 mediante el runtime PreonStar (`p36`), un motor propio con soporte Vulkan.

El modelo es un transformer de arquitectura MoE (mixture of experts) con atención GDN, hyper-connections y Multi-Token Prediction (MTP). El checkpoint cuantizado ocupa 48,1 GB en el repositorio, con 20.480.458.752 parámetros en los pesos y 12,43 GiB de VRAM residente en la BC-250. La longitud de contexto segura en una BC-250 de 16 GB es de ~160K tokens con SealKV K4V2, ~214K con K2V2 y ~131K con cuantización Q4/Q4 sin MTP.

Su relevancia radica en dos factores: por un lado, es una de las pocas cuantizaciones nativas para BC-250 (no GGUF) que alcanza velocidades de decodificación de 99-100 t/s sin MTP y 140-141 t/s con MTP en esa GPU; por otro, ofrece una alternativa sin capa de seguridad añadida para casos de uso que requieren seguir instrucciones que el modelo base rechaza, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GDN, hyper-connections y MTP |
| Parametros totales | 20.480.458.752 (pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | ~160K (SealKV K4V2), ~214K (K2V2), ~131K (Q4/Q4, MTP off) en BC-250 16 GB |
| Tipos de cuantizacion | BCQ-M nativo (q8r, q6r, nf4b, XCOAL); PLE en q4 o Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ-M nativo (safetensors + bin + json), no GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con atención GDN (probablemente Gated DeltaNet o similar), hyper-connections y Multi-Token Prediction (MTP). El fine-tune Unbound v1.3 de nokeep.ai elimina la capa de seguridad del modelo original y añade un `lm_head` propio (corrección multilingüe de nokeep). Los tensores MTP son idénticos a los del Qwen4-35B-A3B de 2026-12-07 (31 tensores byte a byte iguales).

La cuantización BCQ-M aplica un esquema propio: los expertos enrutados por capa se almacenan en `experts/experts_00..39.safetensors` con códigos XCOAL, escalas de grupo u8, super-escalas f16 por fila y una `expert_table`; el tronco (atención, GDN, hyper-connections, router) en `q8r`/`q6r`; y el `lm_head` con bucketing de 72.700 filas calientes en `q8r` y 175.620 frías en `nf4b`. El PLE (probablemente positional/layer embedding) se mmap-ea desde host en `ple/ple_ngram.bin` (q4) o `ple/ple_ngram_q8_0.gguf` (Q8_0, 20,27 GiB). No se han publicado datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del fine-tune.

## Capacidades

- Generación de texto y razonamiento multiturno en contexto largo (hasta ~160K-214K tokens según configuración).
- Capacidad de código y agentes: el evaluador eval6 incluye dominios `agentic_code` y `tools` con KL de 0,0347 y 0,0159 respectivamente frente al teacher BF16.
- Matemáticas: dominio `math` con KL 0,0394 y top-1 del 96,19 %.
- Soporte multilingüe: 8 idiomas declarados (en, zh, pt, es, ja, ko, ru, ar) más etiqueta `multilingual`.
- Visión opcional: el repositorio incluye proyecciones multimodales `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB) y `q8r` (444 MiB) para entrada de imágenes, con soporte en builds de PreonStar con BCQ vision.
- MTP (Multi-Token Prediction) para decodificación especulativa: hasta 140 t/s con `--mtp-draft 5 --mtp-margin 1.0`.
- Modo sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.
- Tool calling y function calling: no se detalla explícitamente en la model card, pero el dominio `tools` del eval6 sugiere soporte.

## Casos de uso

- Investigación de seguridad en IA: el modelo permite estudiar el comportamiento de modelos sin capa de seguridad en entornos controlados, comparando respuestas con el Qwen4-35B-A3B original y midiendo la eficacia de las salvaguardas.
- Evaluación de cuantizaciones en hardware AMD BC-250: al ser BCQ-M nativo con 12,43 GiB residentes y 99-141 t/s, sirve como referencia para medir la calidad de cuantización (KL 0,0419 global, top-1 94,41 %) frente al teacher BF16.
- Atención al cliente con contexto largo: los ~160K-214K tokens de contexto permiten gestionar conversaciones multi-turno con historiales extensos y documentos adjuntos, siempre que se añada una capa de moderación propia.
- Generación de código en pipelines de CI/CD: el dominio `agentic_code` con KL 0,0347 y top-1 94,00 % lo hace adecuado para tareas de agente de código, aunque requiere validación humana por el riesgo de alucinación.
- Procesamiento de documentos multilingües: con 8 idiomas declarados y ventana de contexto amplia, puede resumir y extraer información de contratos, informes o artículos en inglés, chino, portugués, español, japonés, coreano, ruso y árabe.
- Despliegue en edge con GPU AMD BC-250: el formato BCQ-M y el runtime PreonStar permiten ejecutar un MoE de ~20B parámetros en una GPU de 16 GB con velocidades de 100-140 t/s, algo inviable con cuantizaciones GGUF estándar en ese hardware.
- Análisis de imágenes con el proyector multimodal: usando `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB) se pueden procesar imágenes junto con texto, con codificación de imagen ~2x más rápida que el mmproj GGUF de 586 MiB.
- Razonamiento matemático asistido: el dominio `math` con top-1 del 96,19 % lo hace útil para resolución de problemas paso a paso en entornos educativos o de investigación, con supervisión.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de turno de asistente, teacher BF16 de Unbound, top-4096) con el evaluador Torch `bcq_eval6.py`:

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 | BCQ-S KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % | 0,0400 |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % | 0,0470 |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % | 0,0714 |
| Todos los tokens de asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % | 0,0513 |

Verificación GPTQ: 0,1167 KLD, 89,3 % top-1. No medido en este build: eval6 en el runtime `p36` (en el modelo base dio 0,0539 frente a 0,0531 en torch). La comprobación del head multilingüe no se ejecutó en este build.

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `b329f43`, Q8_0 PLE, 2026-12-17):

| Decodificación | Unbound BCQ-M (2 reps) |
|---|---:|
| MTP off | 99,2-100,4 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 139,9-141,2 t/s |

Los números de BCQ-S v3.0 (146,5-148,4 t/s con MTP) provienen de un build anterior de PreonStar (`2dd0e50`) y no son directamente comparables.

## Requisitos de hardware

- VRAM estimada: 12,43 GiB residentes en BC-250 (16 GB). El PLE Q8_0 opcional requiere 20,27 GiB de host mmap.
- GPU recomendadas: AMD BC-250 (objetivo principal). No se han publicado datos para A100, H100 ni RTX 4090; el formato BCQ-M solo se ejecuta en PreonStar (`p36`), no en vLLM, llama.cpp ni Ollama.
- Cabe en consumer GPU: sí, en BC-250 de 16 GB. Para otras consumer GPUs no hay soporte documentado.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`) con Vulkan, commit mínimo `4882b3d` (bucketed head) o `9c7d94e` (Q8_0 PLE). Visión opcional con `--vision` y builds con soporte BCQ vision.
- Latencia y throughput: 99,2-100,4 t/s sin MTP; 139,9-141,2 t/s con MTP en BC-250 a 2K de contexto.
- Contexto seguro en BC-250 de 16 GB: ~160K con SealKV K4V2, ~214K con K2V2, ~131K con Q4/Q4 sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-1.3-BCQ-M | 20.480.458.752 (pesos) | ~160K-214K (BC-250) | KL 0,0419, top-1 94,41 %; 99-141 t/s en BC-250 | apache-2.0 | BCQ-M nativo, solo PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ-M | no disponible | no disponible | no disponible | no disponible | BCQ-M, mismo runtime |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | no disponible | no disponible | Teacher de referencia (PPL 2,278 global) | no disponible | BF16, requiere más VRAM |
| BCQ-S v3.0 (versión anterior) | no disponible | no disponible | KL 0,0513, top-1 inferior en todos los dominios | no disponible | BCQ-S, 58.969 filas calientes |

La cuantización BCQ-M mejora en todos los dominios frente a BCQ-S v3.0 (KL 0,0419 vs 0,0513 global) y supera ampliamente a GPTQ (0,1167 KLD). El head usa 72.700 filas calientes en `q8r` y 175.620 frías en `nf4b`, compartidas con Trecto/Qwen4-35B-A3B-BCQ-M.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no añade capa de seguridad. No exponer directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: presente como en cualquier LLM; el dominio `chat` tiene el KL más alto (0,0566) y top-1 más bajo (92,13 %) del eval6.
- Contexto limitado por hardware: aunque el modelo soporta ventanas largas, en BC-250 de 16 GB el contexto seguro máximo es ~131K-214K según configuración de KV.
- Restricción de runtime: el formato BCQ-M solo funciona en PreonStar (`p36`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Unbound de nokeep.ai incluye un `NOTICE` cuyos términos de atribución aplican y deben respetarse.
- La comprobación del head multilingüe no se ejecutó en este build; el rendimiento multilingüe real no está verificado.
- El eval6 en el runtime `p36` no se midió en este build (solo en el modelo base: 0,0539 vs 0,0531 en torch).
- Los benchmarks eval6 miden fidelidad frente al teacher BF16, no calidad absoluta de tareas; no hay resultados de MMLU, HumanEval ni GSM8K publicados.
- El PLE Q8_0 opcional requiere 20,27 GiB de host mmap, lo que puede ser problemático en máquinas con poca RAM.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Cuantización BCQ-M del base: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
