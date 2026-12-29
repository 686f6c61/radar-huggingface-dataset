# shadow-cann/hispark-modelzoo-densenet121

## Resumen

DenseNet121 es una red neuronal convolucional de clasificación de imágenes publicada en el espejo `shadow-cann/hispark-modelzoo-densenet121`, un mirror de la tarjeta del HiSilicon Developer Portal. El modelo se distribuye compilado para hardware Huawei HiSilicon (NPU de las familias Hi3403V100 y Hi3516CV610) y está asociado a OpenHarmony y Linux, no como pesos entrenables genéricos de PyTorch pese a que la tarjeta indica PyTorch como framework de origen.

La arquitectura DenseNet propone una conectividad densa: cada capa recibe como entrada las salidas de todas las capas anteriores, con bloques estrechos que reducen redundancia de parámetros, mitigan el desvanecimiento del gradiente y mejoran la propagación de características. En esta implementación concreta el modelo tiene 8,04 M de parámetros, consume 6,369 GFLOPs por inferencia y opera sobre entradas de 224x224 píxeles en tareas de clasificación de imagen.

El artefacto es relevante para desarrolladores que integran visión por computador en dispositivos con NPU HiSilicon en el ecosistema OpenHarmony, dado que se ofrece en formato `.om` ya compilado (cuantizado A8W8 y FP16) para esos aceleradores. La tarjeta indica explícitamente que el modelo es solo para aprendizaje/evaluación, lo que limita su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (red neuronal convolucional con conectividad densa entre capas) |
| Parametros totales | 8,04 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 px) |
| Tipos de cuantizacion | A8W8 y FP16 en los artefactos compilados `.om` |
| Idiomas soportados | zh (segun etiqueta de idioma del repo; salida numerica de clasificacion, no texto) |
| Licencia | no disponible en la tarjeta; referencia indicada: licencia de pytorch/vision v0.14.0 |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); tag del repo: `onnx`; framework indicado: PyTorch |
| Entrada | 224x224 |
| Mecanica de red | 6,369 GFLOPs por inferencia |
| Sistemas operativos soportados | OpenHarmony, Linux |
| Aceleradores objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Tarea | Clasificacion |

## Arquitectura y entrenamiento

El modelo implementa DenseNet121, una CNN cuya innovación principal es la conectividad densa: cada bloque convolucional concatena las salidas de todas las capas previas dentro del bloque, lo que reduce el número de canales por capa y el número total de parámetros respecto a un ResNet de capacidad similar. La tarjeta del autor señala como beneficios la mitigación del desvanecimiento del gradiente y una mejor propagación de características. La entrada procesada es de 224x224 píxeles y el coste computacional declarado es de 6,369 GFLOPs por inferencia.

No se especifican en la información disponible ni el conjunto de datos de entrenamiento, ni el número de tokens/pasos de optimización, ni procesos de ajuste alineado (RLHF/DPO). La tarjeta es un artefacto de despliegue (modelo compilado para NPU) más que una ficha completa de entrenamiento. Los artefactos `.om` han sido generados para el compilador de HiSilicon con cuantización A8W8 (activaciones y pesos 8 bits) para Hi3403V100 SVP_NNN y Hi3516CV610, y con FP16 para Hi3403V100 NNN.

## Capacidades

- Clasificación de imágenes sobre entradas 224x224 (salida de probabilidades de clase).
- Inferencia en dispositivos con NPU HiSilicon (Hi3403V100 y Hi3516CV610).
- Ejecución en OpenHarmony y Linux.
- Cuantización A8W8 y FP16 precompilada, sin necesidad de cuantizar manualmente para los aceleradores objetivo.
- No se declaran capacidades de generación de texto, código, matemáticas, visión multimodal, tool calling, agentes ni razonamiento multilingüe.
- No se indica modo de pensamiento (*thinking mode*) ni etiquetas think.
- No se declara soporte de detección, segmentación u otras tareas más allá de clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Hi3516CV610: el `.om` A8W8 está precompilado para ese chip y puede empotrarse en firmware OpenHarmony para tareas de etiquetado visual a baja latencia.
- Aplicaciones de cámara inteligente en placas Hi3403V100: se puede usar la variante FP16 (NNN) para mayor precisión o la variante A8W8 (SVP_NNN) para reducir consumo y latencia cuando la memoria de NPU es limitada.
- Filtrado/clasificación previa en pipelines de visión: con 8,04 M de parámetros y 224x224 de entrada, el modelo puede actuar como primera etapa que descarta o categoriza imágenes antes de modelos más pesados.
- Evaluación y prototipado del compilador HiSilicon: útil para validar el toolchain de compilación de modelos a `.om` y comparar el impacto de la cuantización A8W8 frente a FP16.
- Docencia y aprendizaje de arquitecturas CNN: DenseNet121 es un modelo de referencia compacto para estudiar y ejecutar en hardware específico dentro de cursos de visión por computador.
- Integración en demos OpenHarmony: sirve para demostrar inferencia de clasificación en dispositivos con NPU y sistema operativo OpenHarmony.
- Nota: los propios artefactos indican "此文件仅供学习评估" (solo para aprendizaje/evaluación), por lo que los usos productivos deberían validarse con el licenciante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta no presenta métricas de precisión (por ejemplo, ImageNet top-1/top-5) ni comparativas con otros modelos.

