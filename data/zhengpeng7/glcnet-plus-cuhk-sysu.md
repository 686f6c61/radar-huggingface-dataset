# ZhengPeng7/GLCNet-Plus-CUHK-SYSU

## Resumen
GLCNet-Plus-CUHK-SYSU es un modelo de busqueda de personas (*person search*) desarrollado por ZhengPeng7 que combina deteccion de personas y reidentificacion en una unica pasada. Dada una persona consulta (una caja delimitadora sobre una imagen) y una galeria de imagenes de escena, el modelo detecta a todas las personas de la galeria y ordena las imagenes segun la similitud de su mejor coincidencia con la consulta. Se publica como pesos listos para usar con la libreria `transformers` mediante `trust_remote_code=True` y esta pensado para el pipeline `object-detection`.

El modelo emplea la arquitectura GLCNet+ con un backbone DINOv3-L y cuenta con 260.240.637 parametros (unos 260 M). Ha sido entrenado sobre la particion de entrenamiento de CUHK-SYSU (11.206 imagenes, 5.532 identidades) durante 12 epocas. Es relevante porque alcanza cifras muy altas en el benchmark CUHK-SYSU (mAP 98,7 y top-1 99,0 con galeria de 100 imagenes; mAP 98,2 y top-1 98,4 con galeria de 500) sin re-ranking en tiempo de inferencia, y porque el repositorio incluye los pesos completos en un unico `model.safetensors`, de modo que el modelo funciona sin conexion una vez descargado.

Los metadatos del Hub indican que el autor mantiene variantes adicionales de GLCNet+ para otros conjuntos de datos, aunque esta ficha se centra exclusivamente en la version entrenada con CUHK-SYSU. La licencia del codigo y de los pesos es MIT, si bien la del conjunto de datos de entrenamiento y evaluacion impone restricciones adicionales que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ (deteccion y reidentificacion de personas en una sola etapa) con backbone DINOv3-L |
| Parametros totales | 260.240.637 (aproximadamente 260 M, backbone incluido) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; no procesa texto) |
| Tipos de cuantizacion | no disponible (la model card solo documenta pesos bf16 para inferencia) |
| Idiomas soportados | no aplica (modelo de vision; los metadatos indican "no disponibles") |
| Licencia | MIT (pesos y codigo); los datos CUHK-SYSU son de uso no comercial solo para investigacion o educacion |
| Formato de pesos | safetensors (pesos completos, backbone DINOv3-L incluido) |

## Arquitectura y entrenamiento
GLCNet+ es un modelo de vision orientado a busqueda de personas que integra la deteccion de sujetos en las imagenes de la galeria y la comparacion de apariencia con la persona consulta en un mismo flujo. Utiliza como extractor de caracteristicas un backbone DINOv3-L de Facebook Research, cuyos pesos se incluyen dentro del unico fichero `model.safetensors` del repositorio. La interfaz expuesta por el modelo es el metodo `model.search(query, caja, galeria)`, que devuelve las imagenes de la galeria ordenadas por similitud con la consulta; la caja de la consulta se especifica en pixeles como `(x1, y1, x2, y2)`.

El entrenamiento se realizo exclusivamente sobre la particion train de CUHK-SYSU (11.206 imagenes y 5.532 identidades) durante 12 epocas, siguiendo el calendario definido por el codigo de GLCNet+ para este conjunto; los pesos publicados son los guardados en la epoca 12. No se documenta en la informacion disponible el numero de tokens ni una composicion detallada del dataset mas alla de las cifras de imagenes e identidades, ni se menciona el uso de RLHF o DPO (no aplica a un modelo de vision). Como innovacion tecnica destacada, la model card subraya que los resultados se obtuvieron sin re-ranking en tiempo de inferencia (por ejemplo, sin CBGM), en la configuracion por defecto del codigo con pesos en bf16.

