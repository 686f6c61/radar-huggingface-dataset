# Sainath001/crosscrop_aaai27_weights

## Resumen

CrossCrop es un conjunto de 42 checkpoints de segmentación de instancias de estomas entrenados sobre micrografías de maíz, publicado por Sainath Reddy Gummi, Hankui K. Zhang, Chulwoo Pack, Shyam Solanki y Young Chang para la pista AI for Social Impact de AAAI-27. El repositorio no contiene un único modelo, sino siete componentes entrenados (seis sistemas end-to-end más un sistema diagnóstico) que cubren las principales familias de segmentación de instancias: detectores de dos etapas (Mask R-CNN, Cascade Mask R-CNN), un detector de una etapa (YOLO26x-Seg), un detection transformer (RF-DETR-Seg) y modelos fundacionales promptables (SAM 3, Grounding DINO + SAM 2.1 y GTbox + SAM 2.1).

El objetivo es la generalización de dominio en fenotipado vegetal: cada sistema se ajusta con una sola clase (`stomata`) sobre el split IS-Train (147 micrografías) y se aplica sin cambios a los demás conjuntos del benchmark CrossCrop, de modo que se comparan pipelines completos y no arquitecturas aisladas. El repositorio pesa 86,2 GB y cada carpeta incluye el código y la configuración de entrenamiento del checkpoint correspondiente.

Su relevancia radica en que la segmentación de estomas es una tarea de microscopía con dominios muy variables (cultivo, iluminación, preparación) y en que el trabajo separa explícitamente el error de detección del error de segmentación mediante el sistema diagnóstico GTbox+SAM 2.1, que usa las cajas de referencia como prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Siete componentes: Mask R-CNN, Cascade Mask R-CNN, YOLO26x-Seg, RF-DETR-Seg (backbone DINOv2), SAM 3, Grounding DINO + SAM 2.1 (Hiera-L) y GTbox + SAM 2.1 (diagnóstico) |
| Parametros totales | no disponible (depende del checkpoint; no se publican recuentos por componente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de visión; resoluciones de entrada de 640×640 px a 1024×1024 px según componente) |
| Tipos de cuantizacion | no disponible (checkpoints en precisión nativa del framework) |
| Idiomas soportados | no disponible (modelo de imagen; no procesa texto salvo el prompt `stomata`) |
| Licencia | `crosscrop-model-licences` (licencia por checkpoint; ver LICENSE del repositorio) |
| Formato de pesos | safetensors (checkpoints nativos de cada framework) |

## Arquitectura y entrenamiento

El repositorio agrupa 42 checkpoints procedentes de siete componentes. Mask R-CNN añade una rama de máscara a un detector de dos etapas; Cascade Mask R-CNN refina las cajas en tres etapas entrenadas con umbrales de solapamiento crecientes. YOLO26x-Seg es un detector de una etapa con cabeza de máscaras prototipo y sin non-maximum suppression, entrenado con los ajustes de Ultralytics. RF-DETR-Seg es un detection transformer con backbone DINOv2 y una cabeza de máscara ligera, evaluado como checkpoint XLarge con 6 capas de decoder y 300 queries. SAM 3 detecta y segmenta todas las instancias de un concepto textual y se ajusta end-to-end con el prompt `stomata`. Grounding DINO + SAM 2.1 encadena un Grounding DINO ajustado (prompt `stomata`) con un SAM 2.1 Hiera-L ajustado que convierte cada caja en máscara. GTbox + SAM 2.1 usa las cajas de referencia para promptear el mismo SAM 2.1 y aislar el error de segmentación.

Los datos provienen de 184 micrografías del híbrido de maíz DKC47-85RIB capturadas en 2024, divididas aleatoriamente en IS-Train (147 imágenes), IS-Valid (18, solo para elegir checkpoints y umbrales de confianza) e IS-Test-2024 (19). Cada sistema conserva el preprocesado de su framework: Mask R-CNN y CMRCNN redimensionan el lado corto a 640-800 y 640-864 px; YOLO26x-Seg aplica letterbox a 640×640 px; RF-DETR-Seg entrena a varias escalas y se evalúa a 1008 px; SAM 3 entrena a 480-992 px con padding a 1008 px; Grounding DINO redimensiona a unos 800 px; SAM 2.1 a 1024×1024 px. Además de la augmentación nativa de cada framework (volteos, mosaico, jitter HSV, rotación y shear, etc.), cada componente se entrenó una vez con una augmentación común compartida y otra sin augmentación alguna, con la misma semilla que su checkpoint nativo para aislar el efecto de la augmentación. También se entrenaron tres semillas por componente con ajustes nativos y tres ejecuciones de cambio único sobre una augmentación de color de Mask R-CNN, YOLO26x-Seg o SAM 2.1.

## Capacidades

- Segmentación de instancias de estomas en micrografías de hoja de maíz con una única clase (`stomata`).
- Detección y segmentación end-to-end (Mask R-CNN, CMRCNN, YOLO26x-Seg, RF-DETR-Seg, SAM 3) o en dos etapas con prompt textual (G-DINO+SAM 2.1).
- Segmentación promptable por caja mediante SAM 2.1 (sistema diagnóstico GTbox+SAM 2.1).
- Evaluación de generalización de dominio: los checkpoints se aplican sin reentrenamiento a conjuntos de otros dominios del benchmark CrossCrop.
- Selección de umbral de confianza por ejecución sobre IS-Valid.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidades multilingües: no aplica; el único texto de entrada es el prompt `stomata`.

