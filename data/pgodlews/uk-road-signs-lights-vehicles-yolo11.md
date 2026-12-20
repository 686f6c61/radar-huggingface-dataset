# pgodlews/uk-road-signs-lights-vehicles-yolo11

## Resumen

`uk-road-signs-lights-vehicles-yolo11` es un detector de objetos basado en YOLO11, ajustado por el usuario pgodlews para identificar en una sola pasada señales de tráfico, semáforos y vehículos en vídeo de salpicadero (dashcam) del Reino Unido. El modelo cubre 17 clases repartidas en tres grupos: 8 grupos de señales, 3 tipos de cabezales de semáforo y 6 tipos de vehículo, sustituyendo a tres detectores independientes anteriores del mismo autor.

Se publica en tres variantes de la familia YOLO11 (n, s y m), con 2,6 M, 9,4 M y 20,1 M de parámetros respectivamente, y se distribuye en formato `.pt` de Ultralytics y como exportaciones ONNX a 960×1280 listas para construir motores TensorRT. El entrenamiento se realizó con grabaciones de una única cámara frontal Tesla HW3 a 1280×960 y 36 fps, en carreteras británicas, de día, al atardecer y de noche.

Es relevante para desarrolladores que necesitan un pipeline de percepción vial compacto y de baja latencia sobre hardware modesto, con una sola inferencia por fotograma en lugar de tres. La licencia AGPL-3.0 impone obligaciones importantes para uso comercial o en producto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), detector de una etapa |
| Parámetros totales | 2,6 M (n) / 9,4 M (s) / 20,1 M (m) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (exportaciones ONNX y motores TensorRT mencionados, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de visión; el dominio es el Reino Unido) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics) y `.onnx` (opset 17, entrada 1×3×960×1280, batch 1) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (*finetune*) de `Ultralytics/YOLO11`, un detector de objetos de una etapa con arquitectura convolucional y cuello de agregación multi-escala. Se entrenó para predecir 17 clases en una única pasada: 8 grupos de señales (ids 0–7), 3 tipos de cabezales de semáforo (ids 8–10, alineados con el modelo previo `uk-road-signs-lights-yolo11`) y 6 clases de vehículo (ids 11–16). La resolución de inferencia recomendada es 1280 píxeles.

Los datos de entrenamiento proceden de la cámara frontal de un Tesla HW3 (1280×960, 36 fps) circulando por carreteras del Reino Unido, con condiciones de día, atardecer y noche. El autor indica explícitamente que el vídeo, las etiquetas y el código de construcción del dataset no están publicados. No se detalla el número de tokens ni el volumen exacto de imágenes de entrenamiento, ni si hubo etapas de entrenamiento adicionales más allá del ajuste supervisado estándar de Ultralytics. Se incluye un script `postprocess.py` que implementa un filtro de cajas duplicadas para los vehículos, heredado de `uk-vehicles-yolo11`.

## Capacidades

- Detección de objetos en una sola pasada para 17 clases: 8 grupos de señales de tráfico, 3 tipos de cabezales de semáforo y 6 clases de vehículo.
- Inferencia sobre fotogramas de vídeo de salpicadero a 1280×960, con umbral de confianza recomendado de 0,35.
- Compatibilidad directa con clasificadores auxiliares previos: los ids 0–10 coinciden con `uk-road-signs-lights-yolo11`, de modo que los clasificadores que nombran señales o leen lámparas encendidas funcionan sobre las cajas de este detector sin cambios.
- Exportación a ONNX (opset 17) y construcción de motores TensorRT; el autor reporta equivalencia numérica entre ONNX y `.pt` dentro de 2,6e-5 sobre 12 fotogramas de prueba.
- Postprocesado específico para vehículos mediante `postprocess.py` (filtro de cajas duplicadas).
- No dispone de capacidades de texto, razonamiento, tool calling, agentes ni multilingüismo: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Asistencia a la conducción (ADAS) en vehículos británicos: el detector procesa cada fotograma de la dashcam y devuelve cajas de señales, semáforos y vehículos en una sola inferencia, lo que simplifica el pipeline y reduce la latencia frente a encadenar tres detectores.
- Análisis de flota y telemetría de vehículos comerciales: permite registrar avistamientos de señales y semáforos a lo largo de rutas para auditorías de cumplimiento o mapas de infraestructura, aprovechando que el modelo cubre condiciones diurnas y nocturnas.
- Sistemas de alerta de límite de velocidad o señales de prohibición: las 8 clases de señal y los clasificadores auxiliares compatibles con los ids 0–7 permiten identificar el tipo concreto de señal a partir de la caja detectada.
- Detección de semáforos en intersecciones: las 3 clases de cabezal (ids 8–10) y el clasificador de lámpara encendida asociado permiten construir lógica de parada/marcha en cruces urbanos.
- Conteo y clasificación de tráfico: las 6 clases de vehículo (coches, furgonetas, camiones, autobuses, etc.) permiten estimar composición de tráfico en grabaciones de carretera sin necesidad de un segundo modelo.
- Despliegue en dispositivos embebidos: la variante `unified17-v2-n` (2,6 M de parámetros, 6 MB) está pensada para hardware con recursos limitados, y las exportaciones ONNX permiten generar motores TensorRT para GPUs de borde.
- Procesado por lotes de vídeo archivado: con la variante `s` (9,4 M de parámetros) se obtiene aproximadamente el doble de velocidad de motor que con `m` a costa de una ligera pérdida de precisión, adecuada para analizar grandes volúmenes de grabaciones offline.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card. Todos los conjuntos de prueba están etiquetados automáticamente y no están publicados; las métricas figuran como no verificadas (`verified: false`).

