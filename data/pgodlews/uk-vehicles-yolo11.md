# pgodlews/uk-vehicles-yolo11

## Resumen

`uk-vehicles-yolo11` es un detector de objetos basado en la familia YOLO11 de Ultralytics, afinado por el usuario pgodlews para detectar vehículos en vídeo de salpicadero (dashcam) grabado en carreteras del Reino Unido. El modelo clasifica seis categorías: coche, furgoneta, autobús, camión, motocicleta y bicicleta, cada una como clase independiente.

Se publica en cuatro tamaños (n, s, m y l) entrenados sobre los mismos datos a 1280 px, lo que permite elegir el equilibrio entre precisión y velocidad según el dispositivo de despliegue. Los pesos están disponibles en formato PyTorch (`.pt`) y exportados a ONNX con entrada fija de 1×3×960×1280, pensados para construir motores TensorRT.

Su relevancia radica en la especialización: frente a detectores genéricos como COCO, está ajustado a condiciones reales de conducción británica (día, crepúsculo y noche) y distingue clases que suelen confundirse (furgoneta frente a camión, coche frente a furgoneta). El repositorio incluye además un filtro de posprocesado (`postprocess.py`) para eliminar cajas duplicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11 (familia Ultralytics), detector de objetos de una etapa |
| Parámetros totales | 2,6 M (n) / 9,4 M (s) / 20,1 M (m) / 25,3 M (l) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible (se ofrecen pesos PyTorch y exportaciones ONNX; cuantización no documentada) |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (opset 17, entrada 1×3×960×1280, batch 1) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 de Ultralytics, un detector de objetos de una sola etapa con backbone y neck de tipo convolutional y cabeza de detección. Se trata de un ajuste fino (finetune) sobre los pesos oficiales `Ultralytics/YOLO11`, no de un entrenamiento desde cero.

Los datos de entrenamiento provienen de vídeo grabado con la cámara frontal de un Tesla HW3 (1280×960 a 36 fps) circulando por carreteras del Reino Unido, en condiciones de día, crepúsculo y noche. El autor indica que ninguna caja de entrenamiento fue dibujada a mano: otros modelos propusieron y etiquetaron cada vehículo y una persona revisó muestras. El conjunto de validación consta de 3.760 fotogramas y 5.359 cajas, etiquetado automáticamente y no publicado. El vídeo, las etiquetas y el código de construcción del dataset tampoco se publican. No se documenta el número total de tokens ni el uso de RLHF/DPO (no aplica a un detector).

Como innovación práctica, el repositorio incluye `postprocess.py`, un filtro que elimina cajas anidadas de la misma clase y cajas solapadas con IoU ≥ 0,6 respecto a una de mayor confianza. El autor reporta que, sobre tres clips reservados (2.699 fotogramas), el modelo por sí solo ya producía un 24 % menos de duplicados que la versión anterior.

## Capacidades

- Detección de objetos en imágenes y vídeo con seis clases de vehículos: `car`, `van`, `bus`, `lorry`, `motorcycle` y `bicycle`.
- Inclusión del conductor dentro de la caja en motocicletas y bicicletas.
- Detección de vehículos en movimiento y estacionados, en condiciones de día, crepúsculo y noche.
- Exportación a ONNX para despliegue con TensorRT y otras runtimes.
- Filtrado de detecciones duplicadas mediante el script `postprocess.py`.
- No dispone de tool calling, generación de texto, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión puro).

## Casos de uso

- Análisis de flotas y telemetría de conducción: procesar vídeo de dashcam para contar y clasificar vehículos por tipo en trayectos, usando el tamaño `s` o `n` para ejecución en tiempo real a bordo.
- Sistemas de asistencia a la conducción (ADAS) en prototipos: detección de vehículos cercanos con `vd-v4-m` a 1280 px, combinando detecciones entre fotogramas para estabilizar la clase (el autor recomienda votar la clase más frecuente por vehículo rastreado).
- Auditoría de infraestructura viaria: estimación de volumen y composición del tráfico (proporción de camiones, autobuses, motos y bicicletas) a partir de grabaciones de cámaras fijas o móviles en carreteras británicas.
- Investigación de siniestros y análisis forense de vídeo: localización y clasificación de vehículos en fotogramas concretos con las coordenadas de caja y la confianza.
- Detección de ciclistas y motociclistas para estudios de seguridad vial: el modelo incluye al conductor dentro de la caja, lo que facilita el conteo de usuarios vulnerables.
- Despliegue en dispositivos embebidos: la variante `vd-v4-n` (2,6 M de parámetros, 6 MB) permite inferencia en hardware limitado, y las exportaciones ONNX facilitan la construcción de motores TensorRT en Jetson u otras plataformas.
- Integración con el repositorio hermano `uk-road-signs-lights-vehicles-yolo11` para detección conjunta de vehículos, señales y semáforos en una sola pasada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validación `uk-vehicles-vd-v4-val` (3.760 fotogramas, 5.359 cajas, etiquetado automático, no publicado). Métricas no verificadas (`verified: false`).

