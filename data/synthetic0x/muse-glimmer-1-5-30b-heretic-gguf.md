# synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Heretic-GGUF es una suite de cuantizaciones GGUF (30 variantes calibradas con importance matrix más BF16 partido) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, en su variante "Heretic", un derivado abliterado que elimina los mecanismos de rechazo del modelo base. Lo publica el usuario synthetic0x en Hugging Face bajo licencia Apache 2.0 y está pensado para su uso con llama.cpp, incluyendo soporte de visión y vídeo mediante proyectores mmproj derivados de un codificador ViT-G/14.

El modelo base tiene 27.854.794.240 parámetros (aproximadamente 27,85 mil millones) y una arquitectura multimodal de tipo image-text-to-text con vocabulario no atado de 202.048 entradas. La suite cubre desde BF16 sin cuantizar (51,90 GiB) hasta IQ1_S (6,08 GiB), lo que permite desplegarlo desde estaciones de trabajo con GPU de consumo hasta servidores con aceleradores de datacenter.

Su relevancia radica en dos factores: por un lado, ofrece una vía de ejecución local de un modelo de 30B con capacidad de visión en hardware modesto gracias a las cuantizaciones de 4 y 3 bits; por otro, la abliteración elimina las restricciones de contenido del modelo original, lo que lo hace atractivo para investigación en seguridad y evaluación de alineamiento, pero problemático para despliegues comerciales sin revisión previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con codificador de visión ViT-G/14 y proyector; detalles internos de capas y atención no disponibles |
| Parámetros totales | 27.854.794.240 (27,85B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el flag `--image-max-tokens 4096` sugiere hasta 4096 tokens de imagen, no de contexto textual) |
| Tipos de cuantización | BF16, Q8_0, Q6_K/K_L, Q5_K_M/S/L, Q5_0, Q4_K_M/S/L, Q4_0, IQ4_NL, IQ4_XS, Q3_K_XL/L/M/S, IQ3_M/S/XS/XXS, Q2_K/K_L/K_S, IQ2_M/S/XS/XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 partido en 2 shards; proyectores mmproj en BF16 y F16 |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal que procesa texto e imagen (y, según el PR de llama.cpp citado, también vídeo). El repo incluye proyectores `mmproj` basados en un codificador ViT-G/14 sin modificar, en BF16 (3,59 GiB) y F16 (3,58 GiB). La matriz de vocabulario y la de salida están separadas (untied) con 202.048 × 6.656 entradas; las variantes `_L` y `_XL` promueven ambas a Q8_0 para reducir pérdida de calidad.

La variante Heretic se obtiene mediante una ablación protegida con métrica D post-norm (`V4_fix_r2_loxh_prot_tctools_s105`), documentada en el repositorio `synthetic0x/heretic-muse-glimmer15`. La cuantización se realizó con `ggml-org/llama.cpp` en el commit `79513e8fbb9d`, que incluye el PR #35153 con soporte de visión y vídeo para Muse-Glimmer-1.5. La importance matrix se calculó sobre el BF16 abliterado con 100 fragmentos de 512 tokens (`calibration_datav3.txt`), y todos los shards se verificaron bit a bit contra `EXPORT_SHA256SUMS.txt` antes de la conversión. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multirrobo (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes mediante el codificador ViT-G/14 y el proyector mmproj; el flag `--image-max-tokens 4096` permite presupuestos de hasta 4096 tokens por imagen.
- Soporte de vídeo según el PR #35153 de llama.cpp integrado en el conversor.
- Decodificación especulativa compatible con el drafter oficial DFlash-2 de `meta-models/Muse-Glimmer-1.5-30B-GGUF` (verificado con ΔMAL = -0,96% frente a stock en BF16).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Comportamiento abliterado: el modelo no aplica los mecanismos de rechazo del original, lo que afecta a su comportamiento en consultas sensibles.
- Soporte de tool calling: no confirmado en la información disponible.

## Casos de uso