| Conjunto de prueba | Variante | mAP50 | mAP50-95 |
|---|---|---:|---:|
| Señales, 8 clases (742 fotogramas, 1.406 cajas) | `unified17-v2-m` | 0,869 | 0,685 |
| Señales, 8 clases | `unified17-v2-s` | 0,853 | 0,676 |
| Señales, 8 clases | `unified17-v2-n` | 0,830 | 0,640 |
| Semáforos, 3 clases (570 fotogramas, 1.907 cajas) | `unified17-v2-m` | 0,727 | 0,584 |
| Semáforos, 3 clases | `unified17-v2-s` | 0,699 | 0,562 |
| Semáforos, 3 clases | `unified17-v2-n` | 0,680 | 0,529 |
| Vehículos, 6 clases (validación, 3.760 fotogramas, 5.359 cajas) | `unified17-v2-m` | 0,808 | 0,665 |
| Vehículos, 6 clases | `unified17-v2-s` | 0,802 | 0,651 |
| Vehículos, 6 clases | `unified17-v2-n` | 0,772 | 0,616 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (6 MB, 19 MB y 41 MB para n, s y m) y la resolución de entrada 960×1280, el consumo es reducido y cabe con holgura en cualquier GPU con unos pocos GB de memoria.
- GPU recomendadas: no especificadas por el autor. Las exportaciones ONNX están orientadas a construir motores TensorRT, lo que apunta a GPUs NVIDIA (Jetson, RTX, A100/H100 según el despliegue).
- Compatibilidad con GPU de consumo: sí; las tres variantes son lo bastante pequeñas para ejecutarse en GPUs de consumo actuales, y la variante `n` está pensada para dispositivos pequeños.
- Opciones de despliegue: Ultralytics (`.pt`), ONNX Runtime (`.onnx`), TensorRT (a partir de las exportaciones ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput: no se publican cifras concretas. El autor indica únicamente que la variante `s` ofrece aproximadamente el doble de velocidad de motor que `m`.

## Comparativa con modelos similares

| Modelo | Parámetros | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `uk-road-signs-lights-vehicles-yolo11` (este) | 2,6 M / 9,4 M / 20,1 M | 17 (señales, semáforos, vehículos) | 960×1280 | AGPL-3.0 | Hugging Face |
| `uk-road-signs-lights-yolo11` (mismo autor) | no disponible | 11 (señales y semáforos) | no disponible | AGPL-3.0 (según repo del autor) | Hugging Face |
| `uk-vehicles-yolo11` (mismo autor) | no disponible | 6 (vehículos) | no disponible | AGPL-3.0 (según repo del autor) | Hugging Face |
| `Ultralytics/YOLO11` (modelo base) | 2,6 M / 9,4 M / 20,1 M | 80 (COCO) | configurable | AGPL-3.0 | Hugging Face / GitHub |

La ventaja principal frente a los detectores previos del mismo autor es la unificación en una sola pasada y la compatibilidad de ids con los clasificadores auxiliares ya existentes. Frente al YOLO11 base de COCO, este modelo está especializado en el dominio británico de carretera y cubre clases que COCO no distingue (tipos de señal, cabezales de semáforo).

## Limitaciones y advertencias

- Sesgo de dominio: todo el entrenamiento proviene de una única cámara (Tesla HW3) y de carreteras del Reino Unido; el rendimiento fuera de ese dominio (otras cámaras, otros países, otras condiciones de iluminación) no está validado.
- Datos no publicados: el vídeo, las etiquetas y el código de construcción del dataset no están disponibles, lo que impide reproducir el entrenamiento o auditar la composición de los datos.
- Etiquetado automático: los conjuntos de prueba están etiquetados por máquina y las métricas figuran como no verificadas, por lo que deben tomarse como indicativas.
- Riesgo de falsos negativos y cajas débiles: el propio autor señala en los ejemplos que algunos cabezales y señales lejanos reciben cajas con confianza inferior a 0,6 y que el desenfoque de movimiento degrada la detección.
- Licencia AGPL-3.0: impone obligaciones de liberación de código fuente derivado en caso de distribución o de ofrecer el servicio en red; es un caveat relevante para uso comercial o en producto propietario.
- Sin datos de cuantización publicados: no se documentan variantes INT8 o FP16 ni su impacto en precisión.
- Ausencia de benchmarks comparativos con otros detectores: no hay comparación directa con modelos externos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/uk-road-signs-lights-vehicles-yolo11
- Detector previo de señales y semáforos: https://huggingface.co/pgodlews/uk-traffic-signs-yolo11
- Detector previo de semáforos: https://huggingface.co/pgodlews/uk-traffic-lights-yolo11
- Detector combinado previo de señales y semáforos: https://huggingface.co/pgodlews/uk-road-signs-lights-yolo11
- Detector previo de vehículos: https://huggingface.co/pgodlews/uk-vehicles-yolo11
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Repositorio Ultralytics (YOLO11): https://github.com/ultralytics/ultralytics