| Variante | mAP50 (6 clases) | mAP50-95 (6 clases) |
|---|---:|---:|
| vd-v4-n (YOLO11n) | 0,782 | 0,621 |
| vd-v4-s (YOLO11s) | 0,801 | 0,648 |
| vd-v4-m (YOLO11m) | 0,809 | 0,664 |
| vd-v4-l (YOLO11l) | 0,817 | 0,669 |

El autor señala que la diferencia entre `m` y `l` es menor que el ruido de reentrenamiento, y que `l` es aproximadamente un 30 % más lento que `m`. La variante `s` ofrece unas 1,5 veces la velocidad de `m` de extremo a extremo (el doble en velocidad de motor). Las exportaciones ONNX coinciden con los `.pt` en salida bruta dentro de 3,4e-5 sobre 12 fotogramas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Por el tamaño de los pesos (6 MB a 51 MB), la huella en memoria es reducida y el cuello de botella será la resolución de entrada (1280 px) y el tamaño de lote.
- GPU recomendadas: no se indican modelos concretos. Las exportaciones ONNX están pensadas para construir motores TensorRT, lo que sugiere despliegue en GPU NVIDIA (por ejemplo, Jetson o GPUs de datacenter/consumo con soporte TensorRT).
- Cabe en GPU de consumo: sí, con toda probabilidad, dado que el modelo más grande tiene 25,3 M de parámetros y 51 MB en disco; no obstante, la información no especifica GPUs concretas compatibles.
- Opciones de despliegue: Ultralytics (`.pt`), ONNX Runtime, TensorRT (a partir de los ONNX incluidos). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput: no disponible. Solo se indica comparativamente que `s` es aproximadamente 1,5 veces más rápido que `m` de extremo a extremo y que `l` es un 30 % más lento que `m`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. Como referencia interna, la comparativa entre las cuatro variantes del propio modelo es la siguiente:

| Variante | Parámetros | Tamaño | mAP50 | mAP50-95 | Notas |
|---|---:|---:|---:|---:|---|
| vd-v4-n | 2,6 M | 6 MB | 0,782 | 0,621 | Para dispositivos pequeños; inferior en todas las clases |
| vd-v4-s | 9,4 M | 19 MB | 0,801 | 0,648 | ~1,5× más rápido que `m` de extremo a extremo |
| vd-v4-m | 20,1 M | 41 MB | 0,809 | 0,664 | Opción por defecto |
| vd-v4-l | 25,3 M | 51 MB | 0,817 | 0,669 | Mejores puntuaciones; ~30 % más lento que `m` |

Alternativas de la misma categoría (otros detectores de vehículos o YOLO11 genérico): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: todo el entrenamiento proviene de una única cámara (Tesla HW3 frontal) y de carreteras del Reino Unido; el rendimiento puede degradarse con otras cámaras, alturas de montaje, países o condiciones de iluminación no representadas.
- Riesgo de alucinación: como detector, puede generar falsos positivos y cajas duplicadas; el autor documenta cajas de baja confianza que abarcan varios vehículos o solapamientos en tráfico lejano.
- Confusión entre clases: furgoneta frente a camión y coche frente a furgoneta cambian de fotograma a fotograma en algunos vehículos; se recomienda rastrear y votar la clase más frecuente en vídeo.
- Limitación de resolución: los modelos se entrenaron y validaron a 1280 px sobre fotogramas de 1280×960; usar otra resolución puede afectar al rendimiento.
- Restricciones de licencia: AGPL-3.0. El uso comercial en productos o servicios en red puede obligar a liberar el código fuente bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en producción.
- Datos no publicados: el vídeo, las etiquetas y el código de construcción del dataset no están disponibles, lo que impide reproducir el entrenamiento o auditar la calidad del etiquetado automático.
- Métricas no verificadas: los resultados de benchmarks están declarados por el autor con `verified: false` y sobre un conjunto de validación no publicado.
- El repositorio contiene únicamente pesos y mediciones; no se documenta el proceso de cuantización ni el soporte para otros formatos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/uk-vehicles-yolo11
- Repositorio hermano (vehículos, señales y semáforos): https://huggingface.co/pgodlews/uk-road-signs-lights-vehicles-yolo11
- Modelo base: Ultralytics/YOLO11 (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio de código o demos adicionales: no disponibles en la información proporcionada.
