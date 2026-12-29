# shadow-cann/hispark-modelzoo-yolo11s

## Resumen

El repositorio `shadow-cann/hispark-modelzoo-yolo11s` contiene una adaptación del detector de objetos YOLO11s en formato compilado (`.om`) para la NPU HiSilicon HiSpark. El modelo original YOLO11s, de Ultralytics, es un detector one-stage de la familia YOLO11 con 9,469 millones de parámetros y 23,805 GFLOPs de coste computacional para una entrada de 640x640. Este repositorio no distribuye pesos en PyTorch ni safetensors, sino artefactos binarios compilados para el runtime NNN de HiSilicon, orientados a placas con NPU Hi3403V100 y Hi3516CV610.

El modelo está pensado para inferencia de detección de objetos en entornos embebidos con OpenHarmony o Linux, no para entrenamiento ni para ejecución en GPU genérica. La documentación disponible es escasa: no hay ficha de pipeline, no se especifica licencia propia y la model card remite a la licencia de Ultralytics, advirtiendo de que el uso comercial requiere contactar con el autor original.

Es relevante ahora porque refleja el ecosistema creciente de pesos y modelos compilados para aceleradores NPU de bajo consumo, un nicho donde escasean las publicaciones técnicas detalladas y donde la portabilidad de modelos de visión a placas HiSpark es un cuello de botella habitual en proyectos de edge computing con OpenHarmony.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector one-stage, red convolucional de la familia YOLO11) |
| Parametros totales | 9,469 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640) |
| Tipos de cuantizacion | A16W8, FP16 y A8W8 segun el artefacto `.om` |
| Idiomas soportados | zh (etiqueta declarada en la model card; el modelo no procesa texto) |
| Licencia | no disponible en el repositorio; la model card advierte que el uso comercial requiere autorizacion del autor original (referencia a la licencia de Ultralytics) |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); no se distribuyen safetensors ni GGUF |
| Entrada | 640x640 |
| Coste computacional | 23,805 GFLOPs |
| Plataformas soportadas | OpenHarmony, Linux |
| Aceleradores objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Framework de origen | PyTorch |

## Arquitectura y entrenamiento

YOLO11s es un detector de objetos one-stage de la familia YOLO11 de Ultralytics, con 9,469 M de parámetros y un coste de 23,805 GFLOPs a 640x640. La model card describe mejoras de arquitectura y de método de entrenamiento respecto a versiones previas de la serie YOLO, pero no detalla la composición del dataset, el número de tokens o imágenes de entrenamiento, ni si se emplearon técnicas de alineamiento como RLHF o DPO, que no aplican a un detector de visión.

Los artefactos del repositorio son modelos compilados para el runtime NNN de HiSilicon, no pesos entrenables. Existen tres variantes: `yolo11s_3403_svp_nnn` en precisión A16W8 para el SVP de la Hi3403V100, `yolo11s3403_nnn` en FP16 para la NPU NNN de la Hi3403V100, y `yolo11s_610_svp_nnn` en A8W8 para la Hi3516CV610. La cuantización a A8W8 en la variante de menor consumo indica un compromiso explícito entre precisión y coste de inferencia en el dispositivo más limitado.

## Capacidades

