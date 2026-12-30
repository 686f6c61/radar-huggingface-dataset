# ZhengPeng7/GLCNet-Plus_lite-CUHK-SYSU

## Resumen

GLCNet-Plus_lite-CUHK-SYSU es un modelo de visión por computador para la tarea de *person search* (búsqueda de personas en escenas completas), desarrollado por ZhengPeng7 y publicado en el repositorio de Hugging Face el 19 de diciembre de 2026. Implementa la variante ligera de GLCNet+, el método presentado en el artículo «Contextual Person Search with Extended Identity» (arXiv:2612.44197), con un backbone DINOv3-S+ en lugar del backbone mayor usado en la versión completa.

Dada una persona de consulta (una caja delimitadora sobre una imagen de consulta) y una galería de imágenes de escena, el modelo detecta a todas las personas de la galería y ordena las imágenes según la similitud entre su mejor coincidencia y la consulta. La variante *lite* reduce el fichero de pesos de aproximadamente 1 GB a unos 0,1 GB y acelera la inferencia a cambio de una cierta pérdida de precisión. El modelo está entrenado sobre la partición de entrenamiento de CUHK-SYSU y se distribuye con licencia MIT.

Su relevancia radica en que ofrece una alternativa compacta (32,7 millones de parámetros totales) para una tarea que tradicionalmente requiere modelos de detección más pesados, con resultados declarados de 97,2 mAP en CUHK-SYSU con galería de 100 imágenes y 96,1 mAP con galería de 500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3-S+ con la cabecera GLCNet+ (código personalizado, `custom_code`) |
| Parametros totales | 32.686.461 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; no aplica en el sentido textual) |
| Tipos de cuantizacion | Pesos en safetensors; la model card menciona inferencia en bf16, pero no se enumeran formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponible (modelo de visión, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, aproximadamente 0,1 GB, incluye el backbone) |

## Arquitectura y entrenamiento

El modelo combina un backbone de visión DINOv3-S+ (de la familia DINOv3 de Facebook Research) con la cabecera y el flujo de inferencia propios de GLCNet+, tal como se describe en el artículo «Contextual Person Search with Extended Identity». El pipeline de inferencia integra detección de personas en la galería y recuperación por similitud entre la consulta y cada detección, con un ranking final de las imágenes de galería. La carga se realiza mediante `transformers.AutoModel.from_pretrained` con `trust_remote_code=True`, lo que indica que el modelo utiliza definiciones personalizadas de arquitectura en lugar de una clase estándar del catálogo de Transformers.

El entrenamiento se realizó sobre la partición de entrenamiento de CUHK-SYSU (11.206 imágenes y 5.532 identidades, según la model card), durante 12 épocas, siguiendo el esquema de entrenamiento previsto por el código de GLCNet+ para este conjunto de datos. Los pesos publicados son los guardados en la época 12. No se detallan en la información disponible la composición exacta del dataset más allá de CUHK-SYSU, el número total de tokens o muestras procesadas ni la existencia de etapas de alineación (RLHF/DPO no aplica a un modelo de visión sin lenguaje). La model card advierte que el registro de evaluación guardado con los pesos se generó durante el entrenamiento, con pesos en float32 bajo autocast bf16, por lo que sus cifras pueden diferir hasta en 0,5 puntos respecto a la tabla de resultados.

## Capacidades

- Búsqueda de personas en escenas (*person search*): dada una consulta con caja delimitadora y una galería de imágenes, detecta todas las personas de la galería y ordena las imágenes por similitud con la consulta.
- Detección de objetos centrada en personas: detecta cajas delimitadoras de personas en imágenes de escena.
- Re-identificación de personas (*person re-identification*): la etiqueta del modelo incluye explícitamente esta tarea.
- Extracción de características visuales (`feature-extraction`) para embeddings de apariencia de personas.
- Evaluación en dos configuraciones de galería: 100 imágenes por consulta y 500 imágenes por consulta.
- Inferencia offline: el fichero `model.safetensors` contiene el modelo completo, incluido el backbone DINOv3, de modo que no requiere descargas adicionales.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, *tool calling*, agentes, multilingüismo, visión generativa, audio ni modo de razonamiento (*thinking*).

## Casos de uso

- Búsqueda de personas desaparecidas en archivos de vigilancia: el modelo permite introducir una imagen de consulta con la caja del sujeto y recuperar las imágenes de una galería de escenas que contienen a la persona, priorizando las más similares mediante mAP/top-1. Es adecuado porque la tarea es exactamente la de *person search* con detección integrada.
- Análisis forense de grabaciones: con galerías de 500 imágenes por consulta, la configuración evaluada con 96,1 mAP permite filtrar manualmente solo las candidatas mejor puntuadas, reduciendo el trabajo de revisión humana.
- Sistemas de control de aforo y trazabilidad en interiores: el modelo ligero (0,1 GB) puede desplegarse junto a un pipeline de captura de cámaras para asociar apariciones de una misma persona entre distintas tomas.
- Investigación académica en re-identificación: sirve como línea base reproducible sobre CUHK-SYSU con una carga de pesos reducida, útil para comparar métodos de re-ranking (como CBGM) o variantes de backbone.
- Prototipado en espacios de demostración: la existencia de una demo online (`needle-in-the-crowd`) y el tamaño reducido del fichero facilitan pruebas interactivas sin infraestructura GPU de gran tamaño.
- Integración en pipelines de visión con `transformers`: al cargarse con `AutoModel.from_pretrained` y `trust_remote_code=True`, puede incorporarse a servicios de extracción de características o de detección dentro del ecosistema Hugging Face.
- Evaluación comparativa de backbones: la variante *lite* con DINOv3-S+ permite medir el compromiso entre tamaño (0,1 GB frente a aproximadamente 1 GB de la versión completa) y precisión en la misma tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (porcentajes, mayor es mejor), sin re-ranking en tiempo de prueba (como CBGM), con pesos bf16 en el ajuste de inferencia predeterminado del código de GLCNet+:

