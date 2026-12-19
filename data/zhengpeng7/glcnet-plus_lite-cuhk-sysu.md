# ZhengPeng7/GLCNet-Plus_lite-CUHK-SYSU

## Resumen

GLCNet-Plus_lite-CUHK-SYSU es un modelo de vision por computador para la tarea de *person search* (busqueda de personas), desarrollado por ZhengPeng7. Dado un recorte de una persona en una imagen de consulta y una galeria de imagenes de escena, el modelo detecta todas las personas presentes en cada imagen de la galeria y ordena las imagenes segun la similitud de su mejor coincidencia con la persona consultada. Combina deteccion y re-identificacion en un unico pipeline, lo que evita encadenar un detector generico con un extractor de caracteristicas independiente.

La variante "lite" utiliza como backbone DINOv3-S+ en lugar de una variante mayor, lo que reduce el fichero de pesos a unos 0,1 GB (frente a aproximadamente 1 GB de la version completa) y acelera la inferencia a cambio de una ligera perdida de precision. El modelo cuenta con 32.686.461 parametros y se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`) bajo licencia MIT.

Su relevancia radica en que ofrece un rendimiento alto en el benchmark CUHK-SYSU (97,2 mAP y 97,7 top-1 con galeria de 100 imagenes) con un modelo lo suficientemente ligero para desplegarse en entornos con recursos limitados, y con un unico fichero de pesos autocontenido que incluye el backbone DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-S+ (red de deteccion y re-identificacion de personas) |
| Parametros totales | 32.686.461 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; se menciona inferencia con pesos bf16 (`use_bf16_weights_for_inference`) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (fichero unico `model.safetensors`, ~0,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en GLCNet+ (Global-Local Context Network, version plus), una arquitectura disenada especificamente para person search que integra la deteccion de personas y la extraccion de caracteristicas de re-identificacion en una sola red. En esta variante "lite", el backbone es DINOv3-S+, un modelo de vision auto-supervisado de la familia DINOv3 de Meta. El pipeline `search` recibe una imagen de consulta con la caja de la persona objetivo y una lista de imagenes de galeria, y devuelve por cada imagen de galeria la mejor coincidencia (indice de imagen, caja detectada y puntuacion de similitud), ordenadas de mayor a menor puntuacion.

El entrenamiento se realizo sobre el split de entrenamiento de CUHK-SYSU (11.206 imagenes, 5.532 identidades), un benchmark de person search con escenas de calle y fotogramas de pelicula. Se entrenaron 12 epochs siguiendo el schedule del codigo de GLCNet+ para este dataset, y los pesos publicados corresponden al checkpoint del epoch 12. No se dispone de informacion sobre el numero total de tokens ni sobre el uso de tecnicas de RLHF/DPO, ya que no aplican a un modelo de vision de este tipo.

## Capacidades

- Deteccion de personas en imagenes de escena (object detection aplicado a personas).
- Re-identificacion de personas (person re-identification) mediante comparacion de apariencia entre el recorte de consulta y los candidatos detectados.
- Person search end-to-end: combinacion de deteccion y ranking de galerias en una sola llamada (`model.search`).
- Extraccion de caracteristicas de imagen (`feature-extraction`), util para tareas de recuperacion visual.
- Devuelve, por cada imagen de galeria con al menos una persona, la caja de la mejor coincidencia y una puntuacion de similitud.
- Inferencia en GPU con pesos bf16 (`use_bf16_weights_for_inference`) y ejecucion offline una vez descargado el fichero de pesos.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, tool calling ni agentes: es un modelo puramente visual.

## Casos de uso

- Videovigilancia y busqueda de personas en grabaciones: el modelo permite localizar a un individuo concreto a partir de un recorte de una camara en un conjunto de fotogramas o imagenes de escena, ordenando los resultados por similitud. Su tamano reducido (~0,1 GB) facilita el despliegue en servidores de borde o en GPU de gama media.
- Sistemas de control de accesos y seguimiento en recintos: dado un recorte de referencia de una persona autorizada o buscada, se puede consultar una galeria de imagenes capturadas para detectar coincidencias, aprovechando que el modelo hace deteccion y re-identificacion en un unico paso.
- Analisis forense y revision de material audiovisual: los investigadores pueden introducir un recorte de una persona y obtener un ranking de imagenes de un archivo con las coincidencias mas probables, reduciendo el tiempo de revision manual.
- Recuperacion visual en archivos fotograficos: indexar y buscar personas en colecciones de imagenes de eventos, calles o producciones audiovisuales mediante consultas por recorte.
- Prototipado de aplicaciones de busqueda visual: la API `search` y el demo online permiten construir rapidamente demos de "encuentra a esta persona en estas imagenes" sin entrenar un modelo propio.
- Investigacion en person search y re-identificacion: el modelo sirve como baseline ligero para comparar metodos en CUHK-SYSU, con pesos publicados y resultados reproducibles en el model-index.
- Integracion en pipelines de analitica de video: al ser un modelo de transformers con codigo personalizado, puede cargarse con `AutoModel.from_pretrained(..., trust_remote_code=True)` y ejecutarse en GPU con bf16 para procesar lotes de imagenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (porcentajes, mayor es mejor, sin re-ranking en tiempo de test como CBGM):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| CUHK-SYSU (galeria de 100 imagenes) | 97,2 | 97,7 |
| CUHK-SYSU (galeria de 500 imagenes) | 96,1 | 96,8 |

Los conjuntos de test empleados son el split de test de CUHK-SYSU (6.978 imagenes, 2.900 consultas), evaluado con galerias de 100 y de 500 imagenes por consulta. Los resultados no estan verificados (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa unos 0,1 GB; con 32,7 M de parametros en bf16 el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM para pesos, mas el espacio de activaciones para imagenes de entrada).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; el modelo esta pensado para ejecutarse en GPU de gama media o incluso en CPU (el codigo de ejemplo contempla ejecucion en CPU y en CUDA).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, series RTX 20xx/30xx/40xx), dado su reducido tamano.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; el repositorio incluye `requirements.txt` con versiones fijadas (`torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`), que solo instala automaticamente Hugging Face Inference Endpoints. Compatible con endpoints (`endpoints_compatible` en los tags). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible. El autor indica unicamente que la variante lite "runs faster" que la version completa con backbone mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CUHK-SYSU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus_lite-CUHK-SYSU (este modelo) | 32,7 M | no aplica (vision) | 97,2 mAP / 97,7 top-1 (galeria 100); 96,1 mAP / 96,8 top-1 (galeria 500) | MIT | Hugging Face, ~0,1 GB |
| GLCNet+ (version completa, backbone mayor) | no disponible | no aplica (vision) | no disponible en la informacion proporcionada; el autor indica mayor precision que la version lite | no disponible | Hugging Face (`ZhengPeng7/GLCNet-Plus`) |
| Otros modelos de person search | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con la version completa de GLCNet+, de la que se indica que tiene un fichero de pesos de aproximadamente 1 GB y mayor precision, a cambio de menor velocidad. No se dispone de datos de benchmarks de terceros para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al tratarse de un modelo de re-identificacion de personas entrenado con datos de vigilancia urbana y cine, puede heredar sesgos de apariencia, iluminacion, etnia, genero o vestimenta presentes en CUHK-SYSU.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos en la deteccion y de coincidencias erroneas en el ranking de galerias, especialmente con galerias grandes (el rendimiento baja de 97,2 a 96,1 mAP al pasar de 100 a 500 imagenes).
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin capacidades linguisticas. La precision depende de la calidad del recorte de consulta y de las condiciones de las imagenes de galeria.
- Restricciones de licencia: los pesos del modelo tienen licencia MIT, pero el dataset CUHK-SYSU empleado para entrenamiento tiene licencia "non-commercial research or education, no redistribution", lo que puede condicionar el uso comercial del modelo entrenado con esos datos. Conviene revisar los terminos del dataset antes de un despliegue comercial.
- Caveats para produccion: el modelo requiere `trust_remote_code=True` (codigo personalizado), lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo. La variante lite sacrifica precision frente a la version completa. Las versiones de dependencias fijadas en `requirements.txt` son de referencia y solo se instalan automaticamente en Hugging Face Inference Endpoints. El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-CUHK-SYSU
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Dataset CUHK-SYSU (person search): https://github.com/ShuangLI59/person_search
- Paper de CUHK-SYSU (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Xiao_Joint_Detection_and_CVPR_2017_paper.html
- Paper referenciado en los tags (arXiv:2112.02500): https://arxiv.org/abs/2112.02500
