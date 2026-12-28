# RyanWithIT/radinet-v2-ha-checkpoints

## Resumen

RadiNet v2.0 Clean es un conjunto de checkpoints publicados por el usuario RyanWithIT para experimentos de extracción de tripletas de aspecto y sentimiento (ASTE, Aspect-Sentiment Triplet Extraction) en vietnamita. El repositorio reúne 18 ejecuciones de entrenamiento que cubren las fases H-A1 (tabla principal), H-A2 (BiLSTM-CRF y ensemble) y H-A3 (ablation de aumento de datos con 6 ramas), con un tamaño total de 10,6 GB.

No se trata de un modelo único, sino de una colección de pesos finetuneados sobre cinco arquitecturas distintas: PhoBERT-base-v2, ViT5-base, XLM-R-base, BARTpho-syllable y BiLSTM-CRF. La tarea objetivo es ASTE, que consiste en identificar simultáneamente el aspecto, la categoría de aspecto y la polaridad sentimental dentro de reseñas; en este caso, el dominio es el vietnamita. El checkpoint con mejor F1 estricto es PhoBERT-base-v2 en la variante `ablation_expert`, con 49,95.

La relevancia de esta publicación es práctica: los directorios replican las rutas relativas del repositorio SE363-HVT/urban-flood-monitor, de modo que los pesos pueden descargarse e integrarse directamente en un clon local del proyecto para reproducir o continuar los experimentos. No obstante, el repositorio carece de información sobre licencia, pipeline declarado y documentación de datos de entrenamiento, lo que limita su uso en producción sin verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección multi-arquitectura: PhoBERT-base-v2, ViT5-base, XLM-R-base, BARTpho-syllable (transformers encoder/seq2seq) y BiLSTM-CRF |
| Parametros totales | No disponible de forma agregada; los backbones base rondan los 135M (PhoBERT/BARTpho/entorno RoBERTa) y ~220M (ViT5-base), pero el repositorio no declara cifras por checkpoint |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors sin variantes cuantizadas |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio agrupa cinco familias de modelos aplicadas a la misma tarea ASTE en vietnamita. PhoBERT-base-v2, XLM-R-base y BARTpho-syllable son transformers encoder/codificador-decodificador basados en RoBERTa, mientras que ViT5-base es un transformer seq2seq y BiLSTM-CRF es una arquitectura recurrente con capa de inferencia estructurada CRF. Los checkpoints se organizan en 18 ejecuciones: seis para PhoBERT, seis para BARTpho, dos para ViT5, dos para XLM-R y dos para BiLSTM-CRF.

Las ejecuciones corresponden a tres fases experimentales. H-A1 compara el entrenamiento solo con datos reales (`real_only`) frente al entrenamiento con datos sintéticos (`allsyn`). H-A2 evalúa BiLSTM-CRF y configuraciones de ensemble. H-A3 realiza una ablación de aumento de datos con seis ramas, de las cuales se publican `cda`, `expert`, `phase4` y `real_plus_v3syn`. El número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO y los detalles de preprocesado no están documentados en la model card. La integración de datos sintéticos sí parece una innovación central: en varias familias el mejor resultado se obtiene con `allsyn`.

## Capacidades

- Extracción de tripletas de aspecto y sentimiento (ASTE) en vietnamita: identificación conjunta de aspecto, categoría y polaridad.
- Clasificación de sentimientos a nivel de aspecto (ABSA) como capacidad derivada de la tarea ASTE.
- Inferencia estructurada mediante capa CRF en la variante BiLSTM-CRF.
- Evaluación con métricas de coincidencia exacta (F1 estricto) y coincidencia parcial (IoU@50 F1).
- Generación de texto en vietnamita en las variantes seq2seq (ViT5 y BARTpho).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Análisis de reseñas de comercio electrónico en vietnamita: extraer automáticamente qué aspecto se critica o elogia (envío, calidad del producto, atención) y su polaridad, usando PhoBERT-base-v2 con `ablation_expert` como checkpoint de referencia.
- Monitorización de opinión en redes sociales: procesar comentarios en vietnamita por lotes con ViT5-base o XLM-R-base para agregar sentimiento por aspecto a nivel de producto o servicio.
- Reproducción académica de experimentos ASTE: los checkpoints permiten validar las tablas H-A1, H-A2 y H-A3 sin reentrenar desde cero, descargando los pesos con `hf download` directamente sobre el clon del repositorio.
- Estudio de aumento de datos sintéticos: comparar los checkpoints `real_only` frente a `allsyn` y las ablaciones de H-A3 para medir el impacto de datos sintéticos en F1 estricto e IoU@50.
- Baseline para nuevos proyectos de análisis de sentimiento en vietnamita: partir de PhoBERT-base-v2 o ViT5-base y finetunear sobre el dataset propio, aprovechando la canalización específica de ASTE.
- Investigación de ensamblados y modelos estructurados: usar BiLSTM-CRF y los checkpoints de H-A2 para estudiar la ganancia de ensembles frente a modelos individuales en extracción de tripletas.

