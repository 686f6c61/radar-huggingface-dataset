# Soulfate24/NeoHorse-1-9B-MTP-Paretrix-GGUF

## Resumen

NeoHorse-1-9B-MTP-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo TokenRhythm/NeoHorse-1-9B, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. El modelo base es un transformer de 8.953.803.264 parámetros (aproximadamente 9B) orientado a tareas agénticas, uso de herramientas, generación de código, razonamiento e instrucciones, con capacidades multimodales de visión según las etiquetas del repositorio. La contribución principal de este repositorio no es el modelo en sí, sino el conjunto de variantes cuantizadas planificadas empíricamente y una versión con decodificación especulativa basada en MTP (multi-token prediction).

El interés actual de esta ficha radica en que ilustra una metodología de cuantización no uniforme (Paretrix) que mide la respuesta de cada clase de tensor a cada tipo de cuantización y planifica cada variante mediante un problema de mochila exacto, en lugar de aplicar un único bitwidth a toda la red. El repositorio incluye además un módulo MTP ligero de 32K tokens que acelera la decodificación especulativa en llama.cpp a partir de la build b13009. La licencia es Apache 2.0 y el tamaño total del repositorio es de 101,9 GB, lo que refleja la coexistencia de múltiples variantes y del módulo draft.

La información pública disponible se centra en las métricas de cuantización (PPL, KLD, RMS Δp, top-p) y en las instrucciones de uso con llama.cpp; no se han publicado datos sobre composición del dataset de entrenamiento, número de tokens, idiomas soportados ni resultados de benchmarks de capacidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base NeoHorse-1-9B); las etiquetas indican soporte de visión y MTP |
| Parametros totales | 8.953.803.264 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; la configuración MTP recomienda KV cache q5_1 y draft cache q8_0 para maximizar la ventana; el módulo MTP lite32K se probó con `-c 16384` |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base TokenRhythm/NeoHorse-1-9B es un transformer de aproximadamente 9B parámetros. Las etiquetas del repositorio indican capacidades de visión y de decodificación especulativa mediante MTP, y la model card describe que la versión MTP incorpora la capa MTP de Qwen3.5-9B junto con el embedding propio del modelo y una cabeza de vocabulario recortada a los 32.768 tokens más generados, mediante una tabla `d2t` implementada en el PR #29143 de llama.cpp (disponible desde la build b13009). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de este repositorio es la suite Paretrix: una metodología de cuantización empírica y consciente de las activaciones. Alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo de cuantización y se mide contra los logits en BF16; después, un problema de mochila exacto planifica cada variante a partir de esas celdas, y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan reemplaza al campeón. El módulo MTP lite32K reduce la lectura de la cabeza de 248K a 32K filas por paso de draft, lo que según la model card eleva el throughput de 72,7 t/s a 89,8 t/s (×2,00 a ×2,48 de speedup) en una RTX 4060 de 8 GB.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones.
- Razonamiento multi-paso y resolución de problemas (etiqueta `reasoning`).
- Generación de código (etiqueta `coding`).
- Uso de herramientas y function calling (etiquetas `tool-use` y `agentic`).
- Comportamiento agéntico con planificación y ejecución de pasos.
- Capacidades de visión (etiqueta `vision` en el repositorio).
- Decodificación especulativa mediante módulo MTP, con un draft ligero de 32K tokens.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado, revisión de parches y generación de tests, aprovechando la etiqueta `coding` y la disponibilidad de variantes GGUF de 4 a 8 GB que caben en GPUs de consumo.
- Agentes autónomos con uso de herramientas: gracias a las etiquetas `agentic` y `tool-use`, puede orquestar llamadas a APIs y ejecutar flujos multi-paso; la variante MTP acelera la generación de tokens de draft en estos bucles iterativos.
- Atención al cliente automatizada: el modelo conversacional puede gestionar diálogos multi-turno; la configuración MTP con KV cache q5_1 y draft cache q8_0 maximiza la ventana de contexto disponible para conversaciones largas.
- Procesamiento de documentos con visión: la etiqueta `vision` permite extraer información de capturas, formularios o diagramas en flujos de digitalización, aunque no se han publicado detalles sobre la resolución o el formato de imagen soportado.
- Despliegue en hardware de consumo: las variantes Pico-24pc (4305 MiB) y Femto-21pc (3803 MiB) permiten ejecutar el modelo en GPUs de 8 GB o menos mediante llama.cpp, con pérdidas de calidad medidas (ΔPPL de +0,1459 y +0,2927 respectivamente).
- Aceleración de inferencia en producción: el módulo mtp-lite32K-Paretrix-Balanced (1072 MiB, de los cuales unos 280 MiB ocupan VRAM) se combina con cualquier variante plana para duplicar aproximadamente la velocidad de decodificación en llama.cpp build b13009 o superior.
- Evaluación de metodologías de cuantización: investigadores pueden reproducir la suite Paretrix y comparar las métricas PPL, KLD y top-p de cada variante frente a las cuantizaciones estándar de llama.cpp.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización (no benchmarks de capacidad como MMLU o HumanEval). Se reproducen a continuación:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 9086 | 7,3519 | +0,0010 | 0,0056 | 2,24% | 98,3% |
| Fidelity-48pc | 8212 | 7,3379 | −0,0130 | 0,0047 | 1,82% | 97,9% |
| Precision-42pc | 7227 | 7,3554 | +0,0045 | 0,0060 | 2,15% | 97,6% |
| Q6_K-imx (stock) | 7018 | 7,3647 | +0,0138 | 0,0124 | 2,60% | 97,1% |
| Quality-36pc | 6296 | 7,3987 | +0,0478 | 0,0099 | 2,94% | 96,5% |
| Q5_K_M-imx (stock) | 6194 | 7,4726 | +0,1217 | 0,0134 | 3,01% | 96,2% |
| Compact-33pc | 5765 | 7,4088 | +0,0579 | 0,0131 | 3,14% | 95,7% |
| Mini-30pc | 5280 | 7,3970 | +0,0461 | 0,0212 | 3,97% | 94,4% |
| IQ4_XS-imx (stock) | 5016 | 7,5858 | +0,2349 | 0,0370 | 5,15% | 93,1% |
| Nano-27pc | 4793 | 7,5375 | +0,1866 | 0,0291 | 4,80% | 92,3% |
| Pico-24pc | 4305 | 7,4968 | +0,1459 | 0,0579 | 6,22% | 90,8% |
| IQ3_M-imx (stock) | 4262 | 7,6286 | +0,2777 | 0,1019 | 8,91% | 87,8% |
| Femto-21pc | 3803 | 7,6436 | +0,2927 | 0,1027 | 9,05% | 87,0% |

