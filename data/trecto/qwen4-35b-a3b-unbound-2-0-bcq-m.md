# Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M

## Resumen

Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M es una cuantización de tipo BCQ-M (formato de pesos propio, no GGUF) del modelo nokeepai/Qwen4-35B-A3B-Unbound v2.0, un ajuste fino sin censura (uncensored) del Qwen4-35B-A3B original de Qwen. El modelo base es un transformer de arquitectura MoE con 35B de parámetros totales y 3B activos (de ahí el sufijo A3B).

La relevancia de esta versión radica en que comprime el modelo a 12,43 GiB de VRAM residente (unos 2,84 bits por peso en expertos enrutados) mediante el formato BCQ-M, lo que permite ejecutarlo en una GPU AMD BC-250 de 16 GB con velocidades de decodificación de 99-158 tokens por segundo. Sin embargo, el formato es propietario y requiere el motor PreonStar (p36) desarrollado por el mismo autor.

La cuantización mantiene una fidelidad alta respecto al modelo profesor en BF16 (KL de 0,0405 en tokens de turno de asistente, top-1 de 94,15 %) y conserva el pipeline multimodal image-text-to-text mediante un projection layer opcional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer, con MTP y PLE (ngram-based embedding) |
| Parámetros totales | 20.480.458.752 según metadatos del Hub (el nombre comercial indica 35B-A3B; la discrepancia no está explicada en la información disponible) |
| Parámetros activos | 3B (sufijo A3B) |
| Longitud de contexto | Variable según configuración: ~160K con SealKV K4V2, ~214K con K2V2, ~131K con KV Q4/Q4 y MTP off en BC-250 de 16 GB |
| Tipos de cuantización | BCQ-M (formato propietario), ~2,84 bpw en expertos enrutados, escalas u8, GPTQ bs=2, PLE q4 (10,13 GiB) o PLE q8_0 opcional (20,27 GiB), visión q6r o q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ-Q / BCQ-M (nativo, no GGUF) con safetensors para algunos componentes; requiere PreonStar (p36) |

## Arquitectura y entrenamiento

El modeloes una cuantización del ajuste fino Unbound v2.0 de nokeepai sobre Qwen4-35B-A3B. La arquitectura de Qwen4 MoE incluye expertos enrutados, un módulo MTP (multi-token prediction) que permite decodificación especulativa y una técnica denominada PLE (Probabilistic/Perplexity-based Learned Embeddings, tablas de n-gramas) que actúa como capa auxiliar. Tras el ajuste fino Unbound, el autor reconstruyó 2.0 desde el Qwen4-35B-A3B original: 23 de 33 shards difieren, incluyendo un `lm_head` reentrenado, mientras que `embed_tokens`, `mtp.safetensors`, la torre de visión y las tablas PLE permanecen sin cambios respecto a la versión anterior.

