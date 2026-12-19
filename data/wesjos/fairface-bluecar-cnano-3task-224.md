# wesjos/fairface-bluecar-cnano-3task-224

## Resumen

FairFace-BlueCar-CNano-3Task-224 es un modelo de clasificación de imágenes desarrollado por el usuario wesjos, basado en el backbone ConvNeXt-Nano y entrenado sobre el conjunto de datos FairFace. Su tarea consiste en predecir tres atributos faciales de forma simultánea: raza (7 clases), género (2 clases) y edad (9 rangos ordenados). Con 14.963.457 parámetros y una entrada RGB de 224×224 píxeles, el modelo está pensado para investigación sobre atributos faciales y auditoría de sesgos.

El modelo se obtuvo mediante destilación de conocimiento (KD) desde un profesor denominado SmokeCake, con una estrategia de top-3 sobre el conjunto race_clean_v1. Los resultados reportados en el conjunto de test limpio son 76,75 % de precisión en raza, 95,52 % en género y 59,92 % en edad, con una media de 77,39 %. La relevancia de este modelo radica en su tamaño reducido (aproximadamente 15 millones de parámetros) y en que su autor documenta explícitamente las limitaciones y los riesgos de uso, algo poco frecuente en modelos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Nano (red convolucional) |
| Parametros totales | 14.963.457 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 RGB) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, `model.pt`) |
| Idiomas soportados | no aplica (clasificación de imágenes; metadatos en inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo emplea como backbone ConvNeXt-Nano, una red convolucional moderna que combina bloques tipo Transformer con convoluciones depthwise. Sobre ese backbone se añaden tres cabezas de clasificación: una para raza (7 clases), otra para género (2 clases) y otra para edad (9 rangos ordenados). La entrada es una imagen RGB de 224×224 normalizada con media (0.485, 0.456, 0.406) y desviación típica (0.229, 0.224, 0.225), los valores estándar de ImageNet.

El entrenamiento se realizó sobre el conjunto FairFace (Karkkainen y Joo, WACV 2021), que originalmente contiene 97.698 imágenes. El autor aplicó deduplicación por SHA-256, obteniendo 77.926 imágenes de entrenamiento, 8.659 de selección y 10.931 de test, con intersecciones vacías entre particiones. El modelo se destiló desde un profesor (SmokeCake) mediante destilación de conocimiento top-3 sobre el conjunto race_clean_v1. Solo se ejecutó un único seed de entrenamiento, por lo que el autor advierte que diferencias inferiores a 0,3 puntos porcentuales deben considerarse ruido.

## Capacidades

- Clasificación de raza en 7 clases (incluyendo categorías como Latino, Middle Eastern, Indian y White).
- Clasificación de género en 2 clases.
- Clasificación de edad en 9 rangos ordenados, con métrica auxiliar de error absoluto medio (MAE) de 0,4355 rangos y una tasa de acierto dentro de ±1 rango del 96,94 %.
- Inferencia sobre imágenes RGB de 224×224 píxeles.
- Salida simultánea de las tres tareas en una sola pasada.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de visión para clasificación.

## Casos de uso

- Auditoría de sesgos en sistemas de visión: el modelo permite medir la precisión por subgrupos de raza, género y edad sobre conjuntos de validación propios, siguiendo la metodología del paper FairFace. Es adecuado porque expone las tres etiquetas de forma conjunta y su tamaño reducido facilita evaluaciones a gran escala.
- Investigación académica sobre atributos faciales: sirve como línea base reproducible para comparar técnicas de destilación o de mitigación de sesgos, ya que el autor documenta el particionado exacto (77.926 / 8.659 / 10.931) y las métricas por tarea.
- Validación de pipelines de preprocesado de datos: al ser un modelo ligero (0,1 GB de repositorio), puede integrarse en scripts de curación de datasets para detectar imágenes con atributos demográficos anómalos o mal etiquetados.
- Prototipado educativo: su API sencilla (`inference.load` y `inference.predict`) y sus dependencias mínimas (torch, timm, torchvision, pillow) lo hacen apto para demostraciones en cursos de visión por computador.
- Evaluación de robustez ante cambios de dominio: permite medir la degradación de precisión cuando las imágenes provienen de fuentes distintas a FairFace, útil para estudiar generalización de clasificadores faciales pequeños.
- Análisis de errores por subgrupo: la matriz de confusión y el recall por clase publicados por el autor sirven para identificar qué combinaciones de género y raza presentan tasas de error elevadas, un paso previo a cualquier intento de mitigación.

## Benchmarks y rendimiento

| Tarea | Exactitud | macro-F1 |
|---|---:|---:|
| Raza (7 clases) | 76,75 % | 76,40 % |
| Género (2 clases) | 95,52 % | 95,50 % |
| Edad (9 rangos ordenados) | 59,92 % | 56,62 % |
| Media de las tres tareas | 77,39 % | no disponible |

Métricas adicionales de edad: MAE de 0,4355 rangos y acierto dentro de ±1 rango del 96,94 %. El autor indica que la precisión en raza y género supera significativamente la línea base, mientras que la edad queda ligeramente por debajo de una línea base ResNet34 (59,92 % frente a 60,47 %).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 para una imagen individual, dado el tamaño de 14,96 millones de parámetros (aproximadamente 60 MB de pesos en FP32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: PyTorch nativo (script `inference.py` incluido en el repositorio), exportación a TorchScript u ONNX no documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FairFace-BlueCar-CNano-3Task-224 | 14,96 M | Raza + género + edad | 224×224 RGB | CC BY 4.0 | Hugging Face |
| Línea base ResNet34 (mencionada por el autor) | no disponible | Raza + género + edad | no disponible | no disponible | no disponible |
| Profesor SmokeCake (origen de la destilación) | no disponible | Raza + género + edad | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables con especificaciones detalladas. El autor cita una línea base ResNet34 con precisión de edad del 60,47 %, pero no detalla su configuración ni su disponibilidad.

## Limitaciones y advertencias

- Uso restringido a investigación: el autor prohíbe explícitamente su uso en vigilancia, verificación de identidad, contratación, concesión de créditos u otras decisiones automatizadas de alto riesgo.
- Test set reutilizado: el conjunto de test congelado se ha empleado al menos 8 veces en el proyecto, por lo que las métricas son descriptivas y no constituyen una confirmación independiente.
- Un solo seed de entrenamiento: diferencias inferiores a 0,3 puntos porcentuales deben tratarse como ruido estadístico.
- Sesgos conocidos: los límites entre razas (especialmente Latino, Middle Eastern, Indian y White) son ambiguos; la edad es la tarea más débil; algunos subgrupos de género×raza presentan tasas de error significativamente más altas.
- Origen de las etiquetas: las etiquetas provienen de las anotaciones de FairFace y no representan la identidad real ni la autopercepción de las personas fotografiadas.
- Licencia de las imágenes: aunque el modelo se distribuye bajo CC BY 4.0, las imágenes originales de FairFace provienen de YFCC100M y tienen licencias diversas.
- Licencia de los pesos preentrenados de ConvNeXt-Nano: debe consultarse la página de publicación original para conocer sus términos.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/fairface-bluecar-cnano-3task-224
- Paper FairFace (Karkkainen y Joo, WACV 2021): no se proporciona URL directa en la información disponible; la referencia bibliográfica completa figura en la model card.
