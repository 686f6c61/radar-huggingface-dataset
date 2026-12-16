# pgodlews/uk-vehicles-yolo11

## Resumen

`pgodlews/uk-vehicles-yolo11` es una familia de cuatro detectores de objetos YOLO11 (variantes `n`, `s`, `m` y `l`) ajustados por el usuario pgodlews para detectar vehículos en vídeo de salpicadero del Reino Unido. El modelo resuelve un problema concreto: la detección de vehículos en condiciones de conducción reales británicas (carretera, día, crepúsculo y noche) con seis clases diferenciadas —coche, furgoneta, autobús, camión, motocicleta y bicicleta— en lugar de la clase genérica "vehicle" de los detectores genéricos.

La arquitectura subyacente es YOLO11 de Ultralytics, una red neuronal convolucional de una etapa para detección de objetos, reentrenada sobre 3.760 fotogramas etiquetados de forma automática (machine-labelled) a 1280 px. El repositorio incluye los pesos en formato PyTorch (`.pt`) y exportaciones ONNX a 960×1280 para construir motores TensorRT, lo que facilita el despliegue en dispositivos embebidos y sistemas de visión en vehículo.

Es relevante porque cubre un nicho poco atendido: la clasificación fina de vehículos en contexto británico con datos de una cámara frontal Tesla HW3, y porque el autor documenta con transparencia las métricas, los errores conocidos y el proceso de etiquetado. La licencia AGPL-3.0 es, sin embargo, una restricción importante para uso comercial propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (CNN de una etapa para detección de objetos, Ultralytics) |
| Parametros totales | 2,6 M (`n`), 9,4 M (`s`), 20,1 M (`m`), 25,3 M (`l`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se incluyen exportaciones ONNX; TensorRT implica cuantización FP16/INT8 opcional) |
| Idiomas soportados | No disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` y ONNX (opset 17, entrada 1×3×960×1280, batch 1) |
| Tamano del repositorio | 0,3 GB |
| Clases | 6: `car`, `van`, `bus`, `lorry`, `motorcycle`, `bicycle` |
| Resolución de entrenamiento | 1280 px (entrada 1280×960) |
| Librería | Ultralytics |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11 de Ultralytics, una arquitectura de detección de objetos de una etapa que combina un backbone convolucional con un cuello de agregación de características y una cabeza de predicción densa. Se han publicado cuatro variantes de distinto tamaño (`n`, `s`, `m`, `l`) entrenadas sobre los mismos datos a 1280 px, lo que permite elegir el equilibrio entre precisión y velocidad según el hardware de despliegue.

Los datos de entrenamiento proceden de vídeo de una única cámara frontal Tesla HW3 (1280×960 a 36 fps) grabado en carreteras del Reino Unido, en condiciones de día, crepúsculo y noche. El autor indica que ninguna caja de entrenamiento se dibujó a mano: otros modelos propusieron y nombraron cada vehículo y una persona revisó muestras. El conjunto de validación tiene 3.760 fotogramas y 5.359 cajas, etiquetado automáticamente y no publicado. El vídeo, las etiquetas y el código de generación no se han publicado. No se documenta el uso de RLHF/DPO (no aplica a un detector) ni innovaciones técnicas adicionales más allá del ajuste fino y la exportación a ONNX/TensorRT.

## Capacidades

- Detección de objetos en imágenes y vídeo con seis clases de vehículos: `car`, `van`, `bus`, `lorry`, `motorcycle` y `bicycle`.
- Detección de vehículos en movimiento y estacionados, con cajas que incluyen al conductor en motocicletas y bicicletas.
- Funcionamiento en condiciones de día, crepúsculo y noche (según los datos de entrenamiento).
- Exportación a ONNX y construcción de motores TensorRT para inferencia acelerada.
- Postprocesado incluido (`postprocess.py`) para filtrar cajas duplicadas anidadas o solapadas a IoU ≥ 0,6.
- No dispone de tool calling, generación de texto, razonamiento multilingüe ni capacidades de agente: es un modelo puramente de visión.

## Casos de uso

- **Análisis de flotas y telemetría de conducción**: procesar vídeo de salpicadero para contar y clasificar vehículos por tipo (coches, furgonetas, camiones) en carreteras británicas, usando la variante `m` o `l` a 1280 px para maximizar la precisión en la clasificación fina.
- **Sistemas de asistencia a la conducción (ADAS) en vehículo**: desplegar la variante `n` o `s` exportada a ONNX/TensorRT en hardware embebido con presupuesto de cómputo limitado, aprovechando que `s` es aproximadamente el doble de rápida que `m` en el motor (1,5× de extremo a extremo).
- **Auditoría de tráfico y estudios de movilidad**: extraer estadísticas de composición del tráfico (proporción de furgonetas, camiones, bicicletas) a partir de grabaciones de carretera, combinando las detecciones a lo largo del tiempo para estabilizar la clase de cada vehículo.
- **Detección de vehículos en aparcamientos y vías urbanas**: identificar vehículos estacionados y en circulación en imágenes de cámaras fijas o móviles, con el filtro `clean_detections()` para eliminar cajas duplicadas en vehículos cercanos.
- **Investigación en visión por computador aplicada al Reino Unido**: usar el modelo como línea base para experimentos de detección fina de vehículos en contexto británico, dado que el autor documenta métricas y errores conocidos de forma transparente.
- **Integración en pipelines de vídeo con seguimiento**: combinar el detector con un tracker (por ejemplo, ByteTrack) y votar la clase más frecuente por trayectoria, tal como recomienda el autor para resolver la inestabilidad entre `van`/`lorry` y `car`/`van` fotograma a fotograma.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validación `uk-vehicles-vd-v4-val` (3.760 fotogramas, 5.359 cajas, etiquetado automático, no publicado), 6 clases:

| Variante | Parametros | mAP50 | mAP50-95 |
|---|---:|---:|---:|
| `vd-v4-n` (YOLO11n) | 2,6 M | 0,782 | 0,621 |
| `vd-v4-s` (YOLO11s) | 9,4 M | 0,801 | 0,648 |
| `vd-v4-m` (YOLO11m) | 20,1 M | 0,809 | 0,664 |
| `vd-v4-l` (YOLO11l) | 25,3 M | 0,817 | 0,669 |

El autor señala que la ventaja de `l` sobre `m` es menor que el ruido de reentrenamiento y que `l` es aproximadamente un 30 % más lento que `m`. No se han publicado resultados de benchmarks en la información disponible más allá de estos datos del model-index.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Como referencia orientativa para un detector YOLO11 de 2,6 M a 25,3 M de parámetros, la inferencia en FP32 requiere del orden de 1 a 4 GB de VRAM según la variante y el tamaño de lote, pero el autor no proporciona cifras concretas.
- **GPU recomendadas**: no disponible en la información proporcionada. El repositorio menciona TensorRT y exportaciones ONNX, lo que sugiere despliegue en GPU NVIDIA, pero no se listan modelos concretos (A100, H100, RTX 4090, etc.).
- **Consumer GPU**: no disponible. Las variantes `n` y `s` están pensadas para "dispositivos pequeños" según el autor, pero no se especifica qué GPU consumer las soporta.
- **Opciones de despliegue**: Ultralytics (PyTorch), ONNX Runtime (opset 17, entrada 1×3×960×1280, batch 1) y TensorRT a partir de las exportaciones ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- **Latencia y throughput**: no disponible. El autor solo indica comparativas relativas: `s` es aproximadamente el doble de rápida que `m` en el motor (1,5× de extremo a extremo) y `l` es aproximadamente un 30 % más lenta que `m`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pgodlews/uk-vehicles-yolo11` | YOLO11 finetune | 2,6 M – 25,3 M | 6 vehículos UK | AGPL-3.0 | Hugging Face |
| `pgodlews/uk-road-signs-lights-vehicles-yolo11` | YOLO11 finetune (repo hermano) | No disponible | 6 vehículos + señales UK + semáforos | No disponible | Hugging Face |
| YOLO11 base (Ultralytics/YOLO11) | YOLO11 preentrenado | 2,6 M – 25,3 M | 80 clases COCO (incluye "car", "bus", "truck", "motorcycle", "bicycle") | AGPL-3.0 | Ultralytics / Hugging Face |

