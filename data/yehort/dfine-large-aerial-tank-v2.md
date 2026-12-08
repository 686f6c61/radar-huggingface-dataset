# yehort/dfine-large-aerial-tank-v2

## Resumen

D-FINE-large Aerial Tank & Armored Vehicle Detector (v2) es un modelo de detección de objetos de la familia DETR, concretamente una adaptación del backbone D-FINE large, especializado en la detección de vehículos militares (carros de combate y vehículos blindados) en imágenes aéreas capturadas por drones o UAV. Lo desarrolla el autor independiente yehort y se distribuye a través de Hugging Face con licencia "all rights reserved".

El modelo parte de los pesos preentrenados `ustc-community/dfine-large-coco` y reemplaza la cabeza de clasificación para dos clases (`tank` y `armored_vehicle`), reentrenándose sobre un conjunto de 2.623 imágenes aéreas en formato COCO. Con 31,08 millones de parámetros, ocupa el segundo escalón de la progresión de tamaños D-FINE (small, medium, large, xlarge) y está pensado para completar el estudio de escalado del autor sobre esta tarea concreta.

Su relevancia radica en el nicho: detección de objetivos militares desde perspectiva aérea, un dominio con pocos modelos públicos y donde los detectores genéricos rinden peor por la baja resolución de los objetos, el ángulo cenital y la presencia de distractores. El modelo reporta mAP@50-95 de 0,7548 sobre un conjunto de validación bloqueado de 505 imágenes, con latencia de 58,22 ms/imagen en una A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (familia DETR, transformer con backbone convolucional y decodificador de consultas) |
| Parametros totales | 31.204.510 (31,08 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de detección de imágenes, sin capacidades lingüísticas) |
| Licencia | all-rights-reserved (otros términos, ver LICENSE) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura D-FINE, una variante de la familia DETR que combina un backbone convolucional con un decodificador transformer basado en consultas (queries). D-FINE introduce refinamiento iterativo de las cajas y una formulación de distribución de probabilidad para las coordenadas, lo que mejora la localización respecto a DETR clásico. En este caso se emplea el backbone "large", el segundo más grande de la familia, con 31,08 M de parámetros y resolución de entrada de 640 píxeles.

El entrenamiento parte de los pesos COCO de `ustc-community/dfine-large-coco`, reinicializa la cabeza para dos clases y ajusta finamente durante 25 épocas con el `Trainer` de Hugging Face `transformers`. La configuración es: batch de 6, learning rate de 1,5e-5 con schedule coseno, optimizador AdamW, `max_grad_norm=0.1` y precisión fp32 sobre una NVIDIA A100-SXM4-80GB. El conjunto de entrenamiento `dataset_v2_coco` contiene 2.623 imágenes en formato COCO. El autor indica que la receta de bajo learning rate y fp32 se eligió porque la configuración por defecto (mayor LR y fp16) provocaba divergencia con NaN en esta familia a escalas grandes.

## Capacidades

- Detección de objetos en imágenes aéreas con dos clases: `tank` (índice 0) y `armored_vehicle` (índice 1).
- Localización de cajas delimitadoras con refinamiento iterativo propio de D-FINE.
- Funcionamiento sobre imágenes de drones y UAV en perspectiva cenital u oblicua.
- Detección robusta frente a negativos difíciles (imágenes aéreas de VisDrone sin vehículos militares), con solo 2 falsos positivos sobre 137 en el umbral de confianza 0,25.
- Capacidad de detectar variantes concretas como el BMP-1 (recall@0.5 de 1,0000 en el conjunto de validación).
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector de visión puro.

## Casos de uso

