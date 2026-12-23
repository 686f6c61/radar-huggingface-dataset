# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N70

## Resumen

GLCNet-Plus-MovieNet-PS_N70 es un modelo de búsqueda de personas (person search) desarrollado por ZhengPeng7, que combina detección de personas y re-identificación (re-ID) en un único pipeline. Dada una persona consulta (una caja delimitadora sobre una imagen) y una galería de imágenes de escena, el modelo detecta todas las personas presentes en la galería y ordena las imágenes según la similitud de su mejor coincidencia con la consulta.

El modelo emplea la arquitectura GLCNet+ con un backbone DINOv3-L y cuenta con 258.033.277 parámetros totales. Está entrenado específicamente sobre el conjunto MovieNet-PS (configuración N=70), un dataset de búsqueda de personas en escenas de películas, y se distribuye en formato safetensors con licencia MIT.

Su relevancia actual radica en que resuelve de forma conjunta dos tareas habitualmente separadas (detección y re-identificación) en un solo modelo autocontenido: el archivo `model.safetensors` incluye el backbone DINOv3 completo, por lo que la inferencia funciona sin descargas adicionales. Los resultados declarados en MovieNet-PS (galería de 2000 imágenes) son 67,0 de mAP y 93,5 de top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (transformer) |
| Parametros totales | 258.033.277 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | Pesos en bf16 para inferencia (metodo `use_bf16_weights_for_inference()`); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLCNet+ es un modelo de búsqueda de personas que integra un detector de personas (con region proposal network y RoI heads) y un módulo de re-identificación sobre un backbone DINOv3-L. El modelo detecta personas en imágenes de galería y extrae embeddings de re-ID para cada detección; la búsqueda se resuelve mediante el producto interno entre el embedding de la consulta y los embeddings de las detecciones de la galería.

El entrenamiento se realizó sobre el split de entrenamiento de MovieNet-PS con configuración N=70 (hasta 70 instancias por identidad), que contiene 92.043 imágenes. Se entrenó durante 10 épocas siguiendo el calendario definido en el código de GLCNet+ para este dataset; los pesos publicados corresponden a la época 9. El dataset MovieNet-PS completo consta de 160.000 imágenes (100.000 de entrenamiento), 274.000 cajas delimitadoras y 3.000 identidades, y está descrito por sus autores como el mayor y más diverso dataset de búsqueda de personas. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

## Capacidades

- Detección de personas en imágenes de escena: el método `detect_people(image)` devuelve las detecciones de personas de una imagen.
- Re-identificación de personas: el método `embed_query(query, box)` extrae el embedding de re-ID de una persona consulta.
- Búsqueda y ranking en galería: el método `search(query, box, gallery)` devuelve, por cada imagen de galería con personas, la mejor coincidencia con índice de imagen, caja delimitadora, puntuación de similitud y puntuación de detección, ordenadas de mayor a menor similitud.
- Ranking de múltiples consultas sobre detecciones precalculadas: `rank(embedding, detections)` permite reutilizar las detecciones de la galería para varias consultas.
- Ejecución offline: el archivo safetensors contiene el modelo completo, incluido el backbone DINOv3.
- Inferencia en bf16 en GPU mediante `use_bf16_weights_for_inference()`.
- No dispone de capacidades de generación de texto, tool calling, agentes ni procesamiento multilingüe.

## Casos de uso