## Capacidades
- Busqueda de personas: dado un recorte de consulta (caja sobre una imagen) y una galeria de imagenes de escena, detecta todas las personas de la galeria y ordena las imagenes por similitud con la consulta.
- Reidentificacion de personas: la etiqueta `person-re-identification` aparece explicitamente entre las del modelo, por lo que puede emplearse para comparar apariencia entre instancias.
- Deteccion de personas en escena: el pipeline declarado es `object-detection` y el modelo localiza cajas de personas dentro de las imagenes de galeria.
- Extraccion de caracteristicas: el repo esta marcado con la tarea `feature-extraction`, lo que permite reutilizar los embeddings del backbone.
- Inferencia en bf16: incluye el metodo `use_bf16_weights_for_inference()` para reducir el uso de memoria.
- Ejecucion sin conexion: al contener el backbone dentro de `model.safetensors`, no requiere descargas adicionales despues de la primera carga.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues, ya que no es un modelo de lenguaje.

## Casos de uso
- Videovigilancia y control de accesos: el modelo puede localizar y reidentificar a una persona concreta a partir de una caja de consulta en una galeria de fotogramas, gracias a su mAP de 98,7 en CUHK-SYSU con galerias de 100 imagenes.
- Busqueda forense en archivos de camaras: dada una captura de una persona de interes, se ordena una galeria de imagenes de escena por similitud para priorizar la revision manual. La galeria de 500 imagenes (mAP 98,2, top-1 98,4) es representativa de este escenario.
- Investigacion academica en reidentificacion: el modelo sirve como linea base reproducible para experimentos sobre CUHK-SYSU, con pesos publicados y codigo de referencia en GitHub.
- Prototipos de aplicaciones de "needle in the crowd": la demo online del autor muestra el flujo de consulta y galeria, util para validar integraciones antes de desplegar en local.
- Evaluacion de sistemas de deteccion + reidentificacion: al exponer el pipeline de deteccion y la ordenacion de galeria en una sola llamada, permite medir el impacto de cambios en el modulo de deteccion o en el de comparacion.
- Analisis de imagenes de calle y secuencias de pelicula: CUHK-SYSU cubre escenas de calle y fotogramas de pelicula, por lo que el modelo es adecuado para experimentos sobre ese tipo de contenido.
- Extraccion de embeddings para busqueda vectorial: al estar etiquetado como `feature-extraction`, puede integrarse en un indice vectorial propio para busquedas a mayor escala, aunque los metadatos no documentan detalles del formato de embedding.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (en %, mayor es mejor), evaluados en el conjunto de test de CUHK-SYSU con pesos en bf16 y sin re-ranking en tiempo de inferencia (sin CBGM):

| Conjunto de test | mAP | top-1 |
|---|---|---|
| CUHK-SYSU (galeria de 100 imagenes) | 98,7 | 99,0 |
| CUHK-SYSU (galeria de 500 imagenes) | 98,2 | 98,4 |

Notas de la model card: la evaluacion cubre 6.978 imagenes y 2.900 consultas, cada una buscada en su propia galeria de 100 o 500 imagenes. El registro de evaluacion guardado con los pesos se genero durante el entrenamiento con pesos en float32 bajo autocast bf16, por lo que sus cifras pueden diferir de la tabla en hasta 0,5 puntos. Los resultados del model-index estan marcados como no verificados (`verified: false`). No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que ademas no aplican a un modelo de vision.

