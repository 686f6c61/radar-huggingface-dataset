# ZhengPeng7/GLCNet-Plus_lite-CUHK-SYSU

## Resumen

GLCNet-Plus_lite-CUHK-SYSU es un modelo de visión por computador para la tarea de búsqueda de personas (*person search*), desarrollado por ZhengPeng7. Combina detección de personas y reidentificación en un único pipeline: dada una consulta (una caja de persona sobre una imagen) y una galería de imágenes de escena, detecta a todas las personas de la galería y ordena las imágenes según la similitud de su mejor coincidencia con la consulta. El modelo se apoya en la arquitectura GLCNet+ con un backbone DINOv3-S+.

Se trata de la variante *lite* de GLCNet+: al emplear el backbone más pequeño DINOv3-S+, el fichero de pesos ocupa unos 0,1 GB en lugar de aproximadamente 1 GB y la inferencia es más rápida, a cambio de una cierta pérdida de precisión. Los pesos publicados corresponden al entrenamiento sobre el split de entrenamiento de CUHK-SYSU durante 12 épocas.

Es relevante porque ofrece un punto de partida ligero y con licencia MIT para tareas de búsqueda de personas y reidentificación, con artefactos listos para usar en `transformers` (con código personalizado) y un demo online asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-S+ (código personalizado en `transformers`) |
| Parametros totales | 32.686.461 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; el autor documenta inferencia con pesos en bf16 |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

El modelo implementa GLCNet+ sobre un backbone DINOv3-S+, una arquitectura de visión para extracción de características. El pipeline integra detección de personas en las imágenes de la galería y ranking de las imágenes de galería según la similitud entre la persona consultada y la mejor coincidencia detectada en cada imagen. El repositorio incluye el backbone dentro del propio fichero `model.safetensors`, de modo que no se descargan pesos adicionales y el modelo funciona sin conexión tras la carga.

El entrenamiento se realizó sobre el split de entrenamiento de CUHK-SYSU (11.206 imágenes, 5.532 identidades) durante 12 épocas, siguiendo el calendario del código de GLCNet+ para este conjunto de datos; los pesos publicados son los guardados en la época 12. No se documentan en la información disponible detalles sobre funciones de pérdida, aumentos de datos ni técnicas de regularización empleadas. La evaluación publicada se realizó sin re-ranking en tiempo de test (como CBGM) y con pesos en bf16; el autor advierte que el log de evaluación guardado durante el entrenamiento (float32 con autocast bf16) difiere de la tabla en hasta 0,5 puntos.

## Capacidades

- Detección de personas en imágenes de escena (*object detection*).
- Búsqueda de personas (*person search*): dada una consulta (caja sobre una imagen), localiza y ordena coincidencias en una galería.
- Reidentificación de personas (*person re-identification*) a partir de la similitud de características extraídas por el backbone.
- Extracción de características de imagen (`feature-extraction`), con backbone DINOv3-S+.
- Ranking de imágenes de galería por similitud con la consulta.
- Inferencia en GPU con pesos en bf16 mediante `use_bf16_weights_for_inference()`.
- Uso offline tras la descarga, al incluir el backbone en el fichero de pesos.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingües.

## Casos de uso

