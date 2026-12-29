# shadow-cann/hispark-modelzoo-mobilenetv2

## Resumen
El repositorio `shadow-cann/hispark-modelzoo-mobilenetv2` contiene una réplica del modelo MobileNetV2 para la zoo de modelos de HiSilicon (HiSpark), orientada a la clasificación de imágenes en dispositivos con NPU de HiSilicon y sistemas OpenHarmony o Linux. MobileNetV2 es una red convolucional ligera originalmente publicada por Google, y esta variante se distribuye compilada en formato `.om` para plataformas como Hi3403V100 (con y sin SVP_NNN) y Hi3516CV610.

La arquitectura se basa en convoluciones separables en profundidad con bloques de cuello de botella lineal y residuo invertido, lo que reduce parámetros y operaciones: 3,488 millones de parámetros y 0,640 GFLOPs para una entrada de 3x224x224. El contenido está marcado como orientado exclusivamente al aprendizaje y evaluación, no a producción.

La relevancia actual es limitada fuera del ecosistema HiSilicon: la model card no indica pipeline, licencia ni resultados de precisión, y los binarios precompilados están restringidos a las NPU indicadas. Es útil como recurso para ejecutar clasificación de imágenes en SoCs de HiSilicon con OpenHarmony o Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional MobileNetV2 (depthwise separable convolutions, cuello de botella lineal y residuo invertido) |
| Parametros totales | 3,488 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica (visión por computador) |
| Tipos de cuantizacion | A8W8 y FP16 en binarios precompilados `.om` |
| Idiomas soportados | Zh en metadatos; tarea no lingüística |
| Licencia | No disponible en la model card; referencia a la licencia de torchvision v0.14.0 |
| Formato de pesos | `.om` compilado para NPU HiSilicon; el framework indicado es PyTorch |

## Arquitectura y entrenamiento
MobileNetV2 se compone de convoluciones separables en profundidad, bloques de residuo invertido y cuellos de botella lineales que eliminan las activaciones no lineales en la salida de los bloques. Para una entrada de 3x224x224, el modelo reporta 3,488 millones de parámetros y 0,640 GFLOPs, lo que lo hace adecuado para inferencia en dispositivos de recursos limitados.

La model card no especifica datos de entrenamiento, número de tokens (no aplica), composición del conjunto de datos, ni procedimientos de RLHF, DPO o ajuste fino. Tampoco aporta innovaciones técnicas propias más allá de la arquitectura original de MobileNetV2 y su compilación para NPU HiSilicon con opciones de cuantización A8W8 y FP16.

## Capacidades
- Clasificación de imágenes (la etiqueta del repositorio indica categoría de visión por computador y clasificación).
- Inferencia en NPU HiSilicon con binarios precompilados para Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610.
- Ejecución en OpenHarmony y Linux según la model card.
- Cuantización A8W8 (int8) y FP16 para distintos destinos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso
- Clasificación de imágenes en dispositivos OpenHarmony: ejecutar el binario `.om` en un SoC Hi3516CV610 para etiquetar imágenes en la ventana de 3x224x224 en local, sin conexión.
- Evaluación de la NPU Hi3403V100 SVP_NNN: emplear la variante A8W8 para comprobar el rendimiento y la precisión de la NPU en un flujo de clasificación estándar.
- Validación de pipeline de compilación: el binario FP16 para Hi3403V100 NNN permite comprobar la cadena de compilación de modelos PyTorch a `.om` y su despliegue en Linux.
- Prototipado académico: usar el modelo como referencia docente de arquitecturas ligeras con convoluciones separables y residuos invertidos.
- Reconocimiento de escenas en dispositivos de borde: aprovechar los 0,640 GFLOPs y 3,488 M de parámetros para clasificación puntual en cámaras conectadas con Hi3516CV610.
- Banco de pruebas de benchmark de NPU: comparar la latencia y el consumo del modelo compilado en A8W8 frente a FP16 en Hi3403V100 para seleccionar la variante adecuada en una aplicación de clasificación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/DRAM: no disponible; el modelo tiene 3,488 M de parámetros y en FP16 se estima aproximadamente 7 MB de pesos, y en int8 alrededor de 3,5 MB, aunque no se ha publicado la asignación exacta de memoria.
- GPU recomendadas: no aplica; los binarios están compilados para NPU HiSilicon.
- NPU objetivo: Hi3403V100 SVP_NNN (A8W8), Hi3403V100 NNN (FP16) y Hi3516CV610 (SVP_NNN, A8W8).
- No cabe en una GPU consumer en su formato actual, ya que el artefacto entregado es un `.om` para NPU HiSilicon.
- Opciones de despliegue: ejecución con los binarios `.om` en las plataformas NPU indicadas, sobre OpenHarmony o Linux; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV2 (esta variante) | 3,488 M | No aplica | 0,640 GFLOPs a 3x224x224 | No disponible (referencia a torchvision v0.14.0) | Repositorio HF con binarios `.om` |
| MobileNetV1 | No disponible | No aplica | No disponible | No disponible | No disponible en esta información |
| Otros modelos de clasificación de HiSpark | No disponible | No aplica | No disponible | No disponible | Repositorio HiSpark/modelzoo |

No se han proporcionado datos cuantitativos de precisión (Top-1/Top-5) para comparar con alternativas.

## Limitaciones y advertencias
- La model card indica explícitamente que el modelo es solo para aprendizaje ("该模型仅供学习"), por lo que no está autorizado su uso productivo sin validación adicional.
- No se declara licencia en la ficha; la referencia apunta a la licencia de torchvision v0.14.0, que conviene verificar antes de cualquier uso comercial.
- No se publican métricas de precisión, sesgos ni limitaciones de idioma; solo se indica el idioma chino en los metadatos.
- Los binarios están restringidos a las NPU HiSilicon indicadas; no son portables a GPU, CPU o aceleradores de otros fabricantes.
- Riesgo de que la información del autor no esté actualizada (repo creado en 2026-03-27 y actualizado en 2026-12-29) y sin validación externa.
- No se dispone de pipeline ni de ejemplos de uso verificados, lo que dificulta la integración directa en producción.

## Enlaces
- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-mobilenetv2
- Portal de model card (mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojaja30v000
- Repositorio upstream HiSpark: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/MobileNetV2
- Referencia de licencia: https://github.com/pytorch/vision/blob/v0.14.0/LICENSE
