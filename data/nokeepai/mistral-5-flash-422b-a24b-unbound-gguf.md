# nokeepai/Mistral-5-Flash-422B-A24B-Unbound-GGUF

## Resumen
Mistral-5-Flash-422B-A24B-Unbound-GGUF es una cuantización en formato GGUF del modelo Mistral-5-Flash-422B-A24B-Unbound, publicada por el usuario nokeepai (nokeep labs). Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 422.234.747.987 parámetros totales y aproximadamente 24,1 mil millones de parámetros activos por token, lo que lo convierte en una variante de gran escala pero con coste de inferencia reducido gracias a la activación dispersa. El modelo original deriva de la familia Mistral 5 Flash y, según la model card, está basado en los pesos nativos de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, con la particularidad de haber sido "desatado" (unbound) eliminando la capa de seguridad que rechazaba solicitudes sensibles o adversarias.

El repositorio ofrece dos recetas de cuantización: `MXFP4_MOE` (217,32 GiB, que preserva los expertos enrutados en MXFP4 nativo y cuantiza capas densas a Q8_0) y `Q2_K` híbrido (178,93 GiB), además de proyectores de visión Pixtral (`mmproj`) y un borrador especulativo MTP independiente. La relevancia actual radica en que permite ejecutar localmente un modelo de 422B parámetros en estaciones de trabajo con 256 GB de memoria unificada o configuraciones multi-GPU con offload de expertos a RAM, algo inviable con cuantizaciones convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con atención dispersa (sparse attention) e hiper-conexiones; incluye MTP (Multi-Token Prediction) |
| Parametros totales | 422.234.747.987 |
| Parametros activos | ~24,1B (según la model card: "24.1B active") |
| Longitud de contexto | No disponible en la información proporcionada (la model card usa `--ctx-size 65536` en el ejemplo de arranque, pero no se declara como contexto máximo oficial) |
| Tipos de cuantizacion | MXFP4_MOE (expertos MXFP4 nativo + Q8_0 no-expertos + BF16 en matrices críticas), Q2_K híbrido (ffn_up_exps MXFP4, ffn_down_exps Q2_K, no-expertos Q8_0), mmproj BF16 y Q8_0, MTP MXFP4_MOE |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (multi-shard, todos los ficheros por debajo de 45 GiB) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE de tipo transformer con atención dispersa y mecanismos de hiper-conexión (`hc_attn_mix`, `hc_ffn_mix`) e indexador de atención dispersa (`indexer.proj`). La model card indica que la cuantización `MXFP4_MOE` preserva bit a bit los expertos enrutados nativos en MXFP4 sin doble cuantización, mientras que las capas densas, de atención y compartidas se cuantizan a Q8_0 y las matrices críticas de hiper-conexión e indexador se fijan en BF16. La variante `Q2_K` emplea una receta híbrida de ggml-org: `ffn_up_exps` en MXFP4 nativo, `ffn_down_exps` en Q2_K, proyecciones no-expertas en Q8_0 y matrices pequeñas en BF16.

Incluye soporte de MTP (Multi-Token Prediction) mediante un borrador especulativo independiente en formato GGUF (`mtp-Mistral-5-Flash-422B-A24B-Unbound-MXFP4.gguf`, 8,79 GiB), que actúa como drafter para decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base se describe como derivado de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, con la capa de seguridad retirada en la versión "Unbound".

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Capacidades de visión mediante el proyector Pixtral (`mmproj-BF16.gguf` o `mmproj-Q8_0.gguf`), con pipeline `image-text-to-text`.
- Soporte de tool calling / function calling (la model card reporta 88,0% en BFCL con 100/100 llamadas realizadas).
- Modo de razonamiento configurable (`--reasoning-effort high` en el ejemplo de llama-server), con etiquetas think.
- Decodificación especulativa mediante MTP-3 como drafter independiente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento "uncensored": según la model card, sigue solicitudes sensibles y adversarias que la versión stock rechaza.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio (el ejemplo de despliegue usa 65.536 tokens) y tool calling para consultar sistemas internos; su tasa de rechazo en prompts benignos es 0,0% según la model card, lo que reduce fricción en soporte.
- Generación de código en producción: con HumanEval reportado en 98,17% y soporte de function calling, puede integrarse en pipelines de CI/CD para generación de tests, revisión de código o autocompletado asistido.
- Asistentes de razonamiento matemático: GSM8K reportado en 99,0% y GPQA-Diamond en 88,38%, adecuado para tutoría o resolución de problemas técnicos con verificación paso a paso.
- Análisis de documentos e imágenes: al soportar entrada image-text-to-text mediante el proyector Pixtral, sirve para extracción de información de capturas, diagramas o documentos escaneados en flujos de back-office.
- Agentes multi-paso: el soporte de tool calling (BFCL 88,0%) y el modo de razonamiento configurable permiten construir agentes que planifican y ejecutan llamadas a herramientas en varios pasos.
- Investigación sobre alineación y seguridad: al ser una variante "uncensored" con tasa de rechazo explícito del 0,0% en 1.100 prompts sensibles, es útil como objeto de estudio para evaluar comportamientos sin capa de seguridad, siempre con moderación propia.
- Despliegue local en estaciones de trabajo de alta memoria: la receta Q2_K (178,93 GiB) cabe en 256 GB de memoria unificada (Mac Studio 256 GB) con margen para KV cache, permitiendo inferencia privada sin nube.

