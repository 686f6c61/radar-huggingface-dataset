# qixiansheng/Depth-Anything-3

## Resumen

Depth Anything 3 es un modelo de estimación de profundidad (depth estimation) desarrollado por ByteDance-Seed, distribuido en esta ficha como un repackaging en formato single-file safetensors para su uso directo en ComfyUI. El repositorio `qixiansheng/Depth-Anything-3` no es el repositorio oficial del modelo, sino una conversión de los pesos originales de la familia DA3 (variantes BASE, METRIC-LARGE, MONO-LARGE y SMALL) publicada por el usuario qixiansheng, con licencia Apache 2.0.

El modelo resuelve la predicción de mapas de profundidad densos a partir de imágenes o vídeo, una tarea fundamental para reconstrucción 3D, composición visual, generación de efectos de desenfoque por profundidad y pipelines de postproducción. La familia DA3 incluye variantes monocular y métrica, lo que permite tanto profundidad relativa como profundidad absoluta en unidades físicas.

La relevancia de esta ficha es práctica: empaqueta los pesos en un formato que ComfyUI puede cargar directamente desde `models/geometry_estimation/`, con workflows oficiales de Comfy-Org para imagen y vídeo. No se dispone de información sobre arquitectura interna, número de parámetros ni datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimación de profundidad; detalles no publicados en esta ficha) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors single-file) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (single-file, para ComfyUI) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. La model card del repackaging se limita a indicar que se trata de una conversión de los pesos originales de la familia Depth Anything 3 de ByteDance-Seed y a describir la estructura de carpetas para ComfyUI. No se detallan capas, tipo de backbone, mecanismo de atención ni innovaciones técnicas.

Tampoco se especifican los datos de entrenamiento: número de imágenes, composición del dataset, uso de datos sintéticos, técnicas de destilación o ajuste fino. Las variantes incluidas (BASE, METRIC-LARGE, MONO-LARGE y SMALL) sugieren distintos equilibrios entre tamaño y tipo de salida (profundidad relativa frente a métrica), pero no hay información publicada en esta ficha sobre sus diferencias técnicas concretas.

## Capacidades

- Estimación de profundidad densa a partir de una imagen individual (variantes MONO y BASE).
- Estimación de profundidad métrica (variante METRIC-LARGE), que produce distancias en unidades físicas en lugar de profundidad relativa.
- Procesamiento de vídeo para generar mapas de profundidad por fotograma, según el workflow oficial de Comfy-Org.
- Integración nativa en ComfyUI mediante el nodo de estimación de geometría y los workflows `utility_depth_anything3_image_depth_estimation` y `utility_depth_anything3_video_depth_estimation`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No se documentan capacidades de segmentación, detección de objetos ni otras tareas de visión más allá de la profundidad.

## Casos de uso

- Postproducción de vídeo y cine: generar mapas de profundidad por fotograma para aplicar desenfoque selectivo, sustitución de fondos o efectos de paralaje sin necesidad de captura con cámara de profundidad. La variante de vídeo de ComfyUI permite procesar secuencias completas.
- Reconstrucción 3D a partir de imágenes: usar los mapas de profundidad como entrada para pipelines de fotogrametría o generación de mallas, especialmente con la variante METRIC-LARGE cuando se requiere escala física real.
- Composición en VFX y motion graphics: emplear la profundidad estimada para integrar elementos CGI con oclusión y desenfoque coherentes con la escena original.
- Previsualización de escenas para robótica y conducción autónoma: la profundidad métrica permite estimar distancias a obstáculos en prototipos de bajo coste antes de desplegar sensores dedicados.
- Generación de imágenes con control de profundidad (ControlNet-style): usar el mapa de profundidad como condicionamiento en pipelines de difusión dentro de ComfyUI para preservar la estructura geométrica de una imagen de referencia.
- Herramientas de edición fotográfica: aplicar desenfoque de fondo sintético (efecto bokeh) o recorte por profundidad en aplicaciones de retoque, con la variante SMALL para despliegue ligero en local.
- Análisis de escenas en investigación: generar datasets de profundidad pseudo-etiquetada para entrenar o evaluar otros modelos de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio completo ocupa 3,4 GB, pero incluye cuatro variantes; cada una se carga por separado. La variante SMALL debería caber en GPUs consumer con 4-6 GB, mientras que las variantes LARGE requerirán más memoria, aunque no se especifica la cifra exacta.
- GPU recomendadas: no disponible. Por el tamaño del repo, es plausible que las variantes SMALL y BASE funcionen en RTX 3060/4060 y superiores, y las LARGE en RTX 3090/4090 o GPUs de datacenter (A100, H100), pero no hay confirmación oficial en la información proporcionada.
- Cabe en GPU consumer: probablemente sí para las variantes SMALL y BASE; sin confirmación para LARGE.
- Opciones de despliegue: ComfyUI (soporte nativo mediante `models/geometry_estimation/`), y el repositorio original de ByteDance-Seed para uso fuera de ComfyUI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything 3 (este repackaging) | Estimación de profundidad monocular y métrica | no disponible | no aplica | Apache 2.0 | Hugging Face (repackaging) y repo oficial |
| Depth Anything V2 (versión anterior de la familia) | Estimación de profundidad monocular | no disponible en esta ficha | no aplica | no disponible en esta ficha | Hugging Face |
| MiDaS | Estimación de profundidad monocular | no disponible en esta ficha | no aplica | no disponible en esta ficha | Hugging Face / GitHub |
| Marigold | Estimación de profundidad basada en difusión | no disponible en esta ficha | no aplica | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a categoría y licencia.

## Limitaciones y advertencias

- Este repositorio es un repackaging no oficial de los pesos originales; para uso en producción conviene validar contra el repositorio oficial de ByteDance-Seed y las variantes originales en Hugging Face.
- No se documentan sesgos conocidos del modelo en la información disponible; como modelo de visión, puede heredar sesgos de los datasets de entrenamiento originales (no especificados aquí).
- Riesgo de alucinación: en estimación de profundidad, el equivalente son mapas de profundidad incorrectos en regiones ambiguas, superficies reflectantes, transparencias o texturas repetitivas; no se cuantifica en esta ficha.
- Limitaciones de contexto o idioma: no aplica procesamiento de lenguaje; las capacidades están limitadas a imágenes y vídeo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un repackaging conviene verificar la licencia de los pesos originales y de los workflows de Comfy-Org citados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; tratar como material de prueba.
- La fecha de creación indicada (2026-12-11) es futura respecto a la redacción habitual de fichas; verificar la integridad del repositorio antes de confiar en él.
- No se especifican requisitos de resolución de entrada ni límites de tamaño de imagen o vídeo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qixiansheng/Depth-Anything-3
- Repositorio oficial en GitHub: https://github.com/ByteDance-Seed/Depth-Anything-3
- Modelo base DA3-BASE: https://huggingface.co/depth-anything/DA3-BASE
- Modelo base DA3METRIC-LARGE: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Modelo base DA3MONO-LARGE: https://huggingface.co/depth-anything/DA3MONO-LARGE
- Modelo base DA3-SMALL: https://huggingface.co/depth-anything/DA3-SMALL
- Workflow de profundidad en vídeo (Comfy-Org): https://github.com/Comfy-Org/workflow_templates/blob/main/templates/utility_depth_anything3_video_depth_estimation.json
- Workflow de profundidad en imagen (Comfy-Org): https://github.com/Comfy-Org/workflow_templates/blob/main/templates/utility_depth_anything3_image_depth_estimation.json
