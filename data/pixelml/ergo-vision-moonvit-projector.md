# PixelML/Ergo-Vision-MoonViT-Projector

## Resumen

Ergo-Vision-MoonViT-Projector es un adaptador multimodal de tipo proyector visual desarrollado por PixelML sobre el modelo de lenguaje Amazon-FMR/Ergo, un MoE de 1,1 billones de parámetros totales y 55B activos en formato MXFP4. El componente entrenado es exclusivamente un MLP de 59,0 millones de parámetros (ErgoPatchMerger) que conecta una torre de visión MoonViT-3d con el backbone de texto, que permanece completamente congelado. El modelo se publica como prueba de concepto de investigación y ablación negativa, no como un VLM de propósito general.

La relevancia del artefacto es metodológica: demuestra que un proyector visual de apenas el 0,005% de los pesos totales puede transferir capacidades visuales sobre un LLM congelado (mejora de 4,3× en ChartQA y 3,6× en DocVQA respecto al modelo ciego), y documenta de forma transparente por qué una regularización de norma unitaria (checkpoint v2) degrada el rendimiento en 0 de 6 benchmarks frente al checkpoint primario v1. Incluye además una auditoría exacta de solapamiento de imágenes de evaluación mediante SHA-1 del tensor de píxeles.

Se distribuyen dos checkpoints (v1 sin restricciones y v2 con RMS unitario), 43.422 predicciones greedy en crudo, el trainer personalizado en 4×B300 con paralelismo de pipeline y un parche de serving para SGLang con mmap sin IPC. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con backbone MoE congelado (Amazon-FMR/Ergo) + torre de visión MoonViT-3d + proyector MLP ErgoPatchMerger |
| Parametros totales | 1,1 T en el backbone; 58.997.504 (BF16) en el proyector entrenado |
| Parametros activos | 55B en el backbone MoE (MXFP4) |
| Longitud de contexto | no disponible (el entrenamiento usó max_seq_len=1024) |
| Tipos de cuantizacion | MXFP4 en el backbone; proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (projector.safetensors y ablation_v2/projector.safetensors) |

## Arquitectura y entrenamiento

La torre visual es MoonViT-3d, con 27 capas, hidden_size de 1152, patch_size de 14 y fusión espacial 2x2 que proyecta a 4608 dimensiones; admite hasta 1296 parches de entrada, límite de 512 parches por lado y un máximo de 380 tokens visuales fusionados. Sus pesos provienen de webbrain-one/DeepSeek-V4-Flash-Vision-BF16/vision_tower.safetensors. El proyector ErgoPatchMerger aplica LayerNorm(1152, eps=1e-5), concatenación 2x2 a 4608, Linear(4608, 4608), GELU y Linear(4608, 8192), con claves de tensor compatibles con SGLang bajo el prefijo mm_projector.*.

El backbone Ergo normaliza los input_embeds en la capa 0 (tok_embeddings_rms = 1.0) y propaga la señal por 64 capas mediante residuales con compuerta que preservan la varianza (ErgoResidual). Como todas las capas del LLM permanecen congeladas, el checkpoint v1 (weight_decay=0.0, rms_reg_weight=0.0) escala la salida del proyector hasta un proj_rms de 60,88 para que la señal visual siga siendo competitiva en profundidad; el checkpoint v2 fuerza proj_rms a 1,002 (rms_reg_weight=0.25, weight_decay=0.05), lo que permite que las actualizaciones de texto sobrescriban los tokens visuales y colapsa la extracción fina de OCR y gráficos. La receta de v1 usa 1839 pasos (1,5 épocas, batch size 64), max_seq_len de 1024, AdamW con lr de 5e-4 a 2e-5 y warmup de 90; v2 usó 1300 pasos y lr pico de 3e-4, además de menos filas directas de ChartQA y DocVQA (unas 2,8k frente a 6,5k). El entrenamiento se ejecutó con un trainer personalizado en 4×B300 con paralelismo de pipeline (PP4) y forward/backward MXFP4 dequantizado exacto, con un pico de VRAM de 226-230 GB por GPU y 888-912 GB totales, verificado contra SGLang TP4/EP4 (top1_match=True, max_top1_abs_diff=0.00113).

## Capacidades

- Generación de texto y razonamiento sobre el backbone Ergo, preservados sin regresión por construcción al mantener el LLM congelado.
- Comprensión de imágenes mediante la torre MoonViT-3d y el proyector entrenado: gráficos, documentos, diagramas científicos, escenas del mundo real y capturas de interfaz.
- Respuesta a preguntas sobre gráficos (ChartQA) y documentos (DocVQA), con mejora clara frente al modelo ciego.
- Razonamiento visual de opción múltiple (AI2D, MMStar).
- Comprensión de escenas del mundo real (RealWorldQA).
- Localización de elementos de interfaz mediante point-in-bbox (ScreenSpot), con rendimiento limitado.
- Integración con SGLang mediante parche de serving con mmap sin IPC y claves de tensor compatibles.
- Capacidades de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento de proyectores visuales: el par v1/v2 y las 43.422 predicciones crudas permiten reproducir el hallazgo de que la escala del proyector condiciona la supervivencia de la señal visual en residuales congelados; útil para grupos que estudian adaptadores sobre LLM congelados.
- Extracción de datos de gráficos en pipelines de informes: v1 alcanza 22,88% de precisión relajada en ChartQA frente al 5,32% del modelo ciego, adecuado para prototipos de lectura de series y ejes en documentos financieros.
- Procesamiento de documentos escaneados en fase exploratoria: la mejora de 3,6× en DocVQA (10,90% ANLS) permite validar la viabilidad de un pipeline OCR asistido, aunque el techo bajo obliga a combinarlo con un OCR dedicado.
- Clasificación visual de opción múltiple en material científico: AI2D y MMStar muestran mejoras modestas pero consistentes, útil para etiquetado asistido de diagramas en corpus educativos.
- Evaluación de serving multimodal en SGLang: el parche mmap sin IPC y la paridad TP4/EP4 verificada permiten medir latencia y throughput de un VLM de 1,1T en clústeres B300 sin copias intermedias.
- Auditoría de contaminación de benchmarks: el script de intersección por pv_tensor_sha1 sirve como referencia para detectar solapamiento entre manifiestos de entrenamiento y conjuntos de evaluación en otros proyectos multimodales.
- Estudio de ablaciones negativas: v2 documenta cómo la regularización de norma unitaria y un menor número de pasos degradan ChartQA en 8,12 puntos y DocVQA en 2,30, material útil para diseñar recetas de entrenamiento de proyectores.

