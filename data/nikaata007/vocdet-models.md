# nikaata007/vocdet-models

## Resumen

VOCDet-models es un repositorio de checkpoints de detección de objetos publicados por el usuario nikaata007 (Nika Atanelishvili) en Hugging Face, derivados del proyecto de GitHub `NikaAtanelishvili/voc-object-detection`. No es un modelo de lenguaje: es un conjunto de pesos de detección de objetos entrenados sobre el dataset Pascal VOC 2012 (20 clases), que compara una implementación de Faster R-CNN de torchvision con YOLO26 de Ultralytics. El modelo desplegado y documentado en detalle es E6s, un YOLO26s ajustado desde pesos COCO.

El checkpoint principal se distribuye en formato ONNX con entrada estática de 1×3×640×640 y salida en crudo `(1, 24, 8400)`, pensado para ejecutarse en el navegador mediante onnxruntime-web. El repositorio ocupa 0,2 GB e incluye variantes fp32 (38,2 MB) y fp16 (19,2 MB); la variante int8 se menciona en la model card pero no se publica.

Su relevancia es acotada y práctica: sirve como referencia reproducible de ajuste fino de un detector YOLO sobre VOC 2012 con evaluación honesta (selección sobre validación y una única evaluación sobre test), y como artefacto listo para demos de inferencia en cliente sin backend. La licencia AGPL-3.0, heredada de Ultralytics YOLO26, condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de una etapa, familia Ultralytics); el repositorio incluye tambien experimentos con Faster R-CNN de torchvision |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1×3×640×640) |
| Tipos de cuantizacion | fp32, fp16, int8 (int8 referenciada pero no publicada) |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (best.onnx, best_fp16.onnx) y checkpoints PyTorch best.pt por experimento |

## Arquitectura y entrenamiento

El modelo desplegado, E6s, es un YOLO26s ajustado desde pesos preentrenados en COCO sobre el split de entrenamiento de Pascal VOC 2012 (5145 imágenes). El ajuste copia las 20 filas de la cabeza COCO correspondientes a las clases VOC y aplica un schedule corto con learning rate bajo. Se trata de un detector de una etapa con entrada estática de 640×640 y salida cruda de 8400 anclas con 4 valores de caja (centro y tamaño en píxeles del letterbox) y 20 puntuaciones de clase.

El preprocesado es letterbox a 640×640 (escalado preservando relación de aspecto, centrado y relleno con valor 114), RGB en rango [0, 1]. El postprocesado corre a cargo del consumidor: se conserva la mejor clase por ancla, se filtran puntuaciones por umbral, se aplica NMS class-aware con IoU 0,7 y top 300, y se deshace el letterbox. Los nombres de clase están en los metadatos ONNX, con la grafía COCO de las clases VOC en orden VOC. El umbral de confianza por defecto para visualización es 0,43, óptimo en F1 sobre validación.

No se documentan detalles de aumentación de datos, número de épocas ni composición exacta del dataset más allá de las imágenes VOC 2012. Cada configuración se entrenó con una sola semilla.

## Capacidades

- Detección de objetos en 20 clases de Pascal VOC (aeroplane, bicycle, bird, boat, bottle, bus, car, cat, chair, cow, diningtable, dog, horse, motorbike, person, pottedplant, sheep, sofa, train, tvmonitor).
- Salida de cajas delimitadoras con puntuación por clase, sin máscaras ni keypoints.
- Inferencia en navegador mediante onnxruntime-web, con paridad verificada frente a la implementación Python.
- Exportación a ONNX fp32 y fp16 con degradación prácticamente nula (Δ mAP50 de +0,0000 y +0,0001 respectivamente).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Demo educativa de detección en el navegador: el ONNX fp16 de 19,2 MB se carga en una página web con onnxruntime-web y ejecuta inferencia en cliente sin backend, útil para tutoriales de despliegue de visión por computador.
- Prototipado rápido de pipelines de detección: el checkpoint best.pt permite integrarse en scripts PyTorch existentes para validar preprocesado, NMS y métricas antes de invertir en un modelo mayor.
- Referencia de ajuste fino sobre VOC 2012: sirve para comparar estrategias de transferencia desde COCO (copiar filas de la cabeza, learning rate bajo) frente a entrenamiento desde cero.
- Evaluación de cuantización: las variantes fp32/fp16 permiten medir el impacto real de la precisión reducida en mAP sobre un conjunto de validación fijo de 572 imágenes.
- Filtrado y anotación asistida de imágenes VOC: con umbral 0,43 el modelo puede preetiquetar objetos frecuentes (person, car, dog) para revisión humana, aceptando la tasa de error documentada.
- Benchmark de paridad entre entornos: el test de paridad (diferencias de 7,6e-05 px en cajas y 1,3e-06 en puntuación) sirve como caso de estudio para validar implementaciones de inferencia en JS frente a Python.

