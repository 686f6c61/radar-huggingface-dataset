# shadow-cann/hispark-modelzoo-yolov8s-obb

## Resumen
YOLOv8s-OBB es la variante de detección de objetivos orientados (Oriented Bounding Box, OBB) del modelo YOLOv8 en su escala "small", desarrollada por Ultralytics y empaquetada en este repositorio por shadow-cann como parte del HiSpark modelzoo para plataformas HiSilicon. Resuelve la detección de objetos inclinados o dispuestos de forma irregular (vehículos en imágenes aéreas, barcos, estructuras rotadas), donde las cajas horizontales convencionales pierden precisión. Se entrenó y validó sobre el dataset DOTA.

El repositorio no contiene pesos en formatos estándar de PyTorch ni safetensors, sino modelos ya compilados en formato `.om` para distintos SoCs HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610), con cuantizaciones A16W8, A16W8/FP16 y A8W8. El modelo tiene 11,482 M de parámetros y una entrada fija de 1024x1024 píxeles, con un coste de 80,204 GFLOPs.

Es relevante por su orientación explícita a la inferencia embebida en NPU de HiSilicon y al sistema operativo OpenHarmony, un nicho poco cubierto por los zoos de modelos habituales. El uso previsto por el autor es exclusivamente de aprendizaje y evaluación; la integración en producto requiere licencia comercial del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de una etapa) con cabeza OBB para cajas orientadas |
| Parametros totales | 11,482 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada de 1024x1024 píxeles |
| Tipos de cuantizacion | A16W8, FP16, A8W8 (según el fichero compilado) |
| Idiomas soportados | zh (según metadatos del repositorio); las tareas de vision no dependen del idioma |
| Licencia | No disponible en el repositorio; se remite a la licencia de Ultralytics (AGPL-3.0 según referencia proporcionada) y a la necesidad de licencia comercial para uso en producto |
| Formato de pesos | Modelos compilados `.om` para NPU HiSilicon (no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento
Se trata de un detector de una etapa de la familia YOLOv8, con backbone y cabeza de tipo convolutional y una rama de predicción específica para cajas delimitadoras orientadas, en lugar de las cajas horizontales estándar. La escala "s" implica una anchura reducida de canales, lo que da los 11,482 M de parámetros y los 80,204 GFLOPs para una entrada de 1024x1024.

El autor indica que el modelo se entrenó y validó sobre el dataset DOTA, orientado a detección en imágenes aéreas. No se proporcionan detalles sobre la composición exacta del conjunto de entrenamiento, el número de épocas, si hubo etapas de ajuste con datos adicionales ni si se aplicaron técnicas de refuerzo por retroalimentación humana. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de la familia YOLOv8.

## Capacidades
- Detección de objetos con cajas delimitadoras orientadas (OBB): devuelve el centro, las dimensiones y el ángulo de rotación de cada objeto.
- Adecuado para escenas con objetos inclinados o no alineados con los ejes de la imagen, como imágenes aéreas o satelitales.
- Detección de múltiples clases simultáneas en una sola pasada (el conjunto DOTA cubre clases habituales de imágenes aéreas, aunque el repositorio no detalla la lista).
- Inferencia en NPU HiSilicon mediante modelos precompilados `.om`.
- Entrada de resolución fija 1024x1024 píxeles.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni modo de pensamiento. No es un modelo de lenguaje.
- Soporte de vídeo únicamente mediante el procesamiento fotograma a fotograma de las imágenes que se le pasen.

## Casos de uso
- Análisis de imágenes aéreas o de dron: detección de vehículos, barcos y aviones con cajas orientadas, donde la rotación resulta crítica para no mezclar objetos próximos y para estimar la orientación real del objetivo.
- Monitorización de tráfico en carreteras: seguimiento de vehículos en cámaras de tráfico aéreas o panorámicas con orientación variable, usando la caja orientada para estimar dirección de circulación.
- Inspección industrial sobre cinta transportadora: detección de piezas dispuestas con rotaciones arbitrarias en imágenes de visión artificial, con entrada 1024x1024 que cubre un área amplia.
- Vigilancia marítima en dispositivos embebidos: integración en cámaras conectadas con SoC Hi3403V100 o Hi3516CV610 para localizar embarcaciones y estimar su rumbo sin depender de la orientación del sensor.
- Aplicaciones OpenHarmony en el borde: despliegue local en dispositivos con OpenHarmony que requieran detección orientada sin conexión a la nube.
- Prototipado e investigación en visión por computador sobre NPU HiSilicon: banco de pruebas para medir la precisión y la latencia de YOLOv8s-OBB cuantizado en A8W8 y A16W8 en estos aceleradores.
- Detección en inventarios y almacenes: localización de palés o cajas apiladas con ángulos arbitrarios en imágenes cenitales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión (mAP) ni de latencia obtenidas sobre DOTA u otros conjuntos.

## Requisitos de hardware
- NPU HiSilicon específicamente soportadas: Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610. Los modelos `.om` de este repositorio están compilados para esas plataformas y no son ejecutables directamente en GPU convencional.
- Con 11,482 M de parámetros (~23 MB en FP16, ~11-12 MB en int8), el modelo es pequeño y cabe sin problema en memoria de cualquier NPU o GPU de gama media; la restricción real no es la memoria sino el soporte de los binarios `.om`.
- No se dispone de los pesos originales en PyTorch en este repositorio, por lo que para ejecutar en GPU o CPU con ONNX, TensorRT o PyTorch habría que obtener el modelo original desde Ultralytics o el repositorio HiSpark y exportarlo.
- Opciones de despliegue: únicamente ejecución de los `.om` con las herramientas de HiSilicon para las SoCs listadas. No hay soporte directo documentado para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un detector de visión.
- No se proporcionan datos de latencia ni throughput para ninguna de las configuraciones (A16W8, FP16, A8W8).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLOv8s-OBB (este repositorio) | 11,482 M | Detección OBB | No disponible en el repo; referencia a Ultralytics (AGPL-3.0) y licencia comercial para producto | Solo binarios `.om` para NPU HiSilicon |
| YOLOv8s (Ultralytics) | Del mismo orden (~11 M) | Detección con cajas horizontales | AGPL-3.0 / licencia comercial de Ultralytics | Pesos PyTorch, ONNX, TensorRT |
| YOLOv8m-OBB (Ultralytics) | Mayor que la variante "s" | Detección OBB | AGPL-3.0 / licencia comercial de Ultralytics | Pesos PyTorch, ONNX, TensorRT |
| RT-DETR (PaddleDetection) | No disponible | Detección con cajas horizontales | Apache-2.0 según el proyecto | Pesos PyTorch, ONNX |

Nota: respecto a la variante de YOLOv8 con cajas horizontales, la diferencia clave es la precisión en objetos rotados; a cambio, la salida OBB añade un ángulo por objeto. Frente a RT-DETR, este modelo no incluye mecanismos de atención transformadora y está pensado para inferencia embebida de bajo coste.

## Limitaciones y advertencias
- Solo se distribuyen binarios `.om` compilados para NPU HiSilicon; no hay pesos reutilizables en PyTorch, ONNX, safetensors ni GGUF en este repositorio.
- La licencia no está declarada de forma explícita en el repositorio. El autor indica que el uso es solo de aprendizaje y evaluación y que la integración en producto requiere contactar con el autor original para obtener una licencia comercial. No conviene asumir que el uso comercial es libre.
- El modelo se entrenó sobre DOTA, orientado a imágenes aéreas; su rendimiento puede degradarse en dominios distintos (cámaras fijas en tierra, imágenes sintéticas, escenas muy distintas a las de entrenamiento).
- Entrada fija de 1024x1024: imágenes de distinta resolución deben redimensionarse, lo que altera escalas y puede afectar a la precisión en objetos pequeños.
- Sin datos de mAP, latencia ni precisión por clase: no se puede evaluar de forma cuantitativa su calidad frente a alternativas sin medir en el propio caso de uso.
- Riesgo de falsos positivos y de imprecisión en el ángulo estimado en detecciones con oclusión parcial o resolución baja, algo común en detección orientada.
- Los nombres de fichero chinos y las etiquetas del repositorio están en zh; conviene revisar el mapeo de clases antes de integrar.
- Al estar cuantizado en A8W8 o A16W8, la precisión puede diferir de la versión FP16; no se documentan comparativas de precisión entre configuraciones.

## Enlaces
- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolov8s-obb
- Model card del portal HiSilicon (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lov0o7rkv000
- Repositorio original de HiSpark modelzoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/samples_GPL/built-in/yolov8s-obb
- Licencia de referencia de Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
