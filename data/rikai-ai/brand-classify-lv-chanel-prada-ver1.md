# rikai-ai/brand-classify-lv-chanel-prada-ver1

## Resumen

`rikai-ai/brand-classify-lv-chanel-prada-ver1` es un clasificador de imágenes basado en EfficientNet-B0, desarrollado por el usuario rikai-ai, que distingue entre tres marcas de bolsos de lujo: Chanel (clase 0), Louis Vuitton (clase 1) y Prada (clase 2). El modelo se publica como un checkpoint PyTorch (`.pth`) que incluye el `model_state_dict`, el mapeo `class_to_idx` y la configuración de preprocesado, y está pensado para funcionar junto a un detector YOLO del mismo autor (`rikai-ai/model-detec-brand-lv-chanel-prada`) que recorta el bolso antes de la clasificación.

El modelo no es un modelo de lenguaje ni un modelo generativo: es una red convolucional de clasificación de imágenes de 224×224 píxeles, con letterbox y normalización ImageNet como preprocesado. El autor reporta un macro F1 de 0,913 sobre el conjunto de validación en la época 6, sin métricas de test independientes.

Su relevancia es limitada fuera del caso de uso concreto (clasificación de marcas de bolsos en un pipeline de visión por computador); el repositorio no tiene descargas ni likes, no declara licencia ni idiomas, y el tamaño reportado del repo es de 0,0 GB, lo que sugiere que los pesos pueden no estar realmente alojados o que el dato está sin actualizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (red convolucional de clasificación de imágenes) |
| Parametros totales | no disponible (EfficientNet-B0 estándar ronda los 5,3 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card está en vietnamita; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pth` (`model-classify-lv-chanel-prada_best.pth`), con `model_state_dict`, `class_to_idx` y configuración de preprocesado |
| Tamano de entrada | 224×224, letterbox, color de pad (124, 116, 104), normalización ImageNet |
| Clases | 0 = chanel, 1 = lv, 2 = prada |
| Tamano del repo | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es EfficientNet-B0, una red convolucional con escalado compuesto de profundidad, anchura y resolución, ampliamente usada como backbone de clasificación por su relación precisión/coste computacional. El checkpoint incluye el estado del modelo, el diccionario `class_to_idx` y la configuración de preprocesado, lo que facilita la inferencia reproducible.

Los datos de entrenamiento se dividieron por imagen (no por bolso ni por sesión), y el autor indica que no hay informe de test separado. El resultado reportado es un macro F1 de 0,913 sobre validación en la época 6. No se especifica el número de imágenes, la composición del dataset, si hubo aumento de datos, ni la fecha de entrenamiento. Tampoco se documenta ningún tipo de ajuste fino posterior, destilación ni técnica de regularización concreta.

## Capacidades

- Clasificación de imágenes de bolsos en tres clases: Chanel, Louis Vuitton y Prada.
- Entrada esperada: imagen del bolso ya recortada (el autor la denomina P00), con letterbox a 224×224, pad de color (124, 116, 104) y normalización ImageNet.
- Integración prevista con un detector YOLO del mismo autor (`rikai-ai/model-detec-brand-lv-chanel-prada`) que localiza y recorta el bolso antes de clasificarlo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general: solo clasificación de las tres marcas indicadas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Catalogación automática de inventario en comercio de segunda mano: el clasificador asigna la marca a cada bolso recortado por el detector YOLO, reduciendo el trabajo manual de etiquetado en lotes grandes.
- Moderación de marketplaces: filtrar anuncios que declaran una marca (por ejemplo, Chanel) y comprobar si la imagen del bolso es coherente con la marca declarada, marcando posibles discrepancias para revisión humana.
- Pipeline de visión en aplicaciones móviles de identificación de productos: tras la detección del bolso, el clasificador devuelve la marca en milisegundos en GPU de consumo, lo que permite una experiencia interactiva en el dispositivo o en un servicio ligero.
- Automatización de auditorías de stock en almacén: combinado con el detector, se procesan fotos de estanterías o cintas transportadoras para contar y clasificar bolsos por marca.
- Generación de metadatos para motores de búsqueda visual: etiquetar imágenes de un catálogo con la marca como atributo estructurado, habilitando filtros por marca en la búsqueda.
- Control de calidad en líneas de producción o logística: verificar que el bolso fotografiado coincide con la marca esperada según la orden de trabajo, usando el macro F1 de validación (0,913) como referencia orientativa de fiabilidad.
- Conjunto de datos de entrenamiento para modelos mayores: usar las predicciones del clasificador como etiquetas preliminares (con revisión humana) para ampliar datasets de marcas de lujo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro F1 | 0,913 | Validación (época 6) |
| Métricas de test | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (exactitud, precisión/recall por clase, matriz de confusión) en la información disponible. Tampoco hay comparación con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; EfficientNet-B0 en FP32 ocupa del orden de decenas de MB de pesos (el dato exacto de parámetros no está confirmado en la model card), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, y también en CPU.
- Opciones de despliegue: inferencia directa con PyTorch cargando el `.pth`; exportación a TorchScript u ONNX no documentada en la model card; no hay paquete publicado para esta versión según el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto/entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rikai-ai/brand-classify-lv-chanel-prada-ver1 | EfficientNet-B0 | 3 (chanel, lv, prada) | Imagen 224×224 | Macro F1 0,913 en validación | no disponible | Hugging Face, repo de 0,0 GB |
| EfficientNet-B0 genérico (ImageNet) | EfficientNet-B0 | 1000 clases ImageNet | Imagen 224×224 | Precisión top-1 ~77 % en ImageNet (referencia estándar, no de este repo) | según distribución original | Ampliamente disponible |
| rikai-ai/model-detec-brand-lv-chanel-prada | YOLO (detección) | Detección de bolsos de las tres marcas | Imagen completa | no disponible | no disponible | Hugging Face, mismo autor |

No se dispone de otros clasificadores de marcas de lujo comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo distingue tres marcas; cualquier otro bolso se asignará forzosamente a una de las tres clases.
- No hay métricas de test independientes: el macro F1 de 0,913 procede de validación y puede estar optimista, especialmente si la división por imagen permite fugas entre fotos del mismo bolso.
- La división de datos es por imagen, no por artículo: fotos del mismo bolso en train y validación podrían inflar las métricas.
- El preprocesado es estricto (letterbox 224×224, pad (124, 116, 104), normalización ImageNet); usar otra configuración degradará las predicciones.
- Depende de un recorte previo del bolso (P00) generado por el detector YOLO del mismo autor; errores de detección o recortes parciales afectan a la clasificación.
- No se declara licencia: no se puede asumir uso comercial sin consultar al autor.
- El tamaño del repo es de 0,0 GB y no hay descargas ni likes; conviene verificar que los pesos están realmente disponibles antes de integrarlo.
- Riesgo de sesgo hacia las marcas y condiciones de imagen presentes en el dataset de entrenamiento (no documentado): iluminación, ángulos, fondos o modelos concretos pueden degradar la precisión.
- No hay fecha de entrenamiento ni número de imágenes documentados, lo que dificulta evaluar la vigencia y la cobertura del modelo.
- El autor indica que no existe paquete para esta versión, por lo que la integración requiere cargar el checkpoint manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/rikai-ai/brand-classify-lv-chanel-prada-ver1
- Detector YOLO asociado: https://huggingface.co/rikai-ai/model-detec-brand-lv-chanel-prada
