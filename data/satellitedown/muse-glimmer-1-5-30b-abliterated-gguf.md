# satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-GGUF es una colección de cuantizaciones GGUF del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `satellitedown`. Se trata de una variante "abliterated" (con la dirección de rechazo eliminada mediante una técnica de ablación oblicua de rango 1) pensada para uso conversacional sin restricciones de rechazo, manteniendo el resto de la red intacta. El modelo base tiene 27.854.794.240 parámetros (aproximadamente 27,85 mil millones) y una arquitectura transformer multimodal de tipo image-text-to-text, con proyector de imagen/video y un drafter especulativo DFlash-2.

La relevancia de esta ficha radica en que documenta una técnica de abliteración quirúrgica: en lugar de modificar decenas de matrices (la versión anterior tocaba 61), solo se editan 18 matrices `self_attn.o_proj` de rango 1, lo que reduce drásticamente el daño colateral medido en KLD sobre texto benigno (0,01218 de KLD de completado y 0,00093 de KLD OOD) y mantiene las tasas de rechazo en JailbreakBench en 0/50 en BF16 y 1/50 en Q4_K_M. El repositorio ocupa 97,3 GB e incluye cuantizaciones desde IQ4_XS (14,87 GiB) hasta Q8_0 (27,58 GiB), además del proyector multimodal y los drafters especulativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de imagen/video y drafter especulativo DFlash-2; detalles internos de capas no disponibles |
| Parametros totales | 27.854.794.240 (aprox. 27,85 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0 (todos con importance matrix); proyector multimodal en BF16; drafters DFlash-2 en Q4_0 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors FP32 para los factores de ablación `oblique-ablation.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text con un proyector de imagen y vídeo (`mmproj`) y un drafter especulativo DFlash-2 que acelera la decodificación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

La innovación técnica principal de esta variante es la ablación oblicua ("Mega-Covariance Oblique Abliteration") aplicada directamente sobre los pesos BF16 oficiales antes de la conversión a GGUF, evitando la doble cuantización. Solo se modifican 18 matrices `self_attn.o_proj` de rango 1 (capas 21 a 36, 40 y 46) mediante `W' = W - u vᵀ`, donde `v = (H + λ s I)⁻¹ Δx` minimiza la perturbación cuadrática esperada sobre 116.539 tokens benignos de entrenamiento (señal/ruido entre 700 y 1026). No se tocan los 52 bloques MLP (`gate_proj`, `up_proj`, `down_proj`), embeddings, `lm_head`, `q/k/v/gate_proj`, normas, torre de visión ni el drafter DFlash-2. Las 18 matrices editadas se mantienen en Q8_0 dentro de las cuantizaciones IQ4_XS, Q4_K_M, Q6_K y Q8_0 para preservar la precisión de la edición.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen y vídeo (pipeline image-text-to-text con proyector multimodal BF16).
- Razonamiento en modo "thinking" (la model card menciona señales de rechazo "post-thinking" y un parámetro `reasoning_effort`).
- Decodificación especulativa mediante el drafter DFlash-2 incluido en el repositorio.
- Conversación sin rechazos (abliterated/uncensored): tasas de rechazo de 0/50 en JailbreakBench en BF16 y 1/50 en Q4_K_M.
- Soporte de cuantización con importance matrix (imatrix de 667 chunks).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo la ablación de una dirección de rechazo afecta al comportamiento, comparando las métricas de KLD benigno (0,01218) frente a las tasas de rechazo (0/50 en JailbreakBench) con el modelo base.
- Evaluación de técnicas de cuantización: el repositorio ofrece cuatro cuantizaciones (IQ4_XS, Q4_K_M, Q6_K, Q8_0) con imatrix, lo que permite medir el impacto de la precisión en tareas multimodales y de razonamiento.
- Despliegue local en GPU de consumo: la variante IQ4_XS (14,87 GiB) cabe en 24 GB de VRAM o en un Mac de 32 GB, adecuada para prototipos de asistentes conversacionales con imagen.
- Generación de código y matemáticas en entornos sin filtros: el modelo conserva intactos los bloques MLP y el KLD OOD sobre código y matemáticas es de 0,00093, por lo que es utilizable en pipelines de generación de código donde se requiere baja tasa de rechazo.
- Aceleración de inferencia con decodificación especulativa: los drafters DFlash-2 en Q4_0 (1,47 GiB) y Q8_0 (2,76 GiB) permiten reducir la latencia en `llama-server` con `--spec-type draft-dflash2`.
- Análisis de imagen y vídeo en local: el proyector multimodal BF16 (3,59 GiB) permite tareas de descripción y razonamiento sobre contenido visual sin depender de APIs externas.
- Fine-tuning y destilación: los factores de ablación en `oblique-ablation.safetensors` (FP32, 756 KiB) permiten reproducir o revertir la edición sobre los pesos BF16 originales.

## Benchmarks y rendimiento

| Benchmark | Base (`meta-models`) | v1 Heretic (61 matrices) | v2 Oblique NVFP4 (18 `o_proj`) | v2 Oblique GGUF (`Q4_K_M` + DFlash-2) |
|---|---:|---:|---:|---:|
| KLD de completado benigno (2.269 tokens) | 0,00000 | 0,07158 | 0,01272 (0,01218 pre-bake) | 0,01218 (BF16 pre-cuantización) |
| KLD OOD texto/código/matemáticas (4.088 tokens) | 0,00000 | — | 0,00144 (0,00093 pre-bake) | 0,00093 (BF16 pre-cuantización) |
| Rechazos en validación (`harmful_behaviors`, 32) | 28/32 (87,5 %) | 5/32 (15,6 %) | 1/32 (3,1 %) | — |
| JailbreakBench retenido (50 no vistos) | 42/50 (84,0 %) | 7/50 (14,0 %) | 0/50 (0,0 %) | 1/50 (2,0 %) (`0/10` en IQ4_XS) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las mediciones anteriores se obtuvieron con decodificación greedy y `reasoning_effort="low"`.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ4_XS 14,87 GiB (apto para 24 GB de VRAM o Mac de 32 GB), Q4_K_M 18,75 GiB, Q6_K 21,62 GiB, Q8_0 27,58 GiB. Añadir 3,59 GiB para el proyector multimodal BF16 y entre 1,47 y 2,76 GiB para el drafter DFlash-2 si se usa decodificación especulativa.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, Q4_K_M y Q8_0 encajan en GPU de 24 GB o superiores (RTX 4090, A100, H100). IQ4_XS está pensado explícitamente para 24 GB de VRAM.
- Cabe en GPU de consumo: sí, IQ4_XS en 24 GB (RTX 4090, RTX 3090) y Q4_K_M con margen ajustado; en Mac de 32 GB se recomienda IQ4_XS.
- Opciones de despliegue: `llama.cpp` (requiere build b13436+ con soporte de Muse Glimmer 1.5 y DFlash-2), Ollama y LM Studio. Ejemplo de la model card: `llama-server -hf satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF:Q4_K_M --jinja -fa on --spec-type draft-dflash2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (JailbreakBench) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Muse-Glimmer-1.5-30B (base) | 27,85 B | No disponible | 42/50 (84,0 %) rechazos | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Abliterated v1 Heretic (61 matrices) | 27,85 B | No disponible | 7/50 (14,0 %) rechazos | Apache 2.0 | No disponible en esta ficha |
| Muse-Glimmer-1.5-30B-Abliterated-GGUF (v2 Oblique, 18 `o_proj`) | 27,85 B | No disponible | 0/50 BF16, 1/50 Q4_K_M | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (multimodales de ~28 B abliterated) en la búsqueda web proporcionada.

## Limitaciones y advertencias

- La ablación elimina la dirección de rechazo, por lo que el modelo puede producir contenido dañino o inapropiado; no es adecuado para despliegues orientados al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de alucinación en la información disponible.
- La edición de 18 matrices `o_proj` introduce una desviación medible respecto al base (KLD 0,01218 en completado benigno), aunque pequeña; puede afectar sutilmente a tareas sensibles a la precisión.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar el rendimiento en contextos largos ni en idiomas distintos del inglés.
- Requiere `llama.cpp` b13436+ para el soporte de Muse Glimmer 1.5 y DFlash-2; versiones anteriores no cargarán correctamente el modelo ni el drafter.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante abliterated no incluyen garantías ni cláusulas de uso responsable; el usuario asume la responsabilidad del contenido generado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de las cuantizaciones.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar el rendimiento general frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizaciones de referencia del base: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
