# unidaikon/Qwen4-35B-A3B-Uncensored-Dial-exl3-5.13bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Dial-exl3-5.13bpw es una cuantización EXL3 (ExLlamaV3) del modelo abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial, un fine-tuning sin censura de la familia Qwen4 con arquitectura MoE. El autor de la cuantización es unidaikon, que la ha optimizado específicamente para entornos con 16 GB de VRAM, 32 GB de RAM y offload de la tabla N-gram a SSD, permitiendo contextos de 128k a 256k tokens.

El modelo base es un MoE multimodal (image-text-to-text) de la familia Qwen4, con 35B parámetros totales y aproximadamente 3B activos por token. La cuantización reduce el peso del modelo a un promedio de 5.13 bits por peso (bpw) en el tronco principal, manteniendo componentes críticos como los expertos compartidos, GDN/QSA y lm_head en 8 bpw, y los embeddings en BF16. El resultado es un artefacto de 45.97 GB que cabe en configuraciones de consumo alto con offload inteligente.

La relevancia de esta ficha radica en que demuestra una técnica de cuantización agresiva pero con pérdida mínima de calidad (perplejidad de 8.1874 frente a 8.1918 del BF16 original en WikiText-2), pensada para servir modelos MoE grandes en hardware modesto mediante la combinación de cuantización selectiva, offload de expertos a RAM y streaming de la tabla N-gram desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con GDN (SSM lineal) y QSA (atención), más visión y MTP |
| Parametros totales | 12.574.580.352 (según safetensors del repo cuantizado; el nombre indica 35B-A3B del modelo base) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 128k por defecto; configurable hasta 256k con KV en Q8 |
| Tipos de cuantizacion | EXL3: tronco 5.13 bpw promedio; expertos MoE enrutados 5 bpw; GDN/QSA/shared experts/lm_head 8 bpw; embed_tokens BF16; PLE N-gram 8 bpw; visión 6 bpw; MTP 5 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Smaug-Qwen4-35B-A3B-Uncensored-Dial emplea una arquitectura MoE híbrida con 40 capas, de las cuales solo 10 son de atención QSA y las 30 restantes son GDN (Gated Delta Network, atención lineal con estado fijo en FP16). Esta mezcla reduce drásticamente el coste de KV cache en contextos largos: solo las capas QSA requieren cache, y ExLlamaV3 mantiene el plano de índice del QSA Indexer en FP16 incluso con KV en Q8/Q6/Q4. El modelo incorpora además un módulo de visión (image-text-to-text) y un cabezal MTP (Multi-Token Prediction) para decodificación especulativa.

La cuantización fue realizada con ExLlamaV3 v1.7.0 usando calibración auto-muestreada de 384 trayectorias × 4096 tokens (1.383.205 tokens efectivos), con parámetros `-b 5.0 -hq 2 -hb 8 -mb 5 -vb 6 -eb 16 -ngb 8 -mae 0.01`. La tabla N-gram PLE (20.80 GB, 8 bpw) se almacena por defecto en SSD con lectura bajo demanda, y los expertos MoE se dividen entre VRAM (96 expertos calientes) y RAM (160 expertos fríos). No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 256k tokens).
- Razonamiento matemático y de código, con modo de razonamiento configurable (`reasoning_effort` off/high).
- Capacidades multimodales image-text-to-text (módulo de visión en 6 bpw).
- Tool calling y function calling (heredado del modelo base Qwen4).
- Razonamiento multi-paso y uso como agente.
- Decodificación especulativa mediante cabezal MTP (opcional, desactivado por defecto en configuraciones de 16 GB VRAM).
- Recuperación en contexto largo: needle-in-a-haystack, multi-hop pointer chasing y localización de anomalías en documentos extensos.
- Modelo "uncensored": sin las restricciones de alineación del Qwen4 original (ver limitaciones).

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 128k tokens de historial, adecuado para atención al cliente con documentación extensa adjunta o sesiones de soporte técnico prolongadas.
- Análisis de documentos legales o técnicos: con 128k–256k tokens de contexto y recuperación precisa demostrada en pruebas de needle y multi-hop, puede localizar cláusulas, referencias cruzadas o anomalías en contratos y manuales extensos.
- Generación de código en producción: HumanEval del 94.51% en la cuantización, con soporte de tool calling, lo que permite integrarlo en pipelines de CI/CD para generación de tests, revisión de parches o autocompletado en IDE.
- Razonamiento matemático asistido: MATH-500 del 87% en evaluación muestral, útil para tutoría, verificación de cálculos o generación de problemas con solución paso a paso.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede extraer información de capturas, diagramas o PDFs escaneados combinándolo con el contexto largo.
- Agentes autónomos con memoria extensa: la ventana de 128k–256k permite mantener el estado de una tarea agéntica multi-paso sin resumir el historial, reduciendo pérdida de información.
- Despliegue en hardware de consumo alto: con 16 GB de VRAM y 32 GB de RAM, un usuario con una RTX 4090 o similar puede servir el modelo vía TabbyAPI con offload de expertos y N-gram a SSD.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización (evaluación local, no directamente comparable con evaluaciones completas del modelo base):

