# ZhengPeng7/GLCNet-Plus-PRW

## Resumen

GLCNet-Plus-PRW es un modelo de búsqueda de personas (*person search*) desarrollado por ZhengPeng7, que combina detección de personas y re-identificación en un único pipeline. Dada una consulta (una imagen con una caja que delimita a una persona) y una galería de imágenes de escena, el modelo detecta todas las personas presentes en la galería y ordena las imágenes según la similitud de su mejor coincidencia con la persona consultada.

El modelo emplea como *backbone* DINOv3-L y la arquitectura GLCNet+ (una evolución de GLCNet, arXiv:2112.02500), con 257.009.277 parámetros y un repositorio de 1,0 GB en formato safetensors. Está entrenado específicamente sobre el conjunto de entrenamiento de PRW (5.704 imágenes, 482 identidades) durante 12 épocas.

Su relevancia radica en que ofrece un pipeline completo de búsqueda de personas con pesos autocontenidos (el backbone DINOv3 va incluido en `model.safetensors`), licencia MIT y una API de alto nivel (`search`, `detect_people`, `embed_query`, `rank`) que simplifica su integración en sistemas de videovigilancia y análisis forense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (detector de personas con RPN y RoI heads + proyecciones de embeddings de re-ID) |
| Parametros totales | 257.009.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen con lado corto a 900 px y lado largo máximo de 1500 px) |
| Tipos de cuantizacion | no disponible (soporte de bfloat16 para los módulos de cómputo intensivo en GPU; float32 por defecto) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLCNet-Plus-PRW es un modelo de visión por computador para *person search* que unifica detección y re-identificación. La arquitectura GLCNet+ utiliza un backbone DINOv3-L como extractor de características, una *region proposal network* (RPN) y *RoI heads* para detectar personas, y proyecciones de embeddings para generar representaciones de re-identificación. El modelo devuelve, para cada imagen de la galería, la caja de la persona más parecida a la consulta, una puntuación de similitud (producto interno de los embeddings de re-ID) y una puntuación de detección.

El entrenamiento se realizó sobre el conjunto de entrenamiento de PRW (5.704 imágenes, 482 identidades, capturadas con 6 cámaras en la Universidad de Tsinghua en el verano de 2014) durante 12 épocas, siguiendo el calendario de entrenamiento del código de GLCNet+ para este dataset. Los pesos publicados corresponden a la época 12. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de ajuste, ni sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Detección de personas en imágenes de escena mediante RPN y RoI heads.
- Re-identificación de personas: genera embeddings de re-ID para consultas y para las detecciones de la galería.
- Búsqueda de personas: ordena imágenes de galería según la similitud con la persona consultada (`model.search`).
- Detección reutilizable: permite detectar las personas de una galería una sola vez (`model.detect_people`) y reutilizar esas detecciones para múltiples consultas (`model.rank`).
- Salida estructurada por imagen: índice de imagen, caja de la mejor coincidencia (x1, y1, x2, y2), puntuación de similitud y puntuación de detección.
- Inferencia en GPU con pesos en bfloat16 para los módulos de cómputo intensivo (backbone DINOv3, RPN, RoI heads y proyecciones de embeddings), manteniendo BatchNorm y aritmética de cajas en float32.
- Funcionamiento offline una vez descargado `model.safetensors`, ya que incluye el backbone DINOv3.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Vigilancia y seguridad en espacios públicos: el modelo permite localizar a una persona concreta (definida por una caja en una imagen de consulta) a lo largo de una galería de fotogramas de cámaras, ordenando los resultados por similitud de apariencia. Es adecuado porque integra detección y re-identificación en un único pipeline con 76,1 de mAP en PRW.
- Análisis forense de vídeo: dado un fotograma con la persona de interés, se puede procesar una secuencia de imágenes extraídas de grabaciones para identificar los fotogramas donde aparece y obtener las cajas de localización, gracias a la salida estructurada con `box`, `score` y `detection_score`.
- Búsqueda de personas en archivos fotográficos: en aplicaciones de gestión de imágenes o archivos históricos, el modelo permite recuperar imágenes que contienen a una persona a partir de una consulta, reutilizando las detecciones de la galería con `detect_people` y `rank` para múltiples consultas.
- Sistemas de control de accesos y seguimiento: combinado con un pipeline de captura, el modelo puede generar embeddings de re-ID de las personas detectadas y compararlos con consultas registradas, aprovechando la inferencia en bfloat16 en GPU para reducir el coste de cómputo.
- Investigación en re-identificación y person search: sirve como punto de partida reproducible (licencia MIT, pesos safetensors autocontenidos) para evaluar o ajustar modelos sobre PRW u otros datasets de person search.
- Integración en aplicaciones de análisis de multitudes: el modelo detecta todas las personas de una escena y puntúa cada imagen de la galería por su mejor coincidencia, lo que permite priorizar fotogramas con mayor probabilidad de contener a la persona buscada en escenas con muchas personas.
- Prototipado rápido con la API de alto nivel: `model.search(query, box, gallery)` devuelve directamente las coincidencias ordenadas, lo que facilita demos y validaciones sin implementar el pipeline de detección y re-ID por separado.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el conjunto de test de PRW (en %, mayor es mejor, sin re-ranking en tiempo de test como CBGM):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| PRW | 76,1 | 94,7 |

