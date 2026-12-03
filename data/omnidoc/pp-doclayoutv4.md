# omnidoc/PP-DocLayoutV4

## Resumen

PP-DocLayoutV4 es un modelo de análisis de maquetación de documentos (document layout analysis) desarrollado por el equipo de PaddlePaddle y redistribuido en este repositorio por OmniDoc. Su función es detectar y clasificar las regiones de una página (texto, títulos, tablas, figuras, fórmulas, etc.) en 25 clases distintas, devolver una caja de cuatro puntos por región y establecer el orden de lectura de la página. No es un modelo generativo de lenguaje, sino un detector de objetos especializado en documentos.

El repositorio publica el grafo de inferencia oficial exportado a ONNX (opset 17, FP32) junto con el modelo de inferencia nativo de PaddlePaddle 3. El objetivo es facilitar el despliegue del modelo en entornos heterogéneos (CPUs Intel y AMD, GPUs NVIDIA, AMD e Intel, NPUs Intel) mediante ONNX Runtime, OpenVINO o PaddlePaddle, sin depender de un único stack. El tamaño del repositorio es de 0,3 GB, con un grafo ONNX de aproximadamente 153 MB y pesos Paddle de unos 133 MB.

Es relevante para pipelines de digitalización y extracción documental (OCR, RAG sobre PDFs, análisis de facturas o artículos científicos) porque combina detección de regiones y orden de lectura en una sola pasada, y porque el export a ONNX permite ejecutarlo en infraestructura sin GPUs dedicadas. La información sobre arquitectura interna, número de parámetros y datos de entrenamiento no se detalla en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos para layout de documentos; grafo ONNX opset 17, FP32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por página, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repo publica FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo opera sobre geometría y apariencia visual; no depende del idioma del texto) |
| Licencia | pp-doclayoutv4 (license: other); el código del repositorio GitHub es Apache-2.0 |
| Formato de pesos | ONNX (PP-DocLayoutV4.onnx) y PaddlePaddle 3 (inference.json + inference.pdiparams + inference.yml) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de backbone, cabezas de detección, mecanismo de orden de lectura). Se sabe que es un detector de objetos con pipeline_tag `object-detection`, que produce 25 clases de layout, una caja de cuatro puntos por región y el orden de lectura de la página. El grafo ONNX es el grafo de inferencia oficial exportado con paddle2onnx, con operadores añadidos que, según el autor, no alteran ninguna salida (verificado bit a bit con ONNX Runtime CPU, OpenVINO CPU y ONNX Runtime CUDA).

No se especifican en la información disponible el número de tokens ni la composición del dataset de entrenamiento, ni si hubo etapas de RLHF o ajuste fino. Tampoco se detalla ninguna innovación técnica más allá de la exportación a ONNX y la verificación de equivalencia numérica entre runtimes. Los resultados reportados indican que, sobre 470 páginas públicas, ONNX Runtime en CPU Intel y GPU NVIDIA y OpenVINO en CPU devuelven exactamente las mismas 9.845 regiones que la inferencia oficial de Paddle (ninguna perdida, añadida ni reclasificada, y orden de lectura sin cambios).

## Capacidades

