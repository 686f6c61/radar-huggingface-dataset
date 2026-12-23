# Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-1.4-BCQ-M es una cuantización en formato propietario BCQ-M del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.4, un fine-tune sin censura de Qwen4-35B-A3B. Lo publica el usuario Trecto y está pensado específicamente para ejecutarse en GPUs AMD BC-250 mediante el runtime Vulkan PreonStar (p36), no en llama.cpp ni en ecosistemas GGUF convencionales. El modelo base es un Mixture-of-Experts con 35B de parámetros totales y 3B activos por token, según la nomenclatura A3B.

La relevancia de esta ficha radica en que muestra una vía alternativa de despliegue de modelos MoE grandes en hardware de consumo con memoria limitada: el pack ocupa 48,1 GB en disco, pero el runtime mantiene residentes solo 12,43 GiB de VRAM gracias a la carga por mmap del trunk, los expertos por capas y la tabla PLE en host. Incluye decodificación especulativa con cabeza MTP, cuantización mixta por bloques (q8r/q6r en trunk, XCOAL en expertos, lm_head con filas calientes y frías) y soporte opcional de visión mediante un proyector multimodal separado.

El modelo está etiquetado como uncensored y la propia model card advierte de que sigue instrucciones dañinas que Qwen4 rechaza, sin capa de seguridad añadida, por lo que no debe exponerse directamente a usuarios finales sin moderación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con trunk de atención/GDN/hyper-connection y router; cabeza MTP opcional |
| Parametros totales | 35B (20.480.458.752 parámetros en pesos completos según metadatos del Hub) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | Hasta ~214K con SealKV K2V2 en BC-250 de 16 GB; ~160K con K4V2; ~131K con Q4/Q4 y MTP desactivado; configuración de ejemplo con -c 65536 |
| Tipos de cuantizacion | BCQ-M propietario: trunk q8r/q6r, expertos XCOAL con escalas u8 y super-escalas f16, lm_head bucketed (q8r caliente + nf4b frío), PLE en q4 o Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe |
| Licencia | Apache 2.0 (con NOTICE de atribución de nokeep aplicable) |
| Formato de pesos | BCQ-M nativo (no GGUF); safetensors por capas + manifiesto bcq.json + PLE en .bin/.gguf; requiere PreonStar (p36) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B en configuración Mixture-of-Experts: un trunk compartido con capas de atención, GDN (gated delta network) y hyper-connection, más un router que selecciona expertos por token. La cuantización BCQ-M distribuye los pesos en ficheros separados: `experts/experts_00..39.safetensors` para los expertos enrutados por capa, `trunk.safetensors` para atención/GDN/router, `head.safetensors` para `lm_head` y `embed_tokens`, y `ple/` para la tabla n-gram PLE cargada por mmap desde host. La cabeza `lm_head` usa un esquema bucketed con 72.700 filas calientes en q8r y 175.620 filas frías en nf4b, más una permutación `lm_head_perm`.

El fine-tune Unbound 1.4 de nokeep se entrenó para eliminar capas de rechazo del Qwen4 original; la model card no detalla el dataset, el número de tokens ni si hubo RLHF/DPO. La cuantización BCQ-M se evaluó contra el profesor BF16 de Unbound 1.4 con un evaluador Torch (`bcq_eval6.py`) sin cuantización de KV en runtime. La decodificación especulativa se apoya en una cabeza MTP opcional (`mtp.safetensors`, 259,7 MiB, Qwen 2026-12-07) que en BC-250 aumenta el throughput de 99,3 a 154,2 t/s con `--mtp-draft 5 --mtp-margin 1.0`.

## Capacidades

- Generación de texto y razonamiento multilingüe en en, zh, pt, es, ja, ko, ru y ar.
- Soporte de tool calling y function calling, con un dominio de evaluación específico ("tools") en la tabla de calidad.
- Capacidades agénticas y de código: el dominio "agentic_code" aparece evaluado con 10.013 tokens de referencia.
- Razonamiento matemático: dominio "math" evaluado con 14.916 tokens.
- Visión opcional mediante proyector multimodal BCQ-native (`mmproj-Qwen4-35B-A3B-q6r.safetensors` o `q8r`), reutilizable entre todos los repos BCQ/BCQ-M de Qwen4.
- Decodificación especulativa con cabeza MTP para acelerar la generación.
- Modo sin censura (uncensored): sigue instrucciones que el Qwen4 base rechaza, sin capa de seguridad añadida.
- No se documentan capacidades de audio ni de agente autónomo con planificación multi-paso más allá de lo implícito en el dominio agentic_code.

## Casos de uso

