# nxp/efficientdet-lite0-imx

## Resumen

EfficientDet-lite0-imx es una adaptación del detector de objetos EfficientDet-lite0, desarrollada por NXP para su despliegue sobre los procesadores de la familia i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952. El modelo original procede de Google (equipo AutoML, autores Mingxing Tan, Ruoming Pang y Quoc V. Le) y se distribuye bajo licencia Apache-2.0. NXP no reentrena ni recuantiza el modelo: parte del checkpoint int8 pre-cuantizado publicado por los autores de TensorFlow y lo compila para las NPU integradas en sus SoC.

Se trata de un modelo de visión por computador para detección de objetos en 80 categorías COCO, con entrada RGB de 320x320 píxeles y salida directa de cajas delimitadoras, clases y puntuaciones tras aplicar supresión de no máximos (NMS) dentro del grafo. Con unos 3,2 millones de parámetros y 1,9 GFLOPs, está pensado para inferencia de baja latencia en dispositivos de borde con recursos muy limitados.

Su relevancia actual radica en que demuestra el flujo completo de despliegue de un detector ligero sobre aceleradores NPU específicos (Vivante VX en i.MX 8M Plus, Ethos-U65 en i.MX 93 y Neutron en i.MX 95/952), incluyendo los scripts de receta y un ejemplo de inferencia, lo que facilita la reproducibilidad en entornos industriales y de visión embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet (backbone EfficientNet-lite0 + BiFPN + cabezas de predicción), escalado compuesto |
| Parametros totales | 3,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 320x320x3) |
| Tipos de cuantizacion | int8 (entrada uint8), checkpoint pre-cuantizado de TensorFlow |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite/LiteRT (`.tflite`), incluidos artefactos compilados con Vela y Neutron SDK |
| Entrada | imagen RGB (1, 320, 320, 3), uint8 |
| Salida | cuatro tensores float32: boxes (1,25,4), classes (1,25), scores (1,25), count (1,) |
| FLOPS | 1,9 G |
| Tamano del fichero int8 | 4,35 MB |
| Clases | 80 categorías COCO |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EfficientDet descrita en el paper arXiv:1911.09070, que combina un backbone EfficientNet (en esta variante, EfficientNet-lite0) con una red piramidal de características bidireccional y ponderada (BiFPN) para la fusión multi-escala, y un método de escalado compuesto que ajusta conjuntamente backbone, red de características y cabezas de predicción. EfficientDet-lite0 es el miembro más pequeño de la familia, orientado a dispositivos móviles y de borde.

No se dispone de información sobre el volumen de datos de entrenamiento ni sobre el uso de RLHF/DPO (no aplica a un detector). El modelo base se entrenó sobre el conjunto COCO para las 80 categorías estándar. La innovación técnica relevante en esta versión de NXP es el despliegue: la cuantización int8 se toma directamente del checkpoint de Kaggle publicado por los autores de TensorFlow, sin recuantización local; la compilación para i.MX 93 usa Vela con las etiquetas `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`, mapeando aproximadamente el 97,7 % de los operadores a la NPU Ethos-U65 (los 6 operadores restantes, correspondientes al post-procesado de detección/NMS y operaciones de cuantización/redimensionado, se ejecutan en CPU); la conversión para i.MX 95 e i.MX 952 emplea el SDK eIQ Neutron en versiones 3.1.3, 3.2.1 y 3.2.3. La NMS se mantiene dentro del grafo, de modo que el modelo devuelve detecciones ya decodificadas.

## Capacidades

- Detección de objetos en 80 categorías COCO sobre imágenes RGB de 320x320.
- Salida directa de cajas delimitadoras normalizadas `[ymin, xmin, ymax, xmax]`, clases y puntuaciones, con NMS incluida en el grafo.
- Inferencia acelerada por NPU en i.MX 8M Plus (delegado VX), i.MX 93 (Ethos-U65 vía Vela) e i.MX 95/952 (Neutron SDK).
- Ejecución con el runtime eIQ LiteRT (TensorFlow Lite) y los delegados correspondientes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye visión multimodal ni audio; es exclusivamente un detector de objetos.

## Casos de uso

