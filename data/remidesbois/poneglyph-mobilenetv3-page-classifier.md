# Remidesbois/poneglyph-mobilenetv3-page-classifier

## Resumen

Poneglyph MobileNetV3-Large es un clasificador de imágenes ligero (16,8 MB en ONNX FP32) desarrollado por Remidesbois que etiqueta una página de volumen de manga en una de cuatro categorías: `cover` (cubiertas, sobrecubiertas y páginas de título de capítulo), `story_page` (páginas narrativas de lectura), `annexe` (SBS, fan art, notas del autor, extras, anuncios, páginas en blanco, créditos, avances) y `summary` (índice o tabla de contenidos). Su propósito es filtrar páginas no narrativas antes de ejecutar OCR o detección de viñetas y bocadillos en un pipeline de digitalización de manga.

El modelo se basa en MobileNetV3-Large preentrenado en ImageNet y se ha afinado sobre el dataset auditado `pagetype_v2`: 129 volúmenes y 26.849 páginas, de las cuales 100 son de One Piece (edición Glénat) y 29 de otras series (Berserk, Bleach, Naruto, entre otras). La partición se hizo por volumen, no por página, para evitar fuga de información entre entrenamiento y evaluación. Sustituye a una versión anterior basada en MobileNetV3-Small (6 MB) que solo se había entrenado con One Piece T01–T06 y que obtenía un macro-F1 de 0,7805 en el mismo conjunto de test.

