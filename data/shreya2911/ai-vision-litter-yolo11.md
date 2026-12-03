# Shreya2911/ai-vision-litter-yolo11

## Resumen

ai-vision-litter-yolo11 es un detector de objetos especializado en basura y residuos en fotografías de exteriores, desarrollado por Shreya2911 como parte del proyecto de curso AI-Vision Annotation Tool. Se trata de un fine-tuning de YOLO11 de Ultralytics sobre el conjunto de datos TACO (Trash Annotations in Context), con el objetivo de sugerir cajas delimitadoras que un humano corrige posteriormente en una herramienta de anotación. No es un modelo de lenguaje ni un transformer generativo: es un detector visual convolucional de una sola etapa, pensado para inferencia rápida en imágenes.

El repositorio contiene dos variantes de pesos: una basada en YOLO11n (la más pequeña de la familia) y otra basada en YOLO11s, esta última la recomendada por el autor. Ambas trabajan a 640 píxeles de resolución de entrada y comparten un esquema de 8 clases que agrupa las 60 categorías originales de TACO (botellas, latas, bolsas y envoltorios, papel y cartón, tapones, pajitas, vasos y otros residuos). El modelo está entrenado sobre un conjunto muy reducido (alrededor de 1.000 imágenes), por lo que sus métricas son modestas y debe considerarse una herramienta de asistencia a la anotación más que un sistema de producción.

La relevancia actual del modelo es acotada: sirve como ejemplo práctico de fine-tuning de YOLO11 sobre un dataset de residuos y como componente de un flujo de anotación semiautomática. Su licencia AGPL-3.0, heredada de Ultralytics YOLO11, condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de objetos de una etapa, CNN) |
| Parametros totales | no disponible (variantes YOLO11n y YOLO11s; cifras exactas no publicadas en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos .pt de PyTorch; no se documentan exportaciones a ONNX, TensorRT o INT8) |
| Idiomas soportados | no disponible (modelo visual, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt): yolo_taco_v2_s640.pt y yolo_taco_v1.pt |

## Arquitectura y entrenamiento

La arquitectura es YOLO11 de Ultralytics, un detector de objetos de una sola etapa con backbone y cuello convolucionales y una cabeza de predicción densa. No hay componentes de atención tipo transformer ni mecanismos de decodificación especulativa; el modelo predice cajas y clases directamente sobre la imagen redimensionada a 640 píxeles. Se parte de pesos preentrenados en COCO y se hace fine-tuning sobre el dataset de residuos.

Los datos de entrenamiento provienen de TACO (Proença y Simões, 2020), dividido con semilla 42 en 900 imágenes de entrenamiento, 100 de validación, 300 de pool y 200 de test, redimensionadas a un lado mayor de 1280 píxeles. Las 60 categorías originales se fusionaron en 8 clases y se excluyeron los cigarrillos. La variante v1 usa YOLO11n con 100 épocas, parada temprana con paciencia 20, tamaño de imagen 640 y lote de 32. La variante v2_s640 usa YOLO11s sobre las 900 imágenes de TACO más 161 imágenes del pool anotadas con la herramienta AI-Vision (363 objetos, sin reutilizar sus etiquetas TACO originales), con los mismos hiperparámetros. El entrenamiento se realizó en una NVIDIA RTX PRO 6000, con aproximadamente 4 minutos para v1 y 10 minutos para v2_s640. No se documentan etapas de RLHF ni DPO (no aplican a un detector visual) ni repeticiones con distintas semillas.

## Capacidades

- Detección de objetos de basura en imágenes de exteriores en 8 clases: bottle, can, plastic_bag_wrapper, paper_carton, cap_lid, straw, cup y other.
- Localización de cajas delimitadoras con puntuaciones de confianza, apta para sugerir anotaciones que un humano revisa y corrige.
- Inferencia rápida en GPU de consumo gracias al tamaño reducido de YOLO11n y YOLO11s.
- Integración con la librería ultralytics y con huggingface_hub para descarga y predicción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Asistencia a la anotación de datasets de residuos: el modelo propone cajas sobre nuevas imágenes y el anotador las corrige en la herramienta AI-Vision, reduciendo el tiempo de etiquetado manual en escenas de suelo exterior.
- Preetiquetado en proyectos de ciencia ciudadana: procesar lotes de fotografías de playas, parques o calles para generar borradores de anotaciones que luego se validan, aprovechando la clase bottle y can con AP50 de 0,510 y 0,464 respectivamente.
- Monitorización de limpieza urbana a pequeña escala: análisis offline de imágenes capturadas por personal municipal para cuantificar presencia de botellas, latas y bolsas, siempre con revisión humana dado el bajo recall global.
- Investigación académica sobre detección de basura: servir como línea base reproducible de YOLO11 fine-tuned sobre TACO, con scripts de entrenamiento y evaluación publicados en el repositorio del proyecto.
- Educación y prácticas de visión por computador: ejemplo completo de fine-tuning de YOLO11 con dataset reducido, métricas por clase y análisis de limitaciones, útil en cursos de deep learning.
- Prototipado de aplicaciones móviles o de borde: al ser YOLO11n/s a 640 px, puede exportarse (aunque no se documenta) a formatos ligeros para ejecución en dispositivos con recursos limitados, previa validación de la calidad en el dominio objetivo.
- Filtrado previo en pipelines de clasificación de residuos: usar las detecciones de alta confianza como paso de cribado antes de un clasificador más costoso, aceptando el bajo recall como compromiso.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de TACO del proyecto (200 imágenes, 584 objetos, no usadas en entrenamiento), con IoU 0,5 y 0,5–0,95:

| Modelo | Datos de entrenamiento | mAP50 | mAP50-95 |
|---|---|---|---|
| yolo_taco_v2_s640 (YOLO11s, recomendado) | TACO train (900) + 161 imágenes anotadas con la herramienta | 0,265 | 0,193 |
| yolo_taco_v1 (YOLO11n) | TACO train (900) | 0,223 | 0,156 |

AP50 por clase para v2_s640:

| Clase | AP50 |
|---|---|
| bottle | 0,510 |
| can | 0,464 |
| cap_lid | 0,315 |
| plastic_bag_wrapper | 0,299 |
| paper_carton | 0,185 |
| straw | 0,148 |
| cup | 0,142 |
| other | 0,055 |

Con confianza 0,30: precisión 0,37 y recall 0,25 (caja y clase correctas); el 44 % de los objetos se detectan con alguna clase. Recall por tamaño de objeto: pequeño 0,12, mediano 0,45, grande 0,64.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de YOLO11n y YOLO11s a 640 px, la inferencia cabe holgadamente en GPUs de consumo con 4–8 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el entrenamiento se realizó en una NVIDIA RTX PRO 6000. Para inferencia bastan RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU de consumo: sí, tanto YOLO11n como YOLO11s a 640 px.
- Opciones de despliegue: librería ultralytics (PyTorch) y huggingface_hub para descarga de pesos; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un detector visual).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica tiempos de entrenamiento (unos 4 minutos para v1 y 10 minutos para v2_s640).

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | mAP50 (test del proyecto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-vision-litter-yolo11 v2_s640 | YOLO11s | TACO + 161 imágenes anotadas | 0,265 | AGPL-3.0 | Hugging Face |
| ai-vision-litter-yolo11 v1 | YOLO11n | TACO (900 imágenes) | 0,223 | AGPL-3.0 | Hugging Face |
| YOLO11 preentrenado en COCO | YOLO11 | COCO | no aplica (clases distintas) | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de otros detectores de basura comparables en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Los objetos pequeños (tamaño cigarrillo, tapones, fragmentos) se detectan mayoritariamente mal: recall de 0,12 en objetos pequeños.
- Confusión frecuente entre paper_carton y plastic_bag_wrapper, ambigua incluso para personas.
- La clase other es un grupo heterogéneo con AP50 de 0,055 y baja precisión; objetos naturales como conchas pueden detectarse como cap_lid.
- Entrenado sobre unas 1.000 fotos de escenas mayoritariamente de suelo en exteriores; se espera peor calidad en otros contextos (interiores, iluminación distinta, otros ángulos).
- Las 161 imágenes anotadas con la herramienta no incluyen todos los objetos pequeños, lo que redujo las métricas de un modelo YOLO11n entrenado con ellas (0,188 frente a 0,223 de v1); el modelo YOLO11s sí mejoró.
- Entrenamientos únicos, sin repetición con distintas semillas, por lo que la variabilidad de las métricas no está caracterizada.
- Licencia AGPL-3.0 heredada de Ultralytics YOLO11: el uso comercial en servicios en red exige cumplir las obligaciones de la AGPL, lo que puede ser restrictivo para productos propietarios.
- Las imágenes de TACO tienen anotaciones CC BY 4.0 pero las imágenes están sujetas a las licencias listadas en TACO (http://tacodataset.org); conviene revisarlas antes de redistribuir.
- Riesgo de alucinación en sentido figurado: falsos positivos en objetos naturales y detecciones de baja confianza; se recomienda umbral de confianza 0,30 y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shreya2911/ai-vision-litter-yolo11
- Repositorio del proyecto (código, entrenamiento y evaluación): https://github.com/shreyachallagulla29/AI_Vision_Annotation_App
- Dataset anotado con la herramienta (Google Drive): https://drive.google.com/drive/folders/1CiIeQ69bYYHlaQggo5DVAcTJoCp9HnPh?usp=sharing
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Paper TACO (arXiv:2003.06975): https://arxiv.org/abs/2003.06975
- Sitio de TACO: http://tacodataset.org