## Benchmarks y rendimiento

Resultados publicados en la model card para los mejores checkpoints de cada familia:

| Modelo | Ejecución | F1 estricto (mejor) | F1 IoU@50 (mejor) |
|---|---|---|---|
| PhoBERT-base-v2 | `ablation_expert` / `allsyn` | 49,95 / 49,67 | 66,73 (`allsyn`) |
| ViT5-base | `allsyn` | 48,79 | 63,30 |
| XLM-R-base | `allsyn` | 47,41 | 63,42 |
| BiLSTM-CRF | `allsyn` | 44,04 | 60,77 (`real_only`) |
| BARTpho-syllable | `allsyn` | 42,80 | 59,19 (`ablation_phase4`) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, los backbones base del entorno transformers (135-220M parámetros) en formato safetensors fp16 requieren aproximadamente 0,5-1 GB de VRAM, más el coste de activaciones según la longitud de entrada.
- GPU recomendadas: no documentadas; cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para los backbones base en fp16.
- Cabe en GPU de consumo (RTX 3060, RTX 4090 y similares) previsiblemente, pero no está verificado en la documentación.
- Opciones de despliegue: no declaradas; al ser checkpoints de transformers en safetensors, son compatibles con `transformers` de Hugging Face, lo que permite usar vLLM o TGI para las variantes seq2seq. La variante BiLSTM-CRF requeriría un entorno propio.
- Latencia y throughput: no disponibles.
- Espacio en disco: 10,6 GB para la descarga completa del repositorio; se recomienda descargar solo los checkpoints necesarios mediante ` --include`.

## Comparativa con modelos similares

| Modelo (misma familia de checkpoints) | Arquitectura | Mejor F1 estricto | Mejor F1 IoU@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoBERT-base-v2 | Encoder transformer | 49,95 | 66,73 | No disponible | safetensors en el repo |
| ViT5-base | Seq2seq transformer | 48,79 | 63,30 | No disponible | safetensors en el repo |
| XLM-R-base | Encoder transformer | 47,41 | 63,42 | No disponible | safetensors en el repo |
| BiLSTM-CRF | RNN + CRF | 44,04 | 60,77 | No disponible | safetensors en el repo |
| BARTpho-syllable | Encoder-decoder transformer | 42,80 | 59,19 | No disponible | safetensors en el repo |

No se han encontrado comparativas externas con otros modelos ASTE en vietnamita en la información disponible.

## Limitaciones y advertencias

- Licencia no especificada: no está indicado si se permite uso comercial ni en qué condiciones; debe consultarse al autor antes de usar los pesos en producción.
- Repositorio sin pipeline declarado: `pipeline: no disponible`, lo que impide usarlo directamente con los atajos de inferencia de Hugging Face sin configuración manual.
- Documentación de entrenamiento ausente: no se describen dataset, preprocesado, hiperparámetros ni número de tokens, lo que complica la reproducibilidad completa.
- Dominio restringido: los checkpoints están orientados a reseñas en vietnamita; no hay evidencia de rendimiento en otros idiomas o dominios.
- Riesgo de alucinación y sesgo no evaluado: la model card no incluye análisis de sesgos ni estudio de errores.
- Tamaño del repositorio: 10,6 GB obliga a descargas selectivas si solo se necesita uno de los 18 checkpoints.
- BARTpho y XLM-R presentan un F1 estricto notablemente inferior al de PhoBERT (42,80 y 47,41 frente a 49,95); para producción conviene evaluar el trade-off en el dataset propio.
- El `mT5-base` queda excluido de la publicación por tamaño, por lo que los resultados de esa rama no son reproducibles con estos archivos.

## Enlaces

- Hugging Face: https://huggingface.co/RyanWithIT/radinet-v2-ha-checkpoints
- Repositorio GitHub: https://github.com/SE363-HVT/urban-flood-monitor
