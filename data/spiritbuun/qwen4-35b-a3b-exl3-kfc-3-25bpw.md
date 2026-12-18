# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-3.25bpw es una cuantización en 3 bits (3,25 bits por peso) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario spiritbuun. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto conversacional y razonamiento. La cuantización emplea el formato EXL3-KFC (Kronecker-Fisher Calibrated EXL3), una técnica que combina calibración Kronecker-Fisher bilateral con asignación fraccionaria óptima de bits por experto.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en GPU de gama alta con tan solo 13,86 GiB de VRAM para el núcleo del decodificador, gracias a una tabla de embeddings PLE (Positional Language Embeddings) de 20,80 GB que reside en RAM del host sin consumir VRAM. El modelo incluye además una cabeza de decodificación especulativa MTP (Multi-Token Prediction) destilada on-policy de 254 MiB, lo que acelera la inferencia. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP y PLE |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3-KFC 3,25 bpw (mul1 trellis, per-expert mixed-K con K ∈ {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}, half-integer experts) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 trellis, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 40 capas en el decodificador de texto, 35B parámetros totales y 3B activos. Esta cuantización concreta aplica EXL3-KFC, que combina BlockLDLQ Kronecker-Fisher de dos lados, asignación fraccionaria globalmente óptima de bits por experto (con valores K de 2.0 a 5.0 y expertos half-integer 2.5/3.5), calibración logit-KL con `svh` de coste cero en bytes, y una tabla PLE `ng8` sin pérdida residente en host (20,80 GB en RAM). Incluye además una cabeza MTP `c93e56` destilada on-policy de 254 MiB para decodificación especulativa.