- Detección de regiones de layout en páginas de documentos con 25 clases distintas (la model card no enumera las clases).
- Salida de caja de cuatro puntos por región, además de la caja rectangular y la puntuación de confianza.
- Cálculo del orden de lectura de la página, devuelto en el JSON de cada página.
- Ejecución multiplataforma: ONNX Runtime (CPU Intel/AMD, GPU NVIDIA/AMD/Intel, NPU Intel), OpenVINO (CPU) y PaddlePaddle 3 (CPU y GPU NVIDIA).
- Implementaciones disponibles en Python (ONNX Runtime, OpenVINO, PaddlePaddle) y Rust (ONNX Runtime).
- Procesamiento por lotes de imágenes y PDFs (`run.sh page.png scans/ paper.pdf -o out --vis`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de visión especializado.

## Casos de uso

- Digitalización de PDFs escaneados: el modelo segmenta cada página en regiones (texto, tablas, figuras) y entrega el orden de lectura, lo que permite alimentar un OCR posterior con el orden correcto de bloques y reconstruir el texto de forma coherente.
- Construcción de pipelines RAG sobre documentación técnica: al separar tablas, figuras y texto y preservar el orden de lectura, se pueden generar chunks semánticamente correctos antes de la indexación vectorial.
- Procesamiento de artículos científicos: la detección de figuras, tablas, fórmulas y secciones facilita la extracción estructurada de metadatos y contenido para repositorios académicos.
- Análisis de facturas y formularios: la clasificación por regiones permite localizar campos y tablas en documentos administrativos antes de aplicar reglas de extracción o modelos de OCR especializados.
- Despliegue en infraestructura sin GPU: al ejecutarse con ONNX Runtime u OpenVINO en CPUs Intel y AMD, encaja en servidores de digitalización masiva donde no hay aceleradores dedicados.
- Integración en aplicaciones de escritorio o servicios en Rust: la implementación en Rust sobre ONNX Runtime permite incorporar el análisis de layout en herramientas nativas con baja latencia y sin dependencias de Python.
- Preprocesado para modelos multimodales: el orden de lectura y las cajas de región sirven para recortar y ordenar las entradas visuales antes de pasarlas a un modelo de visión-lenguaje.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de equivalencia funcional y de precisión sobre el dataset de demostración de PaddleX:

| Metrica | Resultado |
|---|---|
| Equivalencia con Paddle oficial (470 páginas públicas) | 9.845 regiones idénticas; ninguna perdida, añadida ni reclasificada; orden de lectura sin cambios |
| mAP en dataset de layout de PaddleX (110 páginas anotadas) | 36,18 a IoU 0,50:0,95 |
| Runtimes verificados | ONNX Runtime CPU (Intel), ONNX Runtime CUDA (NVIDIA), OpenVINO CPU |

No se han publicado resultados comparativos con otros modelos de layout (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de modelo. Los datos de velocidad y latencia se remiten al repositorio de GitHub, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el grafo ONNX FP32 ocupa unos 153 MB, por lo que la huella en memoria es moderada y probablemente inferior a 1 GB en FP32.
- GPU recomendadas: NVIDIA (vía ONNX Runtime CUDA o PaddlePaddle GPU), AMD e Intel (vía ONNX Runtime); NPUs Intel soportadas según la model card.
- CPU: Intel y AMD con ONNX Runtime u OpenVINO; es la vía de despliegue documentada por defecto (`bash run.sh ... --vis`).
- Cabe en GPU de consumo: sí, por el tamaño del grafo (153 MB en FP32), aunque no se publican cifras de latencia ni de throughput.
- Opciones de despliegue: ONNX Runtime (Python y Rust), OpenVINO, PaddlePaddle 3 (CPU y GPU NVIDIA).
- Latencia y throughput: no disponibles en la información proporcionada; se remiten al repositorio de GitHub.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de layout en la información proporcionada para establecer una comparativa rigurosa de parámetros, contexto o rendimiento. La model card solo referencia el modelo oficial de PaddlePaddle como base y el dataset de demostración de PaddleX como referencia de evaluación.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV4 (este) | no disponible | no aplica | mAP 36,18 (IoU 0,50:0,95) en demo PaddleX | pp-doclayoutv4 | ONNX y Paddle en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; su uso está limitado al análisis de layout.
- La licencia es `other` bajo el nombre `pp-doclayoutv4`, con enlace a un NOTICE en el repositorio de GitHub; es necesario revisar los términos del equipo de PaddlePaddle antes de un uso comercial. El código del repositorio es Apache-2.0, pero la licencia del modelo es distinta.
- El modelo se distribuye como grafo de inferencia; no se documentan datos de entrenamiento, sesgos ni composición del dataset, por lo que no es posible evaluar sesgos de dominio (idiomas, tipos de documento, formatos poco frecuentes).
- El rendimiento reportado (mAP 36,18) corresponde a un dataset de demostración concreto; no hay garantías de generalización a otros dominios documentales.
- Riesgo de errores en documentos con layouts atípicos, tablas complejas o páginas con múltiples columnas; el orden de lectura puede requerir validación en producción.
- Solo se verifican tres runtimes (ONNX Runtime CPU, ONNX Runtime CUDA y OpenVINO CPU); otras combinaciones de hardware no están validadas en la model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca adopción y validación comunitaria.
- Los resultados de búsqueda web encontrados corresponden a una empresa sanitaria francesa homónima (Omnidoc), no al autor del modelo; no deben tomarse como información del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/omnidoc/PP-DocLayoutV4
- Repositorio GitHub: https://github.com/omnidocai/PP-DocLayoutV4
- Sitio del autor: https://omnidoc.top
- Licencia del modelo (NOTICE): https://github.com/omnidocai/PP-DocLayoutV4/blob/main/NOTICE
