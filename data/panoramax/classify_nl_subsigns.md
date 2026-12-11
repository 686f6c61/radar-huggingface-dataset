# Panoramax/classify_nl_subsigns

## Resumen

`Panoramax/classify_nl_subsigns` es un modelo de clasificación de imágenes basado en la arquitectura YOLOv8 de Ultralytics, publicado por Panoramax, el proyecto de foto-cartografía libre impulsado por colectivos como OpenStreetMap Francia, el IGN francés y diversas administraciones públicas. El modelo está especializado en la clasificación de señales de tráfico secundarias de los Países Bajos (subsigns), es decir, los paneles complementarios que acompañan a las señales viarias principales y que aportan información adicional como horarios, excepciones o condiciones de aplicación.

El modelo se distribuye a través de la librería `ultralytics` y su tarea declarada en el Hub es `image-classification`, aunque los tags indican el uso de pesos YOLOv8. Con un tamaño de repositorio de 0,1 GB, se trata de un artefacto ligero pensado para integrarse en flujos de trabajo de enriquecimiento de imágenes de campo, un caso de uso central en Panoramax: procesar fotografías geolocalizadas y anotar automáticamente los elementos viarios visibles.

La relevancia del modelo es acotada pero específica: cubre una necesidad concreta dentro del ecosistema Panoramax y de la cartografía colaborativa neerlandesa, donde la clasificación automática de subsigns permite generar metadatos estructurados a partir de imágenes. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face. El modelo únicamente declara soporte para neerlandés (`nl`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (Ultralytics), tarea de clasificación de imágenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandés (`nl`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (repo basado en Ultralytics, probablemente `.pt`; no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea la familia YOLOv8 de Ultralytics, una arquitectura de red neuronal convolucional diseñada originalmente para detección de objetos y adaptada por Ultralytics también a tareas de clasificación de imágenes. En la taxonomía del Hub aparece como `image-classification`, con tags que confirman `ultralytics` y `yolov8`. El modelo base declarado es `ultralytics/assets`, lo que sugiere un ajuste fino a partir de pesos preentrenados de Ultralytics.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de clases de subsigns, ni si se aplicaron técnicas de aumento de datos o validación cruzada. Tampoco hay datos sobre resolución de entrada, número de épocas o métricas de validación. Toda esta información debería consultarse en la model card del repositorio, que no se ha podido verificar en la información disponible.

## Capacidades

- Clasificación de imágenes de señales de tráfico secundarias neerlandesas (subsigns).
- Procesamiento de fotografías de campo procedentes de la plataforma Panoramax.
- Integración con el ecosistema Ultralytics (carga mediante `ultralytics`, exportación a formatos como ONNX o TensorRT, según soporte estándar de la librería).
- Etiquetado automático de elementos viarios para enriquecimiento de metadatos geoespaciales.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No se declara soporte multilingüe más allá del contexto neerlandés de las señales.

## Casos de uso

- Enriquecimiento de imágenes Panoramax: clasificar automáticamente los subsigns visibles en fotografías de campo subidas a una instancia Panoramax, generando metadatos que faciliten la búsqueda y el filtrado por tipo de señal.
- Cartografía colaborativa con OpenStreetMap: detectar y clasificar señales secundarias a partir de imágenes georreferenciadas para ayudar a los mapeadores a registrar restricciones viarias (horarios, excepciones, condiciones) en la base de datos OSM.
- Inventario de señalización viaria: procesar lotes de fotografías de carretera para construir un catálogo clasificado de subsigns, útil para administraciones locales neerlandesas que mantienen inventarios de infraestructura.
- Control de calidad de datos: verificar que las imágenes subidas a una instancia Panoramax contienen las señales esperadas y detectar discrepancias entre la señalización registrada y la observada en campo.
- Análisis de accesibilidad y restricciones: identificar paneles complementarios que indican excepciones (por ejemplo, residentes, horarios de carga y descarga) para estudios de movilidad urbana.
- Preprocesado para pipelines de visión: usar el clasificador como etapa previa antes de un modelo de detección u OCR que extraiga el texto de los paneles, filtrando únicamente las imágenes con subsigns relevantes.
- Investigación en visión artificial aplicada: servir como referencia o punto de partida para ajustar clasificadores de señalización en otros países o regiones con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y la arquitectura YOLOv8 de clasificación, es probable que quepa holgadamente en GPUs de consumo, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. Para modelos YOLOv8 de clasificación ligeros, una RTX 3060 o superior suele ser suficiente, pero es una estimación genérica no verificada para este modelo concreto.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del artefacto, aunque no se dispone de confirmación oficial.
- Opciones de despliegue: librería `ultralytics` (Python); exportación a ONNX, TensorRT u otros formatos según el soporte estándar de Ultralytics. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de clasificación de subsigns neerlandeses ni datos de rendimiento que permitan una comparación rigurosa. Como referencia categórica, cabría comparar con otros clasificadores YOLOv8 de Ultralytics o con modelos de detección de señales de tráfico, pero no se dispone de datos verificables para establecer la comparación.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia CC BY-SA 4.0: permite uso comercial y modificaciones, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Especialización geográfica muy limitada: el modelo está entrenado para señales secundarias de los Países Bajos y no se espera que generalice a otros países sin reentrenamiento.
- Idiomas: solo se declara neerlandés; el modelo no procesa texto de forma general, por lo que el "idioma" se refiere al contexto de las señales.
- Sin información pública sobre sesgos, tasas de error, clases cubiertas ni robustez ante condiciones de iluminación, oclusión o ángulos adversos.
- Riesgo de falsos positivos y negativos en imágenes de baja calidad o con señales parcialmente visibles; no se han publicado métricas que permitan acotar este riesgo.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, tool calling ni agentes, pese a que la ficha del Hub lo etiquete como `image-classification`.
- El número de descargas (2) y de likes (0) indica un modelo muy reciente y con poca validación comunitaria; conviene evaluarlo en el dominio objetivo antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Panoramax/classify_nl_subsigns
- Panoramax (sitio principal): https://panoramax.fr/
- Instancia Panoramax IGN: https://panoramax.ign.fr/
- Explorador Panoramax: https://explore.panoramax.fr/
- Instancia Panoramax de OpenStreetMap Francia: https://panoramax.openstreetmap.fr/
- Ultralytics (librería y documentación): no se incluye enlace específico en la información disponible; el tag `ultralytics` remite al ecosistema estándar de la librería.