| Benchmark | Configuracion | Este modelo (5.13 bpw) | Referencia BF16 / Qwen4 oficial |
|---|---|---|---|
| WikiText-2 Perplexity | 16×2048, `-gp` | 8.1874 | 8.1918 (BF16) |
| WikiText-2 Top-1 Label Acc | 16×2048 | 0.5596 | 0.5598 (BF16) |
| WikiText-2 Top-1 Agreement vs BF16 | 16×2048 | 93.12% | — |
| HumanEval | 164 problemas, greedy, reasoning off | 94.51% (155/164) | No disponible |
| MATH-500 | 100 problemas muestreados, high, max 8192 | 87.0% (87/100) | 98.6% / 98.0% (500 completos) |
| MMLU-Pro | 140 problemas muestreados, high, max 4096 | 81.43% (114/140); 94.21% sin truncar | 84.6% / 84.3% (280) |
| Long-Context Needle | 62.4k y 122.9k, 15/50/85% | 100% (6/6) | No disponible |

Pruebas de rendimiento en EPYC 48 núcleos + RTX PRO 6000:

| Configuracion | VRAM pico (Alloc/Reserved) | RAM sistema | Throughput (prefill/decode) |
|---|---|---|---|
| 128k FP16 KV | 13.73 / 13.76 GiB | 16.66 GiB | 2.123 / 84.9 tok/s |
| 128k FP16 KV + disco | 13.80 / 13.83 GiB | 15.58 GiB | 2.874 / 131.5 tok/s |
| 256k Q8 KV | 14.35 / 14.40 GiB | 16.60 GiB | 912 / 122.7 tok/s |

Calidad de KV cache en 176k slots (comparado con FP16):

| KV | VRAM KV | Prefill 64k→128k / Decode 128k | KLD medio/mediana 128k prefill | Top-1 |
|---|---|---|---|---|
| FP16 | 3.884 GiB | 13.186 / 150.6 tok/s | — | — |
| Q8 | 2.310 GiB | 12.581 / 152.7 tok/s | 0.0427 / 0.0020 | 94.43% |
| Q6 | 1.890 GiB | 12.065 / 153.7 tok/s | 0.0497 / 0.0026 | 93.95% |
| Q4 | 1.470 GiB | 12.788 / 155.5 tok/s | 0.0862 / 0.0059 | 91.60% |

## Requisitos de hardware