El conjunto de test de PRW contiene 6.112 imágenes y 2.057 consultas, cada una buscada en todos los fotogramas de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 257 millones de parámetros, los pesos en float32 ocupan aproximadamente 1,0 GB y en bfloat16 aproximadamente 0,5 GB; a ello hay que sumar la memoria de activaciones para imágenes de entrada de 900 px de lado corto y hasta 1500 px de lado largo.
- GPU recomendadas: no disponible. El modelo soporta inferencia en GPU con `use_bf16_weights_for_inference()` y también puede ejecutarse en CPU en float32.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño de los pesos (alrededor de 1 GB en float32) es compatible con GPU de consumo con suficiente VRAM para las activaciones, aunque no se han publicado requisitos concretos.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; Hugging Face Inference Endpoints (instala automáticamente `requirements.txt`); el repositorio incluye `requirements.txt` con versiones fijadas (`torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo pertenece a la categoría de *person search* (detección + re-identificación) y se evalúa sobre PRW; no se dispone de resultados de otros modelos de la misma categoría para establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El entrenamiento se realizó únicamente sobre PRW, capturado con 6 cámaras en la Universidad de Tsinghua en el verano de 2014, por lo que el rendimiento puede degradarse en dominios, condiciones de iluminación o cámaras distintas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo principal es la identificación errónea de personas (falsos positivos en la coincidencia), especialmente en escenas con muchas personas o apariencias similares.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingües; su entrada son imágenes con un tamaño configurado (lado corto a 900 px, lado largo máximo de 1500 px, `model.config.input_size`).
- Restricciones de licencia: los pesos tienen licencia MIT, pero la licencia de los datos de PRW no está declarada por sus autores ("not stated"), lo que debe tenerse en cuenta para uso comercial o redistribución de datos derivados.
- Caveats para producción: los resultados de benchmarks no están verificados (`verified: false`); el modelo requiere `trust_remote_code=True`; `use_bf16_weights_for_inference()` debe llamarse en CPU antes de `model.to('cuda')` y no se puede deshacer; el modelo funciona en float32 si no se activa bfloat16; la model card indica que el enlace al paper y al código de GLCNet+ aún no están públicos (TODO de release).
- El modelo está orientado a búsqueda de personas en imágenes; no es un modelo de propósito general y no debe usarse fuera de esa tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-PRW
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset PRW (repositorio base): https://github.com/liangzheng06/PRW-baseline
- Paper de PRW (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Zheng_Person_Re-Identification_in_CVPR_2017_paper.html
- Paper de GLCNet (arXiv:2112.02500): https://arxiv.org/abs/2112.02500
