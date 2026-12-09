# Programmer-RD-AI/dangerous-animal-detector

## Resumen

El modelo `dangerous-animal-detector` es un detector de objetos basado en Faster R-CNN con backbone ResNet-50 FPN v2, desarrollado por Programmer-RD-AI y distribuido bajo licencia Apache 2.0. Su propósito es localizar y clasificar cuatro animales potencialmente peligrosos —tigre, león, elefante y serpiente— en imágenes de fauna salvaje, típicamente captadas por cámaras trampa o fotografía de campo. Se trata de un baseline reentrenado en diciembre de 2026 sobre un subconjunto de Open Images V7, no de pesos originales preentrenados.

El modelo resuelve un problema acotado pero relevante en vigilancia de fauna, sistemas de alerta temprana en reservas y proyectos de conservación: detectar de forma fiable especies de gran tamaño o riesgo en imágenes no controladas. Con 43,3 millones de parámetros, un tamaño de repositorio de 0,2 GB y pesos en safetensors, es ligero y desplegable en hardware modesto.

Su relevancia actual radica en que ofrece métricas de validación publicadas y reproducibles sobre un conjunto retenido de Open Images V7 (170 imágenes, 210 cajas), con un mAP@[.5:.95] de 0,7805 y un mAP@.5 de 0,9511. Es un componente listo para integrarse en pipelines de visión por computador, no un modelo generativo ni multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 FPN v2 (torchvision) |
| Parámetros totales | 43.330.792 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es Faster R-CNN, un detector de dos etapas que combina una red de propuesta de regiones (RPN) con un cabezal de clasificación y regresión de cajas. El backbone es ResNet-50 con FPN v2, la variante mejorada de torchvision que incorpora mejoras en la normalización y el muestreo de características piramidales. La cabeza clasificadora tiene 5 salidas: `__background__` más las cuatro clases objetivo (`Tiger`, `Lion`, `Elephant`, `Snake`).

