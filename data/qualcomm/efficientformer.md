# qualcomm/EfficientFormer

## Resumen

EfficientFormer es un modelo de clasificación de imágenes basado en vision transformer, originalmente desarrollado por Snap Research y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con aceleración NPU de Qualcomm (Snapdragon y Dragonwing). El repositorio de Hugging Face contiene los artefactos pre-exportados (ONNX, QNN_DLC y TFLite) junto con las métricas de latencia y memoria medidas sobre hardware Qualcomm mediante AI Hub Workbench.

El checkpoint incluido en este repositorio es `efficientformer_l1_300d`, con 12,3 millones de parámetros, entrada de 224x224 píxeles y un tamaño de 46,9 MB en precisión float (12,2 MB en cuantización w8a16). Está pensado para clasificación de imágenes del dataset ImageNet y para ejecutarse íntegramente en la NPU del dispositivo, con latencias por debajo del milisegundo en las plataformas más recientes.

Su relevancia actual radica en que ejemplifica el flujo de despliegue de modelos de visión en el borde (edge): un transformer ligero compilado y cuantizado para NPU, con artefactos listos para producción y métricas reproducibles por chipset. No es un modelo de lenguaje ni un modelo generativo, sino un clasificador de imágenes de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (EfficientFormer, checkpoint efficientformer_l1_300d) |
| Parametros totales | 12,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); PyTorch en el repositorio |

## Arquitectura y entrenamiento

EfficientFormer es una familia de vision transformers diseñada para eficiencia en dispositivos de borde, que combina bloques de atención con operaciones tipo convolución para reducir el coste computacional manteniendo la capacidad de modelado global. El checkpoint empaquetado corresponde a la variante L1 con destilación de 300 épocas (`efficientformer_l1_300d`), según la nomenclatura del repositorio original de Snap Research.

La model card no detalla la composición del dataset de entrenamiento ni si hubo fases de ajuste fino adicionales más allá del entrenamiento estándar sobre ImageNet. La innovación técnica relevante en este repositorio no está en el entrenamiento, sino en el pipeline de despliegue: exportación a ONNX, QNN_DLC y TFLite, compilación con Qualcomm AI Hub Workbench (QAIRT 2.51) y cuantización w8a16, con profiling sobre NPU de cada chipset.

## Capacidades

- Clasificación de imágenes de 224x224 píxeles sobre las clases de ImageNet.
- Ejecución acelerada en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS8450, QCS8550, entre otros).
- Inferencia de muy baja latencia (desde 0,458 ms en Snapdragon 8 Elite Gen 5 en w8a16).
- Consumo de memoria contenido (rangos de pico declarados entre 1 MB y 92 MB según chipset y precisión).
- Exportación personalizable con la librería Qualcomm AI Hub Models (pesos ajustados, formas de entrada, dispositivo y runtime objetivo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Clasificación de imágenes en tiempo real en smartphones: el modelo se ejecuta en la NPU con latencias inferiores a 1 ms en Snapdragon 8 Elite, lo que permite clasificar fotogramas de cámara sin afectar al consumo de batería.
- Etiquetado automático de fotos en galería local: al ser un modelo de 12,3 M de parámetros y 12,2 MB en w8a16, cabe en el almacenamiento del dispositivo y permite categorizar imágenes sin enviar datos a la nube.
- Moderación de contenido visual en el borde: clasificación previa de imágenes antes de subirlas a un servicio, reduciendo tráfico y preservando la privacidad del usuario.
- Preprocesado en pipelines de visión por computador: uso como extractor/clasificador rápido en la primera etapa de un sistema mayor (por ejemplo, filtrar imágenes candidatas antes de un modelo más pesado).
- Aplicaciones industriales con Qualcomm Dragonwing: despliegue en cámaras inteligentes y gateways IoT con chipset IQ-8275 o IQ-9075, donde la inferencia en NPU a 1,1-1,4 ms permite procesar múltiples flujos de vídeo.
- Prototipado y evaluación de despliegue en borde: gracias a los artefactos ONNX/TFLite/QNN_DLC y a las métricas publicadas, sirve como referencia para medir el rendimiento de la NPU de un dispositivo antes de invertir en un modelo mayor.
- Investigación en eficiencia de transformers de visión: el checkpoint L1 destilado es un punto de partida habitual para experimentos de compresión, cuantización y destilación.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1/top-5 en ImageNet). Sí incluye métricas de latencia y memoria por chipset. Extracto representativo:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,574 | 0-46 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 0,458 | 0-68 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 0,510 | 1-44 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,551 | 2-2 | NPU |
| Snapdragon 8 Gen 3 | ONNX | float | 0,831 | 0-81 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 4,979 | 1-83 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 1,088 | 0-5 | NPU |
| Dragonwing IQ-9075 | ONNX | w8a16 | 1,285 | 0-4 | NPU |

No se han publicado resultados de benchmarks de precisión (exactitud de clasificación) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está diseñado para ejecutarse en NPU integrada. El tamaño de pesos es de 46,9 MB en float y 12,2 MB en w8a16.
- Memoria pico observada en profiling: entre 1 MB y 92 MB según chipset y precisión (ver tabla de rendimiento).
- GPU/dispositivos recomendados: chipsets Qualcomm Snapdragon 8 Gen 1/3, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450 y QCS8550.
- Cabe en cualquier dispositivo Qualcomm moderno con NPU; no requiere GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QAIRT 2.51 (QNN_DLC), TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia: desde 0,458 ms (w8a16, Snapdragon 8 Elite Gen 5) hasta 4,979 ms (float, Snapdragon 8 Gen 1). Throughput no declarado explícitamente, pero implicado por las latencias sub-milisegundo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros clasificadores de visión (por ejemplo, MobileNet, ViT-B/16 o DeiT) en términos de precisión. La comparación solo puede hacerse a nivel de despliegue:

| Modelo | Parametros | Entrada | Licencia | Despliegue en NPU Qualcomm |
|---|---|---|---|---|
| EfficientFormer L1 (este repo) | 12,3 M | 224x224 | Apache 2.0 | Sí, artefactos pre-exportados |
| EfficientFormer L1 (original Snap) | 12,3 M | 224x224 | Apache 2.0 | No (requiere exportación) |
| Otros clasificadores de visión | no disponible | no disponible | no disponible | no disponible |

No disponible para comparativas de precisión frente a alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes; no genera texto ni soporta interacción conversacional.
- No se han publicado métricas de exactitud (top-1/top-5) en la model card, por lo que no se puede evaluar su calidad predictiva a partir de esta información.
- El repositorio está optimizado para hardware Qualcomm; su uso en otras plataformas requiere exportación manual y puede no aprovechar la NPU.
- La cuantización w8a16 puede degradar ligeramente la precisión frente a float; no se documenta la magnitud de esa degradación.
- Riesgo de sesgo heredado del dataset ImageNet (clases limitadas y desbalanceadas, sesgos culturales y de representación).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los artefactos derivados y del SDK QAIRT.
- No apto para tareas fuera de la clasificación de imágenes (detección, segmentación, OCR, etc.) sin reentrenamiento.
- El tamaño del repositorio (1,3 GB) incluye múltiples artefactos; conviene descargar solo el formato necesario para el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/EfficientFormer
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/efficientformer
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/efficientformer
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Implementación original de EfficientFormer (Snap Research): https://github.com/snap-research/EfficientFormer
- Paper de EfficientFormer (arXiv:2212.08059): https://arxiv.org/abs/2212.08059
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