- Inferencia local en GPU AMD BC-250: el pack está optimizado para ejecutarse con 12,43 GiB de VRAM residente en una BC-250 de 16 GB vía Vulkan y PreonStar, lo que permite servir un MoE de 35B en hardware de gama baja.
- Servidor de chat multilingüe con contexto largo: con SealKV K2V2 llega a ~214K tokens de contexto, adecuado para conversaciones multi-turno extensas o análisis de documentos largos en español, inglés, chino o portugués.
- Asistente de código y tareas agénticas: el dominio agentic_code y el soporte de tool calling permiten integrarlo en pipelines que requieran invocar funciones o generar parches de código.
- Automatización de atención al cliente con moderación propia: la ventana de contexto amplia y el multilingüe lo hacen viable, pero la advertencia de safety obliga a interponer una capa de moderación antes de exponerlo a usuarios finales.
- Investigación sobre cuantización y formatos alternativos: sirve como referencia para estudiar BCQ-M frente a GGUF/GPTQ, con métricas KL y top-1/top-5 publicadas contra el profesor BF16.
- Análisis de imágenes con el proyector de visión: descargando `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB) se habilita entrada multimodal con codificación de imagen aproximadamente 2x más rápida que el mmproj GGUF de 586 MiB.
- Evaluación de decodificación especulativa: la cabeza MTP permite medir el impacto de `--mtp-draft` y `--mtp-margin` en throughput real sobre BC-250 (99,3 vs 154,2 t/s).

## Benchmarks y rendimiento

Calidad (eval6, tokens de turno de asistente, profesor BF16 Unbound 1.4, top-4096, evaluador Torch sin cuantización de KV en runtime):

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,465 | 1,464 | 0,0162 | 97,74 % | 99,98 % |
| agentic_code | 10.013 | 2,481 | 2,487 | 0,0351 | 94,13 % | 99,78 % |
| math | 14.916 | 1,874 | 1,855 | 0,0458 | 95,99 % | 99,91 % |
| chat | 17.080 | 3,256 | 3,265 | 0,0587 | 92,04 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,359 | 2,355 | 0,0448 | 94,37 % | 99,86 % |

Referencia GPTQ: 0,1267 KLD y 89,0 % top-1. No medido en esta build: eval6 sobre el runtime p36, pass@1 ni la comprobación de cabeza multilingüe.

Velocidad (AMD BC-250, p36-bench, contexto 2K, 128 tokens, PreonStar 393480d, PLE Q8_0, 2026-12-19):

| Decodificación | Unbound 1.4 BCQ-M |
|---|---:|
| MTP off | 99,3 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 154,2 t/s |

Prefill: 904 t/s a 2K. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM residente: 12,43 GiB en el runtime PreonStar con BCQ-M (trunk, expertos por capa y cabeza en GPU; PLE y embeddings por mmap en host).
- Tamaño en disco: 48,1 GB para el repo completo; la tabla PLE Q8_0 opcional añade 20,27 GiB de mmap en host y la PLE q4 ocupa 10,13 GiB.
- GPU objetivo: AMD BC-250 de 16 GB (validada con resultados de velocidad publicados). No se documentan pruebas en NVIDIA A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe en la BC-250; no hay datos para otras consumer GPUs.
- Despliegue: exclusivamente mediante PreonStar (p36) con backend Vulkan, commit mínimo `4882b3d` (bucketed head) o `9c7d94e` (PLE Q8_0). No es compatible con llama.cpp, Ollama, vLLM ni TGI porque el formato BCQ-M no es GGUF.
- Latencia y throughput: 99,3 t/s en decodificación con MTP off, 154,2 t/s con MTP on, y 904 t/s de prefill a contexto 2K en BC-250.
- Visión: requiere un build de PreonStar con soporte BCQ vision; el mmproj GGUF también funciona.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-1.4-BCQ-M (este) | 35B totales / 3B activos | hasta ~214K con SealKV K2V2 | BCQ-M (PreonStar) | Apache 2.0 | Cuantización BCQ-M del fine-tune Unbound 1.4; 12,43 GiB VRAM en BC-250 |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 (base) | 35B totales / 3B activos | no disponible en la información | safetensors BF16 | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad (profesor BF16) |
| Trecto/Qwen4-35B-A3B-BCQ-M | 35B totales / 3B activos | no disponible | BCQ-M | Apache 2.0 | Versión BCQ-M del Qwen4 base (no Unbound); comparte head.safetensors y PLE |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | safetensors | no disponible en la información | Modelo original con capa de seguridad; rechaza instrucciones dañinas |

## Limitaciones y advertencias

- Safety: el modelo sigue instrucciones dañinas que el Qwen4 stock rechaza y no incorpora capa de seguridad; la model card desaconseja exponerlo a usuarios finales sin moderación propia.
- Licencia y atribución: Apache 2.0 con NOTICE de nokeep; los términos de atribución de nokeep aplican al uso derivado.
- Compatibilidad restringida: el formato BCQ-M solo funciona en PreonStar (p36) con Vulkan; no hay soporte en llama.cpp, Ollama, vLLM ni TGI, lo que limita su portabilidad.
- Cobertura de evaluación parcial: no se han medido eval6 en el runtime p36, pass@1 ni la comprobación de cabeza multilingüe; los benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un fine-tune uncensored, la probabilidad de respuestas inventadas o peligrosas puede aumentar.
- Contexto efectivo dependiente del hardware: el contexto máximo (~214K) solo se alcanza con SealKV K2V2 en BC-250 de 16 GB; con Q4/Q4 y MTP off baja a ~131K.
- Idiomas: aunque se listan ocho idiomas, no hay evaluación multilingüe publicada.
- Cuantización agresiva en expertos y filas frías del lm_head (nf4b): puede degradar dominios poco representados en eval6.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- BCQ-M del Qwen4 base (referencia de head y PLE): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
