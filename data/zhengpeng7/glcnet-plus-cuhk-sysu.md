# ZhengPeng7/GLCNet-Plus-CUHK-SYSU

## Resumen

GLCNet-Plus-CUHK-SYSU es un modelo de visión por computador para la tarea de *person search* (búsqueda de personas): dado un recorte de una persona en una imagen de consulta y un conjunto de imágenes de galería, detecta todas las personas presentes en la galería y ordena las imágenes según la similitud de su mejor coincidencia con la persona consultada. Lo desarrolla ZhengPeng7 (Zheng Peng) y se publica en Hugging Face con licencia MIT.

El modelo emplea la arquitectura GLCNet+ con un backbone DINOv3-L (DINOv3 Large) y se ha entrenado específicamente sobre el split de entrenamiento del dataset CUHK-SYSU durante 12 épocas, guardando los pesos de la época 11. El repositorio contiene el modelo completo en un único fichero `model.safetensors` de aproximadamente 1,0 GB, con 260.240.637 parámetros totales, de modo que la inferencia puede ejecutarse sin descargas adicionales.

Es relevante porque combina detección y re-identificación de personas en un pipeline único, con resultados declarados de 98,6 mAP y 98,8 top-1 en CUHK-SYSU (galería de 100) y 98,0 mAP / 98,2 top-1 con galería de 500, sin re-ranking en tiempo de test. El código requiere `trust_remote_code=True` y depende de `torch`, `torchvision`, `timm` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (red neuronal convolucional/transformer para detección y re-identificación de personas) |
| Parametros totales | 260.240.637 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se documenta inferencia con pesos bf16 (`use_bf16_weights_for_inference()`) y entrenamiento/evaluación con float32 bajo autocast bf16 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, ~1,0 GB, incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

GLCNet+ es una arquitectura para *person search* que integra detección de personas y extracción de características de re-identificación en un mismo modelo. En esta versión concreta, el backbone es DINOv3-L de Meta (referenciado en el repositorio github.com/facebookresearch/dinov3), y el modelo completo se empaqueta en un único fichero safetensors que incluye tanto el backbone como las cabezas de la arquitectura GLCNet+.

El entrenamiento se realizó sobre el split de entrenamiento de CUHK-SYSU (11.206 imágenes, 5.532 identidades), durante 12 épocas siguiendo el calendario del código de GLCNet+ para este dataset; los pesos publicados corresponden a la época 11. No se documenta en la información disponible el número total de tokens ni detalles de RLHF/DPO (no aplica a un modelo de visión). La evaluación se realizó con el código de GLCNet+ en su configuración de inferencia por defecto (pesos bf16), sin re-ranking en tiempo de test como CBGM; el log de evaluación guardado durante el entrenamiento se generó con pesos float32 bajo autocast bf16 y difiere de la tabla publicada en hasta 0,5 puntos.

## Capacidades