Rendimiento de decodificación especulativa con MTP (RTX 4060 8 GB, prefijo de 16.000 tokens, `-c 16384`, chat template activa, n_max 2 a 5):

| Objetivo | MTP | Módulo | n_max | Velocidad |
|---|---|---:|---:|---:|
| Quality-36pc | fused head (`mtp/`) | 171 MiB | 5 | 72,7 t/s · ×2,00 |
| Quality-36pc | mtp-lite32K | 1072 MiB | 5 | 89,8 t/s · ×2,48 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3803 MiB (Femto-21pc) y 9086 MiB (Q8_0 stock) para los pesos; añadir el espacio de KV cache según la longitud de contexto.
- El módulo mtp-lite32K-Paretrix-Balanced ocupa 1072 MiB en disco, pero su embedding de 796 MiB permanece en memoria del host, por lo que el draft consume unos 280 MiB de VRAM.
- GPU recomendadas: RTX 4060 8 GB es suficiente para las variantes Pico-24pc y Femto-21pc con contexto moderado; para Q8_0 o Fidelity-48pc se recomienda una GPU de 12 GB o superior (RTX 4070 Ti, RTX 4080, RTX 4090). Para despliegues de mayor concurrencia, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos de 8 GB con las variantes de menor tamaño; en 12-16 GB con las variantes de calidad media; en 24 GB con Q8_0.
- Opciones de despliegue: llama.cpp (build b13009 o superior para el módulo MTP lite32K); llama-server con `--spec-type draft-mtp`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 89,8 t/s con mtp-lite32K sobre Quality-36pc en RTX 4060 8 GB; 72,7 t/s con la cabeza MTP fusionada. No se dispone de datos para otras GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad del modelo base ni de sus alternativas en la información proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeoHorse-1-9B-MTP-Paretrix (este) | ~9B | no disponible | Apache 2.0 | GGUF | Variantes Paretrix + MTP lite32K |
| TokenRhythm/NeoHorse-1-9B (base) | ~9B | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Qwen3.5-9B (referencia MTP) | ~9B | no disponible | no disponible | no disponible | Su capa MTP se reutiliza en el módulo lite32K |

No se han identificado en la información disponible otros modelos comparables de la misma categoría con datos verificables de rendimiento.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad factual.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base TokenRhythm/NeoHorse-1-9B no declara licencia en la información disponible; conviene verificar la licencia del modelo original antes de un despliegue comercial.
- Las variantes de menor tamaño (Pico-24pc, Femto-21pc) presentan degradación medible: ΔPPL de +0,1459 y +0,2927, y KLD de 0,0579 y 0,1027 respectivamente; no son adecuadas para tareas que requieran alta fidelidad.
- El módulo MTP lite32K requiere llama.cpp build b13009 o superior; las builds anteriores rechazan su cabeza de 32K y deben usar la versión MTP fusionada (`mtp/`).
- El módulo MTP no debe ejecutarse simultáneamente con un draft DFlash o DSpark.
- La configuración MTP recomendada (KV cache q5_1, draft cache q8_0) prioriza la ventana de contexto sobre la precisión de la caché; en cargas de contexto muy alto puede afectar a la calidad.
- El repositorio ocupa 101,9 GB; la descarga completa no es necesaria, pero conviene seleccionar solo la variante y el módulo requeridos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/NeoHorse-1-9B-MTP-Paretrix-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-9B
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp #29143 (tabla d2t para cabeza de 32K): https://github.com/ggml-org/llama.cpp/pull/29143
- PR de llama.cpp #31372 (mencionado en la model card): https://github.com/ggml-org/llama.cpp/pull/31372