El proceso de cuantización se evaluó sobre un conjunto held-out de 33 modelos y 10 familias (`sealed_v3_140`, 286.580 tokens en 7 dominios). Según la model card, EXL3-KFC domina la frontera de Pareto, superando a cuantizaciones EXL3, EXLR8, REXL3, FITQ y TQ existentes por ~0,5-0,8 bpw (1,7-3,0 GiB menos VRAM a igual calidad) y equiparando a Unsloth UD-Q4_K_M / UD-Q4_K_XL con 6,3-7,3 GiB menos VRAM. No se detallan los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento matemático y generación de código (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Capacidades multimodales: incluye encoder de visión BF16 (`model.visual`), por lo que soporta entrada de imágenes.
- Decodificación especulativa mediante cabeza MTP destilada on-policy (aceleración de inferencia).
- Soporte de tool calling / function calling: no disponible explícitamente en la información, aunque es esperable en un modelo Qwen4.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la model card.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con razonamiento, aprovechando la arquitectura MoE que activa solo 3B parámetros por token para mantener baja latencia en producción.
- **Generación de código en producción**: integrable en pipelines de CI/CD como asistente de código, con la ventaja de que el modelo cabe en una GPU de 16 GB (RTX 4090) dejando margen para el resto del sistema.
- **Análisis de documentos con imágenes**: el encoder de visión BF16 incluido permite procesar capturas, diagramas o documentos escaneados junto con texto, útil en tareas de extracción de información.
- **Despliegue en estaciones de trabajo con GPU consumer**: al requerir solo 13,86 GiB de VRAM para el núcleo (15,88 GiB completos), es viable en RTX 4090 (24 GB) o RTX 3090, con la tabla PLE en RAM del host (~21 GiB).
- **Prototipado de agentes con decodificación especulativa**: la cabeza MTP incluida acelera la generación en entornos de investigación donde se necesita throughput alto sin infraestructura de datacenter.
- **Evaluación comparativa de cuantizaciones**: útil para investigadores que comparan técnicas de cuantización (EXL3-KFC frente a EXLR8, FITQ, GGUF) en condiciones controladas con el conjunto `sealed_v3_140`.
- **Servicio local con llama-server**: el quickstart con `buun-llama-cpp` permite levantar un servidor HTTP compatible con la API de OpenAI en un solo comando.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización sobre `sealed_v3_140` (140 documentos held-out × 2.048 tokens = 286.580 tokens), no benchmarks de capacidad del modelo base (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | EXL3-KFC-3.00 | EXL3-KFC-3.25 (este) | EXL3-KFC-3.50 |
|---|---:|---:|---:|
| Core GPU VRAM | 12,72 GiB | 13,86 GiB | 14,86 GiB |
| Full GPU VRAM | 14,74 GiB | 15,88 GiB | 16,88 GiB |
| Disco (pesos / +PLE) | 15,85 GB / 36,65 GB | 17,07 GB / 37,87 GB | 18,15 GB / 38,95 GB |
| Median KLD ↓ | 0,014517 | 0,011656 | 0,009935 |
| Mean KLD ↓ | 0,05495 | 0,04449 | 0,03819 |
| Flips p≥0,90 ↓ | 0,141% | 0,109% | 0,065% |

Comparativas reportadas en la model card (frente a cuantizaciones de la comunidad):
- EXL3-KFC-3.25 (13,86 GiB) supera a EXLR8-3.50 (15,58 GiB, -1,72 GiB) en un 24% en Median KLD (0,011656 vs 0,014483).
- EXL3-KFC-3.25 supera a SAGE-REXL3-3.89 (16,38 GiB, -2,52 GiB) y equipara a Mia-v2-24GB (17,06 GiB) y YTan-TQT (17,69 GiB).
- EXL3-KFC-3.00 (12,72 GiB) iguala a Unsloth UD-IQ4_XS (18,22 GiB, -5,50 GiB).

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 13,86 GiB para el núcleo del decodificador de 40 capas + `lm_head`; 15,88 GiB completos incluyendo `embed_tokens` BF16, encoder de visión BF16 y cabeza MTP de 254 MiB.
- **RAM del host**: ~21 GiB necesarios para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20,80 GB) que reside fuera de la GPU.
- **GPU recomendadas**: RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecución completa en consumer; A100 40GB/80GB, H100 o L40S para entornos de datacenter con mayor margen y throughput.
- **Cabe en consumer GPU**: sí, en RTX 4090/3090 con 24 GB de VRAM, dejando ~8 GiB libres para contexto KV cache y overhead del runtime.
- **Opciones de despliegue**: `buun-llama-cpp` (recomendado, con soporte nativo de MTP y PLE `ng8`), `llamAmpere`, `REXL3`. Stock ExLlamaV3 v1.7.4 soporta Qwen4-35B-A3B, PLE `ng8`, MTP y pesos `mul1` half-integer, pero necesita dispatch per-expert mixed-K `MultiLinear` en `BlockSparseMLP` para cargar estos pesos a velocidad completa.
- **Latencia y throughput**: no disponibles cifras concretas; la cabeza MTP on-policy de 254 MiB está diseñada para acelerar la decodificación especulativa (activada con `--spec-type draft-mtp`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM nucleo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-KFC-3.25bpw | 35B (3B activos) | No disponible | 13,86 GiB | Apache 2.0 | Hugging Face (este repo) |
| Qwen4-35B-A3B-EXL3-KFC-3.00bpw | 35B (3B activos) | No disponible | 12,72 GiB | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-EXL3-KFC-3.50bpw | 35B (3B activos) | No disponible | 14,86 GiB | Apache 2.0 | Hugging Face (mismo autor) |
| EXLR8-3.50 (kindlingai) | 35B (3B activos) | No disponible | 15,58 GiB | No disponible | Hugging Face |
| Unsloth UD-Q4_K_XL | 35B (3B activos) | No disponible | ~20-22 GiB (estimado) | Apache 2.0 | Hugging Face |

La ventaja principal de esta cuantización es la reducción de VRAM (1,7-2,9 GiB menos que EXLR8 equivalente) manteniendo o mejorando la fidelidad de cuantización medida por KLD.

## Limitaciones y advertencias

- **Recuento de parámetros sin verificar**: el tamaño 35B/3B activos proviene del nombre del modelo; la model card advierte explícitamente que no se infiera tamaño de pesos ni VRAM a partir de él.
- **Compatibilidad de motores limitada**: los pesos usan `mul1` trellis con per-expert mixed-K y expertos half-integer (2.5/3.5); requieren motores que soporten ambas características (buun-llama-cpp, llamAmpere, REXL3). Stock ExLlamaV3 necesita un parche de dispatch en `BlockSparseMLP`.
- **Requisito de RAM del host**: ~21 GiB adicionales para la tabla PLE `ng8`, lo que puede ser un cuello de botella en máquinas con poca RAM aunque tengan GPU potente.
- **Riesgo de alucinación**: inherente al modelo base; la cuantización en 3 bits introduce además pérdida de fidelidad (Median KLD 0,011656, flips p≥0,90 del 0,109%).
- **Idiomas no especificados**: la model card no detalla cobertura multilingüe; no asumir soporte de idiomas distintos del inglés/chino sin verificación.
- **Longitud de contexto no disponible**: no se puede planificar el uso en tareas de contexto largo sin consultar la documentación del modelo base Qwen4-35B-A3B.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si añade restricciones adicionales.
- **Fecha de creación futura**: el repositorio figura creado en 2026-12-15; verificar la vigencia y disponibilidad real de los enlaces antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 3.00 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Tier 3.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