El proceso de cuantización usa la herramienta bcq-quant con el preset `bcq-m` (build `v4b-bcqm-u8-hb995ml995`, tag `v2.0`), con un promedio de 2,836164 bits por peso, escaleras `pv2,pv25,pv3,nf4b`, escalas u8, λ=0,60, α=0,70, GPTQ con batch size 2, y el `lm_head` bucketizado en 72.700 tokens calientes `q8r` y 175.620 tokens fríos `nf4b`. El entrenamiento original del ajuste fino Unbound (tokens, composición de dataset, si hubo RLHF/DPO) no está detallado en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional de tipo chat.
- Capacidades de visión (image-text-to-text) mediante un módulo de proyección opcional (`mmproj-Qwen4-35B-A3B-q6r.safetensors` o q8r).
- Codificación de imágenes con speedup de hasta ~2x con el proyector q6r respecto al GGUF de referencia.
- Decodificación especulativa mediante MTP (multi-token prediction) con parámetros `--mtp-draft 5 --mtp-margin 1.0` que elevan la velocidad de decodificación de ~99 a ~158 t/s.
- Soporte multilingüe (en, zh, pt, es, ja, ko, ru, ar).
- Comportamiento sin filtros de seguridad añadidos (uncensored): sigue instrucciones dañinas que el Qwen4 original rechaza.
- Integración con servidor OpenAI-compatible a través de `p36-server`.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta ~160-214K tokens según configuración de KV) y latencia de ~99-158 t/s en hardware de gama BC-250, permitiendo diálogos extensos con historial completo.
- Generación de código y asistencia técnica en entornos controlados: con contexto de ~160K tokens puede mantener repositorios completos en memoria, aunque la ausencia de capa de seguridad exige moderación adicional en producción.
- Investigación en seguridad y red-teaming: el modelo, al ser uncensored y seguir instrucciones dañinas, resulta útil para estudiar comportamientos de modelos sin filtros, siempre que se aísle adecuadamente.
- Análisis de documentos con imágenes: gracias a su pipeline image-text-to-text con proyector q6r/q8r puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue en hardware de consumo: la compresión a 12,43 GiB permite ejecutar un modelo MoE de ~35B totales en una GPU AMD BC-250 de 16 GB, algo imposible con cuantizaciones convencionales del modelo original en esa VRAM.
- Evaluación comparativa de cuantizaciones: con métricas de KL 0,0405-0,2445 y top-1 de 94,15-88,62 %, sirve como referencia de cuánta fidelidad se pierde al aplicar 2,84 bpw en un MoE grande.
- Prototipado multilingüe: cubre inglés, chino, portugués, español, japonés, coreano, ruso y árabe para pruebas de calidad multilingüe en hardware modesto.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Assistant-turn KL (vs BF16 teacher, eval6, top-4096) | 0,0405 |
| Assistant-turn top-1 | 94,15 % |
| Assistant-turn top-5 | 99,88 % |
| KL en los 6 dominios (torch) | 0,2445 |
| Top-1 en los 6 dominios | 88,71 % |
| Top-5 en los 6 dominios | 98,11 % |
| On-device p36-perplexity (Q8/Q4 KV, Q8_0 PLE) | KL 0,2557 · top-1 88,62 % · PPL 10,29 ± 0,12 |
| GPTQ check | KLD 0,1094 · top-1 89,5 % |
| Board pass@1 | qa 1,0 / gen 1,0, 0 loops |
| Prefill (BC-250, 2K ctx, 128 tokens) | 893-991 t/s |
| Decode (BC-250, MTP off) | 99,1-99,8 t/s |
| Decode (BC-250, MTP d5/m1) | 157,1-158,0 t/s |
| Tiempo de carga | 18,5 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: 12,43 GiB residentes con KV Q8/Q4 y PLE q4; con PLE q8_0 opcional se añade un mmap de 20,27 GiB en host.
- GPU objetivo principal: AMD BC-250 (16 GB) con Vulkan, a la que el formato BCQ-M está específicamente optimizado.
- Visión: añade 338 MiB (q6r) o 444 MiB (q8r) al mapa de VRAM/ memoria.
- No cabe en GPU consumer convencionales de 8-12 GB con esta configuración; en 16 GB (BC-250, RTX 4080/4090 con 16-24 GB) sería posible, aunque el soporte nativo es solo para BC-250/Vulkan vía PreonStar.
- Opciones de despliegue: exclusivamente PreonStar (p36), compilado con `make`, con `p36-server --vulkan`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato nativo.
- Latencia y throughput medidos en BC-250: prefill 893-991 t/s, decode 99-158 t/s, carga 18,5 s.
- Requisito de versión mínima de PreonStar: commit `4882b3d`+ (bucketed head), `9c7d94e`+ para PLE Q8_0 opcional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M | 20,48B (35B-A3B nominal) | hasta ~214K según KV | Apache-2.0 | Hugging Face, formato BCQ-M |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B-A3B | no disponible | Apache-2.0 | Hugging Face (BF16) |
| Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M | 35B-A3B | no disponible | Apache-2.0 | Hugging Face (BCQ-M anterior) |
| Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ | 35B-A3B | no disponible | Apache-2.0 | Hugging Face (BCQ) |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | no disponible | Apache-2.0 | Hugging Face |

La principal diferencia frente a las alternativas es que esta versión BCQ-M reduce el peso a 12,43 GiB residentes, permitiendo ejecución en BC-250; las versiones BF16 del modelo base requieren VRAM mucho mayor. El coste es la dependencia exclusiva de PreonStar.

## Limitaciones y advertencias

- Modelo uncensored: sigue instrucciones dañinas que el Qwen4 original rechaza, sin capa de seguridad añadida. No debe exponerse directamente a usuarios finales sin moderación propia.
- El formato BCQ-M es propietario y solo funciona en PreonStar (p36); no es convertible ni compatible con llama.cpp, vLLM, Ollama o TGI sin herramientas específicas del ecosistema.
- Requiere GPU AMD BC-250 o hardware compatible con Vulkan y el binario PreonStar; no hay soporte CUDA documentado.
- La discrepancia entre el nombre comercial "35B" y los 20.480.458.752 parámetros de los metadatos del Hub no está explicada y conviene verificarla antes de dimensionar hardware.
- La ventana de contexto máxima depende de la configuración KV (SealKV K4V2, K2V2, Q4/Q4); con KV Q4/Q4 y MTP off baja a ~131K tokens.
- El PLE q8_0 opcional añade 20,27 GiB de mmap en host, lo que puede ser prohibitivo en máquinas con menos RAM.
- El proyector de visión (q6r/q8r) no está incluido en el repo principal y hay que descargarlo por separado; requiere una build de PreonStar con soporte BCQ vision.
- Riesgo de alucinación inherente a modelos MoE de ~35B activando 3B; los benchmarks publicados miden fidelidad respecto al teacher, no calidad de tarea.
- Los sesgos conocidos del ajuste fino Unbound y del Qwen4 original no están documentados en la información disponible.
- Licencia Apache-2.0 con NOTICE de nokeep; el uso comercial es permitido, pero se debe respetar la atribución del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PreonStar (motor de inferencia): https://github.com/Trecto34/PreonStar
- bcq-quant (herramienta de cuantización): https://github.com/Trecto34/bcq-quant
- Issues de bcq-quant: https://github.com/Trecto34/bcq-quant/issues
- Colección BCQ-M: https://huggingface.co/collections/Trecto/preonstar-bcq-m-quants-6b29915a58ce9498f6423164
- Versión anterior 1.4 BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Versión anterior 1.3 BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M
- Versión anterior 1.3 BCQ: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ
- Sitio del autor del base model: https://nokeep.ai
- Actualizaciones en X: https://x.com/Trecto34