- Detección de personas en imágenes de escena (*person detection*) dentro del pipeline de búsqueda.
- Extracción de características de re-identificación de personas (*person re-identification*).
- Búsqueda de personas (*person search*): dado un recorte de consulta (caja x1, y1, x2, y2 en píxeles) y una galería de imágenes, devuelve las imágenes de la galería ordenadas por similitud con la persona consultada.
- Inferencia offline una vez descargado el repositorio, ya que el safetensors contiene el modelo completo con su backbone.
- Soporte de pesos bf16 para inferencia en GPU (`use_bf16_weights_for_inference()`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo: es un modelo puramente de visión para búsqueda de personas.

## Casos de uso

- Búsqueda de personas en archivos de videovigilancia: dado un recorte de una persona de interés, el modelo detecta todas las personas en cada fotograma de la galería y ordena los fotogramas por similitud, lo que permite localizar apariciones de esa persona en grabaciones de calle o interiores.
- Re-identificación en sistemas de control de accesos: integrar el modelo en un pipeline que compare la persona detectada en una cámara con una galería de personas autorizadas, usando las métricas de similitud para aceptar o rechazar el acceso.
- Análisis forense de material audiovisual: procesar un conjunto de imágenes o fotogramas y recuperar las coincidencias más probables con una persona de interés, reduciendo el trabajo manual de revisión.
- Búsqueda en archivos fotográficos de eventos o rodajes: indexar una galería de imágenes de escena (por ejemplo, snapshots de películas, como en el dataset CUHK-SYSU) y recuperar las imágenes donde aparece una persona concreta.
- Evaluación y benchmarking de modelos de person search: servir como referencia reproducible sobre CUHK-SYSU con galería de 100 y de 500 imágenes, con métricas mAP y top-1 declaradas.
- Sistemas de seguimiento multi-cámara: combinar las detecciones del modelo con un tracker para mantener la identidad de una persona entre cámaras, usando la característica de re-identificación extraída por el modelo.
- Prototipado en investigación académica: al tener licencia MIT y un único fichero de pesos, es adecuado para experimentos de re-identificación y búsqueda de personas en entornos de laboratorio con `transformers` y `timm`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el *model-index* de la model card (en %, mayor es mejor), evaluados con el código de GLCNet+ en su configuración de inferencia por defecto (pesos bf16), sin re-ranking en tiempo de test:

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| CUHK-SYSU (galería de 100) | 98,6 | 98,8 |
| CUHK-SYSU (galería de 500) | 98,0 | 98,2 |

Notas del autor: el log de evaluación guardado con estos pesos se escribió durante el entrenamiento, con pesos float32 bajo autocast bf16, por lo que sus cifras difieren de la tabla en hasta 0,5 puntos. Los resultados no están verificados (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación. Con 260.240.637 parámetros, en bf16 (2 bytes por parámetro) el peso del modelo ocupa aproximadamente 0,5 GB, más el overhead de activaciones y de las imágenes de entrada; en float32 serían aproximadamente 1,0 GB solo de pesos.
- GPU recomendadas: no disponible. El modelo soporta inferencia en GPU con `torch.cuda.is_available()` y pesos bf16; el autor indica llamar a `use_bf16_weights_for_inference()` en CPU antes de `.to('cuda')`.
- ¿Cabe en GPU de consumo? No se especifica; por tamaño de pesos (≈0,5 GB en bf16) es plausible en GPUs de consumo con suficiente VRAM para el backbone DINOv3-L y las imágenes, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; el repositorio incluye un `requirements.txt` con versiones fijadas (`torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`) que solo se instala automáticamente en Hugging Face Inference Endpoints. También está disponible una demo online en Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de la misma categoría (person search sobre CUHK-SYSU) podrían considerarse los modelos clásicos de la literatura (por ejemplo, los publicados en el paper de CUHK-SYSU, CVPR 2017), pero no se dispone de sus cifras en esta ficha, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parámetros | Contexto | mAP CUHK-SYSU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-CUHK-SYSU | 260.240.637 | no aplica (visión) | 98,6 (galería 100) / 98,0 (galería 500) | MIT | Hugging Face |
| Alternativas de person search | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con CUHK-SYSU (escenas de calle y snapshots de películas), el rendimiento puede degradarse en dominios visuales distintos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la detección y de coincidencias erróneas en la ordenación de la galería, especialmente con galerías grandes (top-1 baja de 98,8 a 98,2 al pasar de 100 a 500 imágenes).
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingües; su entrada son imágenes y una caja de consulta en píxeles.
- Restricciones de licencia: el modelo tiene licencia MIT, pero los datos de entrenamiento y evaluación (CUHK-SYSU) tienen licencia "non-commercial research or education, no redistribution" según el README.txt del dataset. Esto condiciona el uso comercial de los pesos derivados del entrenamiento con esos datos.
- Caveats para producción: requiere `trust_remote_code=True`; las versiones de dependencias están fijadas y solo se instalan automáticamente en Hugging Face Inference Endpoints; los resultados del model-index no están verificados; el log de evaluación durante el entrenamiento difiere de la tabla en hasta 0,5 puntos; no hay datos publicados de latencia ni de requisitos de VRAM.
- El paper de GLCNet+ no estaba público en el momento de la model card (marcado como TODO en el README).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-CUHK-SYSU
- Código GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset CUHK-SYSU: https://github.com/ShuangLI59/person_search
- Paper CUHK-SYSU (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Xiao_Joint_Detection_and_CVPR_2017_paper.html
- arXiv referenciado en los tags: https://arxiv.org/abs/2112.02500
