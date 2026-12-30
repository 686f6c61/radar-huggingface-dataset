# ZhengPeng7/GLCNet-Plus_lite-PRW

## Resumen

GLCNet-Plus_lite-PRW es un modelo de búsqueda de personas (person search) desarrollado por ZhengPeng7, que combina detección de personas y re-identificación en un único pipeline. Dada una consulta (una imagen con una caja que delimita a una persona) y una galería de imágenes de escena, el modelo detecta todas las personas presentes en la galería y ordena las imágenes según la similitud de su mejor coincidencia con la consulta.

Se trata de la variante "lite" de GLCNet+, el método presentado en el artículo "Contextual Person Search with Extended Identity" (arXiv:2612.44197). Esta versión emplea como backbone DINOv3-S+ en lugar del backbone de mayor tamaño, lo que reduce el fichero de pesos a unos 0,1 GB (frente a aproximadamente 1 GB de la versión completa) y acelera la inferencia a cambio de una cierta pérdida de precisión.

El modelo cuenta con 29.455.101 parámetros, se distribuye en formato safetensors con código personalizado (`trust_remote_code=True`) y está entrenado específicamente sobre el conjunto de entrenamiento de PRW. Es relevante para investigadores y desarrolladores que necesitan un componente de búsqueda de personas ligero y desplegable en entornos con recursos limitados, con resultados publicados de 67,6 mAP y 93,8 top-1 en el conjunto de test de PRW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-S+ (extracción de características y detección de personas) |
| Parametros totales | 29.455.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | bf16 para inferencia (método `use_bf16_weights_for_inference`); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLCNet+ es un método de búsqueda de personas que unifica la detección de personas en imágenes de escena con la re-identificación de las mismas. En esta variante "lite", el backbone es DINOv3-S+, un extractor de características visuales de menor tamaño que el utilizado en la versión completa del modelo. El pipeline expone dos operaciones principales: `detect_people(image)`, que detecta las personas de una imagen, y `search(query, box, gallery)`, que devuelve una entrada por imagen de galería con la mejor coincidencia (índice de imagen, caja de la persona, puntuación de similitud como producto interno de los embeddings de re-ID y puntuación de detección).

El entrenamiento se realizó sobre el conjunto de entrenamiento de PRW (5.704 imágenes, 482 identidades) durante 12 épocas, siguiendo el calendario del código de GLCNet+ para este conjunto de datos. Los pesos publicados corresponden a la época 10. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens o ejemplos procesados. Tampoco se detalla la composición completa del dataset más allá de PRW, ni innovaciones técnicas adicionales como decodificación especulativa.

## Capacidades

- Detección de personas en imágenes de escena (cajas delimitadoras con puntuación de detección).
- Re-identificación de personas: generación de embeddings de re-ID para comparar una persona consultada con las detectadas en la galería.
- Búsqueda de personas: ordenación de imágenes de galería por similitud con la consulta, devolviendo la mejor coincidencia por imagen.
- Procesamiento de múltiples consultas sobre una misma galería, reutilizando las detecciones mediante `detect_people`.
- Ejecución en GPU con pesos bf16 mediante `use_bf16_weights_for_inference`; también operable en CPU.
- Funcionamiento offline una vez descargado `model.safetensors`, que incluye el backbone DINOv3.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Búsqueda de personas en grabaciones de vigilancia: dada una caja de una persona en un fotograma de consulta, el modelo detecta a todas las personas de los fotogramas de la galería y los ordena por similitud, lo que permite localizar a un individuo a lo largo de múltiples cámaras.
- Recuperación visual en archivos de vídeo: procesando las imágenes de un archivo con `detect_people` una sola vez y reutilizando las detecciones para múltiples consultas con `search`, se pueden responder búsquedas repetidas de forma eficiente.
- Sistemas de alerta en entornos controlados: integración en pipelines que comparan las detecciones de una cámara con una lista de personas de interés, usando la puntuación de similitud (producto interno de embeddings) como umbral de coincidencia.
- Análisis forense de material audiovisual: localización y priorización de fotogramas candidatos para revisión humana, aprovechando el ranking top-1 del modelo para reducir el volumen de imágenes a inspeccionar.
- Prototipado e investigación en re-identificación: uso del modelo como baseline ligero (0,1 GB) para experimentos de person search en PRW sin necesidad de infraestructura de GPU de gran tamaño.
- Despliegue en entornos con recursos limitados: al pesar unos 0,1 GB y soportar inferencia en bf16, es adecuado para servicios de búsqueda de personas en dispositivos con GPU de gama media o incluso CPU para cargas por lotes.
- Demostraciones interactivas: el modelo alimenta la demo online "needle-in-the-crowd" en Hugging Face Spaces, por lo que puede integrarse en aplicaciones de demostración con ejemplos de PRW.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de PRW (en %, mayor es mejor, sin re-ranking en tiempo de test como CBGM, con pesos bf16 en la configuración de inferencia por defecto):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| PRW | 67,6 | 93,8 |