## Casos de uso

- Fenotipado de estomas en producción agrícola: uso de SAM 3 o RF-DETR-Seg para contar y medir áreas de estomas en micrografías de hoja, con el checkpoint elegido según el dominio de cultivo y la resolución de captura.
- Pipeline de microscopía de alto rendimiento: YOLO26x-Seg a 640×640 px ofrece inferencia de una etapa sin NMS, adecuada para procesar lotes grandes de micrografías en un servidor con GPU.
- Análisis de densidad estomática para estudios de estrés hídrico: Mask R-CNN o CMRCNN a 640-864 px permiten obtener máscaras por instancia y agregar área y recuento por campo visual.
- Segmentación asistida por texto en herramientas de anotación: SAM 3 ajustado con el prompt `stomata` permite generar máscaras automáticas que un anotador revisa, reduciendo el coste de etiquetado.
- Diagnóstico de error en modelos de segmentación: GTbox+SAM 2.1, alimentado con las cajas de referencia, separa el error de segmentación del error de detección y sirve para decidir si conviene mejorar el detector o la cabeza de máscaras.
- Evaluación de robustez entre dominios: aplicar los checkpoints sin reentrenamiento a micrografías de otros cultivos o condiciones de iluminación para medir la caída de AP y de R² de área antes de desplegar.
- Investigación reproducible en fenotipado: cada carpeta incluye código y configuración de entrenamiento, lo que permite reproducir las ejecuciones de semillas, augmentación común y sin augmentación descritas en el suplemento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el AP ordena los sistemas en un cultivo nuevo pero no valida sus mediciones, y que dentro de un conjunto de test los sistemas con mayor AP suelen tener mayor R² de área, aunque muchos presentan R² negativos; las cifras concretas están en el artículo y el suplemento, no en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 86,2 GB, pero corresponde a 42 checkpoints; el tamaño de un checkpoint individual no se detalla.
- GPU recomendadas: no disponibles en la información proporcionada; la model card remite a la Sección S4 del suplemento para el hardware de entrenamiento.
- Cabe en GPU de consumo: no se puede confirmar sin el tamaño por checkpoint; los componentes basados en SAM 2.1 Hiera-L y RF-DETR-Seg XLarge son los candidatos más pesados.
- Opciones de despliegue: no se documentan en la información disponible; al tratarse de checkpoints nativos de cada framework, el despliegue dependerá de las librerías de Mask R-CNN/Detectron2, Ultralytics, RF-DETR, SAM 3, Grounding DINO y SAM 2.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrossCrop (este repo) | Suite de 7 componentes de segmentación de instancias de estomas | no disponible | 640×640 px a 1024×1024 px según componente | crosscrop-model-licences (por checkpoint) | Hugging Face, 10 descargas, 2 likes |
| Mask R-CNN (referencia) | Detector de dos etapas con rama de máscara | no disponible | lado corto 640-800 px en este entrenamiento | licencia del framework original | pública |
| SAM 2.1 (referencia) | Modelo fundacional promptable de segmentación | no disponible | 1024×1024 px en este entrenamiento | licencia del modelo original | pública |
| SAM 3 (referencia) | Modelo fundacional de segmentación por concepto textual | no disponible | 480-992 px con padding a 1008 px | licencia del modelo original | pública |

La comparación relevante no es de arquitecturas aisladas sino de pipelines completos ajustados sobre IS-Train y evaluados sin cambios en el resto del benchmark CrossCrop; los datos numéricos de esa comparación están en el artículo y el suplemento, no en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con una única clase (`stomata`) y sobre un solo cultivo (maíz, híbrido DKC47-85RIB); el rendimiento fuera de ese dominio debe validarse con los conjuntos del benchmark.
- El sistema GTbox+SAM 2.1 utiliza las etiquetas de referencia y es solo un diagnóstico: no debe compararse ni desplegarse como sistema real.
- La licencia es `crosscrop-model-licences` y varía por checkpoint; es obligatorio revisar el archivo LICENSE antes de cualquier uso comercial.
- El AP no valida las mediciones morfológicas: la model card advierte de que varios sistemas con AP alto presentan R² de área negativos.
- No se publican recuentos de parámetros, requisitos de VRAM ni latencias, lo que dificulta la planificación de despliegue.
- El repositorio ocupa 86,2 GB por incluir 42 checkpoints y código; la descarga completa no es necesaria si solo se usa un componente.
- No procesa texto ni otros idiomas más allá del prompt `stomata`; no es un modelo de propósito general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sainath001/crosscrop_aaai27_weights
- Dataset CrossCrop: https://huggingface.co/datasets/Sainath001/CrossCrop
- DOI del modelo: https://doi.org/10.57967/hf/12407
- DOI del dataset: https://doi.org/10.57967/hf/12410
- Código y suplemento: https://github.com/gummi001/CrossCrop
- arXiv: 2606.03748 (referenciado en los tags del repositorio)
