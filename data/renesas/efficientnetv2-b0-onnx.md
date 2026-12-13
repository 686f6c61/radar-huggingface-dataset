# Renesas/EfficientNetV2-B0-ONNX

## Resumen

EfficientNetV2-B0-ONNX es la exportación a formato ONNX FP32 del modelo convolucional EfficientNetV2-B0, publicada por Renesas para su despliegue sobre la plataforma R-Car X5H con acelerador NPU NPX6. El modelo realiza clasificación de imágenes sobre las 1000 clases de ImageNet (ILSVRC2012) con una resolución de entrada de 224 × 224 píxeles. Los pesos originales provienen de MMPreTrain (OpenMMLab) y el grafo ONNX ha sido optimizado con ONNX Optimizer.

Con 7,1 millones de parámetros, se trata de un modelo de visión muy ligero pensado para inferencia en el borde (edge) y en sistemas embebidos automotrices, no para servidores de propósito general. La relevancia de esta publicación es que Renesas distribuye artefactos ya optimizados y medidos sobre su propio hardware, incluyendo benchmarks de latencia y FPS en el NPU NPX6, lo que facilita la integración en pipelines de visión embebida.

El repositorio, además de B0, aloja variantes B1, B2 y B3 como artefactos hermanos, todas medidas con el mismo pipeline de CI (APM50 / `metawaremx_runtime`) sobre el R-Car X5H. La licencia es Apache 2.0 y el pipeline declarado en Hugging Face es `image-classification`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-B0 (CNN, convolucional) |
| Parámetros totales | 7,1 M (7,11 M contados desde los inicializadores del ONNX) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | FP32 en ONNX; conversión automática a INT8 en el runtime del NPU NPX6 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX FP32 (optimizado con ONNX Optimizer) |

## Arquitectura y entrenamiento

EfficientNetV2-B0 es una red neuronal convolucional de la familia EfficientNetV2, diseñada para equilibrar precisión y eficiencia computacional mediante búsqueda de arquitectura neural (NAS) y bloques convolucionales con conexiones residuales. El modelo se entrenó originalmente sobre ImageNet ILSVRC2012 con 1000 clases; los pesos aquí publicados son los checkpoints `efficientnetv2_b0_3rdparty_in1k` de MMPreTrain.

La innovación de esta publicación no está en el entrenamiento sino en el flujo de despliegue: exportación desde MMPreTrain a ONNX FP32, aplicación de pases de optimización de grafo con ONNX Optimizer y ejecución en el NPU NPX6 del R-Car X5H mediante dos rutas de runtime (ONNX Runtime con Execution Provider personalizado y MWMX Runtime), ambas con conversión automática a INT8. No se detalla en la información disponible el número de tokens ni la composición del dataset más allá de ImageNet, ni si hubo ajuste fino posterior.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet (ILSVRC2012).
- Entrada fija de 224 × 224 píxeles en formato de imagen estándar.
- Inferencia optimizada para NPU embebida (NPX6) con cuantización automática a INT8.
- Ejecución mediante ONNX Runtime (con EP personalizado) o MWMX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de lenguaje.
- No incluye modo thinking, visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Clasificación de imágenes en sistemas embebidos automotrices: el modelo se ejecuta en el NPU NPX6 del R-Car X5H con latencias de 1,5–2,4 ms, adecuado para tareas de percepción en cabina o entorno del vehículo.
- Inspección visual en línea de producción: con 480 FPS medidos en un solo núcleo NPU, permite clasificar piezas o detectar defectos en cadenas de fabricación de alta cadencia.
- Preprocesado y filtrado en cámaras inteligentes: al ser un modelo de 7,1 M de parámetros, puede integrarse en el pipeline de captura para etiquetar escenas antes de un análisis más costoso.
- Clasificación de imágenes en dispositivos de borde con recursos limitados: su reducido tamaño y la conversión a INT8 lo hacen viable en hardware con presupuesto energético y de memoria restringido.
- Módulo de referencia para validar el toolchain de Renesas: sirve como caso de prueba para verificar la exportación ONNX, la optimización de grafo y el despliegue en el NPU antes de portar modelos propios.
- Prototipado rápido de aplicaciones de visión en la plataforma X5H: al estar ya medido y optimizado, reduce el tiempo de integración frente a partir de pesos PyTorch sin adaptar.

## Benchmarks y rendimiento

