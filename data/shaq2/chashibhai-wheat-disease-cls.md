# Shaq2/chashibhai-wheat-disease-cls

## Resumen

ChashiBhAI Wheat Disease Classifier (v2) es un modelo de clasificación de imágenes especializado en la detección de enfermedades del trigo, desarrollado por el usuario Shaq2 en el contexto del proyecto ChashiBhAI, orientado a la agricultura de Bangladés. El modelo parte de una arquitectura YOLO26-cls de Ultralytics y se distribuye convertido a TFLite en precisión FP16, con un objetivo claro de inferencia en dispositivo (on-device), lo que lo hace apto para despliegues en teléfonos móviles o dispositivos de borde sin conectividad.

La entrada del modelo es un tensor `[1, 640, 640, 3]` en formato NHWC y la salida es un vector de 11 clases con softmax, sin NMS (al ser clasificación pura, no detección). El preprocesado documentado es un centre-crop de la variante C. La versión 2 convive en el repositorio con los artefactos de la generación anterior, conservados por el autor.

Se trata de un modelo de nicho, con 52 descargas y 1 like en el momento de la consulta, sin información publicada sobre composición del dataset, número de parámetros ni resultados de benchmarks. Su relevancia es práctica y local: clasificación de enfermedades del trigo en un contexto agrícola específico, con licencia MIT que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-cls (Ultralytics), exportada a TFLite |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (TFLite); el autor no documenta otras variantes |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | TFLite (FP16); artefactos originales de Ultralytics no detallados en la model card |
| Entrada | `[1, 640, 640, 3]` NHWC |
| Salida | `[1, 11]` softmax, sin NMS |
| Preprocesado | centre-crop variante C |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura de partida es YOLO26-cls, la variante de clasificación de la familia YOLO26 de Ultralytics. Se trata de una red convolucional de una sola etapa adaptada a clasificación de imagen completa: en lugar de predecir cajas delimitadoras, produce un vector de probabilidades sobre las clases del dataset. El modelo se ha exportado a TensorFlow Lite en FP16, lo que reduce el peso y acelera la inferencia en CPU y aceleradores móviles, manteniendo una precisión cercana a FP32 en la mayoría de casos.

No se ha publicado información sobre el número de tokens de entrenamiento (no aplica), la composición del dataset, el número de imágenes por clase, si hubo aumento de datos, ni si se aplicaron técnicas de ajuste fino adicionales. Tampoco se documentan innovaciones técnicas más allá de la propia exportación a TFLite y el esquema de preprocesado centre-crop variante C. La model card es extremadamente escueta y se limita a describir el contrato de entrada/salida.

## Capacidades

- Clasificación de imágenes de trigo en 11 clases de enfermedad (las etiquetas concretas no se detallan en la model card).
- Inferencia on-device gracias al formato TFLite FP16, apta para dispositivos sin GPU dedicada.
- Preprocesado definido y reproducible: entrada `[1, 640, 640, 3]` NHWC con centre-crop variante C.
- Salida softmax directa de 11 dimensiones, sin postprocesado NMS.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador de visión puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Diagnóstico de campo en teléfono móvil: la app captura una foto de la hoja de trigo, aplica el centre-crop variante C, redimensiona a 640x640 y ejecuta el TFLite FP16 en local para devolver la clase de enfermedad. Adecuado por su tamaño reducido y ausencia de dependencia de red.
- Estación de monitorización agrícola con Raspberry Pi: el modelo puede ejecutarse en CPU ARM con el runtime TFLite, permitiendo clasificación periódica de imágenes capturadas por una cámara fija en parcela.
- Triaje previo a asesoramiento agronómico: el clasificador filtra imágenes y deriva solo los casos sospechosos a un agrónomo humano, reduciendo carga de revisión manual.
- Etiquetado asistido de datasets agrícolas: usar el modelo como preanotador para acelerar la construcción de nuevos conjuntos de imágenes de trigo, revisando después las predicciones de baja confianza.
- Integración en drones o vehículos agrícolas: al ser TFLite FP16 y no requerir NMS, encaja en pipelines de inferencia de baja latencia sobre hardware embebido.
- Investigación agronómica comparativa: servir como línea base reproducible (licencia MIT, entrada/salida documentadas) para comparar con otros clasificadores de enfermedades del trigo en la región de Bangladés.
- Aplicación educativa o de extensión agrícola: demo interactiva que muestre al agricultor la clase predicha y recomendaciones asociadas, ejecutándose en el propio dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un modelo convolucional de clasificación exportado a TFLite FP16 con entrada 640x640, la huella esperada es de decenas a pocos cientos de MB, muy por debajo de un modelo de lenguaje.
- GPU recomendadas: no se especifican; el formato TFLite está pensado para CPU y aceleradores móviles (GPU integradas, NPU/DSP Android, Core ML en iOS).
- Cabe en GPU de consumo: sí, con margen amplio, aunque el despliegue natural es CPU/edge.
- Opciones de despliegue: runtime TensorFlow Lite (Python, Android, iOS), intérprete TFLite con delegado GPU o NNAPI; también es posible reexportar desde Ultralytics si se dispone de los pesos originales.
- Latencia y throughput: no disponibles; dependerán del dispositivo y del delegado TFLite empleado.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas: la model card no publica parámetros, dataset ni métricas. A modo orientativo de categoría:

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChashiBhAI Wheat Disease Classifier v2 | YOLO26-cls → TFLite FP16 | 640x640x3 NHWC | 11 clases softmax | MIT | Hugging Face |
| Clasificadores YOLO-cls de Ultralytics (genéricos) | CNN clasificación | configurable | configurable | AGPL/Enterprise según versión | Ultralytics |
| MobileNetV3 / EfficientNet-Lite (TFLite) | CNN clasificación | configurable | configurable | Apache 2.0 / varias | TensorFlow Hub |

La comparación cuantitativa de precisión, parámetros y latencia no está disponible.

## Limitaciones y advertencias

- No se documenta el dataset de entrenamiento: se desconoce la distribución de clases, el balance, la procedencia de las imágenes y si cubre condiciones de campo reales (iluminación, fondo, variedades de trigo).
- Riesgo de sobreajuste al contexto de Bangladés: el modelo puede generalizar mal a otras regiones, variedades o enfermedades no representadas en las 11 clases.
- Riesgo de falsos negativos en producción agrícola: una clasificación errónea puede derivar en tratamientos inadecuados; se recomienda validación humana en decisiones críticas.
- Las 11 etiquetas de clase no se enumeran en la model card, lo que dificulta la integración sin inspeccionar el artefacto.
- El preprocesado es parte del contrato: usar un recorte o redimensionado distinto al centre-crop variante C puede degradar gravemente las predicciones.
- Coexistencia de artefactos de la generación anterior en el repositorio: es necesario seleccionar explícitamente los ficheros de `v2/` para evitar cargar pesos obsoletos.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, pero sin garantías por parte del autor.
- Sin métricas publicadas: no es posible estimar precisión, recall ni calibración antes de desplegar; se recomienda evaluar sobre un conjunto propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shaq2/chashibhai-wheat-disease-cls
- Ultralytics (framework de origen): https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com
- TensorFlow Lite (runtime de despliegue): https://www.tensorflow.org/lite
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