El entrenamiento se realizó sobre un subconjunto de Open Images V7 filtrado por identificadores MID de las cuatro especies. El autor documenta la resolución de los MIDs originales: dos de ellos (`/m/02wdbm`, coral snake, y `/m/02d28x`, snake's head) no eran boxables en Open Images V7 y se remapearon a la superclase boxable `/m/078jl` (Snake). No se especifican en la información disponible el número de tokens ni la composición completa del dataset de entrenamiento, ni si hubo aumentación de datos, ajuste fino por etapas o técnicas de regularización adicionales.

## Capacidades

- Detección de objetos en imágenes con cuatro clases: tigre, león, elefante y serpiente.
- Salida de cajas delimitadoras con puntuación de confianza por detección.
- Procesamiento de imágenes desde ruta local, objeto `PIL.Image` o URL.
- Umbral de puntuación configurable (`score_threshold`) para filtrar detecciones.
- Carga directa desde Hugging Face Hub mediante un módulo auxiliar `model.py` incluido en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.

## Casos de uso

- Vigilancia de reservas y parques naturales: el modelo puede procesar imágenes de cámaras trampa para alertar de la presencia de tigres, leones o elefantes en zonas de riesgo, con un mAP@.5 de 0,9511 que reduce falsos negativos en detección gruesa.
- Sistemas de alerta temprana en poblados próximos a hábitats salvajes: integrado en un pipeline de captura periódica, permite disparar notificaciones cuando se detecta una serpiente o un gran felino cerca de asentamientos.
- Monitorización de fauna en proyectos de conservación: conteo y localización de individuos por especie para estudios de población, aprovechando las métricas por clase publicadas (AP@.5 entre 0,9176 y 0,9887).
- Seguridad en instalaciones zoológicas o santuarios: verificación automática de que los animales permanecen en recintos delimitados mediante detección sobre imágenes de cámaras fijas.
- Filtrado y etiquetado asistido de datasets de fauna: el modelo puede preanotar imágenes para revisión humana, reduciendo el coste de curación de corpus de vida salvaje.
- Educación y divulgación: aplicación de demostración que identifique especies peligrosas en fotografías subidas por usuarios, con la ventaja de un despliegue ligero (0,2 GB) en entornos con recursos limitados.
- Integración en frameworks de detección: el autor mantiene repositorios como `edge-animal-detection` y `object-detection-framework`, lo que facilita incorporar el modelo como baseline en experimentos de detección en el borde.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el subconjunto de validación retenido de Open Images V7 (170 imágenes, 210 cajas), evaluados con `pycocotools` (`COCOeval`, `iouType="bbox"`). El checkpoint reportado es el de la época 10. Los valores no están verificados de forma independiente.

| Métrica | Valor |
|---|---|
| mAP@[.5:.95] | 0,7805 |
| mAP@.5 | 0,9511 |
| mAP@.75 | 0,8836 |
| AR@100 | 0,8333 |

Métricas por clase:

| Clase | Imágenes val | Cajas val | AP@.5 | AP@[.5:.95] |
|---|---:|---:|---:|---:|
| Tiger | 19 | 23 | 0,9887 | 0,8442 |
| Lion | 57 | 65 | 0,9588 | 0,7903 |
| Elephant | 33 | 56 | 0,9176 | 0,7439 |
| Snake | 61 | 66 | 0,9394 | 0,7437 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños; el modelo tiene 43,3 M de parámetros y un repo de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en tarjetas de gama media como GTX 1650, RTX 3050 o superiores. Para lotes grandes o inferencia de alta resolución, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch/torchvision nativo (carga vía `model.py` del Hub), exportación a TorchScript u ONNX no documentada en la información disponible; no se publican variantes GGUF ni soporte directo en Ollama o llama.cpp (no aplica a visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros detectores sobre el mismo subconjunto de cuatro clases de Open Images V7. Como referencia categórica, Faster R-CNN ResNet-50 FPN v2 es una arquitectura estándar de torchvision; alternativas habituales de la misma familia serían YOLOv8/YOLOv11 (detectores de una etapa, más rápidos pero con distinta curva precisión/velocidad) y RetinaNet o DETR, pero no se aportan métricas comparables en este contexto.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dangerous-animal-detector | 43,3 M | no aplica | Apache 2.0 | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo detecta cuatro clases; cualquier otra especie o animal no será reconocido y puede clasificarse erróneamente o ignorarse.
- Las métricas provienen de un subconjunto de validación pequeño (170 imágenes, 210 cajas) y no han sido verificadas de forma independiente (`verified: false` en el model-index).
- El rendimiento en imágenes de cámaras trampa reales, con iluminación nocturna, oclusión o baja resolución, puede diferir del reportado sobre Open Images V7.
- La clase Snake agrupa varias entidades originales remapeadas desde MIDs no boxables, lo que puede introducir ruido en las anotaciones de entrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos: el detector puede generar cajas con alta confianza sobre patrones visuales ambiguos; se recomienda calibrar el umbral de puntuación según el caso de uso.
- No procesa texto ni mantiene conversación; no es adecuado para tareas de razonamiento, generación o agentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de las imágenes de entrenamiento (Open Images V7) si se redistribuyen derivados.
- El autor indica explícitamente que son pesos reentrenados (baseline de diciembre de 2026), no los originales de torchvision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Programmer-RD-AI/dangerous-animal-detector
- Repositorio edge-animal-detection: https://github.com/prdai/edge-animal-detection
- Repositorio object-detection-framework: https://github.com/prdai/object-detection-framework
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- Ejemplo de imagen (león, Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Lion_waiting_in_Namibia.jpg
- Ejemplo de imagen (tigre de Bengala, Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Bengal_tiger_(Panthera_tigris_tigris)_female_3.jpg
- Ejemplo de imagen (elefantes africanos, Wikimedia Commons): https://commons.wikimedia.org/wiki/File:African_bush_elephants_(Loxodonta_africana)_female_with_six-week-old_baby.jpg