## Benchmarks y rendimiento

| Split | mAP50 | mAP50-95 |
|---|---|---|
| val (572 imagenes) | 0,8690 | 0,7145 |
| test (VOC2012 official val, 5823 imagenes, evaluado una vez) | 0,8557 | 0,6888 |

Variantes ONNX sobre validación, con deltas respecto al checkpoint PyTorch:

| Variante | Fichero | Tamano | Δ mAP50 | Δ mAP50-95 |
|---|---|---|---|---|
| fp32 | best.onnx | 38,2 MB | +0,0000 | +0,0000 |
| fp16 | best_fp16.onnx | 19,2 MB | +0,0001 | +0,0002 |
| int8 | no publicado | 10,2 MB | -0,0177 | -0,0223 |

Métricas COCO (interpolación de 101 puntos, objetos difíciles ignorados) calculadas con un único evaluador para todos los modelos. No se publican resultados de Faster R-CNN ni de otros experimentos del repositorio en la información disponible, ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el ONNX fp32 y fp16; el modelo es de 38,2 MB y 19,2 MB respectivamente.
- GPU recomendadas: cualquier GPU con soporte CUDA u ONNX Runtime; para fp16 conviene una GPU con soporte nativo de media precisión (Turing o posterior, p. ej. RTX 2060 en adelante, A100, H100).
- Cabe en cualquier GPU de consumo e incluso en CPU; la variante fp16 es apta para ejecución en navegador vía WebGPU o WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), onnxruntime-web para navegador, y PyTorch para los checkpoints best.pt. No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50 (VOC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VOCDet E6s (YOLO26s) | no disponible | 640×640 | 0,8557 (test) | AGPL-3.0 | ONNX + PyTorch en HF |
| YOLO26s preentrenado en COCO | no disponible | 640×640 | no disponible | AGPL-3.0 | Ultralytics |
| Faster R-CNN torchvision (experimentos del repo) | no disponible | variable | no disponible | BSD-3 (torchvision) | torchvision |

No se dispone de resultados de los experimentos con Faster R-CNN en la información proporcionada, por lo que la comparación cuantitativa con alternativas queda limitada al checkpoint E6s.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre Pascal VOC: 20 clases, sin capacidad de detectar categorías fuera de ese conjunto.
- Los objetos pequeños son el área más débil del modelo, según la propia model card.
- Una sola semilla de entrenamiento por configuración, lo que limita la estimación de varianza entre ejecuciones.
- La configuración se diseñó tras inspeccionar resultados de validación; solo las cifras de test (evaluadas una vez) son una estimación no sesgada.
- Licencia AGPL-3.0 por derivar de Ultralytics YOLO26: el uso comercial en servicios en red exige cumplir las obligaciones de copyleft de la AGPL.
- Las imágenes de VOC son fotografías de Flickr sujetas a sus propios términos, independientes de la licencia del modelo.
- Riesgo de falsos positivos y negativos con el umbral por defecto de 0,43; en producción conviene recalibrar el umbral según el coste relativo de cada error.
- Sin datos publicados sobre sesgos demográficos o de dominio; la evaluación se limita a VOC 2012.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikaata007/vocdet-models
- Repositorio del proyecto: https://github.com/NikaAtanelishvili/voc-object-detection
- Ultralytics YOLO26 (familia base): no disponible en la información proporcionada
- Dataset Pascal VOC 2012: no disponible en la información proporcionada
