# rafiqiraihan/id-card-image-quality-classifier

## Resumen

El ID Card Image Quality Classifier es un modelo de clasificación de imágenes desarrollado por el usuario rafiqiraihan, construido sobre MobileNetV3-Small con pesos preentrenados en ImageNet y ajustado mediante transfer learning en PyTorch. Su propósito es evaluar la calidad visual de imágenes de tarjetas de identidad indonesias, clasificándolas en cuatro categorías: `good`, `blur`, `low_light` y `glare`.

El modelo resuelve un problema concreto en pipelines de procesamiento documental: detectar automáticamente imágenes mal capturadas antes de que entren en etapas posteriores de reconocimiento óptico o verificación. Con 224×224 píxeles de entrada y una arquitectura convolutional ligera, está pensado para despliegue en entornos con recursos limitados.

Es relevante como ejemplo práctico de transfer learning aplicado a control de calidad documental, con una licencia permisiva Apache 2.0. No obstante, el propio autor advierte que no realiza verificación de identidad, detección de autenticidad ni detección de fraude, y que el entrenamiento se basó en imágenes sintéticas de tarjetas dummy con degradaciones generadas artificialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 px) |
| Tipos de cuantizacion | no disponible (checkpoint en FP32) |
| Idiomas soportados | no disponible (clasificación de imagen, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`.pth`) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3-Small, una red neuronal convolucional ligera diseñada para clasificación de imágenes eficiente. Se partió de pesos preentrenados en ImageNet y se aplicó transfer learning con el backbone congelado, adaptando únicamente la capa de clasificación final a las cuatro clases objetivo. La entrada es de 224×224 píxeles en RGB, normalizada con estadísticas de ImageNet (media 0.485/0.456/0.406, desviación 0.229/0.224/0.225).

El entrenamiento utilizó el dataset `cloverx-id/indonesian-id-card-dummy` con 2.000 imágenes originales divididas antes de la aumentación en 1.280 de entrenamiento (64 %), 320 de validación (16 %) y 400 de test (20 %). Se aplicaron tres técnicas de degradación sintética para simular problemas de captura: desenfoque gaussiano con distintos tamaños de kernel, reducción de brillo con intensidad variable y patrones de reflejo brillante mediante máscaras elípticas. La aumentación se realizó por separado dentro de cada split para evitar fuga de datos, expandiendo el conjunto de test de 400 a 1.600 muestras. La configuración de entrenamiento fue CrossEntropyLoss, optimizador Adam, learning rate 0.001, batch size 16 y máximo de 50 épocas, seleccionando el checkpoint con menor pérdida de validación (obtenido en la época 31, con pérdida de validación de 0.0527).

## Capacidades

- Clasificación de imágenes de tarjetas de identidad indonesias en cuatro clases: `good`, `blur`, `low_light` y `glare`.
- Detección de problemas comunes de captura: desenfoque, iluminación insuficiente y reflejos.
- Salida con probabilidad Softmax por clase (el autor advierte que no debe interpretarse como probabilidad calibrada de acierto).
- Preprocesamiento integrado: conversión a RGB, redimensionado a 224×224 con padding preservando el aspecto, conversión a tensor y normalización con estadísticas de ImageNet.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No realiza verificación de identidad, detección de autenticidad documental ni detección de fraude.

## Casos de uso

- Control de calidad previo en pipelines de OCR: el modelo puede filtrar imágenes de tarjetas de identidad antes de pasarlas a un motor de reconocimiento óptico, descartando aquellas clasificadas como `blur`, `low_light` o `glare` para solicitar una nueva captura al usuario.
- Validación en aplicaciones móviles de onboarding: integrado en el flujo de captura de una app, permite dar retroalimentación inmediata al usuario sobre si la foto es aceptable antes de enviarla al servidor.
- Enrutamiento automático en sistemas de gestión documental: las imágenes clasificadas como `good` avanzan al procesamiento; las defectuosas se derivan a una cola de revisión o recaptura.
- Demostración educativa de transfer learning: sirve como ejemplo reproducible de ajuste de un backbone congelado de MobileNetV3-Small para una tarea de clasificación de cuatro clases con dataset propio.
- Prototipado de aseguramiento de calidad en digitalización masiva: permite estimar la proporción de imágenes defectuosas en un lote antes de invertir recursos en corrección manual.
- Filtro de preprocesado en sistemas de verificación documental de terceros: como paso previo independiente, ayuda a reducir falsos negativos causados por imágenes de baja calidad, sin asumir ninguna función de verificación de identidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test aumentado (1.600 muestras):

| Metrica | Valor |
|---|---:|
| Accuracy | 97.88 % |
| Macro Precision | 97.92 % |
| Macro Recall | 97.88 % |
| Macro F1-Score | 97.87 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| Blur | 100.00 % | 100.00 % | 100.00 % |
| Glare | 97.91 % | 93.50 % | 95.65 % |
| Good | 93.78 % | 98.00 % | 95.84 % |
| Low Light | 100.00 % | 100.00 % | 100.00 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Las métricas corresponden a un conjunto de test generado con degradaciones sintéticas, por lo que no reflejan necesariamente el rendimiento en imágenes reales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en FP32 para MobileNetV3-Small con entrada 224×224; el tamaño del repo figura como 0.0 GB (checkpoint ligero).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU con latencia aceptable para aplicaciones de filtrado por lotes.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en dispositivos edge y móviles.
- Opciones de despliegue: PyTorch nativo; exportación a TorchScript u ONNX para servir con ONNX Runtime; conversión a TFLite o Core ML para despliegue móvil. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia genérica de la categoría, MobileNetV3-Small es una arquitectura estándar de clasificación de imágenes ligeras, pero no se han encontrado en la información disponible otros clasificadores de calidad de imágenes de tarjetas de identidad con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El entrenamiento se realizó exclusivamente con imágenes sintéticas de tarjetas dummy y degradaciones generadas artificialmente (desenfoque gaussiano, reducción de brillo, reflejos elípticos); estas transformaciones pueden no representar la complejidad y diversidad de condiciones reales de captura.
- El modelo no realiza verificación de identidad, detección de autenticidad documental, validación de información personal ni detección de fraude; sus predicciones no deben tratarse como evidencia de validez o autenticidad del documento.
- La confianza Softmax de salida no está calibrada como probabilidad de acierto.
- El sesgo de dominio es alto: está especializado en tarjetas de identidad indonesias y puede degradarse en otros tipos de documento o en imágenes con condiciones de captura distintas a las sintéticas.
- El rendimiento por clase es desigual: `glare` (F1 95.65 %) y `good` (F1 95.84 %) son las clases con peor desempeño, mientras que `blur` y `low_light` alcanzan el 100 % en el conjunto de test sintético, lo que sugiere posible sobreajuste a las degradaciones artificiales.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales destacables.
- Para producción, conviene validar el modelo con imágenes reales del dominio objetivo antes de confiar en las métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/rafiqiraihan/id-card-image-quality-classifier
- Dataset utilizado: https://huggingface.co/datasets/cloverx-id/indonesian-id-card-dummy
