# perennialtech/koharu-layout-highres-onnx

## Resumen

`perennialtech/koharu-layout-highres-onnx` es un conjunto de exportaciones en formato ONNX del modelo `mayocream/koharu-layout-highres`, un detector y segmentador de layout para paginas de manga basado en RF-DETR Seg 2XL con resolucion de entrada de 1920x1920. Lo publica el usuario `perennialtech` como artefacto derivado, no como modelo original, y su proposito es facilitar la inferencia en ONNX Runtime y TensorRT-RTX sin depender de PyTorch.

El modelo resuelve un problema concreto del procesado de manga: localizar y segmentar elementos de pagina como texto, onomatopeyas, bocadillos, paneles y fondo. Se trata de una tarea de vision por computador (deteccion con cajas y segmentacion con mascaras), no de un modelo de lenguaje, por lo que no genera texto ni razona. Su relevancia actual radica en que permite desplegar un pipeline de analisis de layout en produccion sobre GPUs NVIDIA con TensorRT-RTX, con grafos separados para backbone, cabeza de segmentacion y variantes en FP16.

El repositorio ocupa aproximadamente 0,5 GB e incluye varios grafos ONNX especializados: red principal para ONNX Runtime, red principal para TensorRT-RTX con operador `Attention` de opset 23, una variante fuertemente tipada con backbone DINOv2 en FP16, y tres cabezas de segmentacion (FP32, FP16 y una version tileada 2x2 en FP16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg 2XL (backbone DINOv2, decoder y cabezas de deteccion/segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 1920x1920) |
| Tipos de cuantizacion | FP32 y FP16 (grafos mixtos: `MultiHeadAttention` o `Attention` en FP16, resto FP32; variantes de backbone y cabeza en FP16) |
| Idiomas soportados | no disponible (modelo de vision, sin interfaz de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (varios grafos: red principal, red TensorRT, cabezas de segmentacion) |

## Arquitectura y entrenamiento

El modelo subyacente es RF-DETR Seg 2XL, una variante de DETR (DEtection TRansformer) orientada a deteccion y segmentacion de instancias, con backbone DINOv2 y resolucion de trabajo de 1920x1920. La red principal produce simultaneamente logits de clase (`pred_logits` de forma `[1, 300, 5]`), cajas (`pred_boxes` de forma `[1, 300, 4]`), caracteristicas espaciales (`spatial_features` de forma `[1, 256, 160, 160]`) y caracteristicas de consulta (`query_features` de forma `[1, 300, 256]`). La cabeza de segmentacion consume las caracteristicas espaciales y de consulta y devuelve mascaras (`mask_logits` de forma `[1, K, 480, 480]`, o `[1, K, 252, 252]` en la variante tileada).

Las cinco clases de deteccion son `text`, `onomatopoeia`, `bubble`, `panel` y `background`, lo que confirma que el modelo esta especializado en analisis de layout de manga. La entrada esperada es `pixel_values` de forma `[1, 3, 1920, 1920]` en `float32`, RGB en rango `[0, 1]`, con redimensionado bilineal sin antialiasing y normalizacion con media y desviacion tipica de ImageNet.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO (no aplicables en un modelo de vision). Tampoco se detalla la innovacion tecnica mas alla de la propia arquitectura RF-DETR y de las optimizaciones de exportacion a ONNX/TensorRT documentadas en la model card.

## Capacidades

- Deteccion de objetos con cajas delimitadoras en paginas de manga, con hasta 300 consultas por imagen.
- Segmentacion de instancias mediante mascaras a resolucion 480x480 (o 252x252 en la variante tileada).
- Clasificacion en cinco categorias: texto, onomatopeya, bocadillo, panel y fondo.
- Procesamiento de imagenes de alta resolucion (1920x1920), adecuado para paginas de manga escaneadas.
- Ejecucion en ONNX Runtime y en TensorRT-RTX, con grafos optimizados para cada runtime.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de pensamiento ni de capacidades de audio.

## Casos de uso

- Digitalizacion y catalogacion de manga: el modelo detecta y segmenta paneles, bocadillos y texto en paginas escaneadas a 1920x1920, lo que permite indexar contenido y separar regiones para su posterior OCR o traduccion.
- Pipeline de traduccion automatica de manga: al aislar las regiones de texto y onomatopeya, se pueden enviar solo esas zonas a un motor de OCR y traduccion, reduciendo el coste computacional frente a procesar la pagina completa.
- Reconstruccion de layout para lectores digitales: las mascaras de paneles permiten reordenar la lectura o adaptar la pagina a formatos moviles y a modos de lectura guiada.
- Deteccion de bocadillos para limpieza de texto (inpainting): las mascaras de `bubble` y `text` sirven de entrada a modelos de inpainting que eliminan el texto original antes de reinsertar la traduccion.
- Analisis de estilo y estructura editorial: la clasificacion de paneles y onomatopeyas permite estudiar la composicion de paginas en corpus de manga a gran escala.
- Despliegue en produccion con TensorRT-RTX: los grafos especificos para TensorRT-RTX con backbone DINOv2 en FP16 permiten servir el modelo en GPUs NVIDIA con menor latencia que la version PyTorch, integrándose en servicios de procesamiento por lotes.
- Procesamiento tileado de paginas muy grandes: la cabeza `tile84` en FP16 procesa recortes de 84x84 y produce mascaras de 252x252, util para paginas de resolucion superior a la entrada estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,5 GB, pero la memoria en ejecucion depende del grafo cargado (red principal a 1920x1920 con backbone DINOv2) y del runtime; se recomienda al menos 8-16 GB de VRAM para las variantes FP32 y menos para las FP16, aunque no hay cifras confirmadas.
- GPU recomendadas: no disponible. Los grafos TensorRT-RTX estan pensados para GPUs NVIDIA compatibles con TensorRT-RTX; las variantes ONNX Runtime pueden ejecutarse en CPU o GPU segun el proveedor de ejecucion configurado.
- Compatibilidad con GPU de consumo: no confirmada. Las variantes FP16 y tileadas reducen requisitos, pero no se especifica que modelos de consumo (RTX 4090, etc.) esten soportados.
- Opciones de despliegue: ONNX Runtime (grafo principal con `com.microsoft.MultiHeadAttention` en FP16) y TensorRT-RTX (grafo con operador `Attention` de opset 23). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Clases | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| perennialtech/koharu-layout-highres-onnx | RF-DETR Seg 2XL (ONNX) | 1920x1920 | 5 (text, onomatopoeia, bubble, panel, background) | Apache 2.0 | ONNX | Hugging Face |
| mayocream/koharu-layout-highres | RF-DETR Seg 2XL (original) | 1920x1920 | 5 | Apache 2.0 | no disponible | Hugging Face |
| roboflow/rf-detr | RF-DETR (framework) | no disponible | generico | Apache 2.0 | no disponible | GitHub |

La comparativa se limita al modelo original y al framework RF-DETR, ya que no se dispone de informacion sobre otros modelos de layout de manga en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de vision especializado en manga; no debe usarse para generacion de texto ni tareas de lenguaje.
- La informacion sobre sesgos, alucinacion y comportamiento fuera de dominio no esta disponible; al ser un detector, el riesgo principal es la deteccion erronea o la omision de regiones en paginas atipicas.
- La resolucion de entrada esta fijada en 1920x1920 con normalizacion ImageNet y redimensionado bilineal sin antialiasing; desviarse de ese preprocesado puede degradar los resultados.
- La cabeza de segmentacion devuelve mascaras a 480x480 (o 252x252 en la variante tileada), por lo que la precision de las mascaras esta limitada por esa resolucion.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las atribuciones indicadas en `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-26; se trata de un artefacto reciente sin validacion comunitaria conocida.
- No se especifican los requisitos de hardware ni el rendimiento medido, por lo que cualquier estimacion de latencia o VRAM debe validarse en el entorno de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/perennialtech/koharu-layout-highres-onnx
- Modelo base: https://huggingface.co/mayocream/koharu-layout-highres
- Framework RF-DETR: https://github.com/roboflow/rf-detr
