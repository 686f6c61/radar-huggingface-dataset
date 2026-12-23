# ZhengPeng7/GLCNet-Plus_lite-MovieNet-PS_N10

## Resumen

GLCNet-Plus_lite-MovieNet-PS_N10 es un modelo de búsqueda de personas (person search) y reidentificación (person re-ID) desarrollado por ZhengPeng7. Resuelve el problema de localizar a una persona concreta dentro de un conjunto de imágenes de escena: dada una consulta (una caja delimitadora sobre una imagen) y una galería de imágenes, detecta a todas las personas de la galería y ordena las imágenes según la similitud de su mejor coincidencia con la consulta.

Se trata de la variante "lite" de la familia GLCNet+, que emplea un backbone DINOv3-S+ más pequeño en lugar del backbone completo. Esto reduce el fichero de pesos a unos 0,1 GB (frente a aproximadamente 1 GB de la versión completa) y acelera la inferencia a costa de cierta precisión. El modelo cuenta con 30,48 millones de parámetros y se distribuye bajo licencia MIT, lo que facilita su integración en pipelines de visión por computador.

Su relevancia actual radica en que ofrece una solución ligera y de código abierto para tareas de búsqueda de personas en vídeo y escenas complejas, un ámbito tradicionalmente dominado por modelos más pesados y con licencias restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-S+ (transformer de visión) |
| Parametros totales | 30.479.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | bf16 para inferencia (via `use_bf16_weights_for_inference()`); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GLCNet+ aplicada a búsqueda de personas, con un backbone DINOv3-S+ de Facebook Research. La tarea combina detección de personas en imágenes de galería y extracción de embeddings de reidentificación para ordenar las imágenes según su similitud con la consulta. La API expone métodos como `search`, `detect_people`, `embed_query` y `rank`, lo que permite separar la detección de la galería del ranking por consulta.

El entrenamiento se realizó sobre el split de entrenamiento de MovieNet-PS con N = 10 (18.714 imágenes, hasta 10 instancias por identidad), durante 10 épocas, siguiendo el calendario del código GLCNet+ para este conjunto de datos. Los pesos publicados corresponden a la época 10. El conjunto MovieNet-PS completo consta de 160.000 imágenes (100.000 de entrenamiento), 274.000 cajas delimitadoras y 3.000 identidades, y está bajo licencia CC BY-NC-SA 4.0 para investigación o educación no comercial.

## Capacidades

- Detección de personas en imágenes de escena mediante cajas delimitadoras.
- Búsqueda de personas (person search): dada una consulta con caja, ordena una galería de imágenes por similitud con la persona consultada.
- Reidentificación de personas (person re-ID): extracción de embeddings de apariencia para comparar identidades entre imágenes.
- Ranking de galerías con detección previa reutilizable (`detect_people` + `rank` para múltiples consultas).
- Inferencia en bf16 para reducir uso de memoria y acelerar la ejecución.
- Funcionamiento offline una vez descargado el fichero `model.safetensors` (incluye el backbone DINOv3).
- No dispone de capacidades de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Búsqueda de personas en archivos de vídeo o cine: el modelo permite localizar a un actor o personaje concreto a lo largo de una galería de fotogramas, ordenando las imágenes por similitud con la consulta. Es adecuado por su entrenamiento específico en MovieNet-PS, un dataset de escenas cinematográficas.
- Sistemas de vigilancia y seguridad: integración en pipelines que detectan personas en cámaras y buscan coincidencias con una persona de interés, aprovechando la detección y el ranking en una sola pasada.
- Indexación y recuperación en archivos fotográficos: etiquetado automático de colecciones de imágenes para recuperar todas las apariciones de una persona concreta mediante una consulta por caja.
- Análisis de contenido audiovisual: seguimiento de personajes en producciones para tareas de anotación, montaje o análisis de presencia en escena.
- Investigación en reidentificación: banco de pruebas ligero (0,1 GB) para experimentar con GLCNet+ y comparar variantes de backbone sin requerir hardware pesado.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite desplegar la búsqueda de personas en GPUs de consumo o incluso CPU para demostraciones y validaciones.
- Sistemas de recomendación visual o búsqueda por similitud: reutilizar los embeddings de reidentificación para tareas de recuperación visual de personas en catálogos o bases de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de MovieNet-PS (tamaño de galería 2000, 1.000 consultas, una por identidad de test), en porcentaje, sin re-ranking en tiempo de test (como CBGM), con pesos bf16:

