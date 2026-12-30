# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N30

## Resumen

GLCNet-Plus-MovieNet-PS_N30 es un modelo de búsqueda de personas (person search) desarrollado por ZhengPeng7, autor del repositorio, y presentado en el artículo "Contextual Person Search with Extended Identity" (arXiv:2612.44197). Resuelve una tarea concreta: dada una persona consultada (una caja delimitadora sobre una imagen de consulta) y una galería de imágenes de escena, detecta a todas las personas de la galería y ordena las imágenes según el parecido de su mejor coincidencia con la consulta.

El modelo combina la arquitectura GLCNet+ con un backbone DINOv3-L y se ha entrenado sobre el split de entrenamiento de MovieNet-PS con N = 30 (48.974 imágenes). Los pesos completos ocupan 258.033.277 parámetros en un repositorio de 2,0 GB y se distribuyen en un único fichero `model.safetensors` que incluye el backbone, por lo que la inferencia puede ejecutarse sin descargas adicionales.

Su relevancia radica en que se publican pesos listos para usar de un método de person search contextual con un backbone de última generación (DINOv3-L), con resultados declarados de 65,8 mAP y 93,0 top-1 sobre la galería de 2.000 imágenes de MovieNet-PS, y con una licencia MIT en los pesos. La disponibilidad de código, demo en línea y conjunto de pesos relacionados facilita su reproducción y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L |
| Parametros totales | 258.033.277 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no procesa texto) |
| Tipos de cuantizacion | no disponible; el autor menciona pesos en bf16 para inferencia y float32 durante el entrenamiento |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | MIT (pesos); datos de entrenamiento y test bajo CC BY-NC-SA 4.0, solo investigación o educación no comercial |
| Formato de pesos | safetensors (un único `model.safetensors` que incluye el backbone DINOv3) |

## Arquitectura y entrenamiento

El modelo implementa el método GLCNet+ descrito en el artículo "Contextual Person Search with Extended Identity" (arXiv:2612.44197), con un backbone DINOv3-L de Facebook Research. La tarea es de person search: se proporciona una caja de consulta sobre una imagen de consulta y una galería de imágenes de escena; el modelo detecta todas las personas de la galería y devuelve, por cada imagen con personas, la caja más parecida a la consulta junto con una puntuación (producto interno de los embeddings de re-identificación).

El entrenamiento se realizó sobre el split de entrenamiento de MovieNet-PS con N = 30 (48.974 imágenes, identidades con como máximo 30 instancias cada una) durante 10 épocas, siguiendo el calendario del código de GLCNet+ para este conjunto de datos; los pesos publicados son los guardados en la época 10. No se indica en la información disponible el número de tokens ni detalles de RLHF/DPO, al no tratarse de un modelo de lenguaje. El autor advierte de que el registro de evaluación guardado con los pesos se generó durante el entrenamiento con pesos en float32 bajo autocast bf16, por lo que sus cifras pueden diferir hasta 0,5 puntos de los valores publicados en la tabla.

## Capacidades

- Búsqueda de personas (person search): dada una consulta (caja sobre imagen) y una galería de escenas, detecta personas en la galería y las ordena por similitud con la consulta.
- Re-identificación de personas (person re-identification) mediante embeddings de identidad y puntuación por producto interno.
- Detección de objetos: el pipeline declarado en Hugging Face es `object-detection` y el modelo devuelve cajas delimitadoras con puntuación.
- Extracción de características: la etiqueta `feature-extraction` está presente en el Hub.
- Integración con `transformers` mediante `AutoModel.from_pretrained(..., trust_remote_code=True)` y método `search(query, caja, galería)` que devuelve, por imagen de galería, índice, caja y puntuación ordenados de mayor a menor.
- Inferencia en bf16 con `use_bf16_weights_for_inference()` en GPU CUDA, y funcionamiento en CPU moviendo el modelo antes de `.to('cuda')`.
- Funcionamiento offline una vez descargado `model.safetensors`, ya que incluye el backbone DINOv3-L.
- No se dispone de información sobre capacidades multilingües, agentes, tool calling ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Búsqueda de personas en archivos audiovisuales: sobre fotogramas extraídos de una película, el modelo localiza en una galería de escenas al personaje indicado por una caja de consulta y devuelve la caja más probable y su puntuación; encaja con el entrenamiento en MovieNet-PS.
- Etiquetado semiautomático de identidades: ordenar y filtrar candidatos de una galería antes de que un anotador humano confirme la identidad, reduciendo el coste de revisión manual.
- Sistemas de videovigilancia y seguridad: encontrar coincidencias de una persona consultada en un conjunto de cámaras, con umbral sobre la puntuación de similitud; la salida por imagen con caja y score permite posprocesado.
- Recuperación visual en catálogos de eventos: localizar a un asistente concreto en galerías fotográficas de conferencias, conciertos o competiciones.
- Investigación académica en person search: evaluar y reproducir resultados sobre MovieNet-PS con galería de 2.000 imágenes (44.520 imágenes de test, 1.000 consultas) usando los pesos publicados.
- Integración en pipelines de visión: combinar el modelo con detectores o con re-ranking en tiempo de test (por ejemplo CBGM), ya que los resultados publicados se miden sin re-ranking.
- Demos y pruebas de concepto: el autor ofrece una Space en línea ("needle-in-the-crowd") con imágenes de ejemplo de PRW, útil para validar la instalación antes de desplegar en local.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test de MovieNet-PS con galería de 2.000 imágenes (1.000 consultas, una por identidad), porcentajes, mayor es mejor, sin re-ranking en tiempo de test, inferencia por defecto con pesos en bf16:

| Test set | mAP | top-1 |
|---|---|---|
| MovieNet-PS (gallery size 2000) | 65,8 | 93,0 |

Estos valores figuran en el model-index del Hub como no verificados y coinciden con la tabla de la model card. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 258 millones de parámetros en bf16 (2 bytes por parámetro) suponen aproximadamente 0,52 GB solo de pesos; en float32, unos 1,03 GB. El repositorio pesa 2,0 GB en total, lo que incluye el backbone empaquetado y otros ficheros.
- Cabe holgadamente en GPU de consumo: cualquier tarjeta con 4 GB o más de VRAM puede ejecutarlo en bf16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, siendo el modelo muy ligero para estas últimas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (versiones de referencia: torch 2.14.1, torchvision 0.29.1, timm 1.0.30, transformers 5.25.1, numpy 2.5.5, pillow 13.0.0); compatibilidad declarada con Hugging Face Inference Endpoints; no se indica soporte para vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. La inferencia se evalúa con pesos en bf16 y la demo procesa galerías de varias imágenes, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos de person search sobre MovieNet-PS para construir una comparativa numérica. Como referencia estructural:

| Modelo | Parametros | Contexto | Rendimiento en MovieNet-PS (galeria 2000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N30 | 258.033.277 | no aplica (visión) | mAP 65,8 / top-1 93,0 | MIT (pesos) | Hugging Face, código y demo públicas |
| Otras variantes GLCNet+ de ZhengPeng7 | no disponible | no aplica | no disponible | no disponible | listadas en Hugging Face bajo el mismo autor |
| Otros métodos de person search | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el entrenamiento se realiza sobre MovieNet-PS, compuesto por fotogramas de películas; el dominio de personajes cinematográficos puede no representar bien escenas reales de vigilancia o fotografía amateur.
- Riesgo de alucinación/error: el modelo siempre devuelve una mejor coincidencia por imagen de galería con personas; sin umbral de puntuación puede seleccionar a alguien incorrecto. Los scores son productos internos de embeddings, no probabilidades calibradas.
- Resultados declarados no verificados en el model-index ("verified": false) y medidos sin re-ranking en tiempo de test; el autor indica que el registro de entrenamiento difiere hasta 0,5 puntos de la tabla publicada.
- Licencia de los datos: MovieNet-PS se distribuye bajo CC BY-NC-SA 4.0, solo para investigación o educación no comercial. Aunque los pesos son MIT, el uso comercial puede verse restringido por la licencia de los datos de entrenamiento; conviene revisarlo antes de producción.
- Restricciones de versión: requerimientos muy recientes (torch 2.14.1, transformers 5.25.1, timm 1.0.30); solo Hugging Face Inference Endpoints instala `requirements.txt` automáticamente, por lo que en local hay que fijar versiones compatibles.
- Entrada específica: la API `search` exige la caja de la persona de consulta en píxeles (x1, y1, x2, y2); errores en la caja degradan el resultado, y no se documentan mecanismos de detección automática de la consulta.
- No es un modelo de lenguaje: no soporta texto, tool calling ni conversación; cualquier uso debe tratarse como pipeline de visión.
- Uso en producción: 138 descargas y 0 "likes" en el momento de la consulta indican adopción escasa y poca validación externa; faltan datos de latencia y throughput para dimensionar sistemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N30
- Artículo: https://arxiv.org/pdf/2612.44197
- Material suplementario (PDF): https://drive.google.com/file/d/1YpXeU79xaI5uMS3spOFE7TRaomavGAO0/view
- Código: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo en línea: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Conjunto de datos MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Artículo de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