Los benchmarks publicados miden latencia y FPS en el NPU NPX6 del R-Car X5H a 850 MHz. No se han publicado resultados de precisión (top-1/top-5) en la información disponible.

| Fuente | Runtime | Slice | Latencia (ms) | FPS | Tipo |
|---|---|---|---|---|---|
| `x5h_mwmx_npu.yaml` | MWMX | 1 NPU · 1 core · 850 MHz | 2,0818 | 480 | Medido (hil) |
| `x5h_ppa_npu.yaml` | PPA Estimator | 1 NPU · 1 core · 850 MHz | 1,517 | 650 | Estimación |
| `x5h_mwmx_npu_apm50_1core.yaml` | MWMX (APM50 CI) | 1 NPU · 1 core · 850 MHz | 1,739605 | — | Medido (hil) |
| `x5h_mwmx_npu_apm50_12core.yaml` | MWMX (APM50 CI) | 1 NPU · 12 cores · 850 MHz | 2,417156 | — | Medido (hil) |

Variantes hermanas en el mismo repositorio, medidas con el mismo pipeline APM50:

| Modelo | Checkpoint | Parámetros | 1 core (ms) | 12 cores (ms) |
|---|---|---|---|---|
| EfficientNetV2-B1 | `efficientnetv2_b1_3rdparty_in1k` | 8,1 M | 2,897629 | 3,27878 |
| EfficientNetV2-B2 | `efficientnetv2_b2_3rdparty_in1k` | 10,1 M | 4,379195 | 4,300261 |
| EfficientNetV2-B3 | `efficientnetv2_b3_3rdparty_in1k` | 14,4 M | 7,498649 | 6,245134 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en el NPU NPX6 del R-Car X5H, no en GPU de propósito general. El artefacto ONNX FP32 ocupa un espacio muy reducido (el repositorio completo figura como 0,0 GB).
- GPU recomendadas: no aplica para el objetivo declarado; el despliegue está pensado para el NPU NPX6 del R-Car X5H.
- Compatibilidad con GPU de consumo: el ONNX FP32 podría ejecutarse en GPU de consumo mediante ONNX Runtime, pero no se han publicado mediciones en ese escenario.
- Opciones de despliegue: ONNX Runtime con Execution Provider personalizado para el NPU, y MWMX Runtime; ambos con conversión automática a INT8.
- Latencia y throughput: 1,5–2,4 ms por inferencia y hasta 480 FPS medidos en un solo núcleo NPU a 850 MHz (650 FPS en estimación PPA).

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNetV2-B0 (este) | 7,1 M | 224 × 224 | ONNX FP32 | Apache 2.0 | Hugging Face (Renesas) |
| EfficientNetV2-B1 | 8,1 M | no disponible | ONNX | Apache 2.0 | Mismo repositorio |
| EfficientNetV2-B2 | 10,1 M | no disponible | ONNX | Apache 2.0 | Mismo repositorio |
| EfficientNetV2-B3 | 14,4 M | no disponible | ONNX | Apache 2.0 | Mismo repositorio |

No se dispone en la información proporcionada de comparaciones con otros modelos de clasificación de terceros (por ejemplo, ResNet o MobileNet) en las mismas condiciones de hardware.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona y no soporta tool calling ni agentes.
- Entrada fija de 224 × 224 y salida limitada a las 1000 clases de ImageNet; no cubre clases personalizadas sin reentrenamiento.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que el rendimiento predictivo no está verificado en esta ficha.
- Los benchmarks están ligados a un hardware concreto (R-Car X5H, NPU NPX6, 850 MHz) y no son extrapolables a otras plataformas.
- Parte de las mediciones son estimaciones del PPA Estimator, no mediciones reales; conviene distinguirlas.
- Riesgo de sesgo heredado del dataset ImageNet y de las clases predefinidas.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificarse contra los términos de los pesos originales de MMPreTrain y de las dependencias del runtime.
- El repositorio aloja varias variantes bajo un nombre que solo menciona B0; conviene revisar las rutas (`fp32/`, `b1/`, `b2/`, `b3/`) antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/EfficientNetV2-B0-ONNX
- Renesas (sitio corporativo): https://www.renesas.com/en
- Renesas, productos: https://www.renesas.com/en/products
- Renesas, sobre la compañía: https://www.renesas.com/en/about
- Wikipedia (EN): https://en.wikipedia.org/wiki/Renesas_Electronics
- Wikipedia (FR): https://fr.wikipedia.org/wiki/Renesas_Electronics
