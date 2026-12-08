# Trecto/Qwen4-35B-A3B-BCQ

## Resumen

Qwen4-35B-A3B-BCQ es una cuantización GPU-native del modelo de texto Qwen4-35B-A3B, publicada por el usuario Trecto bajo el identificador `qwen4-35b-bcq-short-v3`. No es un modelo nuevo entrenado desde cero, sino un paquete de pesos recomprimidos en el formato propietario BCQ (BC-250-native Quantization), un códec y contenedor diseñado específicamente para ejecutarse en la GPU integrada AMD BC-250 (RDNA2, RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada) mediante el runtime `p36` del mismo autor. El modelo base es el Qwen4-35B-A3B de Alibaba Qwen, un transformer híbrido con 40 capas que combinan GatedDeltaNet y Qwen Sparse Attention, 256 expertos enrutados y un total de 35B parámetros con 3B activos por token (arquitectura MoE).

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B, y por otro el trabajo de cuantización, que consigue meter los 32,21B parámetros de los expertos enrutados en 11,97 GiB de pesos residentes en GPU más 10,13 GiB de tabla n-gram PLE mapeada desde host, dejando espacio para contexto de hasta 192K tokens en una APU de 15,34 GiB. El paquete incluye además una capa opcional de Multi-Token Prediction (MTP) que acelera la decodificación entre un 28% y un 45% según el contexto.

