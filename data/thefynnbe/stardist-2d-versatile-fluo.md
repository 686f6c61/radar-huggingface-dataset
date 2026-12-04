# thefynnbe/stardist-2d-versatile-fluo

## Resumen

StarDist 2D Versatile Fluorescence es un modelo de segmentación de instancias de núcleos celulares en imágenes de microscopía de fluorescencia 2D. Desarrollado originalmente por Uwe Schmidt y Martin Weigert (publicado en MICCAI 2018 y WACV 2020), esta versión concreta ha sido reempaquetada por Fynn Beuttenmueller a partir de los pesos oficiales de TensorFlow alojados en Zenodo, reexportándolos a formato ONNX con tamaño de entrada dinámico.

El modelo resuelve el problema de detección y segmentación de núcleos en imágenes de fluorescencia, una tarea fundamental en pipelines de análisis de imagen biomédica. A diferencia de enfoques basados en máscaras binarias, StarDist predice polígonos estrellados-convexos (star-convex polygons) para cada objeto, lo que permite separar núcleos que se tocan o solapan. El paquete incluye el post-procesado de StarDist (supresión de no-máximos con los umbrales originales), de modo que la salida es directamente una imagen de etiquetas de instancias.

Es relevante porque ofrece un modelo ligero (5,72 MB) con entrada de tamaño dinámico, exportado a ONNX (opset 16), lo que facilita su despliegue en producción sin dependencia del ecosistema TensorFlow. El empaquetado fue generado por un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no ha sido revisado por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con predicción de polígonos estrellados-convexos (StarDist) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX en float32) |
| Idiomas soportados | en (etiquetas y documentación; el modelo no procesa texto) |
| Licencia | BSD 3-Clause |
| Formato de pesos | ONNX (opset 16); original en TensorFlow Saved Model 1.15.3 |
| Tamaño del modelo | 5,72 MB |
| Entrada | Imagen 2D monocanal de fluorescencia, ejes batch × y × x × channel, shape mínimo 208×208 con paso 16, dtype float32 |
| Salida | Etiquetas de instancia de núcleos (0 = fondo), int32, misma resolución espacial que la entrada |
| Framework de entrenamiento | TensorFlow Saved Model 1.15.3 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StarDist, basada en una U-Net que predice, para cada píxel candidato a centro de objeto, un conjunto de distancias radiales que definen un polígono estrellado-convexo. La detección de instancias se realiza mediante supresión de no-máximos sobre las puntuaciones de objetividad y los polígonos predichos, con los umbrales originales del paquete de referencia. Esta formulación permite separar objetos adyacentes sin necesidad de post-procesado de watershed.

Los detalles de entrenamiento (número de tokens, composición del dataset, número de imágenes, aumentación de datos) no están disponibles en la información proporcionada. La model card indica explícitamente que los datos de entrenamiento figuran como "missing". No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión para segmentación. La innovación técnica destacable es la exportación a ONNX con tamaño de entrada dinámico (mínimo 208×208, múltiplo de 16), que permite procesar imágenes de distintos tamaños sin reescalado fijo, a diferencia de la conversión previa de `yzx9` que fijaba 512×512.

## Capacidades

- Segmentación de instancias de núcleos celulares en imágenes de fluorescencia 2D.
- Detección de objetos mediante polígonos estrellados-convexos, con separación de núcleos en contacto.
- Salida directa como imagen de etiquetas de instancias (int32, 0 = fondo), sin post-procesado adicional por parte del usuario.
- Entrada de tamaño dinámico: acepta imágenes de al menos 208×208 píxeles en múltiplos de 16 en cada eje espacial.
- Integración con el ecosistema bioimage.io mediante `bioimageio.spec` (>= 0.5.12.0) y `bioimageio.core` (>= 0.11.0), tanto en Python como por CLI.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de segmentación.

## Casos de uso