- Búsqueda de personas en archivos de videovigilancia: dada una imagen de consulta con una caja de persona, el modelo detecta personas en las imágenes de galería y ordena las escenas por similitud, permitiendo localizar apariciones de un individuo en un conjunto de imágenes de escena.
- Reidentificación en sistemas de seguimiento multi-cámara: integrado en un pipeline que extrae características de personas detectadas en distintos fotogramas y las compara con la consulta para mantener la identidad a lo largo del tiempo.
- Análisis forense de material audiovisual: localización de un individuo concreto en grandes volúmenes de imágenes de escena, usando el ranking de galería como filtro previo a la revisión manual.
- Investigación en *person search*: reproducción de resultados sobre CUHK-SYSU (gallery size 100 y 500) como línea base ligera para comparar métodos de detección y reidentificación conjunta.
- Prototipado de aplicaciones de búsqueda visual: el tamaño reducido de los pesos (0,1 GB) y la licencia MIT facilitan la experimentación en entornos con recursos limitados.
- Despliegue en Hugging Face Inference Endpoints: el repositorio incluye `requirements.txt` con versiones fijadas que se instalan automáticamente en ese entorno, lo que simplifica la puesta en producción del endpoint.
- Evaluación de sistemas de detección: el modelo puede emplearse para generar detecciones de personas en imágenes de escena como paso previo a otras tareas de análisis.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de CUHK-SYSU (en %, mayor es mejor), sin re-ranking en tiempo de test y con pesos en bf16:

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| CUHK-SYSU (gallery size 100) | 97,2 | 97,7 |
| CUHK-SYSU (gallery size 500) | 96,1 | 96,8 |

El autor indica que el log de evaluación guardado durante el entrenamiento (float32 con autocast bf16) difiere de estos valores en hasta 0,5 puntos. No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 32,7 millones de parámetros y pesos en bf16 (fichero de unos 0,1 GB), el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican en la información disponible; el código soporta ejecución en GPU (`model.to('cuda')`) y en CPU.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (0,1 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; Hugging Face Inference Endpoints (instala automáticamente `requirements.txt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor señala únicamente que la variante *lite* "runs faster" que la versión completa.
- Dependencias: `torch`, `torchvision`, `timm`, `transformers` (versiones verificadas en `requirements.txt`: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CUHK-SYSU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus_lite-CUHK-SYSU (este modelo) | 32,7 M | No aplica (visión) | mAP 97,2 / top-1 97,7 (galería 100); mAP 96,1 / top-1 96,8 (galería 500) | MIT | Hugging Face |
| GLCNet+ (versión completa) | No disponible | No aplica (visión) | No disponible en la información proporcionada | No disponible | Pesos en Hugging Face (búsqueda `ZhengPeng7/GLCNet-Plus`) |
| Otras variantes GLCNet-Plus | No disponible | No aplica (visión) | No disponible | No disponible | Pesos en Hugging Face (búsqueda `ZhengPeng7/GLCNet-Plus`) |

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables de terceros para la tarea de *person search*.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre CUHK-SYSU; su generalización a otros dominios o conjuntos de datos no está documentada.
- La variante *lite* sacrifica precisión frente a la versión completa de GLCNet+ (el autor indica "at some cost in accuracy"), aunque no se cuantifica la diferencia en la información disponible.
- El código de evaluación guardado durante el entrenamiento difiere de los resultados publicados en hasta 0,5 puntos, por lo que los números deben interpretarse con esa tolerancia.
- Los resultados publicados no incluyen re-ranking en tiempo de test (como CBGM); incorporarlo podría cambiar las métricas.
- La licencia del modelo es MIT, pero los datos de CUHK-SYSU tienen licencia de uso solo para investigación o educación no comercial y sin redistribución, según los términos del propio conjunto de datos; esto condiciona el uso comercial de modelos entrenados con ellos.
- El modelo requiere `trust_remote_code=True` y código personalizado, lo que implica ejecutar código del repositorio y revisar su procedencia antes de usarlo en producción.
- Las versiones de dependencias verificadas (`torch==2.14.1`, `transformers==5.25.1`, etc.) son de referencia y solo se instalan automáticamente en Hugging Face Inference Endpoints.
- No se documentan sesgos conocidos ni tasas de error por subgrupos; al ser un modelo de visión no aplica el riesgo de alucinación textual, pero sí el de falsos positivos y falsos negativos en detección y reidentificación.
- No se especifican los idiomas ni capacidades lingüísticas porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-CUHK-SYSU
- Código GLCNet-Plus: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online (Space): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet-Plus: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset CUHK-SYSU: https://github.com/ShuangLI59/person_search
- Paper CUHK-SYSU (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Xiao_Joint_Detection_and_CVPR_2017_paper.html
- Referencia arXiv del tag: https://arxiv.org/abs/2112.02500
