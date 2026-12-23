# ZhengPeng7/GLCNet-Plus-PRW

## Resumen

GLCNet-Plus-PRW es un modelo de búsqueda de personas (person search) desarrollado por ZhengPeng7, que combina detección de personas y re-identificación en un único pipeline. Dada una consulta (una persona delimitada por una caja en una imagen) y una galería de imágenes de escena, el modelo detecta a todas las personas de la galería y ordena las imágenes según la similitud de su mejor coincidencia con la consulta. Está construido sobre la arquitectura GLCNet+ con un backbone DINOv3-L y se distribuye como pesos completos en formato safetensors dentro del repositorio de Hugging Face.

El modelo se ha entrenado específicamente sobre el conjunto de entrenamiento de PRW (5.704 imágenes, 482 identidades) durante 12 épocas, y se evalúa sobre el conjunto de test de PRW (6.112 imágenes, 2.057 consultas). Con 257 millones de parámetros, ocupa 1,0 GB en el repositorio y se integra en el ecosistema transformers mediante código remoto (`trust_remote_code=True`). Su relevancia radica en que ofrece un pipeline de búsqueda de personas listo para usar, con pesos completos que incluyen el backbone, lo que permite inferencia offline sin descargas adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (detección + re-identificación) |
| Parámetros totales | 257.009.277 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen con lado corto 900 px y lado largo máximo 1500 px) |
| Tipos de cuantización | bfloat16 (inferencia en GPU) y float32; no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo completo, backbone incluido) |

## Arquitectura y entrenamiento

GLCNet+ es un modelo de visión para búsqueda de personas que unifica detección y re-identificación. Utiliza un backbone DINOv3-L como extractor de características, junto con una red de propuesta de regiones (RPN), cabezas RoI y proyecciones de embeddings de re-identificación. El pipeline detecta personas en las imágenes de la galería y calcula embeddings de re-identificación tanto para la consulta como para cada detección, ordenando las coincidencias por el producto interno de dichos embeddings.

El entrenamiento se realizó sobre el conjunto de entrenamiento de PRW durante 12 épocas, siguiendo el schedule del código de GLCNet+ para este dataset. Los pesos publicados corresponden a la época 12. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens o composición detallada del dataset más allá de las 5.704 imágenes y 482 identidades de PRW train. Como innovación destacable, el modelo incluye un método `use_bf16_weights_for_inference()` que almacena en bfloat16 las partes computacionalmente intensivas (backbone DINOv3, RPN, cabezas RoI y proyecciones de embeddings) manteniendo BatchNorm y la aritmética de cajas en float32.

## Capacidades

- Detección de personas en imágenes de escena (pipeline object-detection).
- Re-identificación de personas mediante embeddings comparables por producto interno.
- Búsqueda de personas: dada una consulta (imagen + caja) y una galería, devuelve una entrada por imagen con persona, ordenada por similitud, incluyendo índice de imagen, caja de la mejor coincidencia, puntuación de similitud y puntuación de detección.
- Procesamiento por lotes de múltiples consultas sobre una misma galería: permite detectar personas una vez (`detect_people`) y rankear para cada consulta (`rank`).
- Extracción de embeddings de consulta (`embed_query`) y de detecciones.
- Inferencia offline una vez descargado el repositorio, sin dependencias externas de pesos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión para búsqueda de personas.

## Casos de uso

- Videovigilancia y seguridad: localizar a una persona concreta en un conjunto de fotogramas de escena mediante una consulta con caja delimitadora; el modelo detecta y ordena coincidencias en galerías de miles de imágenes (PRW test contiene 6.112 imágenes), lo que permite revisiones forenses rápidas.
- Control de accesos y verificación de identidad en entornos controlados: comparar la captura de una persona con una galería de imágenes de acceso para confirmar o descartar coincidencias, usando la puntuación de similitud como umbral configurable.
- Búsqueda retrospectiva en archivos audiovisuales: indexar detecciones de personas en fotogramas extraídos de vídeo y consultar por una persona concreta para recuperar todos los fotogramas donde aparece, aprovechando la capacidad de procesar la galería una vez y rankear múltiples consultas.
- Análisis de afluencia y seguimiento en espacios públicos: detectar personas en imágenes de cámara y agruparlas por similitud con consultas de referencia para estudiar patrones de presencia, sin necesidad de reconocimiento facial.
- Integración en pipelines de visión por computador: usar `detect_people`, `embed_query` y `rank` como componentes dentro de un sistema mayor de análisis de imagen, por ejemplo para prefiltrar candidatos antes de una verificación humana.
- Investigación en re-identificación y búsqueda de personas: servir como baseline reproducible sobre PRW con pesos públicos y licencia MIT, útil para comparar métodos de re-ranking (como CBGM) o nuevas estrategias de detección.
- Demostraciones interactivas: el modelo alimenta la demo online "needle-in-the-crowd" en Hugging Face Spaces, donde se puede probar la búsqueda con imágenes de ejemplo de PRW.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de PRW (en %, mayor es mejor), sin re-ranking en tiempo de test (como CBGM), evaluados con el código de GLCNet+ en su configuración de inferencia por defecto (pesos bf16):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| PRW | 76.1 | 94.7 |

Nota del autor: el log de evaluación guardado con estos pesos se escribió durante el entrenamiento, con pesos float32 bajo autocast bf16, por lo que sus números difieren de la tabla en hasta 0,5. Los resultados del model-index están marcados como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 257 millones de parámetros, en float32 los pesos ocupan aproximadamente 1,0 GB y en bfloat16 aproximadamente 0,5 GB, a lo que hay que sumar activaciones y memoria de las imágenes de entrada (lado corto 900 px, lado largo máximo 1500 px).
- GPU recomendadas: no disponible; el modelo soporta ejecución en GPU con bfloat16 mediante `use_bf16_weights_for_inference()` y también en CPU en float32.
- Cabe en GPU de consumo: no disponible de forma explícita, aunque por tamaño de pesos (≈1 GB en float32) es compatible con GPUs de consumo con suficiente VRAM para las activaciones; no se especifican modelos concretos.
- Opciones de despliegue: transformers con `trust_remote_code=True`; compatible con Hugging Face Inference Endpoints (que instala automáticamente `requirements.txt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Dependencias verificadas: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de búsqueda de personas sobre PRW (parámetros, contexto, rendimiento, licencia y disponibilidad). Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse solo con PRW (capturado en 6 cámaras en la Universidad de Tsinghua en verano de 2014), el rendimiento puede degradarse en dominios, condiciones de iluminación o resoluciones distintas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos en la re-identificación, especialmente con personas de apariencia similar; la puntuación de similitud debe calibrarse con umbrales.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene soporte multilingüe. La entrada de imagen está restringida a lado corto de 900 px y lado largo máximo de 1500 px.
- Restricciones de licencia: los pesos tienen licencia MIT, pero la licencia de los datos de PRW no está declarada por sus autores ("not stated"), lo que puede afectar al uso comercial de modelos entrenados con esos datos.
- Caveat de producción: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar dicho código antes de desplegarlo. `use_bf16_weights_for_inference()` debe llamarse en CPU antes de mover el modelo a CUDA y no se puede deshacer. Los resultados de benchmarks están marcados como no verificados y el log de evaluación difiere de la tabla en hasta 0,5.
- El número de descargas (81) y likes (0) indica una adopción muy limitada, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-PRW
- Código: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset PRW (baseline): https://github.com/liangzheng06/PRW-baseline
- Paper de PRW (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Zheng_Person_Re-Identification_in_CVPR_2017_paper.html
- arXiv referenciado en tags: https://arxiv.org/abs/2112.02500
