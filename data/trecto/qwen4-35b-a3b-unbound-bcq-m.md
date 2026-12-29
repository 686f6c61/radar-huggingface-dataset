# Trecto/Qwen4-35B-A3B-Unbound-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-BCQ-M es una cuantización en formato nativo BCQ-M (tier medio) del fine-tune sin censura Qwen4-35B-A3B-Unbound v1.3, desarrollado por nokeep labs y cuantizado por el usuario Trecto. El modelo base es un Mixture-of-Experts de Qwen (Qwen4-35B-A3B) con 35.000 millones de parámetros nominales y 3.000 millones activos por token, afinado para eliminar las capas de rechazo del modelo original. Esta ficha cubre la variante cuantizada, que no está en GGUF sino en un formato propietario BCQ-M pensado específicamente para ejecutarse en GPUs AMD BC-250 mediante el runtime PreonStar (p36) con backend Vulkan.

El problema que resuelve esta variante es el despliegue de un MoE de 35B en hardware de gama baja con memoria muy limitada: la cuantización BCQ-M deja el modelo en aproximadamente 12,43 GiB residentes en GPU, lo que permite ejecutarlo en una BC-250 de 16 GB con contexto seguro de hasta ~160K tokens (SealKV K4V2), ~214K con K2V2, o ~131K con Q4/Q4 sin MTP. La velocidad de decodificación medida en BC-250 es de 99,2–100,4 t/s sin MTP y 139,9–141,2 t/s con MTP activado, cifras notables para el hardware.