- Detección de objetos en imágenes RGB con resolución de entrada fija de 640x640.
- Inferencia sobre NPU HiSilicon mediante runtime NNN, sin dependencia de GPU CUDA.
- Ejecución en OpenHarmony y Linux.
- Tres niveles de precisión de inferencia (FP16, A16W8 y A8W8) según la plataforma objetivo.
- No hay soporte declarado de generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Vigilancia y conteo de objetos en cámaras IP embebidas: el modelo se ejecuta en la NPU Hi3516CV610 o Hi3403V100 dentro de un dispositivo con OpenHarmony, con cuantización A8W8 para minimizar el consumo y detectar personas o vehículos en flujo de vídeo.
- Inspección visual en línea de producción: integración del `.om` en un pipeline Linux sobre Hi3403V100 para detectar defectos o piezas fuera de especificación en la banda de transporte, aprovechando la entrada fija de 640x640 y la variante FP16 para mayor fidelidad.
- Automatización de inventario en almacén: detección de cajas y palés en imágenes capturadas por cámaras fijas, desplegando la variante A16W8 en placas SVP_NNN de bajo consumo.
- Robótica móvil y vehículos autónomos de interior: percepción de obstáculos y objetos cercanos en robots con Hi3403V100, donde el coste de 23,805 GFLOPs por fotograma encaja con presupuestos de cómputo embebido.
- Control de aforo y seguridad en espacios públicos: conteo de personas en tiempo real en dispositivos de borde con OpenHarmony, sin enviar vídeo a la nube.
- Investigación y evaluación de portabilidad de modelos: uso de los tres artefactos para comparar precisión y latencia entre FP16, A16W8 y A8W8 en distintas NPU HiSilicon.
- Prototipado de sistemas de visión en tarjetas HiSpark: validación de la cadena PyTorch a `.om` antes de integrar detección en un producto con requisitos de consumo estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas como mAP, latencia o throughput para ninguna de las tres variantes compiladas. Los únicos datos cuantitativos son los parámetros (9,469 M), el coste computacional (23,805 GFLOPs) y la resolución de entrada (640x640).

## Requisitos de hardware

- No se ejecuta en GPU convencional: los artefactos `.om` están compilados exclusivamente para NPU HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610).
- No cabe en GPU de consumo tipo RTX 4090, A100 o H100 en el formato distribuido, porque el formato `.om` está ligado al runtime NNN de HiSilicon.
- El despliegue requiere el SDK de HiSilicon y el runtime NNN en OpenHarmony o Linux.
- No se indican opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; ninguno de estos runtimes soporta el formato `.om`.
- No se dispone de datos de latencia ni de throughput por fotograma para las tres variantes.
- El peso del repositorio es de 0,1 GB, coherente con tres binarios compilados y sin pesos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s (este repo, HiSpark) | 9,469 M | 640x640 | `.om` (NPU HiSilicon) | no disponible; uso comercial requiere autorizacion del autor original | Hugging Face (shadow-cann/hispark-modelzoo-yolo11s) |
| YOLO11s original (Ultralytics) | 9,469 M | 640x640 | PyTorch, ONNX | AGPL-3.0 / licencia comercial de Ultralytics | GitHub de Ultralytics y PyPI |
| YOLOv8s (Ultralytics) | no disponible en la informacion | 640x640 | PyTorch, ONNX | AGPL-3.0 / licencia comercial de Ultralytics | GitHub de Ultralytics |
| YOLO11n (Ultralytics, misma familia) | no disponible en la informacion | 640x640 | PyTorch, ONNX | AGPL-3.0 / licencia comercial de Ultralytics | GitHub de Ultralytics |

La comparativa con modelos de detección de tamaño similar fuera de la familia YOLO no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es solo para aprendizaje y evaluación, y que la integración en un producto comercial requiere contactar con el autor original para obtener una licencia.
- La licencia no está declarada en el repositorio; la referencia apunta a la licencia de Ultralytics, lo que introduce incertidumbre sobre las condiciones exactas de redistribución y uso.
- Al tratarse de binarios compilados para NPU HiSilicon, no hay forma de reentrenar, hacer fine-tuning ni auditar los pesos con las herramientas habituales de PyTorch.
- La cuantización A8W8 en la variante para Hi3516CV610 puede degradar la precisión de detección respecto a FP16; no se publican métricas que permitan cuantificar la pérdida.
- No hay información sobre sesgos: no se describe la composición del dataset de entrenamiento ni su cobertura geográfica o demográfica.
- No se documentan límites de idioma o de dominio; al ser un detector de visión, la etiqueta `zh` de la model card no describe capacidades de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la última actualización es del 29 de diciembre de 2026; no hay evidencia de mantenimiento activo.
- No se dispone de información sobre latencia, throughput ni consumo energético en ninguna de las plataformas soportadas, lo que dificulta la planificación de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolo11s
- Ficha del portal HiSilicon: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lok060s4v000
- Repositorio upstream (GitCode): https://gitcode.com/Hispark/modelzoo/tree/master/samples/samples_GPL/built-in/yolo11s
- Referencia de licencia (Ultralytics): https://github.com/ultralytics/ultralytics/blob/master/LICENSE
