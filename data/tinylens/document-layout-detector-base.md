# tinylens/document-layout-detector-base

## Resumen

tinylens/document-layout-detector-base es un modelo de detección de objetos especializado en análisis de maquetación de documentos (document layout analysis). Lo desarrolla tinylens y su función es localizar, sobre la imagen de una página, una caja delimitadora por cada región estructural: texto, título, tabla, imagen, fórmula, encabezado, pie de página, lista, pie de figura, nota al pie y cabecera de sección. Se trata de las 11 clases del conjunto DocLayNet.

Técnicamente es un D-FINE medium (arquitectura de detección basada en transformers, con decodificación de consultas y sin NMS en el pipeline original), con 19.535.567 parámetros totales. Deriva del checkpoint ustc-community/dfine-medium-coco y se ha afinado exclusivamente sobre DocLayNet. Se distribuye en safetensors para transformers y en ONNX, con una variante int8 de solo 26 MB, lo que permite ejecutarlo en CPU sin GPU.

Su relevancia práctica está en el rendimiento por tamaño: alcanza 78,38 de mean AP en el test oficial de DocLayNet con 19,5M de parámetros, por delante de modelos de 41M y 42,8M como Aryn deformable-detr-DocLayNet (74,52) o docling-layout-heron (69,01). Con licencia Apache-2.0 y sin código remoto, es una pieza adecuada para pipelines de document AI que necesiten segmentar páginas de PDF antes de aplicar OCR o extracción de tablas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con decodificación de consultas, sin NMS) |
| Parámetros totales | 19.535.567 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 960x960) |
| Tipos de cuantización | fp32 (ONNX, 84 MB) e int8 (ONNX, 26 MB); safetensors en precisión nativa |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos que reformula la regresión de cajas como un problema de transformación de distribuciones (fine-grained distribution refinement), con un decodificador de consultas que predice directamente conjuntos de cajas y puntuaciones, sin necesidad de supresión de no-máximos en el pipeline original. El modelo parte de los pesos de ustc-community/dfine-medium-coco (preentrenado en COCO) y se afina sobre DocLayNet, lo que explica su tamaño contenido de 19,5M de parámetros.

El entrenamiento se realizó únicamente sobre el conjunto DocLayNet (versión v1.2, del proyecto docling), con las 11 clases de maquetación. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de detección. La entrada se redimensiona a 960x960 sin preservar la relación de aspecto, y la salida son 300 consultas con `scores` (1, 300, 11) y `boxes` (1, 300, 4) en coordenadas normalizadas de centro, ancho y alto.

## Capacidades

- Detección de maquetación en imágenes de páginas de documento con 11 clases: caption, footnote, formula, list_item, page_footer, page_header, picture, section_header, table, text y title.
- Salida de cajas delimitadoras con puntuación de confianza por clase, en formato COCO-style.
- Ejecución en CPU mediante ONNX Runtime con el modelo int8 de 26 MB.
- Integración nativa con transformers mediante `DFineForObjectDetection`, sin código remoto.
- Procesamiento de páginas completas a 960x960, con coordenadas reescalables al tamaño original.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Segmentación previa a OCR: detectar las regiones de texto, título y tabla de una página escaneada para enviar cada crop al motor OCR correspondiente y reconstruir el orden de lectura.
- Extracción de tablas en facturas y estados financieros: localizar las cajas de clase table y pasarlas a un detector de estructura como tinylens/table-structure-detector-small para leer filas, columnas y cabeceras.
- Digitalización de artículos científicos: separar fórmulas, pies de figura y secciones para indexar contenido académico con metadatos estructurales.
- Procesamiento de contratos y documentos legales: identificar encabezados, cláusulas y notas al pie para alimentar sistemas de revisión documental.
- Enriquecimiento de pipelines de PDF en servidores sin GPU: el modelo int8 corre en CPU a unas 230 ms por página, adecuado para lotes moderados.
- Análisis de patentes y licitaciones públicas: detectar la estructura de documentos heterogéneos y clasificar regiones antes de la extracción de entidades.
- Preprocesado para RAG documental: generar un mapa de regiones que permita trocear el documento por bloques semánticos en lugar de por longitud fija.

## Benchmarks y rendimiento

Evaluación COCO-style AP (IoU 0.50:0.95, hasta 100 detecciones por página) sobre las 4.999 páginas del test oficial de DocLayNet, con umbral de score bajo (0,001). Tiempos de CPU orientativos con el modelo int8 ONNX (los modelos comparados, en PyTorch).

