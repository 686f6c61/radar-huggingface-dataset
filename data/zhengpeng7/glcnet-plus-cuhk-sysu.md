# ZhengPeng7/GLCNet-Plus-CUHK-SYSU

## Resumen

GLCNet-Plus-CUHK-SYSU es un modelo de visión por computador para la tarea de *person search* (búsqueda de personas): dado un recorte de una persona en una imagen de consulta y una galería de imágenes de escena, detecta todas las personas de la galería y las ordena según su similitud con la consulta. Lo desarrolla ZhengPeng7 y se distribuye en Hugging Face con licencia MIT.

El modelo combina la arquitectura GLCNet+ con un backbone DINOv3-L, lo que eleva el total a unos 260 millones de parámetros. Se ha entrenado específicamente sobre el split de entrenamiento de CUHK-SYSU (11.206 imágenes, 5.532 identidades) durante 12 épocas, y se publica como checkpoint de la época 11.

Su relevancia radica en que unifica detección de personas y re-identificación (re-ID) en un único pipeline, sin necesidad de re-ranking en tiempo de test (como CBGM), alcanzando un 98,6 % de mAP y un 98,8 % de top-1 en el test de CUHK-SYSU con galería de 100 imágenes. Es un modelo de nicho, orientado a investigación en visión artificial, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (red neuronal convolucional/transformer para detección y re-ID) |
| Parametros totales | 260.240.637 (aproximadamente 260 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; soporte bf16 para inferencia) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

GLCNet-Plus es una evolución de GLCNet orientada a *person search*. Integra un backbone DINOv3-L (de Facebook Research) para extraer representaciones visuales robustas, sobre el que se construye el cabezal de detección de personas y el módulo de re-identificación que genera embeddings de persona. El pipeline completo, expuesto mediante el método `search`, detecta todas las personas de cada imagen de la galería y calcula la similitud (producto interno de embeddings) entre cada detección y la persona consultada.

El entrenamiento se realizó sobre el split de entrenamiento de CUHK-SYSU (11.206 imágenes, 5.532 identidades) durante 12 épocas, siguiendo el schedule del código de GLCNet+ para este dataset; los pesos publicados corresponden a la época 11. No se especifica en la información disponible si hubo fases de preentrenamiento adicionales, RLHF/DPO (no aplica a un modelo de visión) ni técnicas de aumento de datos concretas. El repositorio incluye `requirements.txt` con versiones fijadas (torch 2.14.1, torchvision 0.29.1, timm 1.0.30, transformers 5.25.1, numpy 2.5.5, pillow 13.0.0) como referencia.

## Capacidades

- Detección de personas en imágenes de escena (object detection con pipeline `object-detection`).
- Re-identificación de personas (person re-ID) mediante embeddings comparables por producto interno.
- Búsqueda de personas (*person search*): dada una caja de consulta, devuelve para cada imagen de la galería la mejor detección coincidente, su caja y una puntuación de similitud.
- Ordenación de resultados de galería por similitud (best match first).
- Soporte de inferencia en bf16 (`use_bf16_weights_for_inference`) y ejecución offline una vez descargado el safetensors completo.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Búsqueda de personas en archivos de videovigilancia: dada una imagen de consulta con la caja de un individuo, el modelo recorre una galería de fotogramas y devuelve las detecciones más similares con su caja y puntuación, gracias a su pipeline unificado de detección + re-ID.
- Investigación académica en *person search*: permite reproducir y comparar resultados sobre CUHK-SYSU (galería de 100 y de 500) sin re-ranking adicional, sirviendo como baseline fuerte (98,6 % mAP) para nuevos métodos.
- Análisis forense de material audiovisual: localización de un sujeto concreto en conjuntos de imágenes de escena, con salida estructurada (índice de imagen, caja y score) fácil de integrar en herramientas de revisión.
- Indexación y recuperación visual en bases de datos de imágenes: el modelo genera embeddings de persona que pueden almacenarse y consultarse por similitud para construir un motor de búsqueda de individuos.
- Sistemas de control de aforo o seguimiento en entornos controlados: la detección de personas por imagen permite contar y localizar individuos, y el re-ID ayuda a mantener la identidad entre fotogramas.
- Validación de pipelines de visión en producción: al incluir el backbone DINOv3 dentro del safetensors y funcionar offline, es adecuado para entornos con requisitos de reproducibilidad y sin acceso a red.
- Demostraciones interactivas: el autor publica un Space (`needle-in-the-crowd`) que sirve como ejemplo de integración con imágenes de consulta y galería.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el test de CUHK-SYSU, en porcentaje, sin re-ranking en tiempo de test:

| Test set | mAP | top-1 |
|---|---:|---:|
| CUHK-SYSU (galería de 100) | 98,6 | 98,8 |
| CUHK-SYSU (galería de 500) | 98,0 | 98,3 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, en PRW u otros datasets de person search) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 260 M de parámetros, en fp32 ocuparía aproximadamente 1 GB de pesos y en bf16 aproximadamente 0,5 GB, a lo que hay que sumar activaciones y memoria de las imágenes de galería.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs de consumo como RTX 4090 o RTX 3090, y también en A100/H100 para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, dado el tamaño del modelo.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; el repositorio incluye `requirements.txt` que Hugging Face Inference Endpoints instala automáticamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables (por ejemplo, GLCNet original u otros métodos de person search) más allá de la mención a GLCNet+ como base. Por tanto:

| Modelo | Parámetros | Contexto | Rendimiento (CUHK-SYSU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-CUHK-SYSU | 260 M | no aplica | 98,6 mAP / 98,8 top-1 (galería 100) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse solo con CUHK-SYSU (escenas de calle y fotogramas de películas), su generalización a otros dominios no está documentada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos en detección y de emparejamientos incorrectos en re-ID cuando la galería es grande o las condiciones de imagen difieren.
- Limitaciones de contexto o idioma: es un modelo de visión sin capacidades lingüísticas; no procesa texto.
- Restricciones de licencia: los pesos tienen licencia MIT, pero el dataset CUHK-SYSU empleado para entrenamiento y evaluación tiene licencia de uso no comercial solo para investigación o educación, sin redistribución; esto condiciona el uso comercial del modelo entrenado con esos datos.
- Caveats para producción: requiere `trust_remote_code=True` (código personalizado), lo que implica revisar el código antes de desplegar; los resultados de benchmarks están declarados por el autor y marcados como no verificados; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción; las versiones de dependencias fijadas son de referencia y solo se instalan automáticamente en Inference Endpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-CUHK-SYSU
- Demo online (Space): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset CUHK-SYSU: https://github.com/ShuangLI59/person_search
- Paper CUHK-SYSU (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Xiao_Joint_Detection_and_CVPR_2017_paper.html
- arXiv referenciado en los tags: https://arxiv.org/abs/2112.02500
