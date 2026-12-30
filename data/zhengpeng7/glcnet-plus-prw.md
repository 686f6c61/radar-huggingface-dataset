# ZhengPeng7/GLCNet-Plus-PRW

## Resumen

GLCNet-Plus-PRW es un modelo de busqueda de personas (*person search*) desarrollado por ZhengPeng7, que implementa el metodo GLCNet+ descrito en el articulo "Contextual Person Search with Extended Identity" (arXiv:2612.44197). Se trata de un modelo de vision por computador que, dada una persona de consulta (una caja delimitadora en una imagen) y una galeria de imagenes de escena, detecta todas las personas de la galeria y las ordena segun su parecido con la consulta.

La relevancia tecnica del modelo radica en su backbone DINOv3-L y en su enfoque de identidad extendida con contexto, que combina re-identificacion de personas con deteccion en escena, superando la aproximacion clasica de dos etapas (detectar y luego re-identificar). Con 257 millones de parametros, pesos en safetensors y licencia MIT, es un modelo ligero y de uso directo via `transformers` con `trust_remote_code=True`.

Los pesos publicados en este repositorio estan entrenados sobre el conjunto de entrenamiento de PRW y evaluados en su conjunto de test, alcanzando 76,1 de mAP y 94,7 de top-1 sin re-ranking en tiempo de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision con backbone DINOv3-L y modulo de identidad extendida (GLCNet+) |
| Parametros totales | 257.009.277 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible; el repositorio documenta inferencia en bf16 |
| Idiomas soportados | No disponible (modelo multimodal imagen-a-imagen, sin idioma asociado) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, incluye todo el modelo y el backbone) |

## Arquitectura y entrenamiento

GLCNet+ combina un backbone DINOv3-L con un modulo contextual de identidad extendida que, en una unica pasada sobre la imagen de galeria, detecta las personas presentes y produce representaciones de re-identificacion (embeddings) para cada una. La consulta se procesa con `model.embed_query(query, box)` y se compara con las detecciones de la galeria mediante el producto escalar de los embeddings, lo que permite recuperar y ordenar coincidencias. El modelo expone ademas `model.detect_people(image)` y `model.rank(query_embedding, detections)` para reutilizar las detecciones de galeria en multiples consultas.

Los pesos de este repositorio se han entrenado sobre el conjunto de entrenamiento de PRW (5.704 imagenes, 482 identidades) durante 12 epocas, con el calendario definido por el codigo de GLCNet+ para este dataset. El metodo completo se describe en el articulo arXiv:2612.44197. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF/DPO (no aplica a un modelo de vision); la evaluacion documentada se realizo en floats de 32 bits con autocast bf16 y con pesos bf16 por defecto en inferencia.

## Capacidades

- Busqueda de personas: dado un query (caja delimitadora) y una galeria de escenas, devuelve una entrada por imagen de galeria con la caja de la persona mas parecida y una puntuacion de similitud.
- Deteccion de personas en escenas: `detect_people(image)` extrae las cajas y embeddings de todas las personas de una imagen.
- Re-identificacion de personas (person re-ID) mediante embeddings comparables con producto escalar.
- Ranking de galerias por similitud con la consulta, con soporte para multiples consultas sobre detecciones cacheadas.
- Inferencia offline una vez descargado el repositorio (el safetensors contiene el backbone).
- No incluye capacidades de generacion de texto, codigo, matematicas ni vision conversacional; no hay soporte de tool calling, agentes ni modo thinking.

## Casos de uso