## Benchmarks y rendimiento

Evaluación sobre 14.474 elementos celebrados, greedy con SGLang TP4/EP4:

| Benchmark | Split | N | Metrica | Blind-Ergo | v1 (RMS 60,88) | v2 (RMS 1,00) | v1 vs Blind |
|---|---|---:|---|---:|---:|---:|---:|
| ChartQA | test | 2.500 | Relaxed Acc (±5%) | 5,32% | 22,88% | 14,76% | +17,56 (4,3×) |
| AI2D | test | 3.088 | Exact MC Acc | 65,51% | 66,35% | 59,88% | +0,84 |
| MMStar | val | 1.500 | Exact MC Acc | 28,73% | 30,13% | 29,73% | +1,40 |
| RealWorldQA | test | 765 | Norm. Exact Acc | 38,95% | 43,92% | 43,14% | +4,97 |
| DocVQA | validation | 5.349 | ANLS (≥0,5) | 3,00% | 10,90% | 8,60% | +7,90 (3,6×) |
| ScreenSpot | test | 1.272 | Point-in-BBox | 3,14% | 4,40% | 3,38% | +1,26 |

Victorias/derrotas emparejadas de v1 frente a Blind: ChartQA +454/-15, DocVQA +743/-154, AI2D +250/-224, RealWorldQA +165/-127, MMStar +225/-204, ScreenSpot +45/-29.

## Requisitos de hardware

- Inferencia del backbone completo: 1,1T parámetros en MXFP4 requieren un despliegue multi-GPU; el entrenamiento usó 4×B300 con 226-230 GB por GPU, por lo que la inferencia en producción necesita un clúster equivalente o superior.
- GPU recomendadas: B300 para el backbone en MXFP4; el proyector (59M en BF16) cabe holgadamente en cualquier GPU consumer, pero no es funcional sin el backbone.
- GPU consumer: el proyector aislado sí cabe en RTX 4090 o similares; el VLM completo no cabe en ninguna GPU consumer.
- Despliegue: SGLang con TP4/EP4 y el parche mmap sin IPC incluido; el autor verifica paridad numérica con el trainer (top1_match=True, max_top1_abs_diff=0.00113).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-Vision-MoonViT-Projector | 1,1T totales / 55B activos + 59M proyector | no disponible | Proyector sobre LLM congelado (PoC) | Apache 2.0 | Hugging Face |
| DeepSeek-V4-Flash-Vision | no disponible | no disponible | VLM nativo con torre MoonViT | no disponible | Pesos de torre referenciados |
| Amazon-FMR/Ergo | 1,1T / 55B activos | no disponible | LLM MoE solo texto | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- El propio autor lo declara prueba de concepto y ablación negativa, no un VLM competitivo de propósito general.
- El congelamiento de las 64 capas del backbone limita el OCR denso y el grounding de interfaz muy por debajo de los VLM nativos; ScreenSpot alcanza solo 4,40% point-in-bbox.
- El checkpoint v2 pierde en los 6 benchmarks frente a v1 y cae 5,63 puntos por debajo de Blind-Ergo en AI2D, con sesgo hacia la opción 'A' (929 predicciones frente a 641 en Blind).
- Contaminación detectada en v1: 226 imágenes de solapamiento y 274 filas de entrenamiento (0,35%), con 266 filas de waveui que solapan con ScreenSpot; la nota de auditoría corrige un informe previo que indicaba cero solapamiento por un desajuste de dominio de hash.
- Riesgo de alucinación no cuantificado en la información disponible; los porcentajes absolutos bajos en ChartQA y DocVQA sugieren alta tasa de respuestas incorrectas en extracción fina.
- Idiomas soportados no disponibles; no se documenta evaluación multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el backbone base Amazon-FMR/Ergo tiene licencia no disponible en esta ficha y debe verificarse por separado antes de producción.
- Los pesos publicados son solo del proyector; requieren descargar el backbone Ergo y la torre MoonViT por separado.

## Enlaces

- Hugging Face: https://huggingface.co/PixelML/Ergo-Vision-MoonViT-Projector
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Torre de visión referenciada: https://huggingface.co/webbrain-one/DeepSeek-V4-Flash-Vision-BF16
- Repositorio de código y artefactos (trainer, parche SGLang, predicciones, auditoría): no disponible como URL en la información proporcionada.