| Conjunto de prueba | mAP | top-1 |
|---|---:|---:|
| CUHK-SYSU (galería de 100 imágenes) | 97,2 | 97,7 |
| CUHK-SYSU (galería de 500 imágenes) | 96,1 | 96,8 |

Datos de los conjuntos de prueba empleados:

| Conjunto | Imágenes | Descripción |
|---|---:|---|
| CUHK-SYSU | 6.978 | Partición de prueba: 2.900 consultas, cada una buscada en su propia galería de 100 imágenes |
| CUHK-SYSU (galería de 500) | 6.978 | Las mismas 2.900 consultas, cada una buscada en una galería de 500 imágenes |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, PRW) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 32,7 millones de parámetros y pesos en bf16, el peso del modelo ronda los 65 MB, por lo que la memoria dedicada al modelo es pequeña; el consumo real dependerá de la resolución de las imágenes procesadas y del tamaño del lote.
- GPU recomendadas: no se especifican en la model card. Por tamaño, el modelo es apto para GPU de consumo (por ejemplo, RTX 4090) y para GPU de datacenter (A100, H100); no hay datos declarados que permitan priorizar unas sobre otras.
- Cabida en GPU de consumo: sí, por tamaño de pesos (aproximadamente 0,1 GB en disco) es previsible que quepa en cualquier GPU de consumo moderna; no se indican requisitos mínimos verificados.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; la model card menciona que el fichero `requirements.txt` solo se instala automáticamente en Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y su aplicabilidad a un modelo de visión con código personalizado no está documentada.
- Dependencias declaradas: `torch`, `torchvision`, `timm` y `transformers`, con versiones de referencia `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5` y `pillow==13.0.0`.
- Latencia y throughput: no disponibles. La model card solo afirma que la variante *lite* «se ejecuta más rápido» que la versión completa, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / galería | Resultados declarados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus_lite-CUHK-SYSU | 32,7 M | Galería de 100 y 500 imágenes en CUHK-SYSU | 97,2 mAP / 97,7 top-1 (galería 100); 96,1 mAP / 96,8 top-1 (galería 500) | MIT (pesos); datos CUHK-SYSU no comerciales | Hugging Face |
| GLCNet+ completo (DINOv3 mayor) | No disponible | No disponible | No disponible en la información proporcionada; la model card indica que la variante lite pierde cierta precisión | No disponible | Repositorio de pesos de ZhengPeng7 en Hugging Face |
| Alternativas de *person search* (por ejemplo, métodos de la literatura sobre CUHK-SYSU) | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye cifras de modelos de terceros para una comparación numérica; la única comparación explícita es con la propia versión completa de GLCNet+, de la que se indica mayor tamaño de pesos (aproximadamente 1 GB frente a 0,1 GB) y mayor precisión, sin valores concretos.

## Limitaciones y advertencias

- Los resultados declarados no están verificados (`verified: false` en el model-index) y proceden del propio autor.
- El registro de evaluación guardado con los pesos se generó durante el entrenamiento (float32 con autocast bf16), por lo que sus cifras pueden diferir hasta en 0,5 puntos respecto a la tabla publicada.
- Los resultados se han medido sin re-ranking en tiempo de prueba (como CBGM); no se documenta el rendimiento con dichas técnicas.
- La licencia MIT cubre los pesos del modelo, pero el conjunto de datos CUHK-SYSU tiene una licencia propia que restringe su uso a investigación o educación no comercial y prohíbe su redistribución. Cualquier uso comercial debe revisar esa restricción por separado.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar ese código antes de desplegarlo en producción.
- Las versiones de dependencias de referencia son concretas (`torch==2.14.1`, `transformers==5.25.1`, etc.) y solo se instalan automáticamente en Hugging Face Inference Endpoints; en otros entornos puede haber incompatibilidades.
- No se documentan sesgos demográficos, de género, de edad u otros conocidos del modelo ni del dataset de entrenamiento.
- No se proporciona información sobre latencia, throughput, requisitos mínimos de hardware ni comportamiento con resoluciones de imagen distintas de las evaluadas.
- El modelo está entrenado exclusivamente sobre CUHK-SYSU (escenas de calle y fotogramas de películas), por lo que su generalización a otros dominios de captura no está acreditada.
- No se han publicado resultados en conjuntos de prueba distintos de CUHK-SYSU en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-CUHK-SYSU
- Artículo «Contextual Person Search with Extended Identity» (arXiv:2612.44197): https://arxiv.org/pdf/2612.44197
- Material suplementario (PDF): https://drive.google.com/file/d/1YpXeU79xaI5uMS3spOFE7TRaomavGAO0/view
- Código de GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online «needle-in-the-crowd»: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos de GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Conjunto de datos CUHK-SYSU: https://github.com/ShuangLI59/person_search
- Artículo de CUHK-SYSU (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Xiao_Joint_Detection_and_CVPR_2017_paper.html