- Análisis de imágenes de fluorescencia en laboratorio: el modelo segmenta núcleos en imágenes monocanal, permitiendo contar células y obtener máscaras de instancia para análisis morfológico posterior.
- Cuantificación de proliferación celular: al generar etiquetas de instancia, se puede calcular el número de núcleos por campo de visión y estimar índices de proliferación en experimentos in vitro.
- Pipelines de high-content screening: integrado vía `bioimageio.core`, procesa lotes de imágenes de placas multi-pocillo para extraer recuentos y morfología nuclear de forma automatizada.
- Preprocesado para análisis downstream: las máscaras de instancia sirven como entrada para herramientas de seguimiento celular, medición de intensidad por núcleo o clasificación de fenotipos.
- Despliegue en entornos sin TensorFlow: al estar en ONNX, puede ejecutarse con runtimes de inferencia ligeros en servidores o contenedores donde no se desea instalar TensorFlow.
- Prototipado rápido en investigación: su tamaño de 5,72 MB y la API de una sola llamada (`predict`) permiten validar hipótesis de segmentación en minutos sobre datasets propios antes de invertir en modelos más complejos.
- Docencia y reproducibilidad: al estar empaquetado con identificador de recurso en Hugging Face, facilita la reproducción de resultados en cursos y publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa 5,72 MB en float32, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM en la práctica, incluyendo buffers de activación para imágenes de tamaño moderado).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100. Para imágenes grandes, una GPU con más memoria acelera el procesado por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para imágenes de tamaño moderado.
- Opciones de despliegue: ONNX Runtime (principal), `bioimageio.core` (Python y CLI), y potencialmente conversión a otros runtimes ONNX compatibles. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que son específicos de modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thefynnbe/stardist-2d-versatile-fluo | StarDist (U-Net + polígonos) | Dinámica, mín. 208×208, paso 16 | ONNX opset 16 | BSD 3-Clause | Hugging Face (bioimageio) |
| yzx9/stardist-2d-versatile-fluo-onnx | StarDist (U-Net + polígonos) | Fija 512×512 | ONNX | no disponible | Hugging Face |
| Paquete original Zenodo (Schmidt & Weigert) | StarDist (U-Net + polígonos) | No disponible | TensorFlow Saved Model | BSD 3-Clause | Zenodo |

La diferencia principal frente a la conversión de `yzx9` es el tamaño de entrada dinámico y que esta versión se reexporta directamente desde los pesos originales de TensorFlow, sin derivar de la conversión previa. Frente al paquete original de Zenodo, la ventaja es el formato ONNX y la integración con bioimageio.core.

## Limitaciones y advertencias

- El paquete fue generado por un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no ha sido revisado por los autores originales del modelo.
- No apto para fines diagnósticos.
- No validado para modalidades de imagen distintas de las presentes en los datos de entrenamiento (fluorescencia 2D monocanal de núcleos).
- Sesgos potenciales por dependencia del protocolo de imagen, tipo celular específico y datos de entrenamiento limitados a determinadas especies.
- Riesgo de generalización errónea a condiciones experimentales no vistas; se recomienda validación en el dataset propio del usuario antes de uso en producción.
- Riesgo de confiar en salidas sobreconfiadas sin validación y de malinterpretar resultados.
- La licencia BSD 3-Clause permite uso comercial, pero requiere mantener el aviso de copyright y no avalar derivados con los nombres de los autores.
- Los datos de entrenamiento no están documentados en la model card, lo que dificulta evaluar la cobertura del dominio.
- El modelo solo procesa imágenes 2D monocanal; no soporta stacks 3D ni imágenes multicanal de forma nativa.

## Enlaces

- Hugging Face: https://huggingface.co/thefynnbe/stardist-2d-versatile-fluo
- Repositorio GitHub de StarDist: https://github.com/stardist/stardist
- Paper MICCAI 2018 (Cell Detection with Star-Convex Polygons): https://www.doi.org/10.1007/978-3-030-00934-2_30
- Paper WACV 2020 (Star-convex Polyhedra for 3D Object Detection and Segmentation in Microscopy): https://www.doi.org/10.1109/WACV45572.2020.9093435
- Paquete original Zenodo (StarDist Fluorescence Nuclei Segmentation): https://www.doi.org/10.5281/zenodo.6348085
- Conversión ONNX previa con entrada fija 512×512: https://huggingface.co/yzx9/stardist-2d-versatile-fluo-onnx
- Documentación de bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Perfil de Uwe Schmidt en GitHub: https://github.com/uschmidt83
- Perfil de Martin Weigert en GitHub: https://github.com/maweigert
- Licencia BSD 3-Clause: https://spdx.org/licenses/BSD-3-Clause.html