## Requisitos de hardware
- VRAM estimada: con 260,2 M de parametros, los pesos en bf16 ocupan aproximadamente 0,52 GB (en float32, unos 1,04 GB); a ello hay que sumar la memoria de activaciones segun el numero y la resolucion de las imagenes de la galeria, no documentada en la informacion disponible.
- GPU recomendadas: no hay recomendaciones explicitas del autor. Por tamano, el modelo cabe en GPUs de consumo como una RTX 4090 o una RTX 3090, y tambien en A100 o H100 para lotes mayores o galerias grandes.
- Ejecucion en CPU: el codigo de ejemplo contempla el caso sin CUDA; el metodo `use_bf16_weights_for_inference()` debe llamarse en CPU antes de mover el modelo a CUDA.
- Opciones de despliegue: la model card documenta `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`, y el repositorio es compatible con Hugging Face Inference Endpoints (que instala automaticamente el `requirements.txt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Dependencias: `torch`, `torchvision`, `timm` y `transformers`. El `requirements.txt` fija las versiones verificadas: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 2,1 GB.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de datos de modelos comparables (mismo backbone, mismo tamano o misma tarea de busqueda de personas) con los que construir una comparativa cuantitativa. Como referencia de la misma familia, el autor mantiene otras variantes de GLCNet+ para distintos conjuntos de datos, accesibles en la busqueda de modelos del Hub con el filtro `ZhengPeng7/GLCNet-Plus`, pero no se detallan sus cifras en esta informacion.

| Modelo | Parametros | Contexto | mAP / top-1 en CUHK-SYSU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-CUHK-SYSU | 260,2 M | no aplica (vision) | 98,7 / 99,0 (galeria 100); 98,2 / 98,4 (galeria 500) | MIT (pesos); datos no comerciales | Hugging Face, GitHub, demo online |
| Otras variantes GLCNet+ del autor | no disponible | no aplica (vision) | no disponible | no disponible | Hugging Face (filtro `ZhengPeng7/GLCNet-Plus`) |
| Otros modelos de person search | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: no se documentan analisis de sesgos en la informacion disponible. Al tratarse de un modelo de reidentificacion de personas entrenado con un dataset de escenas de calle y pelicula, puede heredar los sesgos de composicion de CUHK-SYSU.
- Alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir falsos positivos en la ordenacion de galeria cuando la persona consulta no aparece o su apariencia es ambigua; las cifras publicadas corresponden a galerias de 100 y 500 imagenes.
- Contexto e idioma: no procesa texto ni tiene soporte multilingue; sus entradas son imagenes y una caja delimitadora en pixeles.
- Restricciones de licencia de datos: aunque los pesos y el codigo son MIT, los datos de CUHK-SYSU (entrenamiento y test) tienen licencia de uso no comercial solo para investigacion o educacion y prohiben su redistribucion segun el README del dataset. Conviene revisar el alcance de esta restriccion antes de un uso comercial del modelo derivado.
- Resultados no verificados: los valores del model-index tienen `verified: false`. Ademas, el registro de evaluacion se genero durante el entrenamiento con float32 bajo autocast bf16 y puede diferir hasta en 0,5 puntos de la tabla publicada.
- Reproducibilidad: la carga requiere `trust_remote_code=True` y el codigo personalizado del repositorio; las versiones de dependencias del `requirements.txt` son las verificadas y pueden no coincidir con entornos actuales.
- Caja de consulta manual: la interfaz `search()` exige proporcionar la caja delimitadora de la persona consulta en pixeles; no se documenta un detector automatico para esa caja.
- Escala de galeria: no se documentan resultados para galerias mayores de 500 imagenes ni para busquedas sobre millones de imagenes sin re-ranking adicional.
- Estado del proyecto: no hay enlace publico al paper de GLCNet+ en la model card (marcado como pendiente de publicacion), y el modelo tiene 107 descargas y 0 likes en el momento de la consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-CUHK-SYSU
- Codigo de GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online ("needle in the crowd"): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Repositorio de DINOv3: https://github.com/facebookresearch/dinov3
- Dataset CUHK-SYSU: https://github.com/ShuangLI59/person_search
- Paper de CUHK-SYSU (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Xiao_Joint_Detection_and_CVPR_2017_paper.html
- Paper de GLCNet (arXiv:2112.02500): https://arxiv.org/abs/2112.02500