El repo hermano añade señales de tráfico y semáforos del Reino Unido en una sola pasada, pero no se dispone de sus parámetros ni licencia en la información proporcionada. YOLO11 base cubre clases genéricas de COCO y no distingue furgonetas de camiones ni está ajustado a datos británicos. No se dispone de comparativas con otros detectores especializados en vehículos UK en la información disponible.

## Limitaciones y advertencias

- **Licencia AGPL-3.0**: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere evaluar el cumplimiento o negociar una licencia alternativa con Ultralytics. Es una restricción importante para producción.
- **Datos de entrenamiento no publicados**: el vídeo, las etiquetas y el código de generación no están disponibles, lo que limita la reproducibilidad y la auditoría del conjunto de datos.
- **Etiquetado automático**: las cajas de entrenamiento y validación fueron generadas por otros modelos y solo revisadas por muestras, lo que puede introducir sesgos y errores sistemáticos.
- **Dominio muy restringido**: entrenado con vídeo de una única cámara frontal Tesla HW3 en carreteras del Reino Unido; el rendimiento fuera de ese dominio (otras cámaras, otros países, otras condiciones de iluminación) no está garantizado.
- **Resolución fija**: los modelos se entrenaron y validaron a 1280 px sobre fotogramas de 1280×960; usar otra resolución puede degradar la precisión.
- **Cajas duplicadas**: vehículos cercanos pueden recibir dos cajas (una furgoneta como `van` y `lorry`, un ciclista como bicicleta completa y parcial); se recomienda aplicar `clean_detections()`.
- **Inestabilidad temporal en vídeo**: la clase `van` frente a `lorry` y `car` frente a `van` cambia entre fotogramas en algunos vehículos; el autor recomienda combinar respuestas a lo largo del tiempo con un tracker.
- **Riesgo de alucinación**: no aplica en el sentido de un modelo de lenguaje, pero sí existe riesgo de detecciones falsas de baja confianza (el autor muestra ejemplos de cajas `lorry` solapadas en tráfico lejano y una caja `van` débil sobre varios vehículos estacionados).
- **Sin capacidades lingüísticas ni de agente**: no es un modelo de lenguaje; no soporta tool calling, razonamiento multi-paso ni generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/uk-vehicles-yolo11
- Repositorio hermano (señales, semáforos y vehículos UK): https://huggingface.co/pgodlews/uk-road-signs-lights-vehicles-yolo11
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