- VRAM estimada: 13.7–14.4 GiB para el tronco en VRAM con 96 expertos calientes y KV de 128k–256k; el resto del modelo (expertos fríos, N-gram) reside en RAM o SSD.
- RAM del sistema: aproximadamente 15.6–16.7 GiB para el proceso principal más worker, con la tabla N-gram en streaming desde disco.
- Almacenamiento: 45.97 GB de pesos (25.17 GB de shards + 20.80 GB de N-gram), más espacio para KV cache si se usa offload.
- GPU recomendadas: RTX PRO 6000 (probada por el autor), RTX 4090/5090 (16–24 GB VRAM), A100/H100 para despliegues multi-usuario. Cabe en GPUs de consumo con 16 GB si se ajusta `gpu_split` a `[13.8]` y `cpu_moe_split_experts` a 168–176.
- Opciones de despliegue: ExLlamaV3 >= 1.7.0 y TabbyAPI (rama principal). No compatible con llama.cpp, Ollama ni vLLM en formato EXL3.
- Latencia y throughput: 2.123–2.874 tok/s en prefill y 85–131 tok/s en decode con 128k FP16 KV; 912 tok/s prefill y 122.7 tok/s decode con 256k Q8 KV (medido en RTX PRO 6000 + EPYC 48 núcleos).
- Configuración recomendada: `gpu_split: [14.5]`, `cpu_moe_split_experts: 160`, `max_seq_len: 131072`, `cache_mode: FP16`, `ngram_ram: false`, `draft_mode: disabled` (activar `mtp` solo con VRAM sobrante).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Dial-exl3-5.13bpw (este) | ~35B totales / ~3B activos | 128k–256k | Apache 2.0 | EXL3 safetensors | Cuantización 5.13 bpw, requiere ExLlamaV3 |
| abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial (BF16) | ~35B / ~3B activos | 128k–256k | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar; requiere ~70 GB VRAM |
| Qwen4-35B-A3B oficial | ~35B / ~3B activos | 128k–256k | Apache 2.0 | safetensors | Versión alineada con censura; referencia de benchmarks |
| Modelos MoE de ~30B con cuantización GGUF (p. ej. Q4_K_M) | ~30B / variable | Depende del modelo | Variable | GGUF | Compatibles con llama.cpp/Ollama, pero sin offload N-gram ni EXL3 |

No se dispone de datos de benchmarks completos del modelo base en la información proporcionada para una comparación rigurosa; los valores de referencia de MATH-500 y MMLU-Pro corresponden a evaluaciones del Qwen4 oficial con conjuntos completos.

## Limitaciones y advertencias

- Modelo "uncensored": el fine-tuning elimina total o parcialmente las restricciones de alineación del Qwen4 original, por lo que puede generar contenido sensible, ofensivo o inseguro. No apto para producción sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; los benchmarks muestrales (MATH-500, MMLU-Pro) presentan truncamientos (2 y 19 problemas respectivamente) que pueden infravalorar el rendimiento real.
- Idiomas soportados no documentados en la información disponible; el modelo base Qwen4 es multilingüe, pero no se detalla la cobertura de esta cuantización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un fine-tuning sin censura cuyos términos de uso pueden añadir restricciones adicionales no documentadas aquí.
- Dependencia de ExLlamaV3 >= 1.7.0: no funciona con llama.cpp, Ollama ni vLLM; el ecosistema de despliegue es limitado.
- Requiere offload a RAM/SSD: sin al menos 16 GB de VRAM y 32 GB de RAM, el rendimiento decae significativamente; la tabla N-gram en SSD introduce latencia variable según el almacenamiento.
- Los benchmarks locales son muestrales y no equivalen a evaluaciones completas; MATH-500 y MMLU-Pro no son directamente comparables con los resultados oficiales del Qwen4.
- Riesgo de degradación en contextos muy largos con KV en Q4 (KLD medio 0.0862 en prefill 128k, Top-1 91.60%).
- Fecha de creación del repo (2026-12-05) y ausencia de descargas/likes: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/unidaikon/Qwen4-35B-A3B-Uncensored-Dial-exl3-5.13bpw
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Configuración de ejemplo: `tabby_config.example.yml` en el repositorio del modelo
- Script de evaluación: `eval/model_diff.py` en el repositorio del modelo