- Visión artificial en cámaras industriales: el modelo detecta objetos en tiempo real sobre la NPU de un i.MX 8M Plus, adecuado para inspección de líneas de producción donde el consumo y el coste por unidad son críticos.
- Vigilancia y conteo de personas en dispositivos de borde: con entrada de 320x320 y 1,9 GFLOPs, puede ejecutarse de forma continua en un i.MX 93 sin depender de la nube, reduciendo latencia y ancho de banda.
- Automoción y robótica embebida: detección de obstáculos y objetos en plataformas con i.MX 95/952 gracias a la compilación con Neutron SDK, integrable en pipelines de percepción de bajo consumo.
- Domótica y electrónica de consumo: detección de objetos cotidianos (personas, mascotas, mobiliario) en dispositivos con NPU Ethos-U65, donde el modelo de 4,35 MB cabe holgadamente en memoria flash.
- Preprocesado en sistemas de videovigilancia: filtrado de fotogramas con detecciones relevantes antes de enviarlos a un servidor, usando la salida con NMS ya resuelta para simplificar la lógica de aplicación.
- Prototipado y evaluación de hardware NXP: el repositorio incluye `recipe.sh` y `example.py`, lo que permite reproducir la compilación y validar el rendimiento de la NPU antes de comprometer un diseño de producto.
- Detección en drones o equipos portátiles: el bajo consumo del int8 y el tamaño reducido del modelo permiten su despliegue en plataformas alimentadas por batería con i.MX 8M Plus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en memoria del sistema o en la memoria local de la NPU. El fichero int8 ocupa 4,35 MB, por lo que la huella de memoria es mínima.
- Hardware objetivo: NXP i.MX 8M Plus (NPU Vivante VX), i.MX 93 (NPU Ethos-U65), i.MX 95 e i.MX 952 (NPU Neutron).
- GPU de escritorio: no es el objetivo del modelo; puede ejecutarse en CPU con el runtime LiteRT para pruebas, pero no se proporcionan datos de rendimiento en GPU.
- Cabe en cualquier dispositivo de borde con al menos unos pocos megabytes de memoria libre; no requiere GPU de consumo.
- Opciones de despliegue: runtime eIQ LiteRT (TensorFlow Lite) con los delegados VX, Ethos-U (Vela) o Neutron según el SoC; los artefactos precompilados están disponibles por versión de BSP y SDK.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientDet-lite0-imx (NXP) | 3,2 M | 320x320 RGB | Detección COCO 80 clases, int8, NPU i.MX | Apache-2.0 | Hugging Face (nxp) |
| EfficientDet-lite0 (original, Google) | 3,2 M | 320x320 RGB | Detección COCO 80 clases, float/int8 | Apache-2.0 | TensorFlow Hub / Kaggle |
| EfficientDet-lite1 (Google) | no disponible en la información | 320x320 RGB | Detección COCO 80 clases | Apache-2.0 | TensorFlow Hub |
| SSD MobileNetV2 (referencia habitual en borde) | no disponible en la información | variable | Detección COCO | Apache-2.0 | TensorFlow Model Zoo |

La comparación con alternativas de la misma categoría se limita a los datos disponibles; no se han proporcionado métricas de precisión (mAP) ni latencias que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo detecta las 80 categorías de COCO; cualquier objeto fuera de ese conjunto no será reconocido.
- Entrada fija de 320x320 píxeles: objetos pequeños o muy lejanos pueden no detectarse con fiabilidad.
- Modelo cuantizado a int8: existe una pérdida de precisión respecto al modelo en coma flotante, aunque no se cuantifica en la información disponible.
- Los artefactos compilados están atados a versiones concretas de BSP y SDK (Vela `lf-6.18.20_2.0.0`/`lf-6.18.37_2.1.0`, Neutron 3.1.3/3.2.1/3.2.3); usar una versión distinta puede requerir recompilación.
- En i.MX 93, aproximadamente el 2,3 % de los operadores (post-procesado/NMS y operaciones asociadas) se ejecutan en CPU, lo que puede afectar a la latencia final.
- No es un modelo de lenguaje: no genera texto, no soporta agentes ni tool calling, y no tiene capacidades multilingües.
- No se han publicado métricas de sesgo, alucinación o robustez en la información disponible; en producción conviene validar el modelo con el dominio concreto de imágenes.
- Licencia Apache-2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia y la atribución a los autores originales y a NXP como modificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/efficientdet-lite0-imx
- Modelo original EfficientDet (google/automl): https://github.com/google/automl/tree/master/efficientdet
- Paper EfficientDet (arXiv:1911.09070): https://arxiv.org/abs/1911.09070
- Paper EfficientNet (arXiv:1905.11946): https://arxiv.org/abs/1905.11946
- Vela (compilador Ethos-U de NXP): https://github.com/nxp-imx/ethos-u-vela
- Etiquetas COCO del repositorio: https://huggingface.co/nxp/efficientdet-lite0-imx/blob/main/coco_labels_list.txt
- Ejemplo de inferencia: https://huggingface.co/nxp/efficientdet-lite0-imx/blob/main/example.py
- Script de receta: https://huggingface.co/nxp/efficientdet-lite0-imx/blob/main/recipe.sh
- Manifiesto de release: https://huggingface.co/nxp/efficientdet-lite0-imx/blob/main/release_manifest.json