| Conjunto de test | mAP | top-1 |
|---|---|---|
| MovieNet-PS (gallery size 2000) | 54,6 | 90,6 |

Nota del autor: el registro de evaluación guardado con estos pesos se generó durante el entrenamiento con pesos float32 bajo autocast bf16, por lo que sus cifras pueden diferir de la tabla hasta en 0,5.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa aproximadamente 0,1 GB; en bf16 el modelo completo (30,48 M de parámetros) requiere del orden de 60-100 MB de pesos, más memoria para activaciones y las imágenes de la galería.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en GPUs de consumo como RTX 3060, RTX 4090 o superiores, y también en GPUs de datacenter (A100, H100) sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para galerías pequeñas.
- Opciones de despliegue: librería `transformers` con `trust_remote_code=True`; compatible con Hugging Face Inference Endpoints (que instala automáticamente el `requirements.txt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles. El autor indica que la variante lite "runs faster" que la versión completa, pero no publica cifras concretas.
- Dependencias: `torch`, `torchvision`, `timm`, `transformers` (versiones de referencia en `requirements.txt`: torch 2.14.1, torchvision 0.29.1, timm 1.0.30, transformers 5.25.1, numpy 2.5.5, pillow 13.0.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MovieNet-PS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus_lite-MovieNet-PS_N10 | 30,48 M | no aplica (visión) | mAP 54,6 / top-1 90,6 | MIT | Hugging Face |
| GLCNet+ (versión completa, backbone mayor) | no disponible (~1 GB de pesos) | no aplica (visión) | no disponible en la información | no disponible | Hugging Face (familia ZhengPeng7/GLCNet-Plus) |
| Otros modelos de person search (p. ej. variantes de la literatura MovieNet-PS) | no disponible | no aplica | no disponible en la información | no disponible | no disponible |

No se dispone de datos comparativos detallados de modelos alternativos en la información proporcionada. La única comparación explícita es con la versión completa de GLCNet+, que usa un backbone mayor, pesa aproximadamente 1 GB y es más precisa pero más lenta.

## Limitaciones y advertencias

- La licencia del modelo es MIT, pero el dataset de entrenamiento y evaluación (MovieNet-PS) está bajo CC BY-NC-SA 4.0, restringido a investigación o educación no comercial; el uso comercial del modelo entrenado con estos datos puede verse afectado por las condiciones del dataset.
- El modelo está especializado exclusivamente en búsqueda y reidentificación de personas; no sirve para otras tareas de visión ni de texto.
- Al ser la variante "lite", sacrifica precisión frente a la versión completa de GLCNet+.
- Los resultados de benchmarks no están verificados (`verified: false` en el model-index) y el propio autor advierte de diferencias de hasta 0,5 puntos entre el registro de entrenamiento y la tabla publicada.
- No se documentan sesgos específicos, pero como modelo de reidentificación de personas entrenado en escenas cinematográficas, puede heredar sesgos del dataset en cuanto a apariencia, vestimenta o demografía.
- Riesgo de alucinación en el sentido de falsos positivos en la ordenación de la galería: el score es un producto interno de embeddings y puede producir coincidencias erróneas cuando la persona consultada no aparece en la galería.
- No se documentan limitaciones de idioma (no aplica), pero sí de dominio: el rendimiento fuera de escenas similares a MovieNet-PS (cine) no está garantizado.
- El código requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene revisarlo antes de usarlo en producción.
- No hay información sobre latencia, throughput ni requisitos de memoria máximos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-MovieNet-PS_N10
- Código GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Paper MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- Paper referenciado en tags (arXiv:2112.02500): https://arxiv.org/abs/2112.02500
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
