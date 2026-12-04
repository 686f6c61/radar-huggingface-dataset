# Saniya41/labelassist-shelf-fasterrcnn

## Resumen

LabelAssist shelf Faster R-CNN es un detector de objetos de una sola clase (`product`) especializado en imágenes de estanterías de comercio minorista. Lo desarrolla Saniya41 como componente opcional del proyecto LabelAssist, una herramienta de anotación de imágenes asistida por IA cuyo código fuente es público. El modelo actúa como pre-etiquetador en dominios difíciles donde los detectores zero-shot rinden peor, de modo que el anotador humano solo tiene que corregir cajas ya propuestas en lugar de dibujarlas desde cero.

Técnicamente es un `fasterrcnn_resnet50_fpn_v2` de torchvision, inicializado con pesos COCO V1 y con la cabeza de predicción de cajas sustituida por una de dos clases (fondo y `product`). El ajuste fino se hizo sobre recortes en mosaico 3×3 de fotografías del conjunto SKU-110K, con 300 teselas de entrenamiento y 5.348 cajas anotadas. El checkpoint final se distribuye como un único fichero PyTorch de unos 0,2 GB (aproximado por el tamaño del repositorio).

Su relevancia es acotada pero clara: demuestra que un ajuste fino ligero sobre un backbone COCO genérico supera de forma sustancial tanto al detector COCO sin ajustar como a Grounding DINO-T zero-shot en la tarea concreta de detectar productos en estanterías, con un AP de 0,471 frente a 0,153 y 0,28 respectivamente. No es un modelo de propósito general ni un modelo de lenguaje: es un componente de un pipeline de anotación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 y FPN (`fasterrcnn_resnet50_fpn_v2` de torchvision) |
| Parametros totales | no disponible (no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint PyTorch en fp32) |
| Idiomas soportados | no aplica (detección de objetos; sin capacidades lingüísticas) |
| Licencia | `other`, con nombre `research-only-sku110k`; uso académico y no comercial |
| Formato de pesos | PyTorch (`.pt`), diccionario con `state_dict` y `categories` |
| Clases detectadas | 2 (fondo y `product`) |
| Tamaño del repositorio | 0,2 GB |
| Métrica declarada | mAP (AP, AP50, AP75) |

## Arquitectura y entrenamiento

El modelo parte de `FasterRCNN_ResNet50_FPN_V2_Weights.COCO_V1`. Faster R-CNN es un detector de dos etapas: la primera (RPN) propone regiones candidatas sobre el mapa de características multiescala que produce el FPN, y la segunda clasifica y refina cada propuesta mediante RoI pooling y cabezas de clasificación y regresión. En este caso se reemplaza `roi_heads.box_predictor` por un `FastRCNNPredictor` con dos salidas, lo que descarta las 80 clases de COCO y conserva el resto del backbone preentrenado.

Los datos de entrenamiento provienen de SKU-110K (Goldman et al., CVPR 2019), split de entrenamiento. Cada fotografía de estantería se dividió en una rejilla de 3×3 teselas, con unas 18 cajas por tesela de media, conservando únicamente las cajas visibles al menos al 50 %. Se usaron 300 teselas (5.348 cajas), una por fotografía original, con un 10 % reservado para validación. El ajuste fino duró 12 épocas con SGD (lr 0,005, momentum 0,9, weight decay 5e-4), scheduler coseno, batch size 2 y volteo horizontal aleatorio; la pérdida de entrenamiento bajó de 0,98 a 0,32. No se documenta uso de RLHF, DPO ni ninguna innovación de decodificación, algo esperable en un detector de este tipo.

## Capacidades

