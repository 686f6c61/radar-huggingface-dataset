# yomaestro/motorcycle-helmet-classifier

## Resumen

El modelo `yomaestro/motorcycle-helmet-classifier` es un clasificador de imágenes basado en ConvNeXt-Tiny, desarrollado por el usuario yomaestro, que evalúa el uso del casco en cada ocupante de una motocicleta a partir de recortes de imágenes de CCTV de tráfico. Para cada posición del ocupante (de delante hacia atrás) predice una de tres clases: sin persona, con casco o sin casco, lo que permite derivar dos decisiones operativas: si hay algún ocupante sin casco y cuántos ocupantes hay.

El modelo se entrenó con el dataset público HELMET (Lin et al., 2020), compuesto por 910 clips de 10 segundos grabados en 2016 en 12 ubicaciones de Myanmar. Está pensado como material didáctico para simulaciones de sistemas de multas electrónicas, y el propio autor advierte explícitamente de que no es una herramienta de sanción. Su relevancia radica en que ejemplifica un pipeline completo de visión por computador para seguridad vial: detección con RF-DETR, seguimiento con McByte y clasificación final con este modelo, con resultados medidos frente a un evaluador basado en Gemini.

El modelo se distribuye en formato ONNX (tamaño de repositorio de 0,1 GB) bajo licencia CC BY 4.0, con la arquitectura ConvNeXt-Tiny de `timm/convnext_tiny.fb_in22k_ft_in1k` como backbone y una capa de salida de 5×3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (`timm/convnext_tiny.fb_in22k_ft_in1k`) con capa de salida 5×3 |
| Parametros totales | no disponible (no se indica el recuento exacto en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (el tag `base_model:quantized` aparece en los metadatos, pero no se detalla el esquema) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX |
| Entrada | Imagen BGR `uint8` de 1×224×224×3 (conversión a RGB y normalización internas) |
| Salida | Probabilidades de forma 1×5×3 (5 posiciones × 3 clases) |
| Posiciones | `P0` (niño delante del conductor), `D` (conductor), `P1`, `P2`, `P3` (pasajeros detrás) |
| Clases | `absent`, `helmet`, `no_helmet` |
| Librería | ONNX Runtime |

## Arquitectura y entrenamiento

El modelo utiliza como backbone ConvNeXt-Tiny preentrenado en ImageNet-22k y ajustado en ImageNet-1k (`timm/convnext_tiny.fb_in22k_ft_in1k`, licencia Apache 2.0), al que se añade una única capa de salida de 5×3 que produce, para cada una de las cinco posiciones del ocupante, una distribución de probabilidad sobre tres clases (ausente, con casco, sin casco). La entrada es un recorte de la motocicleta con todos sus ocupantes, con un margen del 15 % por cada lado, redimensionado a 224×224 con `cv2.INTER_AREA` sin preservar la relación de aspecto.

El entrenamiento se realizó durante 10 épocas con AdamW (learning rate 1e-4, weight decay 0,05), scheduler coseno, batch de 64 y precisión mixta en una GPU T4 (aproximadamente 250 segundos por época). Las aumentaciones aplicadas fueron random resized crop (escala 0,8–1), flip horizontal, color jitter y Gaussian blur. La época seleccionada fue la 4, escogida por la media de F1 en dos decisiones derivadas: "hay algún ocupante sin casco" y "más de 2 ocupantes". El modelo se exportó a ONNX con salidas equivalentes a las del modelo PyTorch sobre el conjunto de validación.

Los datos de entrenamiento provienen del dataset HELMET: 910 clips de 10 segundos de CCTV en 12 ubicaciones de Myanmar (2016, resolución 1920×1080, 10 fps), con anotaciones de caja por motocicleta y estado de casco por posición. Se muestrearon recortes cada 5 frames, solo de cajas de al menos 100 px de altura completamente dentro del frame, obteniendo 33.198 recortes de 6.290 motocicletas para entrenamiento y 4.902 recortes de 850 motocicletas para validación. El reparto siguió `data_split.csv` del dataset original.

## Capacidades

- Clasificación de imágenes en 5 posiciones de ocupante y 3 clases por posición (ausente, con casco, sin casco).
- Derivación de dos decisiones agregadas: existencia de ocupante sin casco y número de ocupantes mayor que 2.
- Procesamiento de recortes de motocicleta extraídos de imágenes de CCTV de tráfico.
- Integración con pipelines de detección (RF-DETR) y seguimiento (McByte) para evaluar cada motocicleta a partir de su mejor vista.
- Compatible con ONNX Runtime, lo que permite despliegue en CPU o GPU sin dependencias de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo "no visible": siempre asigna una de las dos clases de casco, incluso ante cabezas tapadas o borrosas.

## Casos de uso

- Simulación de sistemas de multa electrónica: el modelo se integra en un pipeline con detección y seguimiento para generar alertas de ocupantes sin casco en vídeos de CCTV, con fines didácticos y de evaluación de arquitecturas, tal como propone el autor.
- Evaluación comparativa de pipelines de visión: sirve como clasificador de referencia para medir el impacto de la detección, el seguimiento y la selección de la mejor vista en el rendimiento final del sistema.
- Filtrado previo a un evaluador de mayor coste: el modelo actúa como primera etapa (precisión de 0,683 en el experimento del autor) antes de confirmar con un VLM como Gemini, reduciendo el número de llamadas y los falsos positivos (2,0 % de alarmas falsas en motos conformes).
- Docencia e investigación en seguridad vial: permite reproducir experimentos sobre detección de uso de casco con el dataset HELMET y comparar configuraciones de backbone y aumentaciones.
- Prototipado de aplicaciones de análisis de tráfico: al estar en ONNX, se puede desplegar en servicios ligeros para procesar lotes de recortes y obtener estadísticas agregadas de cumplimiento.
- Validación de modelos de detección de motocicletas: los recortes generados por un detector pueden evaluarse con este clasificador para medir la calidad de las cajas producidas antes de invertir en etiquetado manual.

## Benchmarks y rendimiento

Resultados publicados en la model card (F1 para dos decisiones derivadas):

| Conjunto | F1 sin casco | F1 más de 2 ocupantes |
|---|---|---|
| Validación HELMET (por recorte) | 0,893 | 0,611 |
| Test HELMET (por recorte) | 0,889 | 0,534 |

Resultados en el pipeline de aplicación (1.674 motocicletas del split de test, una vista por motocicleta):

| Evaluador | F1 sin casco | Precisión sin casco | Alarmas falsas en motos conformes | F1 más de 2 ocupantes |
|---|---|---|---|---|
| Solo Gemini | 0,654 | 0,599 | 17,4 % | 0,611 |
| Solo este modelo | 0,678 | 0,683 | 4,8 % | 0,562 |
| Este modelo, luego confirmación con Gemini | 0,704 | 0,770 | 2,0 % | 0,619 |

Los números del pipeline incluyen errores por cambios de ID de seguimiento y por infractores no evaluados, por lo que son inferiores a los resultados por recorte.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del backbone ConvNeXt-Tiny (repo de 0,1 GB en ONNX) se espera un consumo de inferencia muy bajo, apto para GPU de gama baja o CPU.
- GPU recomendadas: el autor entrenó en una GPU T4; la inferencia es viable en cualquier GPU moderna (RTX 4090, A100, H100) sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo actual; el dato concreto de VRAM no está publicado.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se mencionan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: no disponibles; el único dato temporal publicado es el entrenamiento (aproximadamente 250 s por época en T4).

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros clasificadores de casco en la información proporcionada. Como referencia estructural, el modelo se apoya en ConvNeXt-Tiny (`timm/convnext_tiny.fb_in22k_ft_in1k`), un backbone estándar de la familia ConvNeXt de aproximadamente 28 millones de parámetros (dato del backbone, no confirmado para este modelo concreto en la model card). El único punto de comparación empírico publicado es el evaluador basado en Gemini descrito en la sección de benchmarks.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | Clasificador de imagen (ConvNeXt-Tiny + cabeza 5×3) | no disponible | no aplica | CC BY 4.0 | ONNX en Hugging Face |
| Gemini (evaluador de referencia del autor) | VLM propietario | no disponible | no disponible | propietaria | API |
| Otros clasificadores de casco | no disponible | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de ubicación: los clips de test de HELMET provienen de las mismas 12 cámaras que los de entrenamiento, por lo que el rendimiento en cámaras nuevas previsiblemente será peor.
- Sesgo geográfico y temporal: los datos de entrenamiento son de Myanmar en 2016. En una prueba con vídeo público de CCTV de Bandung (2026), el modelo reportó 9 de 70 motocicletas sin casco, de las cuales solo 3 eran correctas, 5 incorrectas (mayoritariamente cascos oscuros o cerrados) y 1 dudosa; tras confirmación con Gemini quedaron 3, todas correctas.
- No existe clase "no visible": el modelo siempre elige entre con casco y sin casco, incluso cuando la cabeza está tapada o borrosa.
- No es una herramienta de sanción: el autor indica explícitamente que solo debe usarse para aprendizaje y simulación, y que cualquier hallazgo requiere un segundo evaluador y revisión humana antes de tomar decisiones.
- Riesgo de alucinación en la clasificación: el modelo puede asignar "sin casco" a cascos oscuros o mal iluminados, como muestra el experimento de Bandung.
- Licencia: CC BY 4.0 permite uso comercial con atribución, pero exige citar también el dataset HELMET y su paper.
- El repositorio contiene solo el modelo, sin imágenes del dataset; no se redistribuye el dataset original.
- El autor del dataset HELMET no participó en la creación de este modelo ni lo recomienda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yomaestro/motorcycle-helmet-classifier
- Backbone: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
- Dataset HELMET: https://osf.io/4pwj8/
- Paper HELMET: Lin, H., Deng, J. D., Albers, D., Siebert, F. W. (2020). "Helmet Use Detection of Tracked Motorcycles Using CNN-Based Multi-Task Learning". IEEE Access, 8, 162073-162084. DOI: 10.1109/ACCESS.2020.3021357
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
