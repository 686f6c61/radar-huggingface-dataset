# yassir-dev/mri-brain-tumor

## Resumen

El modelo `yassir-dev/mri-brain-tumor` es un conjunto de pesos para clasificación y detección de tumores cerebrales en imágenes de resonancia magnética (MRI). Lo publica el usuario yassir-dev como artefactos del proyecto educativo [yassir-lazreq/MRI_class_DL](https://github.com/yassir-lazreq/MRI_class_DL), que incluye una demo en Streamlit que descarga estos ficheros al arrancar. No es un modelo de lenguaje: es un clasificador de imágenes y un detector de objetos entrenados sobre un dataset público de MRI cerebral con cuatro clases (glioma, meningioma, no tumor y pituitary).

El repositorio contiene dos modelos independientes: un clasificador EfficientNet-B0 implementado en Keras 3 (fichero `classifier_best.keras`) y un detector de lesiones YOLOv8n de Ultralytics (fichero `detector_best.pt`). El autor reporta una accuracy del 90,3 % y un macro-F1 del 91,0 % en el split de test para el clasificador, y un mAP@50 del 96,3 % para el detector. El propio autor lo etiqueta explícitamente como "prototipo pedagógico, no un dispositivo médico".

Es relevante como referencia para quien quiera reproducir un pipeline de visión aplicada a imagen médica con herramientas estándar (Keras, Ultralytics), pero no debe confundirse con un modelo clínico: no hay validación externa, no hay información sobre sesgos de población y la licencia MIT no exime de las responsabilidades regulatorias del uso sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador: EfficientNet-B0 (Keras 3). Detector: YOLOv8n (Ultralytics) |
| Parametros totales | No disponible (no se publica el recuento; EfficientNet-B0 ronda los 5,3 M y YOLOv8n los 3,2 M, pero el autor no lo confirma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No disponible (pesos en formato nativo Keras y PyTorch; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | No disponible (no aplica; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.keras` (clasificador) y `.pt` (detector) |

## Arquitectura y entrenamiento

El clasificador es una EfficientNet-B0 con una cabeza de cuatro clases (Glioma, Meningioma, No Tumor, Pituitary). El preprocesado de EfficientNet está embebido en el modelo, de modo que la entrada esperada son píxeles RGB en el rango `[0, 255]` redimensionados a 224×224. El detector es un YOLOv8n de Ultralytics, la variante más pequeña de la familia YOLOv8, pensado para detección de lesiones. Ambos se distribuyen como artefactos separados, sin pipeline conjunto: el usuario debe orquestar la clasificación y la detección por su cuenta.

El autor no detalla en la model card el número de tokens de entrenamiento (no aplica), la composición exacta del dataset, el esquema de aumentación de datos ni si hubo ajuste fino desde pesos preentrenados en ImageNet. Solo indica que se entrenó sobre "un dataset público de MRI cerebral" con las cuatro clases citadas y que el repositorio contiene únicamente pesos, sin imágenes de pacientes. No se documenta validación cruzada, calibración de probabilidades ni partición train/val/test más allá de mencionar un "held-out test split".

## Capacidades

- Clasificación de imágenes de MRI cerebral en cuatro categorías: glioma, meningioma, no tumor y pituitary.
- Detección de lesiones con cajas delimitadoras mediante YOLOv8n.
- Preprocesado de EfficientNet integrado en el propio modelo (no requiere normalización externa).
- Carga directa desde Hugging Face con `hf_hub_download` y `tf.keras.models.load_model` / `ultralytics.YOLO`.
- Integración con una demo Streamlit que descarga los pesos al inicio.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general fuera del dominio MRI.
- No se documentan capacidades multilingües (no aplica).

## Casos de uso

- Docencia y demostración de pipelines de visión médica: el modelo sirve para ilustrar cómo se combinan un clasificador Keras y un detector Ultralytics en una app Streamlit, con pesos descargables y código de ejemplo en la model card.
- Prototipado rápido de triaje de imágenes MRI: un investigador puede clasificar un lote de resonancias en las cuatro categorías para explorar la distribución de casos antes de un estudio más profundo, asumiendo que no es un dispositivo médico.
- Comparación de arquitecturas ligeras: EfficientNet-B0 y YOLOv8n son dos referencias habituales en visión; este repo permite contrastar sus curvas de rendimiento en un mismo dataset de MRI.
- Generación de datasets aumentados: el detector puede usarse para proponer cajas candidatas sobre imágenes no etiquetadas y acelerar el etiquetado manual posterior, siempre con revisión humana.
- Integración en cuadernos de investigación reproducibles: al estar en formatos estándar (`.keras` y `.pt`) y con licencia MIT, se puede incorporar en notebooks y scripts de experimentación sin fricción legal.
- Desarrollo de interfaces de visualización: la demo Streamlit y los pesos permiten construir visores que muestren la clase predicha junto con la caja de la lesión, útil para comunicar resultados en contextos académicos.
- Evaluación de robustez ante dominios distintos: sirve como baseline para medir cómo cae el rendimiento al aplicar el modelo a MRI de otras fuentes o protocolos, un experimento habitual en investigación metodológica.

## Benchmarks y rendimiento

Datos reportados por el autor en el split de test reservado:

| Modelo | Métrica | Valor |
|---|---|---|
| Clasificador EfficientNet-B0 | Accuracy | 90,3 % |
| Clasificador EfficientNet-B0 | Macro-F1 | 91,0 % |
| Clasificador EfficientNet-B0 | Macro-precision | 91,9 % |
| Clasificador EfficientNet-B0 | Macro-recall | 91,2 % |
| Detector YOLOv8n | mAP@50 | 96,3 % |
| Detector YOLOv8n | mAP@50-95 | 75,0 % |

Nota: la clase Pituitary aparece como `null` en el informe del detector porque no hay instancias anotadas en la evaluación. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; EfficientNet-B0 y YOLOv8n son modelos ligeros (del orden de pocos millones de parámetros) y caben holgadamente en GPUs de consumo con 4-6 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; para entrenamiento desde cero conviene una A100 o H100 si se quiere iterar rápido, pero para inferencia no es necesario.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: TensorFlow/Keras para el clasificador, Ultralytics para el detector, exportación a ONNX o TensorRT para producción, y la demo Streamlit incluida en el repositorio del autor.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño de los modelos, se espera latencia de milisegundos por imagen en GPU consumer, pero el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor con otros modelos de clasificación de MRI cerebral. Como referencia cualitativa de la categoría:

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| yassir-dev/mri-brain-tumor (clasificador) | EfficientNet-B0 | Clasificación 4 clases MRI | MIT | Hugging Face |
| yassir-dev/mri-brain-tumor (detector) | YOLOv8n | Detección de lesiones | MIT | Hugging Face |
| EfficientNet-B0 preentrenado en ImageNet | EfficientNet-B0 | Clasificación general de imágenes | Apache 2.0 (Keras) | Keras Applications |
| YOLOv8n preentrenado en COCO | YOLOv8n | Detección general de objetos | AGPL-3.0 (Ultralytics) | Ultralytics |

Advertencia: la licencia del detector YOLOv8n original de Ultralytics es AGPL-3.0; el autor redistribuye los pesos bajo MIT, pero el uso comercial del código de Ultralytics puede requerir licencia adicional. Verificar antes de desplegar.

## Limitaciones y advertencias

- El propio autor declara que es un "prototipo pedagógico, no un dispositivo médico" y que no debe usarse para diagnóstico.
- No hay información sobre sesgos de población, protocolo de adquisición ni centro hospitalario de origen del dataset; el rendimiento en dominios distintos es desconocido.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí de falsos positivos y falsos negativos en la clasificación y detección, con consecuencias potencialmente graves en contexto clínico.
- La clase Pituitary no tiene instancias anotadas en la evaluación del detector, por lo que su rendimiento real en detección es desconocido.
- No se documenta calibración de probabilidades ni intervalos de confianza; las métricas reportadas son puntuales.
- El repositorio contiene solo pesos, sin imágenes de pacientes, lo que limita la reproducibilidad del entrenamiento.
- La licencia MIT del repositorio no sustituye los requisitos regulatorios (MDR en la UE, FDA en EE. UU.) para uso clínico.
- El detector depende de Ultralytics, cuya licencia AGPL-3.0 puede afectar al uso comercial del código que lo acompaña.
- No se especifican requisitos de versión de TensorFlow/Keras ni de Ultralytics, lo que puede provocar incompatibilidades al cargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yassir-dev/mri-brain-tumor
- Repositorio del proyecto: https://github.com/yassir-lazreq/MRI_class_DL
- EfficientNet (paper original): https://arxiv.org/abs/1905.11946
- YOLOv8 (Ultralytics): https://github.com/ultralytics/ultralytics
- Keras Applications (EfficientNet): https://keras.io/api/applications/efficientnet/
