# yutongwang1012/VDOTpp

## Resumen

VDOT++ (Unbalanced Optimal Transport Distillation) es un conjunto de checkpoints destilados para generación de vídeo de pocos pasos, desarrollado por Yutong Wang y colaboradores (con el respaldo del artículo arXiv 2610.03221 y el repositorio GitHub hhhh1138/VDOT). Resuelve el coste computacional de la generación de vídeo con modelos de difusión: en lugar de ejecutar el muestreador completo con decenas de evaluaciones de la red y guidance classifier-free, el modelo produce vídeo en 4 pasos de inferencia (NFE) y con `guide_scale = 1.0`, lo que supone 25 veces menos evaluaciones del backbone que los profesores de 100 NFE.

Se publica en tres variantes que cubren las tareas principales de creación de vídeo: Text-to-Video (T2V), Image-to-Video (I2V) y creación controlable con VACE. Las tres variantes están destiladas sobre modelos Wan2.1 de 14.000 millones de parámetros (`Wan-AI/Wan2.1-T2V-14B`, `Wan2.1-I2V-14B-480P` y `Wan2.1-VACE-14B`) y se distribuyen en precisión `bfloat16`.

La relevancia inmediata del modelo es práctica: permite integrar generación de vídeo de calidad en pipelines de producción con requisitos de latencia y coste de GPU mucho más ajustados que los modelos de difusión sin destilar, manteniendo la misma arquitectura de backbone Wan2.1 y, por tanto, el mismo ecosistema de pesos base y herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Wan2.1 (difusión, 14B) destilado mediante Optimal Transport Distillation no balanceada |
| Parametros totales | 14.000 millones (heredados del backbone Wan2.1-14B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica (modelo de generación de vídeo); no disponible la resolución máxima fuera de la documentada: 832x480, 81 fotogramas en los scripts de inferencia |
| Tipos de cuantizacion | No disponible (checkpoints publicados en `bfloat16`) |
| Idiomas soportados | No disponible (las entradas de texto son prompts; no se detallan idiomas soportados) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

VDOT++ se apoya en los backbones Wan2.1 de 14B parámetros, que son modelos de difusión para vídeo. La innovación del método está en el procedimiento de destilación: en lugar de una destilación de consistencia o de rectified flow estándar, emplea una destilación por transporte optimal no balanceado (Unbalanced Optimal Transport Distillation), publicada en el artículo arXiv 2610.03221 (2026). El objetivo es reducir el número de evaluaciones del modelo profesor necesario durante el muestreo, pasando de 100 NFE a 4 NFE, y eliminar la necesidad de classifier-free guidance (`guide_scale = 1.0`), evitando el coste duplicado por batch en la inferencia guiada.

Las tres variantes mantienen el backbone correspondiente sin cambios de arquitectura y se distinguen por el ajuste de muestreo: T2V con `shift = 5.0`, I2V con `shift = 3.0` y VACE con `shift = 16.0`. Todas se publican en `bfloat16`. La versión previa VDOT (CVPR 2026, DOI/asociado a VACE-14B) usaba una OTD con squared-l2 balanceada; VDOT++ introduce la variante no balanceada y unifica las tres tareas de creación de vídeo. Los detalles de composición de datos de entrenamiento, número de tokens de vídeo, si hubo RLHF/DPO u otros ajustes no se detallan en la información disponible.

## Capacidades

- Generación de vídeo a partir de texto (T2V) con checkpoints específicos.
- Generación de vídeo a partir de imagen (I2V), pipeline declarado en el Hub como `image-to-video`.
- Creación de vídeo controlable mediante VACE (VACE-14B como backbone), que en Wan2.1 permite condicionar por control estructural, profundidad, pose u otras señales según el formato de entrada de VACE.
- Inferencia a 4 pasos (NFE) sin classifier-free guidance, lo que reduce el coste de cálculo en aproximadamente 25 veces frente a profesores de 100 NFE.
- Ajuste de `shift` por tarea (5.0 en T2V, 3.0 en I2V, 16.0 en VACE) para adaptar el muestreo.
- Resolución y duración documentadas en los scripts: 832x480 y 81 fotogramas.
- Capacidades multilingües: no disponibles (no se especifican idiomas admisibles en el prompt).
- Tool calling, function calling y agentes: no disponibles; el modelo no está orientado a texto/razonamiento lingüístico.
- Modo de razonamiento (etiquetas think), visión adicional o audio: no disponibles.

## Casos de uso

- Generación de clips publicitarios cortos: usar la variante T2V con 4 pasos para producir clips de 832x480 y 81 fotogramas a partir de prompts descriptivos, integrados en un pipeline de contenido de bajo coste por petición.
- Prototipado rápido de vídeo a partir de storyboard: con la variante I2V, animar un fotograma clave generado o dibujado (una escena, un personaje, un plano) manteniendo coherencia temporal, útil para equipos de previsualización.
- Edición y control espacial de vídeo: usar la variante VACE para condicionar la generación mediante mapas de profundidad, pose o estructura y producir variaciones controladas de una secuencia existente, por ejemplo al cambiar el estilo conservando el movimiento.
- Aumento de datos para entrenamiento de modelos de visión: generar lotes de vídeos sintéticos controlados (cámaras, movimientos, acciones) para entrenar detectores y modelos de acción con coste reducido.
- Herramientas de creación de contenido en navegador o estaciones de trabajo: la inferencia en 4 pasos y sin CFG reduce la latencia de forma que permite acoplar la generación a interfaces interactivas en GPU de gama alta.
- Investigación en destilación de modelos de difusión: los checkpoints sirven como referencia reproducible para comparar métodos de OTD y de destilación en dominios de vídeo con el mismo backbone Wan2.1-14B.
- Integración en plataformas de generación masiva (batch): al requerir 25 veces menos evaluaciones del backbone que el profesor, el coste por vídeo cae de forma sustancial, lo que hace viable procesar lotes grandes en un servidor con varias GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (FVD, VBench, CLIP score, etc.), y se limita a indicar que la inferencia es de 4 NFE y `guide_scale = 1.0`, con 25 veces menos evaluaciones del backbone que el profesor de 100 NFE. El autor referencia un benchmark propio, UVCBench, alojado en `https://huggingface.co/datasets/yutongwang1012/UVCBench`, pero no se adjuntan resultados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 14.000 millones de parámetros en `bfloat16`, los pesos ocupan aproximadamente 28 GB, más activaciones para 81 fotogramas de 832x480; esto excede una GPU de consumo individual de 24 GB y requiere GPUs de 40-80 GB o cuantización adicional no documentada.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o similares; A100 40 GB puede ser insuficiente para el backbone completo con las resoluciones documentadas, aunque no hay datos oficiales al respecto.
- ¿Cabe en consumer GPU?: probablemente no en una sola RTX 4090 (24 GB) sin cuantización no publicada; no disponible un modo oficial de bajo rango o cuantización.
- Opciones de despliegue: el repositorio GitHub `hhhh1138/VDOT` incluye scripts de inferencia (`scripts/infer_t2v.sh`, `scripts/infer_i2v.sh`, `scripts/infer_vace.sh`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión de vídeo). La carga requiere descargar los modelos base Wan2.1 correspondientes.
- Latencia y throughput: no disponibles; la model card solo informa de 4 NFE frente a 100 NFE del profesor.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos / CFG | Resolucion y duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VDOT++ (T2V, I2V, VACE) | 14.000 millones (Wan2.1) | 4 NFE, CFG 1.0 | 832x480, 81 fotogramas (documentado) | Apache-2.0 | Hugging Face `yutongwang1012/VDOTpp`, GitHub `hhhh1138/VDOT` |
| Wan2.1-14B (T2V / I2V / VACE) | 14.000 millones | Muestreo completo habitual (decenas de pasos) | Resolución soportada por Wan2.1 | Apache-2.0 | Hugging Face `Wan-AI/Wan2.1-*` |
| VDOT (CVPR 2026) | 14.000 millones (VACE-14B) | Destilación OTD balanceada (squared-l2) | No detallado | Apache-2.0 | Hugging Face `yutongwang1012/VDOT` |
| Otros generadores de vídeo open source (p. ej. CogVideoX, HunyuanVideo) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Varía segun modelo | No disponible |

La comparación se limita a los modelos referenciados en la información disponible (los propios backbones Wan2.1 y el predecesor VDOT); no se aportan datos de otros modelos de la categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Wan2.1, cabe esperar los sesgos de los datos y del backbone base, pero no hay evidencia declarada.
- Riesgo de alucinación: no aplica en el sentido textual, pero la generación de vídeo condicionada por texto puede mostrar contenido plausible pero incorrecto respecto a la descripción; no hay tasas de fallo publicadas.
- Limitaciones de contexto o idioma: no se especifican idiomas para los prompts ni límites de longitud; la única configuración documentada es 832x480 y 81 fotogramas.
- Restricciones de licencia: Apache-2.0 en los checkpoints publicados; conviene comprobar la licencia de los backbones Wan2.1 y de los modelos VACE base para uso comercial, aunque el backbone Wan2.1 es también Apache-2.0 según la información disponible.
- Caveat de producción: el repositorio y los checkpoints se publicaron recientemente (creado y actualizado el 2027-01-01) y sin descargas ni likes; la madurez de los scripts, la reproducibilidad de resultados y la estabilidad de las dependencias no están verificadas.
- No hay soporte documentado de cuantización ni de despliegue con serveidores de alto rendimiento (vLLM, TGI), lo que limita la escalabilidad en producción.
- Los valores de `shift` (5.0, 3.0, 16.0) y el formato de entrada de VACE deben respetarse para obtener resultados coherentes con el entrenamiento; desviarse puede degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/yutongwang1012/VDOTpp
- Artículo arXiv: https://arxiv.org/abs/2610.03221
- Página del proyecto: https://yutongwang1012.github.io/VDOTpp
- Código en GitHub: https://github.com/hhhh1138/VDOT
- Benchmark UVCBench: https://huggingface.co/datasets/yutongwang1012/UVCBench
- Versión previa VDOT (CVPR 2026): https://huggingface.co/yutongwang1012/VDOT
- Backbones Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B , https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P , https://huggingface.co/Wan-AI/Wan2.1-VACE-14B