| Modelo | Parámetros | Licencia | Mean AP | AP50 | ms/página CPU |
|---|---|---|---|---|---|
| tinylens/document-layout-detector-small | 10,2M | Apache-2.0 | 76,54 | 90,18 | 122 |
| **tinylens/document-layout-detector-base** | 19,5M | Apache-2.0 | **78,38** | **91,32** | 230 |
| Aryn deformable-detr-DocLayNet | 41,0M | Apache-2.0 | 74,52 | 90,85 | 1766 |
| docling-layout-heron | 42,8M | Apache-2.0 | 69,01 | 86,35 | 336 |
| docling-layout-egret-medium | 19,5M | Apache-2.0 | 66,79 | 85,06 | 163 |
| docling-layout-egret-large | 31,1M | Apache-2.0 | 66,19 | 85,50 | 249 |
| docling-layout-egret-xlarge | 62,5M | Apache-2.0 | 65,93 | 85,27 | 425 |
| avbiswas dfine-nano-doclaynet | 3,7M | Apache-2.0 | 66,18 | 84,20 | 104 |
| PP-DocLayoutV3 | 33,2M | Apache-2.0 | 36,47 | 57,78 | 549 |

El modelo queda por detrás del mejor comparado en 2 de las 11 clases: formula (69,19 frente a 69,38 de docling-layout-egret-large) y section_header (70,78 frente a 71,38 de Aryn).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo int8 ONNX ocupa 26 MB y el fp32 84 MB, por lo que cabe en cualquier entorno con unos pocos cientos de MB de RAM.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria (RTX 4090, A100, H100) para inferencia por lotes; no es necesario hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, e incluso en CPU.
- Despliegue: ONNX Runtime (recomendado para CPU), transformers con `DFineForObjectDetection`, y exportación a otros runtimes ONNX compatibles. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia: aproximadamente 230 ms por página en CPU con int8 según la model card; el fp32 y la GPU reducen el tiempo, aunque no se publican cifras concretas de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Mean AP DocLayNet | Licencia | Disponibilidad |
|---|---|---|---|---|
| tinylens/document-layout-detector-base | 19,5M | 78,38 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| Aryn deformable-detr-DocLayNet | 41,0M | 74,52 | Apache-2.0 | Hugging Face |
| docling-layout-heron | 42,8M | 69,01 | Apache-2.0 | Hugging Face |
| docling-layout-egret-medium | 19,5M | 66,79 | Apache-2.0 | Hugging Face |

Frente a Aryn y docling, el modelo de tinylens ofrece mayor precisión con la mitad o menos de parámetros, a costa de un tiempo de CPU superior al de egret-medium (230 frente a 163 ms) pero muy inferior al de Aryn (1766 ms).

## Limitaciones y advertencias

- Solo detecta las 11 clases de DocLayNet; no cubre estructuras fuera de ese conjunto (por ejemplo, sellos, firmas o anotaciones manuscritas).
- El redimensionado a 960x960 sin preservar la relación de aspecto puede distorsionar páginas con formatos muy alargados.
- Puede generar cajas solapadas de la misma clase; la model card recomienda quedarse con la de mayor score cuando el IoU supera 0,5.
- No hay datos publicados sobre sesgos por tipo de documento ni sobre robustez ante escaneos de baja calidad.
- Riesgo de falsos positivos y negativos en páginas con maquetación atípica; conviene validar el umbral de score (0,4 en los ejemplos) según el dominio.
- Licencia Apache-2.0, que permite uso comercial, pero el dataset DocLayNet tiene su propia licencia (CDLA-Permissive-1.0) que conviene revisar si se redistribuyen datos derivados.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/document-layout-detector-base
- Modelo hermano pequeño: https://huggingface.co/tinylens/document-layout-detector-small
- Demo en el navegador: https://huggingface.co/spaces/tinylens/document-layout-detector
- Detector de tablas: https://huggingface.co/tinylens/table-detector-small
- Detector de estructura de tablas: https://huggingface.co/tinylens/table-structure-detector-small
- Modelo base: https://huggingface.co/ustc-community/dfine-medium-coco
- Comparado Aryn: https://huggingface.co/Aryn/deformable-detr-DocLayNet
- Comparado docling-layout-heron: https://huggingface.co/docling-project/docling-layout-heron
- Comparado docling-layout-egret-medium: https://huggingface.co/docling-project/docling-layout-egret-medium
- Comparado docling-layout-egret-large: https://huggingface.co/docling-project/docling-layout-egret-large
- Comparado docling-layout-egret-xlarge: https://huggingface.co/docling-project/docling-layout-egret-xlarge
- Comparado avbiswas dfine-nano-doclaynet: https://huggingface.co/avbiswas/dfine-nano-doclaynet
- Comparado PP-DocLayoutV3: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