- Vigilancia aérea automatizada con drones: el modelo procesa fotogramas de UAV y devuelve cajas con clase y confianza para carros y blindados, adecuado por su entrenamiento específico en perspectiva aérea y su recall alto en objetivos pequeños.
- Análisis de imágenes satelitales o de reconocimiento: se puede aplicar sobre recortes de imágenes de mayor altitud para inventariar vehículos militares en una zona, aprovechando la robustez frente a negativos difíciles.
- Monitorización de conflictos y verificación de daños: integrado en pipelines de procesamiento por lotes, permite contar y localizar vehículos blindados en series temporales de imágenes para evaluar cambios en el terreno.
- Sistemas de alerta en tiempo casi real embarcados en estaciones terrestres: con 58,22 ms/imagen en A100 y exportación ONNX, puede desplegarse en servidores con GPU para procesar flujos de vídeo de drones a decenas de FPS por lotes.
- Investigación académica en detección aérea: sirve como referencia de la progresión de tamaños D-FINE (small, medium, large, xlarge) para estudiar el escalado de mAP en dominios específicos.
- Etiquetado asistido y aumento de datasets: el modelo puede preanotar imágenes aéreas con las dos clases, reduciendo el coste de anotación manual antes de una revisión humana.
- Control de fronteras y seguridad perimetral: detección de vehículos militares en imágenes de vigilancia aérea para activar alertas, siempre con supervisión humana dado el dominio sensible.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación bloqueado de 505 imágenes aéreas (439 `tank`, 202 `armored_vehicle`, incluyendo 32 BMP-1 y 32 imágenes de UAV Simuletic, más 137 negativos difíciles de VisDrone):

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,7548 |
| mAP@50 | 0,9467 |
| Tank AP@50 | 0,9296 |
| Armored Vehicle AP@50 | 0,9637 |
| UAV Tank Recall@0.5 | 0,9394 |
| BMP-1 Recall@0.5 | 1,0000 |
| Falsos positivos en negativos difíciles (conf=0,25) | 2/137 |
| Parametros | 31,08 M |
| Latencia en A100 (batch=1) | 58,22 ms/imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 31,08 M de parámetros en fp32 los pesos ocupan aproximadamente 125 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 4 GB o más, incluyendo el coste de activaciones a resolución 640.
- GPU recomendadas: NVIDIA A100 (referencia del autor, 58,22 ms/imagen), RTX 5090 (usada en la comparativa del autor), y GPUs consumer de gama media como RTX 3060 o superiores son suficientes por tamaño de modelo.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; el cuello de botella es la resolución de entrada y el backbone, no la memoria.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, y en general cualquier runtime compatible con D-FINE/DETR; no se documentan integraciones con vLLM, llama.cpp u Ollama por tratarse de un modelo de visión.
- Latencia y throughput: 58,22 ms/imagen en A100 con batch=1 según el autor; el throughput agregado con lotes mayores no está documentado.

## Comparativa con modelos similares

Comparación con alternativas del mismo autor y categoría, según la tabla de líderes publicada en la model card (mismo conjunto de validación):

| Modelo | Arquitectura | Parametros (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) | Licencia |
|---|---|---:|---:|---:|---:|---|
| dfine-large-v2 (este modelo) | D-FINE large | 31,08 | 0,7548 | 0,9467 | 58,22 | all-rights-reserved |
| rfdetr-large-v2 | RF-DETR large (DINOv2) | 33,62 | 0,7868 | 0,9493 | 16,43 | no disponible |
| dfine-xlarge-v2 | D-FINE xlarge | 62,46 | 0,7374 | 0,9277 | 120,18 | no disponible |
| rtdetrv2-r50-v2 | RT-DETR v2 R50 | 42,73 | 0,7370 | 0,9359 | 46,61 | no disponible |
| dfine-medium-v2 | D-FINE medium | 19,44 | 0,7146 | 0,9170 | 42,24 | no disponible |

El modelo se sitúa segundo en mAP@50-95 de la comparativa, por detrás de rfdetr-large-v2 (0,7868) pero con mayor latencia que este (58,22 frente a 16,43 ms/imagen). Supera a dfine-xlarge-v2 pese a tener la mitad de parámetros, lo que sugiere que el escalado de backbone no mejora linealmente en esta tarea.

## Limitaciones y advertencias

- Licencia "all rights reserved": no se concede permiso explícito de uso comercial; es imprescindible contactar con el autor (`yehor.tereshchenko@outlook.com`) antes de cualquier despliegue productivo.
- Dominio muy restringido: solo detecta dos clases (`tank` y `armored_vehicle`); no reconoce otras categorías ni objetos civiles.
- Entrenado exclusivamente con imágenes aéreas de drones y UAV; el rendimiento en perspectiva terrestre, satelital de muy alta altitud u otras condiciones de iluminación no está validado.
- Conjunto de entrenamiento pequeño (2.623 imágenes) y de validación limitado (505 imágenes), lo que aumenta el riesgo de sobreajuste y reduce la fiabilidad de las métricas fuera de la distribución.
- Riesgo de falsos positivos y negativos en escenas con vehículos civiles similares, vegetación densa o baja resolución; el autor reporta 2 falsos positivos sobre 137 negativos difíciles, pero no se documentan curvas PR completas.
- No se han publicado análisis de sesgos, robustez ante oclusiones, cambios de dominio ni evaluación en condiciones nocturnas o adversas.
- Uso sensible: la detección de objetivos militares plantea consideraciones éticas y legales; conviene verificar el cumplimiento normativo antes de cualquier aplicación.
- No dispone de información sobre cuantizaciones ni despliegue en edge; el rendimiento en Jetson u otros dispositivos embarcados no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/dfine-large-aerial-tank-v2
- Modelo base: https://huggingface.co/ustc-community/dfine-large-coco
- Repositorio D-FINE (referencia de arquitectura): no disponible en la información proporcionada
- Paper D-FINE: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
