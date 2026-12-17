# Soulfate24/LFM3-VL-2B-DSpark-Paretrix-GGUF

## Resumen

LFM3-VL-2B-DSpark-Paretrix-GGUF es una cuantización GGUF del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario Soulfate24 dentro de su suite experimental Paretrix Quantization Suite. El modelo base es un modelo de visión y lenguaje de 2B de la familia LFM3 de Liquid AI, orientado a dispositivos edge, con arquitectura líquida híbrida y capacidad image-text-to-text.

La ficha describe un conjunto de "escalones" (rungs) de cuantización planificados mediante un procedimiento empírico de búsqueda tipo mochila sobre mediciones de perplejidad y divergencia KL frente a los logits BF16, en lugar de aplicar un ancho de bits uniforme a toda la red. Además, el repositorio incluye un draft de decodificación especulativa Lite DSpark entrenado sobre las respuestas del propio modelo, pensado para acelerar la inferencia con llama.cpp.

Su relevancia radica en que ofrece variantes de 738 MiB a 1.586 MiB con métricas de degradación explícitas (PPL, KLD, RMS Δp, top-p) y un draft de especulación medido, lo que facilita desplegar un modelo de visión y lenguaje de 2B en GPUs de consumo como una RTX 4060 de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo líquido híbrido de la familia LFM3 (según tags `liquid`, `lfm3`); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (≈1,73B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el draft DSpark se evalúa con prefijo de 16.000 tokens y ventana de 32.768 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx y rungs propietarios Paretrix (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (repo de 19,6 GB con múltiples variantes); también etiquetado con `transformers` y `custom_code` |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B pertenece a la familia LFM3 de Liquid AI, etiquetada como `liquid`, `lfm3`, `edge` y `vision`, con pipeline `image-text-to-text`. Los tags indican una arquitectura líquida híbrida orientada a inferencia en el borde, aunque la model card no detalla capas, mecanismo de atención ni composición del dataset de entrenamiento del modelo base.

El trabajo de Soulfate24 consiste en una cuantización GGUF guiada por mediciones: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) se mueve cada clase de tensor a cada tipo y se mide frente a los logits BF16; después, una mochila exacta planifica cada rung y un duelo en el régimen de veredicto (contexto 4096×3) decide si el plan sustituye al campeón. El repositorio incluye además un draft Lite DSpark (`dspark-lite32K-Paretrix-Balanced.gguf`) entrenado desde el draft Lite de LFM3-1.7B sobre las respuestas del propio modelo a prompts de texto, con readout sobre los 32.768 tokens más escritos (`d2t`). Las mediciones del draft se hicieron con llama.cpp build 13024, `--spec-draft-n-max 5`, KV q8_0 y una RTX 4060 de 8 GB.

## Capacidades

- Generación de texto conversacional en 16 idiomas (incluido español).
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Razonamiento y respuesta multi-turno en modo conversacional.
- Decodificación especulativa mediante el draft DSpark incluido en el repositorio.
- Compatible con llama.cpp y con endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en el borde: desplegar la variante Compact-33pc (1.116 MiB) o Mini-30pc (1.021 MiB) en una GPU de consumo para responder preguntas sobre imágenes en local, con el draft DSpark para reducir la latencia.
- Atención al cliente multimodal: gestionar conversaciones multi-turno con texto e imágenes en 16 idiomas, aprovechando el tamaño reducido para ejecutar en servidores modestos.
- Descripción y etiquetado automático de imágenes: usar el modelo para generar descripciones y metadatos en pipelines de catálogo, con la variante Fidelity-48pc cuando la fidelidad frente a BF16 sea prioritaria (KLD 0.0037).
- Prototipado de agentes visuales: integrar el GGUF en llama.cpp con el draft DSpark (`--spec-type draft-dspark`) para iterar rápido en entornos de desarrollo con una RTX 4060 de 8 GB.
- Evaluación de cuantizaciones: emplear las métricas publicadas (PPL, KLD, RMS Δp, top-p) para comparar rungs y elegir el equilibrio calidad/tamaño en un despliegue concreto.
- Inferencia en dispositivos con poca memoria: usar Femto-21pc (738 MiB) o Pico-24pc (832 MiB) en equipos con 2-4 GB de VRAM para tareas de visión y texto de baja exigencia.
- Aceleración de servidores llama.cpp: combinar el target con `dspark-lite32K-Paretrix-Balanced.gguf` para obtener hasta ×2,12 de speedup con KV q5_1 según las mediciones del autor.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por el autor (perplejidad, ΔPPL, KLD, RMS Δp y top-p frente a BF16):

| Variante | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 72,5538 | −0,2753 | 0,0023 | 1,01% | 97,6% |
| Fidelity-48pc | 1586 | 72,3604 | −0,4688 | 0,0037 | 1,24% | 96,8% |
| Precision-42pc | 1397 | 72,7719 | −0,0572 | 0,0067 | 1,70% | 95,6% |
| Q6_K-imx (stock) | 1362 | 71,6176 | −1,2116 | 0,0105 | 2,06% | 94,9% |
| Quality-36pc | 1210 | 72,6525 | −0,1766 | 0,0174 | 2,70% | 93,2% |
| Q5_K_M-imx (stock) | 1200 | 74,2463 | +1,4172 | 0,0292 | 3,58% | 91,7% |
| Compact-33pc (recomendado) | 1116 | 70,1715 | −2,6577 | 0,0304 | 3,67% | 91,4% |
| Mini-30pc | 1021 | 71,9673 | −0,8619 | 0,0559 | 4,86% | 88,4% |
| IQ4_XS-imx (stock) | 957 | 81,4097 | +8,5806 | 0,1524 | 7,95% | 82,0% |
| Nano-27pc | 927 | 68,1664 | −4,6627 | 0,0879 | 6,24% | 85,4% |
| Pico-24pc | 832 | 69,7715 | −3,0576 | 0,1687 | 8,71% | 80,3% |
| IQ3_M-imx (stock) | 829 | 77,6518 | +4,8226 | 0,2685 | 10,71% | 75,6% |
| Femto-21pc | 738 | 68,7865 | −4,0426 | 0,2755 | 10,74% | 74,3% |

Rendimiento del draft DSpark (medido frente a Quality-36pc, draft cuantizado Paretrix-Balanced, KV del draft q8_0, build 13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB):

| Target | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-VL-2B Quality-36pc | dspark-lite32K | 142 MiB | 222,3 t/s · ×1,95 | 229,3 t/s · ×2,12 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,7 GB (Femto-21pc, 738 MiB) y ~1,7 GB (Q8_0, 1.761 MiB) para los pesos, más KV cache y buffers; el draft añade 142 MiB.
- GPU recomendadas: RTX 4060 de 8 GB (el autor midió con ella), GPUs de consumo con 4-8 GB; A100/H100 sobran ampliamente para este tamaño.
- Cabe en GPU de consumo: sí, en toda la gama con 4 GB o más para los rungs pequeños y medios.
- Opciones de despliegue: llama.cpp / llama-server (build 13024 o superior con soporte `draft-dspark`), GGUF compatible con el ecosistema llama.cpp; también etiquetado con `transformers` y `custom_code`.
- Latencia y throughput: 222,3 t/s (×1,95) con KV q8_0 y 229,3 t/s (×2,12) con KV q5_1 usando el draft DSpark sobre Quality-36pc en RTX 4060 8 GB, con prefijo de 16.000 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-DSpark-Paretrix-GGUF | ≈1,73B | No disponible (draft a 32.768 tokens) | lfm1.0 | GGUF | Cuantizaciones Paretrix + draft DSpark |
| LiquidAI/LFM3-VL-2B | ≈1,73B | No disponible | lfm1.0 | Transformers (BF16) | Modelo base sin cuantizar |
| LFM3-1.7B | ≈1,7B | No disponible | lfm1.0 | No disponible | Modelo de texto de la misma familia; origen del draft Lite |
| Otras alternativas (p. ej. modelos VL de ~2B) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Licencia lfm1.0 (etiquetada como `other`): revisar el archivo LICENSE antes de cualquier uso comercial.
- Las cuantizaciones agresivas (Femto-21pc, Pico-24pc, IQ3_M-imx) presentan KLD de 0,17-0,28 y top-p de 74-80%, con degradación notable frente a BF16.
- El draft DSpark está entrenado sobre respuestas del propio modelo a prompts de texto; su rendimiento en tareas de visión no está medido en la información disponible.
- Algunas métricas de PPL llevan el símbolo † en la tabla original sin explicación en la información proporcionada.
- El repositorio ocupa 19,6 GB por incluir múltiples variantes; conviene descargar solo el rung y el draft necesarios.
- La model card no documenta sesgos, tasas de alucinación ni límites de contexto del modelo base.
- El proyecto es de un autor individual (Soulfate24) y la suite Paretrix es experimental; validar en producción antes de adoptarla.
- El soporte de tool calling, agentes y modo de razonamiento no está confirmado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-VL-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: LICENSE (enlazada desde la model card del repositorio)
