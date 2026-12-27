# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N70

## Resumen

GLCNet-Plus-MovieNet-PS_N70 es un modelo de búsqueda de personas (person search) y reidentificación de personas (person re-ID) desarrollado por ZhengPeng7, entrenado sobre la partición de entrenamiento de MovieNet-PS con un límite de 70 instancias por identidad (N = 70). Recibe una persona de consulta, definida como una caja delimitadora sobre una imagen, y una galería de imágenes de escena; detecta a todas las personas de la galería y ordena las imágenes según el parecido de su mejor coincidencia con la consulta.

El modelo emplea la arquitectura GLCNet+ con un backbone DINOv3-L y cuenta con 258.033.277 parámetros totales. Se publica bajo licencia MIT en formato safetensors, con la totalidad del modelo (backbone incluido) en un único archivo de pesos, lo que permite inferencia offline sin descargas adicionales.

Su relevancia actual radica en que ofrece un pipeline completo de búsqueda de personas en una sola llamada (detección, extracción de embeddings de re-ID y ranking), con resultados declarados de 67,0 mAP y 93,4 top-1 sobre galerías de 2.000 imágenes del conjunto de test de MovieNet-PS, y con un espacio de demostración público.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (red de propuestas de región, cabezas RoI y proyecciones de embedding) |
| Parámetros totales | 258.033.277 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | bfloat16 para las partes de mayor coste computacional (backbone DINOv3, red de propuestas de región, cabezas RoI y proyecciones de embedding); pesos en float32 por defecto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (archivo único con backbone incluido) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GLCNet+ para búsqueda de personas, con un backbone DINOv3-L. El pipeline interno incluye una red de propuestas de región (RPN), cabezas RoI y proyecciones de embedding de re-ID. La API expone métodos para detectar personas en una imagen (`detect_people`), extraer el embedding de una persona de consulta (`embed_query`) y ordenar una galería a partir de las detecciones (`rank`), además de un método `search` que encadena todo el proceso.

Se entrenó sobre la partición de entrenamiento de MovieNet-PS con N = 70 (92.043 imágenes, con un máximo de 70 instancias por identidad) durante 10 épocas, siguiendo el calendario definido en el código de GLCNet+ para este conjunto. Los pesos publicados corresponden a la época 10. MovieNet-PS contiene 160.000 imágenes, 274.000 cajas delimitadoras y 3.000 identidades. El registro de evaluación guardado con los pesos se generó durante el entrenamiento con pesos float32 bajo autocast bf16, por lo que sus cifras difieren de la tabla oficial en hasta 0,5 puntos. No se indican en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO, dado que no se trata de un modelo de lenguaje.

## Capacidades

- Búsqueda de personas (person search): dada una caja de consulta, detecta personas en una galería y la ordena según el parecido con la consulta.
- Reidentificación de personas (person re-ID): extracción de embeddings de identidad comparables mediante producto interno.
- Detección de objetos de la clase persona en imágenes de escena.
- Ranking de galerías con puntuación por coincidencia (`score`) y puntuación de detección (`detection_score`).
- Procesamiento por lotes de galerías: detección única de personas y ranking posterior frente a múltiples consultas.
- Inferencia en GPU con weights en bfloat16 para las partes más costosas del modelo.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo generativo de texto).

## Casos de uso

- Indexación y búsqueda en archivos de rodaje: el modelo permite localizar todas las apariciones de un personaje en un catálogo de escenas, detectando las personas y ordenando las imágenes por similitud con la caja de consulta, gracias al pipeline `search` integrado.
- Sistemas de vigilancia o análisis de vídeo: detección y seguimiento de personas concretas entre fotogramas o cámaras, aprovechando la combinación de detección y embedding de re-ID en un mismo modelo.
- Etiquetado y curación de conjuntos de datos de cine: la detección y el ranking automatizan la asociación de cajas con identidades sobre MovieNet-PS u otros datasets de escenas.
- Demostraciones interactivas de búsqueda visual: integración en aplicaciones tipo Space (como la demo pública `needle-in-the-crowd`) para consultas de "aguja en un pajar" sobre galerías de imágenes.
- Evaluación de sistemas de re-ID: uso de los embeddings y rankings para medir mAP y top-1 frente a protocolos con galerías de 2.000 imágenes.
- Automatización de tareas de postproducción: búsqueda de tomas que contienen a un actor o extra concreto a partir de una referencia en una imagen.
- Investigación en recuperación de personas: punto de partida para experimentos con re-ranking y comparativas sobre MovieNet-PS, con pesos MIT y código público.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de MovieNet-PS (galería de 2.000 imágenes), en porcentaje, sin re-ranking en tiempo de test, con pesos en bf16 y la configuración de inferencia por defecto:

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (tamaño de galería 2000) | 67,0 | 93,4 |