- Investigación en seguridad y alineamiento: la variante abliterada permite estudiar cómo se distribuyen los mecanismos de rechazo en un modelo de 30B y evaluar técnicas de recuperación de capacidades, comparando directamente contra el modelo base no modificado.
- Análisis de documentos con imágenes en local: con la cuantización Q4_K_M (15,77 GiB) y el proyector mmproj BF16, se puede ejecutar OCR asistido, extracción de tablas y descripción de figuras en una estación con una RTX 4090 de 24 GB.
- Asistentes conversacionales sin filtros para entornos de pruebas internos: útil para generar datasets sintéticos de casos límite o para evaluar la robustez de filtros de contenido de terceros frente a un modelo sin rechazo.
- Procesamiento de vídeo en pipelines de anotación: el soporte de vídeo del PR #35153 permite resumir o etiquetar clips cortos en flujos de trabajo de visión por computador, siempre que el presupuesto de tokens de imagen se ajuste al hardware disponible.
- Despliegue en hardware de consumo con cuantizaciones agresivas: las variantes IQ2_M (9,17 GiB) o IQ3_M (11,94 GiB) caben en GPUs de 12-16 GB y permiten prototipar aplicaciones multimodales sin servidor dedicado.
- Aceleración de inferencia con decodificación especulativa: integrar el drafter DFlash-2 en llama-server reduce la latencia de generación con una pérdida de calidad medida de menos del 1% en BF16, adecuado para aplicaciones interactivas.
- Evaluación comparativa de cuantizaciones: la suite de 30 variantes con imatrix y checksums permite medir el compromiso entre tamaño, KLD y velocidad (`tg128`, `pp512`) en un mismo modelo, útil para equipos que calibran despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las tablas de `llama-perplexity --kl-divergence` (WikiText-2, 20 × 512) y `llama-bench` (`pp512` / `tg128`), así como los gráficos de frontera de Pareto (KLD frente a tamaño, `tg128` y `pp512`), están pendientes de subida. El único dato numérico de rendimiento publicado es la verificación del drafter DFlash-2 con ΔMAL = -0,96% frente a stock en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto; añadir 3,59 GiB del proyector mmproj BF16 si se usa visión):
  - BF16: 51,90 GiB.
  - Q8_0: 27,58 GiB.
  - Q6_K: 21,30 GiB.
  - Q5_K_M: 18,45 GiB.
  - Q4_K_M: 15,77 GiB.
  - Q3_K_M: 12,74 GiB.
  - IQ2_M: 9,17 GiB.
  - IQ1_S: 6,08 GiB.
- GPU recomendadas: A100 80 GB o H100 para BF16 y Q8_0; A100 40 GB, L40S o RTX 6000 Ada para Q6_K y Q5_K_M; RTX 4090 (24 GB) para Q4_K_M con proyector de visión; RTX 3090 o 4080 (16-24 GB) para Q3_K_M e IQ3_M; GPUs de 12 GB para IQ2_M o IQ3_S en modo texto.
- Cabe en GPU de consumo: sí, desde Q4_K_M hacia abajo en RTX 4090/3090; IQ2_M e IQ1_S en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 999 -fa on` y `--mmproj`), compatible con el ecosistema GGUF (Ollama y otros frontends basados en llama.cpp); vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles; las mediciones `pp512` y `tg128` están pendientes de publicación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-GGUF | 27,85B | No disponible | Sí (imagen y vídeo) | Apache 2.0 | GGUF en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 27,85B | No disponible | Sí | No disponible en la información | Modelo base original |
| synthetic0x/Muse-Glimmer-1.5-30B-Heretic | 27,85B | No disponible | Sí | Apache 2.0 | BF16 en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 27,85B | No disponible | Sí | No disponible en la información | GGUF oficial con drafter DFlash-2 |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastarlo con alternativas de otros fabricantes. La diferencia clave entre las cuatro entradas es el grado de modificación (abliterado o no) y el formato (BF16 frente a GGUF cuantizado).

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base; el modelo puede generar contenido sensible o inapropiado sin filtros, lo que exige moderación externa en cualquier despliegue expuesto a usuarios.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados de precisión, fidelidad factual ni KLD por cuantización, por lo que la degradación de las variantes de 2 y 1 bit (IQ2, IQ1) es desconocida.
- Las cuantizaciones IQ1_S (6,08 GiB) e IQ1_M (6,58 GiB) implican compresión extrema (1,5-1,75 bits por peso) con pérdida de calidad previsiblemente alta; no se recomiendan para producción sin evaluación propia.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe homogéneo.
- Longitud de contexto no disponible; el límite de 4096 tokens de imagen no equivale al contexto textual.
- La licencia Apache 2.0 permite uso comercial, pero la condición de modelo abliterado puede incumplir políticas de uso aceptable de plataformas intermedias o de clientes finales.
- El repositorio ocupa 504,1 GB por incluir 35 ficheros GGUF; la descarga selectiva de una sola variante es imprescindible en entornos con cuota de disco.
- El autor indica que las tablas de benchmarks y los gráficos de Pareto están pendientes; la calidad relativa entre cuantizaciones no está verificada públicamente.
- El modelo se creó en diciembre de 2026 según los metadatos del Hub; la información sobre el modelo base es escasa y no se dispone de detalles de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF
- Modelo BF16 abliterado: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial con drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de ablación y verificación: https://github.com/synthetic0x/heretic-muse-glimmer15
- Checksums: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF/blob/main/SHA256SUMS.txt
- Manifiesto de cuantización: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF/blob/main/quant_manifest.json
