# ZhengPeng7/GLCNet-Plus_lite-PRW

## Resumen

GLCNet-Plus_lite-PRW es un modelo de búsqueda de personas (person search) desarrollado por ZhengPeng7, una variante "lite" de la familia GLCNet+ que emplea el backbone DINOv3-S+ en lugar del backbone más grande. Resuelve una tarea concreta: dada una persona consulta (una caja delimitadora sobre una imagen) y una galería de imágenes de escena, detecta a todas las personas de la galería y las ordena según su similitud con la consulta. Combina detección de personas y re-identificación (re-ID) en un único pipeline.

El modelo está entrenado sobre el conjunto PRW y se distribuye en formato safetensors con código personalizado (`trust_remote_code=True`). Con 29,45 millones de parámetros y un archivo de pesos de unos 0,1 GB, está pensado para inferencia rápida y ligera: es aproximadamente diez veces más pequeño que la variante completa de GLCNet+, a cambio de una cierta pérdida de precisión. Su relevancia radica en ofrecer una alternativa de bajo coste computacional para tareas de videovigilancia y análisis de multitudes, con licencia MIT y un demo online disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ (detector de personas con RPN y cabezas RoI) con backbone DINOv3-S+ |
| Parametros totales | 29.455.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen con lado corto a 900 px y lado largo máximo de 1500 px) |
| Tipos de cuantizacion | no disponible (soporta pesos en bfloat16 para inferencia en GPU; por defecto float32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLCNet-Plus_lite-PRW es un modelo de visión para person search que integra detección y re-identificación. Utiliza como extractor de características el backbone DINOv3-S+, sobre el que se añaden una red de propuestas de región (RPN), cabezas RoI y proyecciones de embedding para re-ID. La variante "lite" sustituye el backbone original de GLCNet+ por el DINOv3-S+, reduciendo el archivo de pesos de aproximadamente 1 GB a unos 0,1 GB y acelerando la inferencia a costa de algo de precisión. El modelo completo, incluido el backbone, se almacena en un único `model.safetensors`.

El entrenamiento se realizó sobre el conjunto de entrenamiento de PRW (5.704 imágenes, 482 identidades, capturadas con 6 cámaras en la Universidad de Tsinghua en el verano de 2014) durante 12 épocas, siguiendo el calendario del código de GLCNet+ para este dataset; los pesos publicados corresponden a la época 10. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de alineación, ni sobre la composición exacta de datos adicionales. En inferencia en GPU se recomienda activar `use_bf16_weights_for_inference()`, que almacena en bfloat16 las partes computacionalmente intensivas (backbone, RPN, cabezas RoI y proyecciones) manteniendo BatchNorm y la aritmética de cajas en float32.

## Capacidades

- Detección de personas en imágenes de escena mediante RPN y cabezas RoI.
- Re-identificación de personas: genera embeddings de re-ID para consultas y para las detecciones de la galería.
- Búsqueda y ranking: dada una consulta (imagen + caja), devuelve por cada imagen de la galería la mejor coincidencia con su caja, puntuación de similitud y puntuación de detección.
- Soporte de múltiples consultas: permite detectar las personas de la galería una sola vez (`detect_people`) y ordenarlas para cada consulta con `rank`.
- Extracción de características (feature-extraction) mediante el backbone DINOv3-S+.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Videovigilancia y seguridad: localizar a una persona concreta a partir de un recorte de una cámara y ordenar los fotogramas de una galería por similitud, aprovechando la combinación de detección y re-ID en un solo modelo.
- Análisis de multitudes en grabaciones: detectar todas las personas de cada fotograma una vez y reutilizar esas detecciones para múltiples consultas mediante `rank`, reduciendo el coste de cómputo.
- Búsqueda retrospectiva en archivos de vídeo: indexar detecciones de re-ID de un archivo y consultar posteriormente por una persona de interés con `embed_query`.
- Sistemas de control de accesos o aforo: usar las detecciones y sus cajas para contar y localizar personas en escenas con múltiples individuos.
- Prototipado y demos interactivas: su tamaño reducido (0,1 GB) y su licencia MIT facilitan desplegarlo en espacios de Hugging Face o entornos de prueba con recursos limitados.
- Investigación en re-identificación: servir como línea base ligera para experimentos de person search sobre PRW, con la opción de comparar frente a la variante completa de GLCNet+.
- Integración en pipelines de visión con Transformers: cargar el modelo con `AutoModel.from_pretrained(..., trust_remote_code=True)` y usar `search`, `detect_people`, `embed_query` y `rank` dentro de flujos de procesamiento de imágenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de PRW (todas las imágenes de test, 6.112 imágenes, 2.057 consultas), en porcentaje, sin re-ranking en tiempo de test (como CBGM):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| PRW | 67,6 | 93,9 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,45 millones de parámetros y pesos de 0,1 GB, el modelo es muy ligero y cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican; el autor indica que en GPU se use `use_bf16_weights_for_inference()` antes de `model.to('cuda')`, y que sin ella el modelo funciona en float32.
- Cabe en GPU de consumo: sí, por tamaño de pesos (0,1 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (requiere `torch`, `torchvision`, `timm` y `transformers`); el repositorio incluye un `requirements.txt` con versiones fijadas que solo instala automáticamente Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la variante lite "runs faster" que la completa, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en PRW | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus_lite-PRW | 29,45 M | Imagen: lado corto 900 px, lado largo máx. 1500 px | mAP 67,6; top-1 93,9 | MIT | Hugging Face (ZhengPeng7/GLCNet-Plus_lite-PRW) |
| GLCNet+ (variante completa) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Pesos en Hugging Face (búsqueda ZhengPeng7/GLCNet-Plus) |
| Otras variantes GLCNet+ | no disponible | no disponible | no disponible | no disponible | Pesos en Hugging Face (búsqueda ZhengPeng7/GLCNet-Plus) |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en person search y re-ID; no es un modelo de lenguaje ni admite tareas de texto.
- La variante lite sacrifica precisión frente a la versión completa de GLCNet+; el autor no cuantifica esa diferencia en la información disponible.
- Los resultados de PRW (mAP 67,6; top-1 93,9) se declaran sin re-ranking en tiempo de test (como CBGM); con re-ranking los valores podrían variar.
- El conjunto PRW fue capturado en 2014 en la Universidad de Tsinghua con 6 cámaras; el rendimiento puede degradarse en dominios, cámaras o condiciones de iluminación distintos.
- La licencia de los datos de PRW (entrenamiento y test) no está declarada por sus autores, lo que puede afectar al uso comercial de modelos entrenados con ellos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene revisarlo antes de usarlo en producción.
- El tamaño de entrada está fijado por defecto a lado corto 900 px y lado largo máximo 1500 px; cambiarlo puede alterar el rendimiento.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica a un modelo de visión) ni latencias en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-PRW
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Conjunto PRW (repositorio de referencia): https://github.com/liangzheng06/PRW-baseline
- Paper de PRW (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Zheng_Person_Re-Identification_in_CVPR_2017_paper.html
- Paper arXiv referenciado en los tags: https://arxiv.org/abs/2112.02500
