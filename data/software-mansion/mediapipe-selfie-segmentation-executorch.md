# software-mansion/MediaPipe-Selfie-Segmentation-ExecuTorch

## Resumen

MediaPipe-Selfie-Segmentation-ExecuTorch es la exportación a formato ExecuTorch (`.pte`) del modelo de segmentación de selfies de MediaPipe, publicada por Software Mansion para su uso con la librería React Native ExecuTorch. No es un modelo de lenguaje, sino un modelo de segmentación de imagen orientado a la separación de la persona (selfie) respecto al fondo en dispositivos móviles, con variantes específicas para orientación vertical y horizontal.

El modelo original proviene de la solución Image Segmenter de MediaPipe de Google y se redistribuye aquí como programas ejecutables en dispositivo listos para producción, con backends CoreML (precisión fp16) y XNNPACK (precisión fp32). Su relevancia radica en que permite ejecutar segmentación de selfies completamente en local en iOS y Android dentro de aplicaciones React Native, sin depender de servicios en la nube.

El repositorio es muy ligero (los ficheros `.pte` ocupan entre 463 kB y 601 kB), lo que refleja un modelo compacto diseñado para inferencia en tiempo real en hardware móvil. La arquitectura subyacente no se detalla en la model card; se trata de la red de segmentación de MediaPipe, cuyos detalles internos no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación de imagen de MediaPipe (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (CoreML) y fp32 (XNNPACK) |
| Idiomas soportados | no disponible (no aplica, tarea de segmentación de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (programas ejecutables) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se trata de la red de segmentación de selfies de MediaPipe, exportada a ExecuTorch mediante el flujo de exportación de React Native ExecuTorch. El repositorio incluye dos backends: CoreML (con precisión fp16, para dispositivos Apple) y XNNPACK (con precisión fp32, multiplataforma). Existe además un backend MLX que fue exportado pero no publicado, con una nota (`mlx/NOTES.md`) que documenta el motivo del fallo.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras, ni sobre técnicas de ajuste como RLHF o DPO, ya que no aplican a este tipo de modelo ni se mencionan en la documentación. La innovación destacable es la propia exportación a ExecuTorch para ejecución en dispositivo con los backends CoreML y XNNPACK, y la disponibilidad de variantes para orientación vertical y horizontal (`landscape`).

## Capacidades

- Segmentación de imagen de selfie: separa la persona del fondo en una imagen de entrada.
- Variantes de orientación: modelos específicos para orientación vertical y horizontal (`landscape`).
- Ejecución en dispositivo: los programas `.pte` están pensados para correr localmente en iOS y Android mediante React Native ExecuTorch.
- Backends múltiples: CoreML (fp16) para Apple y XNNPACK (fp32) multiplataforma.
- Compatibilidad con el runtime ExecuTorch v1.4.1.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Efectos de cámara en aplicaciones móviles: el modelo segmenta la persona en tiempo real para aplicar fondos virtuales, blur o filtros en apps React Native, aprovechando su tamaño reducido (menos de 601 kB) y su ejecución local.
- Videollamadas con sustitución de fondo: integrado en el pipeline de vídeo de una app, permite reemplazar el fondo del usuario sin enviar frames a la nube, reduciendo latencia y preservando la privacidad.
- Edición de fotos en dispositivo: recorte automático de selfies para perfiles, stickers o composiciones, usando la variante CoreML fp16 en iOS para mayor eficiencia.
- Privacidad en procesamiento de imágenes: aplicaciones que requieren no subir imágenes a servidores pueden ejecutar la segmentación localmente con XNNPACK en Android y CoreML en iOS.
- Preprocesado para otras tareas de visión: generar máscaras de persona como paso previo a reemplazo de fondo, estimación de pose o efectos de realidad aumentada.
- Aplicaciones de redes sociales: filtros y máscaras que dependen de la silueta del usuario, con inferencia en dispositivo y sin coste de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es muy pequeño (463-601 kB por fichero `.pte`), por lo que la huella de memoria es mínima y está pensada para ejecución en dispositivo móvil.
- GPU recomendadas: no aplica en el sentido de GPU de escritorio; el modelo está orientado a aceleración en dispositivo mediante CoreML (Apple) y XNNPACK (CPU multiplataforma).
- Cabe en hardware móvil: sí, es su destino principal (iOS y Android vía React Native ExecuTorch).
- Opciones de despliegue: React Native ExecuTorch (runtime ExecuTorch v1.4.1), con backends CoreML y XNNPACK. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| MediaPipe-Selfie-Segmentation-ExecuTorch | Segmentación de selfie (ExecuTorch) | 463-601 kB por `.pte` | Apache 2.0 | Hugging Face (software-mansion) |
| MediaPipe Image Segmenter (upstream) | Segmentación de imagen | no disponible | no disponible | Google AI Edge / MediaPipe |
| Otros modelos de segmentación de selfie en ExecuTorch | Segmentación de selfie | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni limitaciones de idioma; al ser un modelo de segmentación de imagen, el riesgo de alucinación de texto no aplica, pero sí puede haber errores de segmentación en condiciones de iluminación adversas o fondos complejos (no documentado).
- Compatibilidad estricta con ExecuTorch v1.4.1: ExecuTorch no garantiza compatibilidad hacia adelante, por lo que runtimes más antiguos pueden fallar al cargar los `.pte`.
- El backend MLX fue exportado pero no publicado; su nota documenta el fallo, por lo que no hay variante MLX disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo upstream de MediaPipe.
- No hay información sobre el rendimiento ni la precisión del modelo en la documentación disponible.
- El repositorio figura con tamaño 0.0 GB y 0 likes, lo que sugiere un uso limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/MediaPipe-Selfie-Segmentation-ExecuTorch
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de React Native ExecuTorch: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Modelo upstream (MediaPipe Image Segmenter): https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Nota del backend MLX no publicado: https://huggingface.co/software-mansion/react-native-executorch-selfie-segmentation/blob/main/mlx/NOTES.md
