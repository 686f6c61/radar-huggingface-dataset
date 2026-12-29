# shadow-cann/hispark-modelzoo-resnet50

## Resumen

ResNet50 es una red neuronal convolucional de tipo residual (Residual Network) ampliamente utilizada en clasificación de imágenes y como backbone en tareas de visión por computador. Esta ficha documenta el repositorio `shadow-cann/hispark-modelzoo-resnet50`, un espejo del model zoo de HiSilicon (HiSpark) que distribuye ResNet50 en formato ONNX y modelos compilados (`.om`) para aceleradores NPU de HiSilicon, orientados a OpenHarmony y Linux.

El modelo tiene 25,530 millones de parámetros y una carga computacional de 8,235 GFLOPs con entrada de 224x224 píxeles. La relevancia de este repositorio no reside en el modelo en sí —ResNet50 es una arquitectura clásica de 2015— sino en que proporciona artefactos ya compilados para las NPU Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610, lo que permite desplegar clasificación de imágenes en dispositivos embebidos con OpenHarmony sin necesidad de recompilar.

La model card indica explícitamente que el modelo es "solo para aprendizaje" (学习/学习评估), y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso experimental o de referencia más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (red convolucional residual) |
| Parametros totales | 25,530 M (25.530M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224) |
| Tipos de cuantizacion | A8W8 (int8 pesos y activaciones), FP16 |
| Idiomas soportados | zh (etiqueta del repositorio; no aplica a visión) |
| Licencia | no disponible en el repo; referencia a licencia de torchvision v0.14.0 |
| Formato de pesos | ONNX, `.om` (modelos compilados para NPU HiSilicon) |
| Entrada | 224x224 píxeles |
| Carga computacional | 8,235 GFLOPs |
| Plataformas soportadas | OpenHarmony, Linux |
| Aceleradores objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Tarea | Clasificación de imágenes |

## Arquitectura y entrenamiento

ResNet50 es una red convolucional residual introducida en el paper *Deep Residual Learning for Image Recognition* (He et al., 2015). Su elemento distintivo son las conexiones residuales (skip connections) que permiten entrenar redes de hasta 50 capas sin degradación del gradiente. La arquitectura estándar consta de una convolución inicial 7x7, seguida de cuatro etapas de bloques residuales (bottleneck) con 3, 4, 6 y 3 bloques respectivamente, y una capa fully connected final para clasificación.

No se dispone de información sobre el proceso de entrenamiento específico de esta copia: la model card no detalla número de tokens, composición del dataset, ni si hubo ajuste fino o RLHF (no aplica en visión). El repositorio incluye tres artefactos compilados: `resnet50_3403_svp_nnn` en A8W8, `resnet50_3403_nnn` en FP16 y `ResNet50_610_SVPNNN` en A8W8. La compilación a `.om` implica un proceso de conversión y optimización para el compilador de NPU de HiSilicon (CANN), con cuantización a int8 en los modelos A8W8.

## Capacidades

- Clasificación de imágenes con entrada de 224x224 píxeles.
- Extracción de características como backbone para tareas de visión (detección, segmentación) siempre que se recorte la cabeza de clasificación.
- Inferencia en NPU HiSilicon con modelos precompilados (`.om`) para A8W8 y FP16.
- Ejecución en OpenHarmony y Linux.
- Exportación en ONNX para integración en pipelines de inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un modelo puramente visual de clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos con OpenHarmony: el modelo compilado en `.om` para Hi3516CV610 permite ejecutar inferencia en NPU de bajo consumo sin dependencias de framework pesado.
- Validación de pipelines de conversión a NPU: los tres artefactos (A8W8 y FP16 para distintas NPU) sirven como caso de prueba para verificar que el flujo de compilación CANN produce modelos funcionales.
- Prototipado de visión en placas Hi3403V100: el modelo SVP_NNN en A8W8 permite medir latencia y precisión de la NPU antes de portar modelos propios.
- Backbone para tareas de clasificación personalizadas: partiendo del ONNX, se puede recortar la capa final y añadir una cabeza adaptada a un dataset concreto.
- Benchmark de cuantización: comparar la precisión del modelo A8W8 frente al FP16 en el mismo hardware para evaluar el impacto de la cuantización int8.
- Educación y evaluación: la model card indica que el modelo es "solo para aprendizaje", por lo que encaja en entornos de formación sobre despliegue de redes neuronales en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (top-1, top-5) ni latencias medidas para los modelos compilados.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 25,530 M de parámetros; en FP16 requiere aproximadamente 51 MB de pesos, y en A8W8 alrededor de 25 MB. La memoria de activaciones para 224x224 es reducida y cabe en cualquier NPU objetivo.
- GPU recomendadas: no aplica para los modelos `.om`; para la versión ONNX se puede ejecutar en CPU, GPU o NPU genérica.
- Aceleradores objetivo: Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610 (NPU HiSilicon).
- Cabe en hardware de consumo: sí, por tamaño (≈51 MB en FP16); cualquier GPU consumer con al menos 1 GB de VRAM puede ejecutar la versión ONNX.
- Opciones de despliegue: runtime de HiSilicon CANN para `.om`; ONNX Runtime, TensorRT o similar para la versión ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet50 (este repo) | 25,530 M | 224x224 | ONNX, `.om` (NPU HiSilicon) | No disponible (ref. torchvision v0.14.0) | Hugging Face, GitCode HiSpark |
| ResNet50 (torchvision) | 25,530 M | 224x224 | PyTorch, ONNX | BSD-3-Clause (torchvision) | PyTorch Hub, torchvision |
| ResNet101 | ~44,5 M | 224x224 | PyTorch, ONNX | BSD-3-Clause (torchvision) | PyTorch Hub |
| MobileNetV2 | ~3,5 M | 224x224 | PyTorch, ONNX, TFLite | Apache 2.0 (Keras) | TensorFlow Hub, torchvision |

La diferencia clave de este repositorio frente a la versión estándar de torchvision es la disponibilidad de artefactos `.om` precompilados para NPU HiSilicon, algo que no ofrecen las distribuciones habituales. Frente a ResNet101 y MobileNetV2, este modelo mantiene el equilibrio clásico entre precisión y coste computacional de ResNet50.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo es "solo para aprendizaje" (仅供学习), lo que sugiere que no está pensado para producción sin una validación adicional.
- La licencia no está declarada en el repositorio; la referencia apunta a la licencia de torchvision v0.14.0 (BSD-3-Clause), pero no se confirma que aplique a los artefactos `.om` compilados.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- Es un espejo de un portal externo (HiSilicon Developer Portal) con metadatos de sincronización; la propiedad de los ficheros sigue el mapeo del portal, no la similitud de nombres.
- No se proporcionan métricas de precisión ni latencias, por lo que no se puede evaluar el impacto de la cuantización A8W8 frente a FP16.
- El modelo solo realiza clasificación de imágenes; no soporta texto, tool calling ni razonamiento.
- La etiqueta de idioma "zh" es un metadato del repositorio y no implica capacidades multilingües del modelo.
- Al ser un modelo de visión clásico, puede presentar sesgos heredados del dataset de entrenamiento original (ImageNet), no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-resnet50
- Portal card: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lrhgflaov000
- Repositorio upstream (GitCode): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/ResNet50
- Referencia de licencia (torchvision v0.14.0): https://github.com/pytorch/vision/blob/v0.14.0/LICENSE