- Videovigilancia y control de acceso: buscar a una persona concreta por sus rasgos visuales en un archivo de imagenes de camaras, usando la deteccion y el ranking integrados para cada fotograma.
- Investigacion forense sobre imagenes: dada una caja de una persona de interes, ordenar todas las imagenes de una galeria por parecido para reducir el espacio de revision manual.
- Recuperacion visual en bibliotecas de fotos o videos: indexar detecciones de personas y recuperar instantaneas relacionadas con una consulta sin re-identificacion clasica en dos pasos.
- Analisis de afluencia y conteo con identidad: extraer detecciones y embeddings por imagen y reutilizarlos para analizar coincidencias entre camaras dentro de un mismo emplazamiento.
- Demos y prototipos de busqueda de personas: el modelo se integra con la API `AutoModel` en un pipeline de pocas lineas, lo que permite validar casos de uso antes de construir un sistema a medida.
- Investigacion academica en person search: sirve como punto de partida reproducible sobre el benchmark PRW (76,1 mAP, 94,7 top-1) para comparar modificaciones del codigo GLCNet+.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test de PRW, en porcentaje, mayores es mejor, sin re-ranking en tiempo de prueba (como CBGM) y con pesos bf16 por defecto:

| Dataset | Metrica | Valor |
|---|---|---|
| PRW (test, config `all-test-frames`) | mAP | 76,1 |
| PRW (test, config `all-test-frames`) | top-1 | 94,7 |

Nota del autor: el log de evaluacion guardado con estos pesos se genero durante el entrenamiento con pesos en float32 bajo autocast bf16, por lo que sus cifras pueden diferir de la tabla en hasta 0,5 puntos. No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 257 millones de parametros en bf16 (aproximadamente 2 bytes por parametro) se estiman del orden de 0,5-1 GB solo para pesos, mas las activaciones del backbone DINOv3-L y las imagenes de galeria.
- GPU recomendadas: no especificadas por el autor; el codigo soporta CUDA con `model.use_bf16_weights_for_inference()` y `model.to('cuda')`.
- Uso en GPU de consumo: no confirmado en la informacion disponible; el tamaño del repositorio (1,0 GB) y los 257 millones de parametros sugieren que puede caber en GPUs de consumo con suficiente VRAM, pero no hay datos publicados de latencia o memoria maxima.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ejemplo oficial), Hugging Face Inference Endpoints (instala automaticamente `requirements.txt`), y ejecucion en CPU segun la documentacion (llamar antes a `use_bf16_weights_for_inference()`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias fijadas en `requirements.txt`: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de person search sobre PRW, ni datos de alternativas como OIM, NPSM, SeqNet o AlignPS. Los datos disponibles solo permiten comparar el modelo consigo mismo en distintas metricas (mAP y top-1).

| Modelo | Parametros | Contexto | PRW mAP | PRW top-1 | Licencia | Disponible |
|---|---|---|---|---|---|---|
| GLCNet-Plus-PRW | 257.009.277 | No aplica | 76,1 | 94,7 | MIT | Hugging Face |
| Alternativas de person search | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especifico de vision para person search: no es un modelo de lenguaje y no realiza generacion de texto ni razonamiento.
- Riesgo de falsos positivos en escenas con personas de apariencia similar; el ranking depende de la calidad de los embeddings y de las detecciones.
- La evaluacion se ha realizado exclusivamente en PRW; no hay datos sobre generalizacion a otros dominios, camaras o condiciones de iluminacion.
- Sesgos potenciales derivados de los datos de entrenamiento de PRW (grabado en 2014 en la Universidad de Tsinghua con 6 camaras), que pueden no representar otros entornos, demografias o resoluciones.
- Licencia del modelo MIT, pero la licencia de los datos de PRW figura como "not stated" en la documentacion enlazada por el autor; verificar los terminos del dataset antes de usos comerciales o de redistribucion derivada.
- Diferencia de hasta 0,5 puntos entre el log de entrenamiento y los resultados publicados en la tabla de evaluacion.
- Requiere `trust_remote_code=True` y `custom_code`, con las versiones de dependencias fijadas; versiones distintas de `torch`, `torchvision`, `timm` o `transformers` pueden alterar el comportamiento.
- No se documentan tiempos de inferencia ni requisitos minimos de hardware para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-PRW
- Articulo (arXiv:2612.44197): https://arxiv.org/pdf/2612.44197
- Material suplementario (PDF): https://drive.google.com/file/d/1YpXeU79xaI5uMS3spOFE7TRaomavGAO0/view
- Codigo GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset PRW: https://github.com/liangzheng06/PRW-baseline
- Articulo PRW (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Zheng_Person_Re-Identification_in_CVPR_2017_paper.html