- Detección de objetos de una única clase (`product`) en imágenes de estanterías de comercio minorista.
- Localización de cajas delimitadoras con puntuaciones de confianza por instancia, aptas para pre-anotación y revisión humana.
- Manejo razonable de escenas densas: el entrenamiento con teselas de ~18 productos por imagen está pensado para estanterías con alta densidad de instancias.
- Integración directa en el pipeline de LabelAssist como detector "Custom model", colocando el fichero en `data/weights/detector_finetuned.pt`.
- Carga estándar mediante `torch.load` y reconstrucción con torchvision, sin dependencias de librerías propietarias.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Pre-etiquetado en herramientas de anotación: el modelo propone cajas de producto sobre cada tesela de estantería y el anotador solo valida o corrige, reduciendo el coste por imagen frente a dibujar cajas manualmente. Es el uso para el que fue entrenado y el único documentado por el autor.
- Aceleración de la creación de datasets propios: si se dispone de imágenes de estanterías de un dominio similar a SKU-110K, el modelo sirve como primer paso para generar un conjunto etiquetado que luego se revise y, si procede, se use para reentrenar.
- Investigación en detección densa de objetos: el checkpoint y la comparación con Grounding DINO-T zero-shot y con Faster R-CNN COCO sin ajustar ofrecen una línea base reproducible para experimentos de dominio específico.
- Prototipado de auditoría de planogramas en laboratorio: contar o localizar productos en fotografías de estantería para validar hipótesis de investigación sobre cumplimiento de disposición, siempre dentro del marco no comercial de la licencia.
- Docencia y demostraciones de ajuste fino: el flujo completo (rejilla 3×3, reemplazo de la cabeza de predicción, 12 épocas de SGD) es un ejemplo compacto y reproducible de transferencia de aprendizaje en detección.
- Evaluación comparativa de detectores zero-shot frente a ajustados: sirve como referencia cuantitativa (AP 0,471 frente a 0,28 de Grounding DINO-T) en estudios sobre cuándo merece la pena ajustar un detector genérico.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 200 teselas de test de SKU-110K (3.510 cajas):

| Modelo | AP | AP50 | AP75 |
|---|---|---|---|
| Faster R-CNN COCO sin ajustar (agnóstico de clase) | 0,153 | 0,331 | 0,121 |
| Grounding DINO-T zero-shot ("product") | 0,28 | 0,57 | no disponible |
| Este modelo (Faster R-CNN ajustado) | 0,471 | 0,822 | 0,504 |

El ajuste fino multiplica por algo más de tres el AP del detector COCO sin ajustar y supera en unas 0,19 décimas de AP a Grounding DINO-T zero-shot en este dominio. No se han publicado otros benchmarks (por ejemplo, latencia o throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un Faster R-CNN con backbone ResNet-50 y FPN en fp32 suele requerir del orden de 2 a 4 GB para lotes pequeños, pero el autor no publica cifras.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA y suficiente memoria para el modelo en fp32 debería servir. El checkpoint se puede cargar en CPU con `map_location="cpu"`, lo que sugiere que la inferencia en CPU es viable aunque lenta.
- GPU de consumo: no confirmado por el autor, pero por tamaño del backbone (ResNet-50) es plausible que quepa en tarjetas de consumo con 6 GB o más; no hay medición publicada.
- Opciones de despliegue: carga directa con PyTorch y torchvision; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. La integración prevista es dentro de LabelAssist.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | AP (SKU-110K test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | Faster R-CNN ajustado | 1 (`product`) | Imagen (teselas 3×3) | 0,471 | research-only-sku110k | Hugging Face |
| Faster R-CNN COCO V1 | Faster R-CNN genérico | 80 | Imagen | 0,153 (agnóstico) | torchvision (BSD) | torchvision |
| Grounding DINO-T | Detector abierto texto-imagen | Abierta por prompt | Imagen + texto | 0,28 | no disponible en la información | Público |

La comparación es la que publica el propio autor; no se dispone de datos de otros detectores especializados en SKU-110K en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con teselas de estanterías de SKU-110K: no generaliza a otros dominios ni a otras clases; solo conoce `product` y fondo.
- El rendimiento cae previsiblemente fuera de la distribución de teselas 3×3 con ~18 productos; imágenes con otra escala o densidad no están cubiertas.
- Licencia `research-only-sku110k`: el conjunto SKU-110K es de uso académico y no comercial, y el modelo hereda esa restricción. No es apto para producción comercial sin una revisión legal explícita.
- Riesgo de falsos positivos y negativos en productos ocluidos o parcialmente visibles: el entrenamiento solo conservó cajas visibles al menos al 50 %.
- Sin datos publicados sobre sesgos demográficos o geográficos; al tratarse de imágenes de estanterías, los sesgos relevantes serían de surtido, iluminación y formato de packaging del dataset original.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural; cualquier expectativa de ese tipo es un error de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día: no hay evidencia de uso comunitario ni de mantenimiento posterior.
- El tamaño del repositorio (0,2 GB) es una aproximación; el autor no publica el número exacto de parámetros ni la huella de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saniya41/labelassist-shelf-fasterrcnn
- Código fuente de LabelAssist: https://github.com/Saniyaghb/labelassist
- Dataset SKU-110K (Goldman et al., CVPR 2019): no disponible enlace directo en la información proporcionada
- Pesos COCO V1 de torchvision: no disponible enlace directo en la información proporcionada