Notas del autor: el registro de evaluación guardado con estos pesos se escribió durante el entrenamiento, con pesos float32 bajo autocast bf16, por lo que sus cifras difieren de la tabla en hasta 0,5 puntos. No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa aproximadamente 0,1 GB en safetensors, y el modelo puede ejecutarse con pesos bf16 mediante `use_bf16_weights_for_inference` (invocado en CPU antes de `.to('cuda')`).
- GPU recomendadas: no disponible; el tamaño reducido del modelo (29,4 M de parámetros) hace previsible su ejecución en GPU consumer, aunque el autor no publica recomendaciones concretas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte de bf16 o fp32 dada la huella de pesos de ~0,1 GB; no se especifican modelos concretos.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; Hugging Face Inference Endpoints (instala automáticamente `requirements.txt`, con versiones fijadas: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`); ejecución offline tras la descarga. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el autor solo indica que esta variante "lite" corre más rápido que la versión con backbone mayor, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PRW mAP / top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus_lite-PRW (este modelo) | 29.455.101 | no aplica (visión) | 67,6 / 93,8 | MIT | Hugging Face (ZhengPeng7/GLCNet-Plus_lite-PRW), ~0,1 GB |
| GLCNet+ completo (backbone mayor) | no disponible | no aplica (visión) | no disponible en la información proporcionada | MIT (según repositorio del autor) | Hugging Face (búsqueda "ZhengPeng7/GLCNet-Plus"), ~1 GB |
| Otros modelos de person search | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos de person search en la información proporcionada para una comparativa numérica rigurosa.

## Limitaciones y advertencias

- El modelo está entrenado únicamente sobre PRW (482 identidades, 5.704 imágenes de entrenamiento), por lo que su generalización a otros dominios, cámaras o distribuciones de escena no está documentada.
- Los resultados publicados (67,6 mAP, 93,8 top-1) corresponden a la configuración de inferencia por defecto sin re-ranking en tiempo de test (como CBGM); añadir re-ranking puede alterar las cifras, y el registro de evaluación del entrenamiento difiere hasta 0,5 puntos.
- La variante "lite" sacrifica precisión frente a la versión completa de GLCNet+ con backbone mayor, según indica el propio autor.
- El modelo requiere `trust_remote_code=True` y depende de versiones concretas de `torch`, `torchvision`, `timm`, `transformers`, `numpy` y `pillow`; pueden surgir incompatibilidades con entornos distintos a los verificados.
- La licencia del modelo es MIT, pero la licencia de los datos de PRW no está declarada por sus autores ("not stated"), lo que debe considerarse antes de un uso comercial o de la redistribución de datos derivados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las puntuaciones de similitud y las detecciones pueden producir falsos positivos; se recomienda validar con umbrales y revisión humana en aplicaciones sensibles.
- No se documentan sesgos demográficos ni evaluaciones de equidad; en aplicaciones de vigilancia y búsqueda de personas existen riesgos legales y éticos que deben evaluarse.
- No se documentan idiomas soportados ni capacidades de texto; el modelo es exclusivamente visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-PRW
- Artículo (arXiv): https://arxiv.org/pdf/2612.44197
- Material suplementario (PDF): https://drive.google.com/file/d/1YpXeU79xaI5uMS3spOFE7TRaomavGAO0/view
- Código: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos de GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset PRW (repositorio de referencia): https://github.com/liangzheng06/PRW-baseline
- Artículo de PRW (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Zheng_Person_Re-Identification_in_CVPR_2017_paper.html