Es relevante ahora porque demuestra una vía alternativa de cuantización (BCQ/XCOAL) fuera del ecosistema GGUF, con métricas de fidelidad frente al teacher BF16 publicadas (KL 0,0419 global, top-1 94,41 % en eval6), soporte multimodal image-text-to-text mediante un mmproj separado y capacidades multilingües en ocho idiomas más multilingüe. El modelo incluye además decodificación especulativa MTP y una cabeza de salida "bucketed" (72.700 filas calientes en q8r + 175.620 frías en nf4b).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con atención/GDN/hyper-connection/router en el trunk, decodificación especulativa MTP y PLE (probablemente n-gram embedding) |
| Parámetros totales | ~35B nominales (metadatos Hub: 20.480.458.752 pesos) |
| Parámetros activos | ~3B (MoE A3B) |
| Longitud de contexto | ~160K con SealKV K4V2, ~214K con K2V2, ~131K con Q4/Q4 y MTP off (en BC-250 de 16 GB); el servidor de ejemplo arranca con `-c 65536` |
| Tipos de cuantización | BCQ-M nativa (no GGUF): q8r/q6r en trunk, XCOAL en expertos, q8r + nf4b en lm_head, PLE en q4 o Q8_0, mmproj de visión en q6r/q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe |
| Licencia | Apache 2.0 (con términos de atribución de nokeep aplicables) |
| Formato de pesos | safetensors + binarios BCQ nativos (bcq.json, experts/*.safetensors, trunk.safetensors, head.safetensors, mtp.safetensors, ple/*) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El fine-tune Unbound de nokeep labs elimina las capas de seguridad del modelo original y añade su propia `lm_head` (la "corrección multilingüe" de nokeep), por lo que la cabeza de salida de esta cuantización es propia y no la del Qwen4 stock. El modelo incorpora además MTP (multi-token prediction) para decodificación especulativa, en concreto la actualización de Qwen del 2026-12-07, con los 31 tensores MTP idénticos byte a byte a los de Qwen4-35B-A3B.

La cuantización BCQ-M de Trecto reorganiza los pesos en un layout propio: `experts/` contiene 40 ficheros safetensors por capa con códigos XCOAL, escalas de grupo u8 y superescalas de fila f16; `trunk.safetensors` guarda atención, GDN, hyper-connection y router en q8r/q6r; `head.safetensors` implementa una cabeza "bucketed" con 72.700 filas calientes en q8r (elegidas por masa en eval6 y en 20 wikipedias) y 175.620 filas frías en nf4b; y `ple/` contiene la tabla PLE mapeada desde host. La fidelidad frente al teacher BF16 de Unbound v1.3 se midió con el evaluador torch `bcq_eval6.py` (sin cuantización KV en runtime), mostrando una KL global de 0,0419 y top-1 del 94,41 % sobre 47.398 tokens.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta ~160K–214K tokens según configuración de SealKV en BC-250).
- Razonamiento, matemáticas y generación de código, medidos en el eval6 del autor (dominios tools, agentic_code, math, chat).
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text) mediante un mmproj Qwen4 separado en q6r (338 MiB) u q8r (444 MiB).
- Soporte multilingüe en inglés, chino, portugués, español, japonés, coreano, ruso y árabe, más multilingüe general.
- Decodificación especulativa MTP con drafts configurables (`--mtp-draft 5 --mtp-margin 1.0`).
- Sin capas de seguridad: el modelo sigue instrucciones que Qwen4 stock rechaza (por diseño del fine-tune Unbound).
- Modo servidor HTTP con `p36-server` y backend Vulkan.

## Casos de uso

- Asistente conversacional en hardware de gama baja: una BC-250 de 16 GB puede servir un MoE de 35B con 12,43 GiB residentes y contexto de 64K–160K, a 100–140 t/s, apto para chat multi-turno local.
- Generación de código asistida por agentes: el dominio agentic_code del eval6 (KL 0,0347, top-1 94,00 %) respalda su uso en bucles multi-paso sobre repositorio, siempre que se integre con tool calling por parte del entorno.
- Evaluación de investigación sobre cuantización: el modelo sirve como caso de estudio de BCQ/XCOAL frente a GGUF o GPTQ (comparación GPTQ publicada: 0,1167 KLD, 89,3 % top-1 frente a 0,0419 KLD y 94,41 % top-1 de BCQ-M).
- Despliegue en laboratorio sin restricciones de contenido: adecuado para investigación en seguridad de modelos (jailbreaks, robustez), con la advertencia de no exponerlo a usuarios finales sin moderación.
- Análisis de imágenes en servidor local: con el mmproj q6r/q8r se pueden realizar tareas image-text-to-text (descripción, QA visual) sobre el mismo runtime PreonStar con Vulkan.
- Simulación de agentes de herramientas en idiomas no ingleses: su multilingüismo (es, pt, zh, ja, ko, ru, ar) permite pilotos conversacionales con tool calling en entornos restringidos.
- Pruebas de rendimiento de inferencia en GPUs AMD BC-250: los números publicados (99,2–141,2 t/s) sirven de referencia para benchmarking de nuevas builds de PreonStar.

## Benchmarks y rendimiento

Evaluación eval6 sobre tokens de turno de asistente frente al teacher BF16 de Unbound v1.3 (evaluador torch `bcq_eval6.py`, top-4096, sin cuantización KV en runtime):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % | 0,0400 |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % | 0,0470 |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % | 0,0714 |
| Todos los tokens de asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % | 0,0513 |

Comparación con GPTQ (publicada por el autor): 0,1167 KLD y 89,3 % top-1. No se midió eval6 en el runtime p36 sobre esta build.

Rendimiento en AMD BC-250 (PreonStar `b329f43`, 2K de contexto, 128 tokens, Q8_0 PLE, 2026-12-17):

| Modo de decodificación | Velocidad |
|---|---:|
| MTP off | 99,2–100,4 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 139,9–141,2 t/s |

No se han publicado resultados MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,43 GiB residentes en GPU para el modelo principal BCQ-M.
- GPU objetivo principal: AMD BC-250 con 16 GB de memoria y backend Vulkan; es el único hardware validado en la información disponible.
- Cabe en consumer GPU: sí, en BC-250 de 16 GB; no hay datos publicados para RTX 4090, A100, H100 u otras GPUs. El formato BCQ-M solo funciona en el runtime PreonStar (`p36`), por lo que otras GPUs dependen de que PreonStar soporte Vulkan en ellas.
- Opciones de despliegue: exclusivamente PreonStar `p36-server --vulkan`; no es compatible con vLLM, llama.cpp, Ollama ni TGI (el formato no es GGUF).
- Commit mínimo de PreonStar: `4882b3d`+ para cabeza bucketed y `9c7d94e`+ para PLE Q8_0.
- Contexto seguro en BC-250: ~160K con SealKV K4V2, ~214K con K2V2, ~131K con Q4/Q4 y MTP off; el ejemplo de arranque usa 65.536 tokens.
- Latencia y throughput: 99,2–100,4 t/s sin MTP; 139,9–141,2 t/s con MTP (medidos en BC-250, 2K de contexto).
- Memoria adicional en host para PLE Q8_0: 20,27 GiB de mmap; la variante q4 embebida reduce ese requisito.
- Visión opcional: mmproj q6r de 338 MiB (recomendado, ~2x más rápido en codificación de imagen que el GGUF de 586 MiB) o q8r de 444 MiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-BCQ-M (esta ficha) | ~35B MoE, ~3B activos | ~131K–214K en BC-250 | KL 0,0419, top-1 94,41 % (eval6); 99–141 t/s en BC-250 | Apache 2.0 | PreonStar (p36) únicamente |
| Trecto/Qwen4-35B-A3B-BCQ-M | ~35B MoE, ~3B activos | no disponible | no disponible en la información proporcionada | Apache 2.0 | PreonStar (p36) |
| Trecto/Qwen4-35B-A3B-Unbound-BCQ-S (tier superior) | ~35B MoE, ~3B activos | no disponible | KL 0,0513 global en eval6 | Apache 2.0 | PreonStar (p36) |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | ~35B MoE, ~3B activos | no disponible | Es el teacher de la evaluación | Apache 2.0 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El modelo es un fine-tune sin censura: según la model card original, sigue instrucciones dañinas que Qwen4-35B-A3B stock rechaza. No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- El formato BCQ-M no es GGUF ni safetensors estándar: solo se ejecuta en PreonStar (`p36`), lo que limita la portabilidad y el ecosistema de herramientas.
- Riesgo de alucinación: es un modelo de lenguaje de 35B sin benchmarks estándar publicados (no hay MMLU, HumanEval ni GSM8K en la información disponible), por lo que la fiabilidad fuera de dominio es difícil de acotar.
- La cuantización introduce pérdida frente al teacher BF16: KL 0,0419 global y top-1 94,41 % (es decir, ~5,6 % de discrepancias top-1 en tokens de asistente).
- Limitación de licencia: aunque es Apache 2.0, la model card indica que se aplican los términos de atribución (NOTICE) de nokeep.
- Restricción de hardware: el único hardware validado es la AMD BC-250 con 16 GB; el contexto seguro y las velocidades publicadas solo están verificados en ese entorno.
- La comprobación multilingüe de la cabeza bucketed no se ejecutó en esta build; el rendimiento en los ocho idiomas declarados no está medido específicamente.
- El contexto máximo depende de SealKV y puede requerir configuración (K4V2/K2V2 o Q4/Q4); con Q4/Q4 y MTP off baja a ~131K.
- La versión Q8_0 de PLE requiere 20,27 GiB de mmap en host; sin ese requisito hay que usar la PLE q4.
- No se ha medido eval6 en el runtime p36 sobre esta build; los números de calidad provienen del evaluador torch.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Repositorio PreonStar: https://github.com/Trecto34/PreonStar
- Cuantización hermanada en base Qwen4: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
