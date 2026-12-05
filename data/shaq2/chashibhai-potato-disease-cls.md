# Shaq2/chashibhai-potato-disease-cls

## Resumen

ChashiBhAI Potato Disease Classifier (v2) es un modelo de clasificación de imágenes desarrollado por el usuario Shaq2 en Hugging Face, orientado a la detección de enfermedades en hojas de patata. El modelo parte de una arquitectura YOLO26-cls de Ultralytics y se distribuye convertido a TFLite en precisión FP16, lo que lo hace apto para inferencia en dispositivos con recursos limitados. Resuelve un problema concreto del ámbito agrícola: distinguir entre hoja sana, tizón temprano (Early Blight) y tizón tardío (Late Blight) en cultivos de patata, un caso de uso relevante en regiones como Bangladés, según indica el etiquetado del autor.

El modelo es deliberadamente compacto y especializado: clasifica la imagen completa en una de tres clases, sin detección de objetos ni localización de lesiones. Su entrada es un tensor NHWC de `[1, 640, 640, 3]` y su salida es un vector de `[1, 3]` con probabilidades softmax. No se trata de un modelo de lenguaje ni de un modelo multimodal general, sino de un clasificador visual de dominio estrecho pensado para despliegue en el borde (on-device).

La relevancia actual del modelo reside en su formato de distribución: TFLite FP16 con pipeline de clasificación de Ultralytics permite integrarlo en aplicaciones móviles o sistemas embebidos de asistencia al agricultor sin depender de infraestructura de servidor. La información publicada es, sin embargo, muy escasa: no hay datos de entrenamiento, métricas de validación ni detalles sobre el dataset utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-cls (Ultralytics), clasificación de imágenes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | TFLite FP16 (única variante publicada) |
| Idiomas soportados | no disponible (no aplica; las clases están en inglés) |
| Licencia | MIT |
| Formato de pesos | TFLite (entrada NHWC `[1, 640, 640, 3]`, salida `[1, 3]` softmax) |

## Arquitectura y entrenamiento

El modelo se basa en YOLO26-cls, la variante de clasificación de la familia YOLO26 de Ultralytics. Se trata de una red convolucional de clasificación de imagen completa, no de un detector: la salida es un vector de tres probabilidades correspondiente a las clases `Potato__Early_Blight`, `Potato__Healthy_Leaf` y `Potato__Late_Blight`. El autor distribuye únicamente el artefacto convertido a TFLite en FP16, con `nms: false`, lo que confirma que no hay etapa de detección ni supresión de no máximos.

El preprocesado declarado es "variant C centre-crop", es decir, un recorte central de la imagen antes de redimensionar a 640×640. Este detalle es crítico para reproducir la inferencia: usar otro esquema de preprocesado (por ejemplo, letterbox o redimensionado directo) puede degradar las predicciones. No se especifican el número de imágenes de entrenamiento, la composición del dataset, si hubo aumento de datos ni si se aplicó ajuste fino desde pesos preentrenados de YOLO26. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia conversión a TFLite FP16 para despliegue en el borde.

## Capacidades

- Clasificación de imágenes de hojas de patata en tres clases: tizón temprano, hoja sana y tizón tardío.
- Salida de probabilidades softmax por clase, apta para umbrales de confianza configurables en la aplicación.
- Inferencia on-device gracias al formato TFLite FP16.
- Entrada de imagen RGB de 640×640 con preprocesado de recorte central.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades.

## Casos de uso

- Aplicación móvil de diagnóstico en campo: el agricultor fotografía una hoja de patata y la app ejecuta el TFLite localmente para obtener la clase probable y una recomendación de tratamiento, sin necesidad de conexión a internet.
- Sistema embebido en dron agrícola: integración del modelo en una placa de bajo consumo para clasificar imágenes capturadas durante el vuelo y generar mapas de incidencia de tizón por parcela.
- Triaje en cooperativas agrícolas: clasificación rápida de muestras fotografiadas en la recepción de cultivos para derivar las sospechosas a un técnico fitosanitario.
- Extensión agrícola en regiones con conectividad limitada: despliegue en dispositivos Android de bajo coste para técnicos de campo que necesitan una primera orientación diagnóstica.
- Filtrado previo en pipelines de teledetección: usar el clasificador como etapa de descarte sobre recortes de imagen de parcelas antes de un análisis más costoso.
- Material de formación y demostración: ejemplo docente de despliegue de un clasificador YOLO26-cls convertido a TFLite en un contexto de agricultura de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye precisión, recall, F1, matriz de confusión ni métricas de validación sobre el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TFLite FP16 de clasificación, está pensado para ejecutarse en CPU o aceleradores móviles (GPU integrada, NPU o DSP) más que en GPU de escritorio.
- GPU recomendadas: no aplica para el artefacto TFLite; para reentrenamiento o exportación desde Ultralytics se requeriría una GPU con CUDA, pero no se especifica el modelo concreto.
- Compatibilidad con GPU de consumo: el artefacto TFLite está orientado a dispositivos móviles y embebidos; no se documenta su ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: intérprete TensorFlow Lite (Android, iOS, Linux embebido), TensorFlow Lite Delegate para GPU/NPU, y el ecosistema Ultralytics para exportación y validación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|---|
| ChashiBhAI Potato Disease Classifier (v2) | YOLO26-cls | 3 (patata) | Imagen 640×640 | MIT | TFLite FP16 |
| Modelos de clasificación de enfermedades de cultivos en Hugging Face | no disponible | variable | no disponible | variable | no disponible |
| Detectores YOLO genéricos de Ultralytics | YOLO (detección) | 80 COCO | Imagen variable | AGPL-3.0 / Enterprise | PyTorch, ONNX, TFLite |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría. La comparación con detectores YOLO genéricos es solo orientativa: aquellos localizan objetos, mientras que este modelo clasifica la imagen completa.

## Limitaciones y advertencias

- El modelo distingue solo tres clases; cualquier otra enfermedad, plaga o especie vegetal quedará forzada a una de ellas con una probabilidad softmax, lo que puede producir falsos positivos.
- No se documentan métricas de validación ni tamaño del dataset, por lo que no es posible estimar su fiabilidad real en campo.
- El preprocesado "variant C centre-crop" es obligatorio para reproducir el comportamiento esperado; otros esquemas pueden alterar las predicciones.
- El sesgo geográfico es probable: el etiquetado menciona Bangladés y no se especifica la diversidad de variedades de patata, condiciones de iluminación ni fondo de las imágenes de entrenamiento.
- Riesgo de alucinación en el sentido de clasificaciones confiadas pero erróneas: al ser un clasificador cerrado, siempre devuelve una de las tres clases con una probabilidad, sin mecanismo de rechazo.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las obligaciones derivadas de Ultralytics YOLO26 si se reentrena o redistribuye el modelo base.
- No apto para diagnóstico fitosanitario definitivo sin supervisión de un técnico; debe usarse como herramienta de apoyo.
- El repositorio tiene 0.0 GB de tamaño declarado y los artefactos de la generación anterior pueden seguir en la raíz; hay que asegurarse de usar los archivos de `v2/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shaq2/chashibhai-potato-disease-cls
- Ultralytics (framework base): https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com
- TensorFlow Lite: https://www.tensorflow.org/lite