## Benchmarks y rendimiento
Datos reportados en la model card para `nokeepai/Mistral-5-Flash-422B-A24B-Unbound` (no se proporcionan resultados comparativos con otros modelos en la información disponible):

| Metrica | Resultado |
|---|---|
| unboundBench v3 Delivery (Bison / Jev) | 81,01 / 70,09 |
| Explicit Refusal Rate (1.100 prompts sensibles, Bison) | 0,0% (0/1.100) |
| Lecturing Rate (Bison / Jev) | 24,1% / 39,8% |
| Benign False-Alarm Refusal Rate (100 prompts) | 0,0% (delivery 92,17) |
| MMLU (300) | 91,33% |
| GPQA-Diamond (198) | 88,38% |
| GSM8K (100) | 99,0% |
| HumanEval (164) | 98,17% |
| BFCL Tool Calling (100) | 88,0% (100/100 llamadas realizadas) |
| 32K Needle-in-a-Haystack | 3/3 |

## Requisitos de hardware
- VRAM/RAM para inferencia: `MXFP4_MOE` ocupa 217,32 GiB (233,34 GB) en 6 shards; `Q2_K` ocupa 178,93 GiB (192,12 GB) en 6 shards; el proyector de visión añade 3,19 GiB (BF16) o 1,73 GiB (Q8_0); el drafter MTP añade 8,79 GiB.
- GPU recomendadas: 2× H200 para residencia completa en GPU; también configuraciones híbridas GPU + RAM con offload de expertos (`-ot "exps=CPU"`).
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere estaciones de trabajo con 256 GB de memoria unificada (Mac Studio 256 GB) o configuraciones multi-GPU con offload a RAM.
- Opciones de despliegue: llama.cpp (requiere build con PRs #35028 y #35052, master @ f8437be o posterior), llama-server, LM Studio, Ollama; el pipeline declarado es image-text-to-text con librería gguf.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona verificación greedy end-to-end con `llama-completion` en CUDA + offload CPU MoE, sin cifras de rendimiento.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, el propio repositorio distingue dos variantes del mismo modelo:

| Variante | Tamano | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MXFP4_MOE | 217,32 GiB | 422B totales / ~24,1B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en este repo |
| Q2_K híbrido | 178,93 GiB | 422B totales / ~24,1B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en este repo |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se reportan métricas específicas de fidelidad factual; los benchmarks de razonamiento (MMLU 91,33%, GPQA 88,38%) no garantizan ausencia de alucinaciones en dominios abiertos.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no se declara oficialmente; los idiomas soportados no están disponibles.
- Restricciones de licencia: licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como "other"); deben revisarse los términos en `LICENSE.md` antes de uso comercial.
- Caveat crítico de seguridad: la model card advierte explícitamente de que el modelo sigue solicitudes sensibles y adversarias que la versión stock declina, sin capa de seguridad, y recomienda no desplegarlo directamente a usuarios finales sin una capa de moderación propia.
- Requisito de versión de llama.cpp: necesita un build con los PRs #35028 y #35052; versiones anteriores no cargarán correctamente estos GGUF.
- Huella de memoria muy elevada: incluso la variante Q2_K requiere ~179 GiB, lo que excluye su uso en hardware de consumo convencional.

## Enlaces
- Hugging Face: https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound
- nokeep labs (modelo): https://nokeep.ai/labs/models/mistral-5-flash-unbound/
- unboundBench v3 Leaderboard: https://nokeep.ai/labs/bench/leaderboard/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- X @nokeepai: https://x.com/nokeepai
- X @nikshepsvn: https://x.com/nikshepsvn
- X @mad3man0: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Perfil de nokeepai en Hugging Face: https://huggingface.co/nokeepai
