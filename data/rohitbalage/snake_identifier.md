# rohitbalage/Snake_Identifier

## Resumen

Rstar Snake Identifier V1 es un modelo de clasificación de imágenes desarrollado por Rohit Balage que identifica 377 especies de serpientes a partir de fotografías RGB. Está construido mediante transfer learning y fine-tuning sobre EfficientNetB0 con pesos preentrenados en ImageNet, y se distribuye en formato Keras (para investigación y reentrenamiento) y en dos variantes TensorFlow Lite cuantizadas (Float16 e INT8) orientadas a despliegue en Android y dispositivos edge.

El modelo se entrenó con imágenes seleccionadas del conjunto de datos SnakeCLEF2023 (90.498 imágenes de entrenamiento y 8.561 de validación, 99.059 en total), un recurso de investigación para identificación automática de especies de serpientes. Su propuesta principal es la inferencia completamente offline en dispositivos móviles, sin necesidad de conexión a internet, lo que resulta relevante para aplicaciones de biodiversidad, conservación y seguridad en campo donde la conectividad es limitada.

El repositorio ocupa 5,3 GB e incluye los pesos en tres formatos, la lista de etiquetas, el mapeo de clases y metadatos de especies. No se especifica licencia en la información disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetB0 (CNN con transfer learning desde ImageNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | Float16, INT8 (TensorFlow Lite); Keras en precisión original |
| Idiomas soportados | en (etiquetas de especies en inglés) |
| Licencia | no disponible |
| Formato de pesos | Keras (.keras), TensorFlow Lite (.tflite) Float16 e INT8 |

Especificaciones adicionales de entrada y salida:

| Parametro | Valor |
|---|---|
| Tarea | Clasificación de imágenes (image-classification) |
| Resolución de entrada | 224 × 224 × 3, RGB, rango de píxeles 0–255 |
| Preprocesamiento | Redimensionado con padding (resize with padding) |
| Activación de salida | Softmax sobre 377 clases |
| Especies soportadas | 377 |
| Framework | TensorFlow / Keras |
| Versión del modelo | 1.0.0 |

## Arquitectura y entrenamiento

El modelo parte de EfficientNetB0 con pesos preentrenados en ImageNet y sustituye la cabeza de clasificación original por una cabeza personalizada de 377 clases correspondientes a especies de serpientes. El entrenamiento se realizó por transfer learning y fine-tuning de capas preentrenadas seleccionadas, no desde cero. El pipeline documentado incluye recolección y extracción del dataset, análisis y limpieza de metadatos, selección de especies, preparación de particiones de entrenamiento y validación, preprocesamiento y aumento de imágenes, transfer learning, fine-tuning, evaluación y selección de checkpoint, conversión a TensorFlow Lite y cuantización a Float16 e INT8.

Los datos de entrenamiento proceden de SnakeCLEF2023: 90.498 imágenes de entrenamiento y 8.561 de validación, con 99.059 imágenes totales y 377 especies seleccionadas. Las imágenes originales no se incluyen en el repositorio. No se documenta el número de épocas, hiperparámetros de entrenamiento, composición exacta del dataset ni si se aplicaron técnicas de regularización específicas más allá del aumento de imágenes. EfficientNetB0 se referencia mediante el paper de Tan y Le (2019), arXiv:1905.11946.

## Capacidades

- Clasificación de imágenes de serpientes en 377 especies, con predicciones de nombre científico.
- Soporte de clasificación Top-K, útil para mostrar candidatos alternativos cuando la confianza es baja.
- Inferencia offline sin conexión a internet, adecuada para entornos de campo.
- Tres formatos de despliegue: Keras para investigación y reentrenamiento, TFLite Float16 e INT8 para móvil y edge.
- Compatibilidad con Android y dispositivos edge mediante TensorFlow Lite.
- Posibilidad de fine-tuning adicional sobre el modelo Keras original.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling: es exclusivamente un clasificador de imágenes.
- Capacidad multilingüe limitada a etiquetas de especies en inglés.

## Casos de uso

- Identificación de serpientes en campo sin conectividad: una aplicación Android integra el modelo TFLite INT8 y clasifica una foto capturada por el usuario entre 377 especies, funcionando sin red en zonas rurales o de conservación.
- Apoyo a la conservación y biodiversidad: investigadores y ciudadanos registran avistamientos con nombre científico predicho, alimentando bases de datos de distribución de especies.
- Educación y divulgación herpetológica: aplicaciones educativas que muestran la especie probable y datos de referencia a partir de `snake_species_info.json`.
- Triage de seguridad en primeros auxilios: una app de asistencia puede ofrecer la especie más probable y candidatos Top-K para que el personal sanitario valore el riesgo, siempre como apoyo y no como diagnóstico definitivo.
- Monitorización en estaciones edge: cámaras trampa con Raspberry Pi u otro dispositivo edge ejecutan el modelo cuantizado para detectar y clasificar serpientes en un hábitat concreto.
- Investigación y reentrenamiento: el modelo Keras permite a desarrolladores ajustar la cabeza de clasificación a especies locales o ampliar el número de clases con nuevos datos.
- Prototipado de pipelines de visión para fauna: base para experimentos de clasificación de otras especies mediante transfer learning sobre la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, F1, top-1 ni top-5 sobre el conjunto de validación ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; EfficientNetB0 a 224 × 224 es un modelo pequeño que en la práctica cabe en menos de 1 GB de VRAM en precisión completa, pero el dato no está documentado en la ficha.
- GPU recomendadas: no disponible. Para entrenamiento y fine-tuning se recomienda una GPU con al menos 8–12 GB de VRAM, aunque no se especifica en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño de EfficientNetB0, aunque no se documenta en la ficha.
- Despliegue en móvil y edge: variantes TFLite Float16 e INT8 diseñadas para Android y dispositivos edge; el tamaño exacto de cada archivo no está disponible.
- Opciones de despliegue: TensorFlow / Keras para servidor o investigación; TensorFlow Lite para Android y edge. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparaciones publicadas en la información proporcionada. Como referencia estructural, se puede comparar con otros clasificadores de imágenes basados en EfficientNetB0, pero no hay métricas del modelo que permitan una comparación cuantitativa.

| Modelo | Arquitectura | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rstar Snake Identifier V1 | EfficientNetB0 | 377 especies de serpientes | 224 × 224 × 3 | no disponible | Hugging Face (rohitbalage/Snake_Identifier) |
| EfficientNetB0 (ImageNet) | EfficientNetB0 | 1.000 clases generales | 224 × 224 × 3 | según distribución original | TensorFlow / Keras |
| Otros clasificadores SnakeCLEF2023 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- No se publican métricas de precisión ni de rendimiento, por lo que no es posible evaluar la fiabilidad real del modelo en producción.
- Riesgo de alucinación: el modelo siempre devuelve una de las 377 clases con una probabilidad softmax; ante imágenes ambiguas, de baja calidad o de especies no incluidas, puede asignar una especie incorrecta con confianza aparente. Se recomienda usar Top-K y umbrales de confianza.
- Solo cubre 377 especies de serpientes; cualquier especie fuera de ese conjunto se clasificará erróneamente dentro de las clases conocidas.
- Entrenado con imágenes de SnakeCLEF2023 procedentes de iNaturalist y HerpMapper, lo que puede introducir sesgos de dominio (iluminación, fondo, ángulo, calidad de cámara) y sesgos geográficos en la distribución de especies.
- El modelo no debe usarse como herramienta de diagnóstico médico ni como única fuente para decisiones de seguridad ante mordeduras.
- No se documenta el número de parámetros, el tamaño de los archivos TFLite ni los requisitos exactos de memoria en dispositivo.
- El repositorio ocupa 5,3 GB, lo que puede ser excesivo para despliegues con almacenamiento limitado si se descarga completo; conviene seleccionar solo la variante TFLite necesaria.
- Las etiquetas y metadatos están en inglés; no hay soporte multilingüe documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohitbalage/Snake_Identifier
- SnakeCLEF2023 (sitio oficial): https://www.imageclef.org/SnakeCLEF2023
- ImageCLEF: https://www.imageclef.org/
- iNaturalist: https://www.inaturalist.org/
- HerpMapper: https://www.herpmapper.org/
- Paper de EfficientNet (Tan y Le, 2019): https://arxiv.org/abs/1905.11946
