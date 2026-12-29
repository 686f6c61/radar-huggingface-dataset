# shadow-cann/hispark-modelzoo-efficientnetv2

## Resumen

EfficientNetV2 es una familia de modelos de clasificación de imágenes desarrollada originalmente por Google Research, aquí distribuida como espejo dentro del model zoo de HiSpark para plataformas HiSilicon. El repositorio `shadow-cann/hispark-modelzoo-efficientnetv2` contiene modelos compilados en formato `.om` (offload model) listos para ejecutarse sobre aceleradores NPU HiSilicon y el sistema operativo OpenHarmony, orientados a visión por computador en dispositivos de borde.

El modelo emplea una arquitectura CNN con bloques Fused-MBConv y MBConv optimizados mediante Neural Architecture Search (NAS), lo que reduce el coste computacional frente a EfficientNetV1. En esta ficha concreta se documenta una variante con 13,59 millones de parámetros, 7,334 GFLOPs y resolución de entrada de 288x288 píxeles.

Su relevancia radica en que permite ejecutar clasificación de imágenes en hardware HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610) mediante cuantización A8W8 o FP16, algo útil para despliegue en cámaras inteligentes, domótica y dispositivos OpenHarmony con recursos limitados. No obstante, la model card indica explícitamente que es "solo para aprendizaje y evaluación".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientNetV2 (bloques Fused-MBConv / MBConv optimizados con NAS) |
| Parametros totales | 13,590M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 288x288 píxeles) |
| Tipos de cuantizacion | A8W8 y FP16 (según artefacto `.om`) |
| Idiomas soportados | zh (metadato; el modelo es de visión, no lingüístico) |
| Licencia | no disponible como licencia explícita; se referencia la licencia de pytorch-image-models (Apache-2.0) como upstream |
| Formato de pesos | ONNX y modelos compilados `.om` (offload model para NPU HiSilicon); framework fuente PyTorch |

## Arquitectura y entrenamiento

EfficientNetV2 es una familia de redes convolucionales propuesta por Google Research (Tan y Le, 2021). Se basa en EfficientNetV1 pero introduce búsqueda de arquitectura neuronal (NAS) que optimiza conjuntamente el tamaño del modelo y la velocidad de entrenamiento, incorporando bloques Fused-MBConv en las primeras etapas y usando regularización progresiva durante el entrenamiento. El resultado son modelos con mejor eficiencia parámetro-computación que sus predecesores.

En este repositorio concreto no se documenta el dataset de entrenamiento, el número de tokens o imágenes, ni si hubo RLHF/DPO (no aplica a un modelo de visión). Tampoco se detalla la técnica de destilación o fine-tuning empleada por HiSilicon. La model card únicamente referencia el repositorio upstream del model zoo de HiSpark, donde se encuentran las recetas de conversión y compilación a `.om` para las distintas plataformas.

## Capacidades

- Clasificación de imágenes a 288x288 píxeles de entrada.
- Inferencia optimizada para NPU HiSilicon mediante modelos `.om` compilados.
- Ejecución en OpenHarmony y Linux.
- Compatibilidad con cuantización A8W8 (int8 en activaciones y pesos) y FP16.
- Integración en pipelines de visión por computador en dispositivos de borde.
- No soporta tool calling, agentes, ni capacidades lingüísticas: es un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en cámaras IP y dispositivos Hi3516CV610: el modelo compilado en `.om` con cuantización A8W8 permite ejecutar inferencia de bajo consumo directamente sobre el NPU del SoC.
- Detección de objetos en domótica OpenHarmony: como backbone de clasificación para filtrar regiones candidatas antes de etapas más costosas.
- Reconocimiento de escenas en dispositivos de borde con Hi3403V100: el artefacto `SVP_NNN` (A8W8) está pensado para el procesador de visión del chip.
- Prototipado académico de modelos EfficientNetV2 cuantizados: útil para evaluar el impacto de A8W8 frente a FP16 en precisión y latencia.
- Clasificación de imágenes médicas o industriales en entornos sin conectividad a la nube, aprovechando la ejecución local en NPU.
- Benchmarking de conversión ONNX a `.om`: caso de estudio para desarrolladores que necesitan comparar pipelines de compilación HiSilicon.
- Educación y formación en despliegue de modelos en hardware propietario: la model card indica que los artefactos son "solo para aprendizaje".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; el modelo está pensado para NPU HiSilicon con cuantización A8W8 o FP16.
- GPUs recomendadas: el repositorio no reporta pruebas en GPU; los artefactos están compilados para Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610.
- Consumer GPU: no se documenta compatibilidad ni rendimiento en GPUs de consumo.
- Despliegue: modelos `.om` (offload model HiSilicon) cargados en NPU mediante el runtime CANN correspondiente; el framework de origen es PyTorch/ONNX.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,3 GB, con tres artefactos `.om` incluidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientNetV2 (esta ficha, HiSpark) | 13,590M | 288x288 px | no disponible explícita (referencia upstream Apache-2.0) | Repositorio HF + HiSilicon Developer Portal |
| EfficientNet-B0 (PyTorch/timm) | ~5,3M | 224x224 px | Apache-2.0 | Hugging Face `timm/efficientnet_b0.ra_in1k` |
| EfficientNetV2-S (timm) | ~21,5M | 300x300 px | Apache-2.0 | Hugging Face `timm/tf_efficientnetv2_s.in21k` |
| MobileNetV3-Large | ~5,5M | 224x224 px | Apache-2.0 | Hugging Face `timm/mobilenetv3_large_100` |

Los modelos de la tabla se listan como referencias públicas de la misma categoría; no se dispone de comparativas de rendimiento en NPU HiSilicon publicadas para esta ficha.

## Limitaciones y advertencias

- La model card indica explícitamente: "该模型仅供学习" y los nombres de los archivos incluyen "仅供学习评估" (solo para aprendizaje y evaluación), por lo que no está autorizado su uso comercial sin consultar con el autor original.
- No se documenta la licencia efectiva del repositorio; la referencia apunta a la licencia de pytorch-image-models (Apache-2.0) como upstream, pero no está confirmado que cubra los artefactos `.om` aquí distribuidos.
- Repositorio espejo: los archivos provienen del HiSilicon Developer Portal y pueden no mantenerse sincronizados con el upstream.
- Cero descargas y cero likes: no hay evidencia pública de uso ni validación por la comunidad.
- Modelo de visión sin capacidades lingüísticas: no debe utilizarse para tareas de generación de texto, agentes o tool calling.
- El idioma "zh" en los metadatos es engañoso: el modelo no procesa lenguaje.
- No hay benchmarks publicados; cualquier afirmación sobre precisión en tareas reales requiere validación propia.
- No se documentan sesgos específicos del modelo, aunque como clasificador de imágenes hereda los sesgos de los datasets de entrenamiento (no especificados aquí).

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-efficientnetv2
- Portal card (mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lrj484d92000
- Repositorio upstream HiSpark model zoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/EfficientNetV2
- Licencia de referencia (pytorch-image-models): https://github.com/huggingface/pytorch-image-models/blob/main/LICENSE