El conjunto de test cuenta con 44.520 imágenes y 1.000 consultas (una por identidad de test). No se han publicado en la información disponible resultados comparativos adicionales (por ejemplo, frente a otros modelos) ni métricas de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 258 millones de parámetros, los pesos en float32 ocupan aproximadamente 1 GB y en bfloat16 alrededor de 0,5 GB; a ello se suma la memoria de las activaciones, que depende del número y tamaño de imágenes de la galería procesadas.
- GPU recomendadas: no disponibles de forma específica en la documentación. El modelo está pensado para ejecutarse en GPU con `use_bf16_weights_for_inference()` antes de mover el modelo a CUDA, y puede ejecutarse también en CPU.
- Cabe en GPU de consumo: no se indica un modelo concreto; por el tamaño de parámetros es razonable esperar que quepa en GPU de consumo modernas, pero no hay dato verificado en la información proporcionada.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; el repositorio incluye `requirements.txt` con versiones verificadas (torch 2.14.1, torchvision 0.29.1, timm 1.0.30, transformers 5.25.1, numpy 2.5.5, pillow 13.0.0). Es compatible con HF Inference Endpoints, que instala automáticamente ese archivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado comparativas con modelos equivalentes en la información proporcionada.

| Modelo | Parámetros | Contexto | mAP (MovieNet-PS, galería 2000) | top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N70 | 258.033.277 | no aplica (visión) | 67,0 | 93,4 | MIT | Hugging Face (ZhengPeng7) |
| Otros GLCNet+ de ZhengPeng7 (variantes N) | no disponible | no aplica (visión) | no disponible | no disponible | no disponible | Hugging Face (búsqueda `ZhengPeng7/GLCNet-Plus`) |
| DINOv3-L como feature extractor genérico | no disponible | no aplica (visión) | no disponible | no disponible | no disponible | GitHub facebookresearch/dinov3 |
| Otros modelos de person search de MovieNet-PS | no disponible | no aplica (visión) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados declarados (mAP 67,0 y top-1 93,4) no están verificados (`verified: false` en el model-index) y corresponden a pesos bf16 sin re-ranking en tiempo de test; el registro de entrenamiento en float32 bajo autocast bf16 puede diferir hasta 0,5 puntos.
- El conjunto de datos MovieNet-PS tiene licencia CC BY-NC-SA 4.0, restringida a investigación o educación no comercial; aunque los pesos del modelo son MIT, el uso de los datos y posibles implicaciones asociadas deben revisarse para producción comercial.
- Los sesgos conocidos no están documentados en la información disponible; al estar entrenado en escenas de cine, el rendimiento puede degradarse en dominios visuales distintos (vigilancia real, interiores, condiciones de poca luz, etc.).
- Riesgo de alucinación o falsos positivos en escenas con muchas personas o identidades visualmente similares; no hay datos publicados sobre tasas de error en dominios externos.
- La API requiere `trust_remote_code=True`, por lo que se ejecuta código personalizado del autor; conviene auditar el código antes de su uso en producción.
- No se especifican limitaciones de idioma al no ser un modelo de texto.
- La evaluación está ligada a un protocolo específico (galería de 2.000 imágenes, 1.000 consultas); los números no son comparables directamente con configuraciones de galería o consultas distintas.
- El repositorio referencia una versión específica de librerías (`requirements.txt`); solo Inference Endpoints las instala automáticamente, lo que puede afectar la reproducibilidad en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N70
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Código GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- Referencia arXiv indicada en los tags: https://arxiv.org/abs/2112.02500