Se trata de un artefacto muy especializado: solo es ejecutable con `p36` sobre hardware BC-250 con Vulkan, no es compatible con llama.cpp, vLLM ni otros runtimes convencionales, y no incluye los pesos del codificador visual del modelo original. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas con GatedDeltaNet + Qwen Sparse Attention (QSA), 256 expertos enrutados, 4 hyper-connections, tabla PLE n-gram de 160M filas |
| Parametros totales | 35B (modelo base); 32,21B en expertos enrutados según la model card |
| Parametros activos | 3B (aproximado, según el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 192K tokens en BC-250 (196.608 con KV Q8_0 K / Q4_0 V); 32K por defecto en `p36` |
| Tipos de cuantizacion | BCQ con códecs XCOAL: `pv2` (2,09 bpw), `pv25` (2,59 bpw), `nf4b` (4,125 bpw) para expertos; `q8r` (8,125 bpw) y `q6r` (6,125 bpw) para trunk sensible; `f16`/`f32`/`bf16` para normas y biases; PLE n-gram en Q4 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (`bcq.json`, `trunk.safetensors`, `head.safetensors`, `experts_00..39.safetensors`, `ple_ngram.bin`, `mtp.safetensors` opcional); no es GGUF ni safetensors estándar |
| Tamano del repositorio | 25,0 GB |
| Hardware objetivo | AMD BC-250 (RDNA2, GFX1013, 40 CUs, 15,34 GiB UMA), Vulkan |
| Runtime | `p36` (https://github.com/trecto/q36) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que alterna capas de atención lineal GatedDeltaNet con capas de Qwen Sparse Attention (QSA), un mecanismo de atención dispersa que permite manejar contextos muy largos con coste reducido. La capa MoE contiene 256 expertos enrutados por capa, de los cuales se activan un subconjunto reducido por token (de ahí los 3B activos sobre 35B totales). Incorpora además cuatro hyper-connections, un experto compartido y una tabla PLE (Probabilistic Lookup Embedding) n-gram de 160.003.584 filas que actúa como memoria asociativa de n-gramas. El modelo base incluye un codificador visual (`visual.*`) que esta cuantización no incluye.

El trabajo de Trecto no reentrena el modelo: recomprime los pesos con asignación de bits ponderada por sensibilidad (Hessian), rotaciones de signo WHT-32 por capa, códecs vectoriales 2D globales (`cb_gu`, `cb_dn`) y mantiene en mayor precisión el trunk sensible (routers, proyecciones de atención, hyper-connections, shared expert, `lm_head` en `q8r` con 512 clusters k-means esféricos). La tabla PLE se pre-cuantiza a Q4 y se mapea desde host sin cargarse en VRAM. El paquete incluye una capa MTP opcional de 259,6 MiB que permite decodificación especulativa multi-token. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto en inglés y chino, con soporte de plantilla de chat (`chat_template.jinja`).
- Razonamiento de múltiples pasos y respuesta a preguntas de conocimiento (MMLU-Pro evaluado en el smoke test del autor).
- Contexto largo real: recuperación exacta verificada en pruebas needle-in-a-haystack a 41K y 123K tokens con QSA.
- Decodificación especulativa mediante la capa MTP opcional (hasta 5 tokens de borrador, margen 1.0).
- Inferencia en hardware de gama integrada con memoria unificada, sin GPU discreta.
- No incluye visión: los pesos `visual.*` no están en este paquete (text-only).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta modo thinking ni etiquetas think en la model card.

## Casos de uso

- Despliegue de un LLM de 35B en una APU AMD BC-250 de 15,34 GiB: el paquete permite ejecutar el modelo completo con contexto de 32K por defecto y hasta 192K con KV cuantizado, algo inviable con pesos BF16 en ese hardware.
- Procesamiento de documentos largos en local: con QSA y contexto de 123K verificado en needle-in-a-haystack, se pueden resumir o extraer información de contratos, informes o código extenso sin truncar.
- Asistencia conversacional multi-turno en inglés o chino sobre hardware de bajo consumo, usando la plantilla de chat incluida y el binario `p36` en modo interactivo.
- Evaluación comparativa de técnicas de cuantización: el repositorio publica métricas de perplejidad, fidelidad de logits (KLD 0,1182, 89,2% top-1) y throughput frente a GGUF, útil para investigadores que estudien códecs de pesos.
- Generación de código y razonamiento técnico en entornos aislados sin GPU discreta, aprovechando el rendimiento de decodificación de 78–95 t/s según contexto.
- Prototipado de pipelines de decodificación especulativa: la capa MTP opcional permite medir el trade-off entre velocidad (+28–45% decode) y consumo de UMA (+336 MiB a 80K).
- Benchmarking de hardware RDNA2/Vulkan: los scripts `p36-bench` permiten barrer longitudes de contexto de 2K a 32K con pasos multiplicativos.

## Benchmarks y rendimiento

Datos medidos por el autor en AMD BC-250 (15,34 GiB UMA) comparando BCQ `short-v3` con GGUF `NanoPlus-V3` sobre NVMe:

| Metrica | BCQ short-v3 | GGUF NanoPlus-V3 | Delta |
|---|---:|---:|---:|
| Pesos residentes en GPU | 11,97 GiB | ~12,0 GiB | Paridad |
| WikiText-2 PPL (`-c 512`, 10.200 tok) | 6,9547 ± 0,1854 | 7,4121 ± 0,1976 | -0,457 PPL (-6,2%) |
| WikiText-2 Top-1 next-token | 57,52% | 56,61% | +0,91% |
| `p36-eval --suite hard-smoke` (temp 0, 4K) | 7/12 (5/6 MMLU-Pro, 2/2 Juliet) | 5/12 (3/6 MMLU-Pro, 2/2 Juliet) | +2 aciertos |
| Fidelidad de logits BF16 (`ref_top64`) | KLD 0,1182; 89,2% top-1 | — | — |
| 2K contexto | 674,4 t/s prefill · 93,4 t/s decode | 627,9 t/s · 87,6 t/s | +6,7% decode |
| 8K contexto | 646,8 t/s prefill · 95,3 t/s decode | 679,5 t/s · 85,5 t/s | +11,4% decode |
| 32K contexto (QSA) | 586,5 t/s prefill · 78,6 t/s decode | 594,2 t/s · 79,4 t/s | Paridad |
| Needle-in-a-haystack 41K (QSA) | PASS · 630,9 t/s · 85,4 t/s | — | Recuperación exacta |
| Needle-in-a-haystack 123K (QSA) | PASS · 560,6 t/s · 71,5 t/s | — | Recuperación exacta, 0 OOM |
| Asignación 192K (`-c 196608`, KV Q8/Q4) | PASS (14,13 GiB UMA, 88,8 t/s) | — | Sin OOM |
| Pico de decodificación en ráfaga | 103,0 tok/s | — | — |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) del modelo base Qwen4-35B-A3B en la información disponible.

## Requisitos de hardware

- VRAM/UMA: 11,97 GiB de pesos en GPU más 10,13 GiB de tabla PLE mapeada desde host; el conjunto requiere los 15,34 GiB de memoria unificada del BC-250 para contexto de 32K, y 14,13 GiB para la asignación de 192K con KV Q8/Q4.
- GPU objetivo: AMD BC-250 (RDNA2, GFX1013, 40 CUs). No se documenta compatibilidad con otras GPU.
- GPU de consumo: el paquete no está pensado para RTX 4090, A100 ni H100; el formato BCQ y el runtime `p36` son específicos de la APU BC-250 con Vulkan/RADV.
- Almacenamiento: se recomienda NVMe; las mediciones de throughput se hicieron sobre NVMe.
- Despliegue: únicamente mediante `p36` y `p36-bench` (https://github.com/trecto/q36). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 674,4 t/s prefill y 93,4 t/s decode a 2K; 586,5/78,6 t/s a 32K; 560,6/71,5 t/s a 123K. Con MTP activo, 135–143 t/s decode en contexto corto y 117 t/s a 24K, con un 5–8% de sobrecoste en prefill.
- Limitación térmica: prefills sostenidos de varios minutos (p. ej. 128K continuos) calientan la APU a 77–85 °C y bajan el reloj de ~2,0 GHz a ~1,6–1,8 GHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible en la información | Safetensors/BF16 (presumible) | Apache 2.0 | GPU discretas |
| Qwen4-35B-A3B-BCQ (esta ficha) | 35B totales, ~3B activos | Hasta 192K en BC-250 | BCQ (códecs XCOAL) | Apache 2.0 | AMD BC-250, Vulkan |
| GGUF `NanoPlus-V3` (referencia del autor) | No disponible | No disponible | GGUF | No disponible | No disponible |

La comparativa con alternativas de la misma categoría (otros MoE de ~35B con ~3B activos) no está disponible en la información proporcionada. El único contraste cuantificado es frente al GGUF `NanoPlus-V3` del propio autor, con mejor PPL y decodificación superior en contexto corto y medio.

## Limitaciones y advertencias

- Solo texto: no incluye el codificador visual del modelo base; no sirve para tareas multimodales.
- Compatibilidad restringida: requiere el runtime `p36` y hardware AMD BC-250 con Vulkan. No es portable a llama.cpp, vLLM, Ollama ni a GPU NVIDIA.
- La capa MTP y el `lm_head` con clustering k-means requieren `p36` `feat/bcq` P9 o posterior; versiones anteriores devuelven identificadores de token incorrectos.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- La cuantización a 2,67 bpw promedio en expertos introduce pérdida de fidelidad (KLD 0,1182 frente a BF16, 89,2% de coincidencia top-1), aceptable para uso general pero no para tareas que exijan precisión numérica estricta.
- Limitación térmica: el rendimiento sostenido cae por throttling en prefills largos (de ~2,0 a ~1,6–1,8 GHz).
- El contexto práctico baja a ~150–160K si se activa MTP (frente a ~192K sin él) por el consumo extra de UMA.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica está atada a un hardware muy concreto y a un runtime mantenido por un único autor.
- No se documenta soporte de tool calling, function calling ni modo thinking; no asumir su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime `p36`: https://github.com/trecto/q36
- No se han encontrado en la información proporcionada papers, blogs, demos ni otros repositorios adicionales.
