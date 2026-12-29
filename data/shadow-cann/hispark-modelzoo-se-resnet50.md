# shadow-cann/hispark-modelzoo-se-resnet50

## Resumen

SE-ResNet50 es una red neuronal convolucional de clasificación de imágenes basada en ResNet50 a la que se añaden módulos SE (Squeeze-and-Excitation) para recalibrar de forma adaptativa las respuestas de los canales de características. El repositorio `shadow-cann/hispark-modelzoo-se-resnet50` distribuye versiones compiladas del modelo (formato `.om`) para las NPU HiSilicon Hi3403V100 y Hi3516CV610, dentro del ecosistema HiSpark/OpenHarmony.

El modelo original se entrenó con PyTorch y tiene 28,045 millones de parámetros y 8,263 GFLOPs de cómputo a una entrada de 224x224 píxeles. El repositorio incluye pesos compilados en precisión FP16 y A8W8 (activaciones y pesos de 8 bits), orientados a inferencia en dispositivos de borde. Es relevante sobre todo para desarrolladores de sistemas embebidos con NPU HiSilicon que necesitan un clasificador de imágenes listo para desplegar en OpenHarmony o Linux.

La model card indica explícitamente que el modelo es "solo para aprendizaje y evaluación". No se publica información sobre el pipeline de Hugging Face, los datos de entrenamiento ni la licencia del modelo compilado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 con módulos SE (Squeeze-and-Excitation) |
| Parámetros totales | 28,045 M |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes, entrada 224x224) |
| Tipos de cuantización | FP16, A8W8 (8 bits en activaciones y pesos) |
| Idiomas soportados | No aplica (modelo de visión); la model card etiqueta el idioma como `zh` |
| Licencia | No disponible en el repositorio; se referencia una licencia externa en GitHub sin datos concretos |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); framework fuente PyTorch |

## Arquitectura y entrenamiento

SE-ResNet50 parte de la arquitectura ResNet50 (50 capas convolucionales con conexiones residuales) y añade bloques Squeeze-and-Excitation en los que una rama de pooling global seguida de dos capas densas produce un vector de pesos por canal que reescala la salida de la rama convolucional. Esto permite modelar dependencias entre canales con un coste adicional mínimo. La entrada es de 224x224 píxeles y el coste computacional es de 8,263 GFLOPs.

No se dispone de datos sobre el conjunto de entrenamiento, el número de imágenes o épocas, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio incluye tres artefactos compilados: `seresnet50_3403_svp_nnn` (A8W8), `seresnet50_3403_nnn` (FP16) y `SEResNet50_610_SVPNNN` (A8W8), dirigidos a las variantes de NPU SVP_NNN y NNN.

## Capacidades

- Clasificación de imágenes en 224x224 píxeles (tarea `分类` según la model card).
- Inferencia en NPU HiSilicon: Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610.
- Ejecución en OpenHarmony y Linux.
- Cuantización A8W8 y FP16 para despliegue en dispositivos con recursos limitados.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni multimodalidad conversacional.
- No se documenta soporte multilingüe (el modelo no procesa texto).

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con Hi3403V100: desplegar el `.om` en A8W8 para tareas de etiquetado en tiempo real en cámaras o terminales con NPU.
- Visión por computador en OpenHarmony: integrar el modelo como componente de aplicaciones nativas que clasifiquen imágenes capturadas por el dispositivo.
- Evaluación de modelos en simuladores HiSilicon: usar las variantes SVP_NNN y NNN para comparar rendimiento FP16 frente a A8W8 antes de decidir el despliegue.
- Automatización industrial de inspección: clasificar imágenes de producto en líneas de producción cuando las capacidades de cómputo están limitadas a NPU HiSilicon.
- Investigación y educación: estudiar el efecto de los módulos SE frente a ResNet50 estándar usando un artefacto compilado y reproducido.
- Prototipado de aplicaciones IoT con Hi3516CV610: emplear la variante A8W8 para tareas de clasificación de baja potencia en cámaras conectadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610.
- VRAM estimada: no disponible. El modelo tiene 28,045 M parámetros; en FP16 ocuparía aproximadamente 56 MB de pesos y en A8W8 unos 28 MB, sin contar activaciones.
- GPU recomendadas: no aplica para este formato; no hay datos de ejecución en GPU NVIDIA o AMD.
- Tamaño del repositorio: 0,4 GB.
- Opciones de despliegue: formato `.om` para NPU HiSilicon; no se documenta compatibilidad nativa con vLLM, llama.cpp, Ollama o TGI, al ser un modelo de visión compilado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SE-ResNet50 (este repo) | 28,045 M | 224x224 | FP16, A8W8 | No disponible | `.om` para NPU HiSilicon |
| ResNet50 estándar | ~25,6 M (referencia de la arquitectura) | 224x224 | FP32/FP16/INT8 | Variable según origen | Pesos en PyTorch/ONNX |
| SE-ResNeXt / SENet | No disponible en esta información | No disponible | No disponible | No disponible | Repositorios de terceros |

No se dispone de benchmarks ni de datos de modelos comparables verificados en la información proporcionada.

## Limitaciones y advertencias

- La model card indica que el modelo es solo para aprendizaje y evaluación; no se autoriza ni se detalla un uso comercial.
- La licencia no está declarada en el repositorio; la referencia enlazada apunta a un LICENSE de terceros en GitHub sin datos concluyentes.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de robustez.
- No se ha publicado benchmark alguno; no es posible comparar rendimiento de forma rigurosa.
- Los artefactos están compilados para NPU HiSilicon concretas; no funcionan fuera de esas plataformas sin recompilación.
- El repositorio tiene 0 descargas y 0 me gusta, sin métricas de producción.
- El campo de idioma (`zh`) no debe interpretarse como capacidad lingüística: el modelo no procesa texto.
- Las etiquetas de la model card no especifican el conjunto de clases de salida ni el número de categorías.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-se-resnet50
- Portal card: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=loja65m8v000
- Repositorio upstream (HiSpark modelzoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/SEResNet50
- Licencia de referencia: https://github.com/morning4346/Se_resnet50/blob/master/LICENSE
