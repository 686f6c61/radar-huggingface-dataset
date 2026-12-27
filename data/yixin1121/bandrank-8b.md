# yixin1121/BandRank-8B

## Resumen

BandRank-8B es un checkpoint de reranking multimodal para recuperación de vídeo, desarrollado por yixin1121 (Yixin Qin y colaboradores) y publicado bajo licencia Apache-2.0. Se trata de un ajuste fino del modelo base Qwen/Qwen3-VL-8B-Instruct, orientado a puntuar la relevancia de pares consulta-documento (query-video) en una sola pasada. El modelo implementa el método BandRank, descrito en el artículo "BandRank: Interval-Anchored ListMLE for Threshold-Transferable Pointwise Reranking" (arXiv:2612.36574).

Su relevancia radica en que propone un esquema de puntuación puntual (pointwise) calibrado: la puntuación de relevancia se obtiene como `s(q, d) = sigmoid(logit("yes") - logit("no"))` en la posición final del prompt de generación, con bandas de grado objetivo [0, 0.4], [0.4, 0.6], [0.6, 0.8] y [0.8, 1.0] que centran el umbral operativo sin ajuste en τ = 0.5. Esto permite transferir umbrales entre dominios sin recalibración, algo útil en pipelines de recuperación donde el umbral de corte debe ser estable.

El checkpoint está entrenado sobre el conjunto MultiVENT 2.0 y se distribuye como pesos fusionados en `bfloat16` (formato `Qwen3VLForConditionalGeneration`), cargables directamente con `transformers` o `vLLM`. El repositorio ocupa 17,5 GB y los metadatos del Hub reportan 8.767.123.696 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3-VL (clase `Qwen3VLForConditionalGeneration`) |
| Parametros totales | 8.767.123.696 (aproximadamente 8,77 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado en bfloat16) |

## Arquitectura y entrenamiento

BandRank-8B parte del backbone Qwen/Qwen3-VL-8B-Instruct, un modelo vision-lenguaje de la familia Qwen3-VL con capacidad de procesar imagen y vídeo junto con texto. El ajuste fino se realizó sobre el conjunto MultiVENT 2.0, un corpus de recuperación de vídeo multilingüe con anotaciones bajo licencia CC BY 4.0. El modelo se entrena como reranker puntual: en lugar de generar una respuesta libre, produce una puntuación escalar de relevancia a partir de los logits de los tokens "yes" y "no" en la posición final del prompt de generación.

La innovación técnica principal es el objetivo de entrenamiento ListMLE anclado en intervalos (interval-anchored ListMLE), que asigna a cada par consulta-documento una banda de grado objetivo y centra el umbral operativo en 0,5 sin necesidad de ajuste posterior. Según la model card, el anotador utilizado fue Qwen/Qwen3.6-27B (también Apache-2.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reranking multimodal de pares consulta-vídeo en una sola pasada (pointwise scoring).
- Recuperación de vídeo y recuperación multimodal texto-vídeo.
- Puntuación calibrada con umbral transferible (τ = 0.5 por defecto) gracias a las bandas de grado objetivo.
- Procesamiento de entradas de imagen y vídeo junto con texto (pipeline `video-text-to-text`).
- Generación de texto y razonamiento heredados del backbone Qwen3-VL-8B-Instruct.
- Compatible con endpoints del Hub (`endpoints_compatible`) y con despliegue mediante `transformers` y `vLLM`.
- No se documenta en la información disponible soporte explícito de tool calling, modo thinking ni capacidades de audio.

## Casos de uso

- Reranking en motores de búsqueda de vídeo: dado un conjunto de candidatos recuperados por un retriever inicial (por ejemplo, búsqueda híbrida BM25 + embeddings), BandRank-8B puntúa cada par consulta-vídeo y reordena los resultados; su umbral calibrado en 0,5 permite filtrar directamente sin recalibrar por dominio.
- Filtrado de resultados en plataformas de vídeo bajo demanda: el modelo puede descartar candidatos con puntuación inferior a 0,5 antes de mostrar resultados, reduciendo falsos positivos en la primera página de resultados.
- Pipelines de recuperación multimodal en investigación: evaluación reproducible sobre MultiVENT 2.0 y otros benchmarks de recuperación de vídeo, con scripts de reranking y evaluación incluidos en el repositorio GitHub del proyecto.
- Búsqueda dentro de archivos audiovisuales empresariales: indexación de vídeos corporativos (formación, reuniones grabadas) y recuperación de segmentos relevantes para una consulta textual, aprovechando la capacidad de Qwen3-VL para procesar vídeo.
- Sistemas de recomendación con reordenación semántica: uso como etapa final de reranking en un pipeline de recomendación de contenido audiovisual, donde la puntuación calibrada facilita la mezcla con señales de negocio.
- Moderación y clasificación de contenido audiovisual: la puntuación de relevancia respecto a una consulta o criterio textual puede emplearse para priorizar revisiones humanas de vídeos candidatos.
- Integración en servicios de API compatibles con OpenAI: el tag `endpoints_compatible` permite desplegarlo en infraestructura de inferencia gestionada y consumirlo desde aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para pesos, más memoria para el contexto y las entradas de vídeo; en la práctica se recomienda al menos 24 GB de VRAM para inferencia en bfloat16 con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto limitado; GPUs con menos VRAM requerirían cuantización, que no está documentada en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con margen ajustado; no se documentan recetas de cuantización para GPUs de 16 GB o menos.
- Opciones de despliegue: `transformers` (carga directa de `Qwen3VLForConditionalGeneration`) y `vLLM`, según la model card; también compatible con endpoints del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BandRank-8B | 8,77 mil millones | No disponible | Reranking multimodal de vídeo | Apache-2.0 | Hugging Face (yixin1121/BandRank-8B) |
| Qwen/Qwen3-VL-8B-Instruct (base) | Aproximadamente 8 mil millones | No disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (anotador citado) | 27 mil millones (según nombre) | No disponible | Modelo general | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre MultiVENT 2.0, puede heredar los sesgos de ese corpus y de las anotaciones generadas por Qwen/Qwen3.6-27B.
- Riesgo de alucinación: el modelo está diseñado para puntuación puntual, no para generación libre; su uso como generador de texto no está validado por el autor.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; MultiVENT 2.0 es multilingüe, pero no se detalla la cobertura efectiva.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las anotaciones de MultiVENT 2.0 están bajo CC BY 4.0, lo que exige atribución si se redistribuyen datos derivados.
- Caveats para producción: el umbral operativo de 0,5 está calibrado para las bandas de grado del entrenamiento; en dominios muy distintos puede requerir validación. El repo ocupa 17,5 GB y el checkpoint está en bfloat16 sin cuantizaciones oficiales publicadas. El número de descargas (29) y likes (0) indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yixin1121/BandRank-8B
- Artículo (arXiv): https://arxiv.org/abs/2612.36574v1
- Repositorio GitHub: https://github.com/qyx1121/BandRank
- Dataset de entrenamiento: https://huggingface.co/datasets/yixin1121/BandRank_Data
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