## Requisitos de hardware

- Acelerador objetivo obligatorio: NPU HiSilicon Hi3403V100 (variantes SVP_NNN y NNN) o Hi3516CV610; los `.om` están compilados específicamente para esos chips.
- Memoria: no se detalla VRAM/DRAM; con 8,04 M de parámetros en A8W8 el peso ronda los ~8 MB, y en FP16 ~16 MB (estimación a partir de parámetros, no dato de la tarjeta).
- GPU consumer: no aplica/aparte del propósito del artefacto; el repo no publica pesos PyTorch ni GGUF para ejecución en GPU estándar.
- Sistemas operativos: OpenHarmony y Linux.
- Opciones de despliegue: compilador y runtime de HiSilicon (formato `.om`); no se ofrecen artefactos vLLM, llama.cpp, Ollama ni TGI (no corresponden a este tipo de modelo). Tag `onnx` en el repo, sin pesos ONNX listados en la descripción.
- Latencia y throughput: no disponibles. El coste declarado es 6,369 GFLOPs por inferencia; la latencia real dependerá del chip objetivo.
- Tamaño del repositorio: 0,1 GB (tres `.om`). Descargas registradas: 0.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Plataforma destino |
|---|---|---|---|---|---|
| DenseNet121 (HiSpark, este repo) | 8,04 M | 224x224 | `.om` (A8W8, FP16) | no disponible | NPU HiSilicon, OpenHarmony/Linux |
| ResNet-18 | ~11,7 M | 224x224 | safetensors / ONNX | BSD-3 (torchvision) | GPU/CPU generales |
| MobileNet v2 | ~3,5 M | 224x224 | safetensors / ONNX | BSD-3 (torchvision) | GPU/CPU/movil generales |
| EfficientNet-B0 | ~5,3 M | 224x224 | safetensors / ONNX | Apache 2.0 (timm/torchvision) | GPU/CPU generales |

Los datos de ResNet-18, MobileNet v2 y EfficientNet-B0 se ofrecen solo como referencia de la familia; no se dispone de comparativas de precisión entre este DenseNet121 compilado y esos modelos en la información proporcionada. Tampoco consta si el `.om` de este repo mantiene la precisión del DenseNet121 estándar tras la cuantización A8W8.

## Limitaciones y advertencias

- Uso restringido: los nombres de archivo incluyen "此文件仅供学习评估" (`...仅供学习...`), es decir, solo para aprendizaje/evaluación; no se autoriza explícitamente uso comercial.
- Licencia no declarada en la tarjeta; la referencia apunta a la licencia de `pytorch/vision v0.14.0`, por lo que debe verificarse antes de cualquier reutilización.
- Fuerte acoplamiento al hardware: los `.om` solo se ejecutan en NPU HiSilicon Hi3403V100 o Hi3516CV610; no hay pesos agnósticos listados.
- No se publican precisión ni curvas de calibración tras la cuantización A8W8, lo que introduce incertidumbre sobre la caída de exactitud frente al modelo FP32.
- Tarea única: solo clasificación. No hay detección, segmentación ni generación de descripciones.
- Se declara `zh` como idioma, pero la salida es numérica; las etiquetas de clase no se detallan en la tarjeta y habría que mapearlas con el dataset de origen.
- Riesgo de alucinación no aplicable en el sentido de LLM (no genera texto), pero sí existe riesgo de clasificación incorrecta sobre dominios fuera de la distribución de entrenamiento, no documentada.
- La tarjeta procede de un espejo (Id. `loj9f68l2000`); los datos pueden estar desactualizados respecto al portal original de HiSilicon.
- Repositorio con 0 descargas y 0 likes: sin evidencia de validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-densenet121
- Tarjeta en el portal (mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=loj9f68l2000
- Repositorio upstream HiSpark modelzoo (DenseNet121): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/DenseNet121
- Referencia de licencia indicada: https://github.com/pytorch/vision/blob/v0.14.0/LICENSE