Es relevante ahora porque demuestra que un clasificador de página de 16 MB, ejecutable en CPU o en navegador vía onnxruntime-web WASM (unos 19 ms por inferencia en un hilo bajo Node), puede eliminar el 92,6 % de las páginas anexas con una tasa de falsos borrados del 0,49 % a un umbral de 0,90, lo que reduce de forma significativa el coste de OCR en corpus de manga a gran escala. Forma parte de la familia de modelos Poneglyph junto con detectores de bocadillos, OCR y recuperación de páginas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (`mobilenetv3_large_100.ra_in1k`, timm), CNN convolucional |
| Parametros totales | no disponible (peso ONNX FP32 de 16,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | solo FP32 estático en el repositorio; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (clasificación visual independiente del idioma; el dataset incluye manga en francés, japonés traducido e inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX estático opset 17 (`page_type_classifier.onnx`), checkpoint PyTorch (`final.pt`), metadatos (`page_type_classifier.metadata.json`), métricas (`metrics.json`) |

Detalles adicionales de la entrada y la salida:

| Aspecto | Valor |
|---|---|
| Forma de entrada | `[1, 3, 224, 224]`, tensor `input` |
| Forma de salida | `[1, 4]` logits, tensor `logits` |
| Orden de clases | `['cover', 'story_page', 'annexe', 'summary']` |
| Preprocesado | redimensionar el lado corto a 256, recorte central 224x224, normalización ImageNet (media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]`) |
| Tamaño del repositorio | 0,0 GB notificado por Hugging Face (peso ONNX de 16,8 MB en la model card) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional MobileNetV3-Large, inicializada con pesos de `mobilenetv3_large_100.ra_in1k` de la librería timm, preentrenados en ImageNet. La cabeza de clasificación se sustituye por una capa de 4 salidas correspondientes a las cuatro clases de página. El modelo no emplea mecanismos de atención ni arquitecturas híbridas; es un clasificador de imagen estándar con entrada fija de 224x224 píxeles RGB y salida de logits por clase.

El ajuste fino se realizó durante 10 épocas con tamaño de lote 256, precisión BF16 y optimizador AdamW con tasas de aprendizaje diferenciadas (4e-4 para el backbone y 2e-3 para la cabeza), programación coseno y seed 42. La función de pérdida fue entropía cruzada ponderada por clase usando el recíproco del número efectivo elevado a -0,45, lo que compensa el fuerte desbalance entre `story_page` (2.455 páginas en test) y `summary` (15 páginas en test). La aumentación de datos fue geométrica y fotométrica ligera: rotación de ±2 grados, traslación, zoom, contraste y brillo.

El corpus de entrenamiento es `pagetype_v2`, con 129 volúmenes y 26.849 páginas en total, particionado por volumen en 106 volúmenes de entrenamiento (22.277 páginas), 8 de validación (1.587 páginas) y 15 de test (2.985 páginas). El conjunto de test incluye los tomos de One Piece Glénat T07, T12, T19, T27, T35, T44, T53, T61, T72, T81, T93 y T100, además de Berserk T20, Bleach T40 y Naruto T30. La selección del punto de parada se hizo por macro-F1 de validación, que alcanzó 0,9672 con una precisión del 98,42 % en la época 10. El código de entrenamiento está en `docker_scripts/train_pagetype_classifier/train_v3.py` del repositorio Poneglyph.

## Capacidades

- Clasificación de una página de manga en cuatro tipos: `cover`, `story_page`, `annexe` y `summary`.
- Detección de páginas anexas (SBS, fan art, notas del autor, extras, anuncios, páginas en blanco, créditos, avances) para su filtrado previo a OCR.
- Detección de páginas de índice o tabla de contenidos para una selección posterior.
- Identificación de cubiertas, sobrecubiertas, portadas de capítulo y portadas a doble página.
- Reconocimiento de páginas narrativas, incluidas las páginas de historia a color.
- Inferencia sobre CPU y en navegador mediante onnxruntime-web WASM, con paridad de logits menor que 1e-5 frente a PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales fuera de la clasificación de imagen fija.

## Casos de uso

- Filtrado previo de OCR en pipelines de digitalización de manga: el modelo etiqueta cada página como `annexe` y permite descartarla antes de invocar el OCR, lo que evita el coste de procesar páginas sin texto narrativo. Con el umbral 0,90 del modelo se eliminan 288 de 311 anexas en el conjunto de test, con solo 13 borrados erróneos sobre páginas no anexas (0,49 %).
- Selección automática de resúmenes e índices: mediante la probabilidad de la clase `summary` (umbral p ≥ 0,80 por volumen) se recuperan 14 de 14 páginas de índice en el test, sin falsos candidatos.
- Control de calidad en importadores de bibliotecas de manga: el importador de Poneglyph usa un umbral conservador de 0,99 para borrar páginas anexas sin riesgo de pérdida de páginas narrativas, ya que a 0,90 los errores residuales son portadas de capítulo de diseño inusual como las negras de Berserk T20.
- Detección de cubiertas para catálogos y metadatos: la clase `cover` identifica portadas de volumen y sobrecubiertas en bibliotecas digitalizadas, útil para generar miniaturas y metadatos de catálogo.
- Segmentación de puntos de lectura y navegación: al clasificar `story_page` frente a `annexe` y `cover` se puede construir una secuencia limpia de lectura para visores o aplicaciones de lectura, omitiendo avisos, SBS y publicidad.
- Ejecución en el navegador del usuario: al ser un ONNX FP32 de 16,8 MB con inferencia en WASM (19 ms por página en un hilo bajo Node), se puede integrar en una herramienta web de previsualización o curaduría de archivos de manga sin servidor.
- Clasificación por lotes en CPU dentro de un contenedor: al no requerir GPU, la inferencia se puede distribuir horizontalmente en workers de CPU para preprocesar volúmenes completos antes de tareas de detección y OCR.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (2.985 páginas, ONNX FP32):

| Clase | Soporte | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| `cover` | 204 | 84,08 % | 82,84 % | 0,835 |
| `story_page` | 2455 | 98,57 % | 98,49 % | 0,985 |
| `annexe` | 311 | 94,30 % | 95,82 % | 0,951 |
| `summary` | 15 | 100,00 % | 100,00 % | 1,000 |

Métricas globales:

| Metrica | Valor |
|---|---|
| Macro F1 | 0,9426 |
| Accuracy | 97,15 % |
| An&#8203;exas eliminadas automáticamente con p(annexe) > 0,90 | 288 / 311 (92,60 %) |
| Eliminaciones erróneas de páginas no anexas con ese umbral | 13 (0,49 %) |
| Resúmenes detectados con p ≥ 0,80 (mejor página por volumen) | 14 / 14, 0 candidatos falsos |

Matriz de confusión en el orden `cover`/`story_page`/`annexe`/`summary` (filas = verdad, columnas = predicción):

| Verdad \ Predicción | cover | story_page | annexe | summary |
|---|---:|---:|---:|---:|
| cover | 169 | 26 | 9 | 0 |
| story_page | 28 | 2418 | 9 | 0 |
| annexe | 4 | 9 | 298 | 0 |
| summary | 0 | 0 | 0 | 15 |

Comparación con la versión anterior (MobileNetV3-Small, v1) sobre el mismo conjunto de test:

| Modelo | Macro F1 | Eliminaciones erróneas de annexe a 0,90 | Anexas eliminadas |
|---|---:|---:|---:|
| MobileNetV3-Small v1 | 0,7805 | 67 | 238 / 311 |
| MobileNetV3-Large (este modelo) | 0,9426 | 13 | 288 / 311 |

La model card menciona además una búsqueda de arquitectura (MobileNetV4, controles V3-Small/V3-Large, cabeza de 5 clases) y una variante solo de One Piece (`pagetype_v4_op`) que no superó a este modelo; los números completos están en `poneglyph-datasets/pagetype_v3/COMPARISON.md`.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, un modelo ONNX FP32 de 16,8 MB con entrada 224x224 cabe holgadamente en cualquier GPU con más de 1 GB de VRAM, con margen sobrado para el lote.
- GPU recomendadas: ninguna obligatoria; sirve cualquier GPU consumer (por ejemplo RTX 3060, RTX 4070, RTX 4090) y cualquier GPU de servidor (A100, H100) si se desea batchear.
- Cabe en GPU consumer: sí, incluso en GPU integradas o en CPU. La model card indica que la inferencia en CPU con onnxruntime está verificada.
- Opciones de despliegue: onnxruntime CPU; onnxruntime-web WASM (verificado, ~19 ms por inferencia en un hilo bajo Node); también es posible desplegar el checkpoint PyTorch `final.pt` con timm. No se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: ~19 ms por inferencia en onnxruntime-web WASM en un hilo bajo Node; latencia en CPU con onnxruntime no publicada; WebGPU no medido en esta build.
- Paridad numérica: los logits con onnxruntime y PyTorch difieren menos de 1e-5 en una página de test.

## Comparativa con modelos similares

No se dispone de resultados publicados de modelos comparables directamente sobre el mismo conjunto de test, salvo la versión anterior del propio autor y los controles mencionados en la búsqueda de arquitectura.

| Modelo | Parametros | Contexto / entrada | Rendimiento en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph MobileNetV3-Large (este modelo) | No disponible (16,8 MB ONNX FP32) | Entrada fija 224x224 RGB; salida 4 clases | Macro F1 0,9426; accuracy 97,15 % | MIT | Hugging Face (`Remidesbois/poneglyph-mobilenetv3-page-classifier`) |
| Poneglyph MobileNetV3-Small (v1, reemplazado) | 6 MB ONNX | Entrada fija 224x224 RGB; salida 4 clases | Macro F1 0,7805; 67 borrados erróneos a 0,90 | no disponible en la información | Sustituido por este modelo |
| Variante `pagetype_v4_op` (solo One Piece) | No disponible | No disponible | No superó a este modelo según la model card | no disponible | no disponible |
| Controles de la búsqueda de arquitectura (MobileNetV4, V3-Small/Large, cabeza de 5 clases) | No disponible | No disponible | No disponibles en detalle | no disponible | Resultados en `poneglyph-datasets/pagetype_v3/COMPARISON.md` |

## Limitaciones y advertencias

- El conjunto de test cubre 12 tomos de One Piece Glénat y 3 tomos de otras series (2.455 páginas de historia, 311 anexas, 204 cubiertas o títulos y 15 resúmenes); las métricas por clase de `cover`, `summary` y de series distintas de One Piece tienen una incertidumbre amplia por el bajo soporte.
- Con el umbral de borrado automático de anexas de 0,90, los errores residuales son en su mayoría portadas de capítulo de diseño inusual (por ejemplo, las portadas negras de Berserk T20), una página de historia casi vacía y una sobrecubierta; el importador de Poneglyph usa 0,99 para ser conservador.
- La entrada es un recorte central fijo de 224x224 a partir de un redimensionado del lado corto a 256 píxeles, por lo que se pierde información en páginas muy altas o muy anchas (por ejemplo, portadas a doble página o spreads).
- Los límites entre `cover` y `annexe` dependen de la convención de etiquetado: las páginas de título de capítulo y las portadas a doble página se cuentan como `cover`.
- La licencia MIT está declarada en los metadatos originales del repositorio; si se reutiliza el modelo en un producto, conviene conservar el aviso de licencia del autor.
- No es un modelo generativo de texto: no admite tool calling, agentes ni razonamiento multi-paso, y sus salidas son únicamente logits de 4 clases por página.
- No hay datos publicados sobre sesgo demográfico ni de otro tipo, ni sobre estabilidad de la inferencia más allá de la página de paridad; no se ha publicado rendimiento en WebGPU.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face en la fecha de consulta y un tamaño de repositorio notificado de 0,0 GB, lo que puede indicar que los pesos ONNX no estén incluidos en el repositorio o que el tamaño no se haya calculado correctamente; conviene verificarlo antes de asumir disponibilidad directa del archivo `page_type_classifier.onnx`.
- No se indica el idioma de las páginas: el modelo clasifica visualmente y no depende del idioma del texto, pero no hay evaluación separada por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Remidesbois/poneglyph-mobilenetv3-page-classifier
- Poneglyph Readernet (detección de bocadillos, viñetas y orden de lectura): https://huggingface.co/Remidesbois/poneglyph-readernet
- Poneglyph TrOCR large FR (OCR de bocadillos): https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr
- Poneglyph f2llm-v2 160M retrieval (recuperación de páginas): https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval
- Código de entrenamiento: `docker_scripts/train_pagetype_classifier/train_v3.py` y `docker_scripts/train_pagetype_classifier/README.md` en el repositorio Poneglyph
- Comparativa de arquitecturas: `poneglyph-datasets/pagetype_v3/COMPARISON.md`
