# ZhengPeng7/GLCNet-Plus_lite-PRW

## Resumen

GLCNet-Plus_lite-PRW es un modelo de *person search* (busqueda de personas en escenas) desarrollado por ZhengPeng7. Combina deteccion de personas y re-identificacion en un unico pipeline: dada una consulta (una persona marcada con una caja en una imagen) y una galeria de imagenes de escena, detecta a todas las personas de la galeria y ordena las imagenes segun el parecido de su mejor coincidencia con la consulta. Resuelve el problema de "encontrar a esta persona concreta" en grandes conjuntos de imagenes de vigilancia sin necesidad de recortes previos.

Es la variante *lite* de la familia GLCNet+: utiliza como backbone DINOv3-S+, lo que reduce el fichero de pesos a unos 0,1 GB (frente a aproximadamente 1 GB de las variantes con backbone mayor) y acelera la inferencia a cambio de cierta perdida de precision. El modelo tiene 29.455.101 parametros y se publica con licencia MIT, lo que facilita su uso comercial e integracion en produccion. Se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`) y esta etiquetado con el pipeline `object-detection` de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-S+ (detector con region proposal network y RoI heads mas proyecciones de embedding de re-ID) |
| Parametros totales | 29.455.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de texto) |
| Tipos de cuantizacion | bfloat16 para los modulos de computo intensivo (backbone, RPN, RoI heads, proyecciones), con BatchNorm y aritmetica de cajas en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (fichero unico `model.safetensors`, ~0,1 GB) |

## Arquitectura y entrenamiento

GLCNet+ es un modelo de vision para person search que unifica deteccion y re-identificacion. La variante publicada emplea DINOv3-S+ como backbone de extraccion de caracteristicas, seguido de una region proposal network y cabezas RoI para localizar personas, junto con proyecciones que generan embeddings de re-identificacion. La similitud entre la consulta y cada persona detectada se calcula como el producto interno de sus embeddings, de modo que el ranking de la galeria se obtiene ordenando por esa puntuacion.

El entrenamiento se realizo sobre el conjunto de entrenamiento de PRW (5.704 imagenes, 482 identidades, capturadas con 6 camaras en la Universidad de Tsinghua en el verano de 2014) durante 12 epocas segun el calendario del codigo de GLCNet+ para este dataset. Los pesos publicados corresponden a la epoca 10. En inferencia se recomienda usar pesos en bfloat16 para los modulos de computo intensivo (`use_bf16_weights_for_inference()`), manteniendo BatchNorm y la aritmetica de cajas en float32; el log de evaluacion guardado se genero con pesos float32 bajo autocast bf16, por lo que sus cifras pueden diferir hasta 0,5 puntos de la tabla de resultados.

## Capacidades

- Deteccion de personas en imagenes de escena mediante region proposal network y cabezas RoI.
- Re-identificacion de personas: genera embeddings de re-ID para cada persona detectada.
- Busqueda por consulta: dada una caja de persona en una imagen de consulta y una galeria, devuelve por cada imagen de la galeria la mejor coincidencia (indice, caja, puntuacion de similitud y puntuacion de deteccion).
- Ranking multi-consulta: permite detectar las personas de la galeria una sola vez (`detect_people`) y ordenar para varias consultas con `rank` y `embed_query`.
- Inferencia offline una vez descargado el fichero de pesos, que incluye el backbone DINOv3.
- Soporte de bfloat16 para acelerar la inferencia en GPU.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes, multilingue, thinking mode, audio ni video.

## Casos de uso

- Videovigilancia y seguridad: buscar a una persona concreta (definida por una caja en una imagen de referencia) a traves de una galeria de fotogramas de camaras, ordenando las imagenes por similitud. El modelo esta entrenado especificamente en PRW, capturado con camaras de vigilancia, por lo que el dominio es representativo.
- Analisis forense de grabaciones: localizar apariciones de un individuo en archivos de video convertidos a fotogramas, usando la deteccion integrada para no requerir recortes manuales previos.
- Recuperacion visual en archivos de imagen: indexar personas detectadas en un repositorio de imagenes y recuperar las mas parecidas a una consulta, aprovechando que `detect_people` y `rank` permiten procesar la galeria una vez y reutilizarla para multiples consultas.
- Control de acceso y verificacion de identidad en entornos fisicos: comparar la persona captada por una camara con una galeria de referencia, usando la puntuacion de similitud (producto interno de embeddings) como criterio de coincidencia.
- Investigacion en re-identificacion y person search: servir como linea base ligera (0,1 GB) para experimentos en PRW y para comparar con variantes GLCNet+ de backbone mayor o con metodos con re-ranking en tiempo de test como CBGM.
- Despliegue en entornos con recursos limitados: al ser la variante lite con backbone DINOv3-S+, cabe en GPUs de consumo y permite prototipado rapido o inferencia en el borde sin cargar pesos de ~1 GB.
- Demostraciones interactivas: la model card enlaza un Space de Hugging Face (`needle-in-the-crowd`) con imagenes de ejemplo de PRW, util para validar el pipeline antes de integrarlo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (porcentajes, mayor es mejor, sin re-ranking en tiempo de test como CBGM, evaluados con el codigo de GLCNet+ en su configuracion por defecto de inferencia con pesos bf16). El campo `verified` de model-index figura como `false`.

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| PRW | 67,6 | 93,8 |

Nota de la model card: el log de evaluacion guardado con estos pesos se escribio durante el entrenamiento, con pesos float32 bajo autocast bf16, por lo que sus cifras difieren de la tabla hasta 0,5 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 29,5 millones de parametros y un fichero de pesos de ~0,1 GB, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El codigo soporta ejecucion en GPU con bfloat16 (llamando a `use_bf16_weights_for_inference()` en CPU antes de `.to('cuda')`) y tambien en CPU.
- Cabe en GPU de consumo: si, por su tamano reducido; no se indican modelos concretos.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y el fichero `model.safetensors`; Hugging Face Inference Endpoints instala automaticamente el `requirements.txt` del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision de este tipo).
- Dependencias verificadas: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos comparativos con otros modelos de person search. Como referencia interna de la propia familia, la model card indica que esta variante lite usa el backbone DINOv3-S+ y pesa unos 0,1 GB frente a aproximadamente 1 GB de las variantes GLCNet+ con backbone mayor, con inferencia mas rapida y cierto coste en precision.

| Modelo | Parametros | Contexto | mAP PRW | top-1 PRW | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| GLCNet-Plus_lite-PRW | 29.455.101 | no aplica | 67,6 | 93,8 | MIT | Hugging Face (ZhengPeng7/GLCNet-Plus_lite-PRW) |
| Otras variantes GLCNet+ | no disponible | no aplica | no disponible | no disponible | no disponible | Hugging Face (busqueda ZhengPeng7/GLCNet-Plus) |
| Otros modelos de person search | no disponible | no aplica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en PRW, con imagenes de vigilancia de 6 camaras en un campus universitario; el rendimiento puede degradarse en dominios distintos (iluminacion, resolucion, angulos, densidad de personas).
- Los resultados publicados (mAP 67,6 y top-1 93,8) estan marcados como no verificados en el model-index y se obtuvieron sin re-ranking en tiempo de test; con tecnicas como CBGM las cifras pueden variar.
- El log de evaluacion guardado durante el entrenamiento difiere hasta 0,5 puntos de la tabla de resultados, por lo que las cifras deben tomarse con esa tolerancia.
- La licencia de los datos de PRW no esta declarada por sus autores, lo que puede afectar al uso comercial del modelo entrenado con ellos aunque el codigo y los pesos sean MIT.
- Requiere `trust_remote_code=True` y codigo personalizado, con lo que hay que revisar el codigo del repositorio antes de ejecutarlo en produccion.
- La model card indica que el enlace al paper de GLCNet+ esta pendiente de publicacion (marcador TODO en el README), por lo que no hay referencia academica completa disponible.
- No es un modelo linguistico: no soporta texto, idiomas, tool calling ni agentes; su ambito es exclusivamente vision (deteccion y re-identificacion de personas).
- Las versiones de dependencias fijadas en `requirements.txt` son de referencia y solo se instalan automaticamente en Hugging Face Inference Endpoints; en otros entornos hay que gestionarlas manualmente.
- Riesgo de falsos positivos y negativos en la deteccion y en el ranking, especialmente con oclusiones o personas de apariencia similar; la puntuacion de similitud es un producto interno de embeddings y no una probabilidad calibrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-PRW
- Codigo de GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online (Space): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset PRW (repositorio base): https://github.com/liangzheng06/PRW-baseline
- Paper de PRW (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Zheng_Person_Re-Identification_in_CVPR_2017_paper.html
- arXiv referenciado en los tags (2112.02500): https://arxiv.org/abs/2112.02500