- Búsqueda de personas en archivos audiovisuales: dado un fotograma con una persona de interés, el modelo localiza y ordena los fotogramas de una galería donde aparece esa misma persona, útil para catalogación y análisis de material de cine o vídeo.
- Análisis forense de vídeo: localización de un individuo concreto a lo largo de grabaciones de vigilancia o material grabado, usando la consulta como caja sobre un fotograma y la galería como conjunto de fotogramas candidatos.
- Indexación y etiquetado de bibliotecas de imágenes: detección automática de personas en grandes colecciones y generación de embeddings de re-ID para construir índices de búsqueda por identidad.
- Sistemas de búsqueda visual en producción: integración del pipeline `detect_people` + `rank` para consultas repetidas sobre una galería fija, evitando recalcular detecciones en cada búsqueda.
- Investigación en re-identificación de personas: evaluación y comparación de métodos de person search sobre el protocolo MovieNet-PS con galerías de 2.000 imágenes.
- Prototipado de aplicaciones de "aguja en un pajar": el demo online `needle-in-the-crowd` muestra el caso de localizar una persona concreta entre muchas imágenes de escena, escenario replicable en aplicaciones de búsqueda visual.
- Análisis de reparto y personajes en producción cinematográfica: agrupación y seguimiento de apariciones de personajes a partir de consultas visuales sobre fotogramas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de MovieNet-PS (galería de 2.000 imágenes, 1.000 consultas, una por identidad de test), en porcentaje, sin re-ranking en tiempo de test (como CBGM), con pesos bf16 y la configuración de inferencia por defecto del código GLCNet+:

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (galería de 2.000 imágenes) | 67,0 | 93,5 |

Nota del autor: el log de evaluación guardado con estos pesos se escribió durante el entrenamiento, con pesos float32 bajo autocast bf16, por lo que sus cifras difieren de la tabla en hasta 0,5. Los resultados del model-index figuran como no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 258 millones de parámetros, en bf16 los pesos ocupan aproximadamente 0,5 GB; el pico de memoria dependerá del tamaño de las imágenes de entrada y del número de detecciones procesadas.
- GPU recomendadas: no se especifican modelos concretos; el autor documenta ejecución en GPU con pesos bf16 y también contempla ejecución en CPU (la llamada a `use_bf16_weights_for_inference()` debe hacerse en CPU antes de `.to('cuda')`).
- GPU de consumo: no disponible. Por el tamaño del modelo (258M de parámetros) es previsible que quepa en GPU de consumo, pero la información proporcionada no lo confirma.
- Opciones de despliegue: librería `transformers` con `trust_remote_code=True` y `AutoModel`; el repositorio incluye un `requirements.txt` con versiones fijadas (`torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`) que solo instala automáticamente Hugging Face Inference Endpoints. No se documentan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia del mismo dominio, el propio autor mantiene otros pesos de GLCNet+ bajo el prefijo `ZhengPeng7/GLCNet-Plus` en Hugging Face, pero no se incluyen sus cifras en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N70 | 258.033.277 | No aplica (visión) | mAP 67,0 / top-1 93,5 en MovieNet-PS (galería 2000) | MIT | Hugging Face |
| Otros GLCNet+ del autor | No disponible | No aplica (visión) | No disponible | No disponible | Hugging Face (`ZhengPeng7/GLCNet-Plus`) |
| Alternativas de person search | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento sobre escenas de películas (MovieNet-PS) puede no representar la distribución de otros dominios visuales.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos en la re-identificación: el ranking devuelve siempre la mejor coincidencia por imagen, con una puntuación de similitud que debe interpretarse con umbrales adecuados.
- Limitaciones de contexto o idioma: el modelo es puramente visual y no procesa texto ni idiomas.
- Restricciones de licencia: los pesos tienen licencia MIT, pero el dataset de entrenamiento y evaluación MovieNet-PS está bajo CC BY-NC-SA 4.0 (uso no comercial, solo investigación o educación), lo que condiciona el uso comercial derivado del entrenamiento.
- Caveat de evaluación: los resultados declarados no están verificados y el log de entrenamiento difiere hasta 0,5 puntos de la tabla por la precisión usada; además, las cifras son sin re-ranking en tiempo de test.
- Dependencia de código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Versiones de dependencias muy específicas en `requirements.txt`; fuera de Inference Endpoints no se instalan automáticamente.
- El paper de GLCNet+ no estaba público en el momento de la model card (marcado como TODO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N70
- Código: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- arXiv referenciado en los tags: https://arxiv.org/abs/2112.02500
