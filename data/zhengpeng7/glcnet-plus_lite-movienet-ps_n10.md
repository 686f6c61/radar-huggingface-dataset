# ZhengPeng7/GLCNet-Plus_lite-MovieNet-PS_N10

## Resumen

GLCNet-Plus_lite-MovieNet-PS_N10 es un modelo de *person search* (búsqueda de personas en imágenes de escena) desarrollado por ZhengPeng7. Dada una persona consultada —definida por una caja delimitadora sobre una imagen— y una galería de imágenes de escena, el modelo detecta todas las personas presentes en cada imagen de la galería y ordena las imágenes según la similitud de su mejor coincidencia con la consulta.

Se trata de la variante *lite* de GLCNet+, el método presentado en el artículo "Contextual Person Search with Extended Identity" (arXiv:2612.44197). Frente a la versión completa, emplea el backbone más pequeño DINOv3-S+, lo que reduce el fichero de pesos a unos 0,1 GB (frente a aproximadamente 1 GB) y acelera la inferencia a cambio de una cierta pérdida de precisión. El modelo completo, backbone incluido, ocupa unos 30,5 millones de parámetros y se distribuye en un único `model.safetensors`.

Es relevante porque cubre una tarea de visión por computador que combina detección y reidentificación en un solo pipeline, con pesos autocontenidos que funcionan sin conexión y con métricas declaradas sobre el protocolo de test de MovieNet-PS con galerías de 2.000 imágenes (mAP 54,6; top-1 90,6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-S+ (feature extraction + deteccion/reidentificacion de personas) |
| Parametros totales | 30.479.101 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (la model card solo documenta pesos en bf16 para inferencia) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (todo el modelo, backbone incluido, en `model.safetensors`) |

## Arquitectura y entrenamiento

GLCNet+ es un modelo de *person search* que integra la detección de personas en imágenes de escena y la reidentificación de la persona consultada. La variante aquí publicada usa el backbone DINOv3-S+ de Facebook Research (referenciado en github.com/facebookresearch/dinov3), de ahí su denominación *lite*: el fichero de pesos ronda los 0,1 GB frente a aproximadamente 1 GB de la versión completa, con mayor velocidad de ejecución y menor precisión. El modelo se carga mediante `AutoModel.from_pretrained(..., trust_remote_code=True)` y expone un método `search(query, box, gallery)` que devuelve, para cada imagen de la galería, la caja de la mejor coincidencia y una puntuación.

El entrenamiento se realizó sobre el split de entrenamiento de MovieNet-PS con N = 10 (18.714 imágenes, hasta 10 instancias por identidad) durante 10 épocas, siguiendo el calendario del código de GLCNet+ para este conjunto. Los pesos publicados son los guardados en la época 10. Los datos de MovieNet-PS (descrito por sus autores como el mayor y más diverso conjunto de *person search*: 160K imágenes, 274K cajas delimitadoras y 3K identidades en total) están bajo licencia CC BY-NC-SA 4.0, restringida a investigación o educación no comercial. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Detección de todas las personas presentes en una imagen de escena.
- Reidentificación y ranking de imágenes de galería por similitud con una persona consultada (caja sobre imagen de consulta).
- Extracción de características (*feature extraction*) con el backbone DINOv3-S+.
- Pipeline conjunto de detección y búsqueda en una sola llamada (`search`).
- Métricas declaradas sobre MovieNet-PS con galería de 2.000 imágenes: mAP 54,6 y top-1 90,6.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).
- Funcionamiento offline una vez descargado `model.safetensors`, sin descargas adicionales del backbone.

## Casos de uso

- Búsqueda de personas en archivos audiovisuales: dado un fotograma y la caja de un personaje, localizar en qué fotogramas o escenas de una galería aparece, ordenando los resultados por similitud. Adecuado porque el modelo integra detección y reidentificación y está entrenado sobre datos de tipo película (MovieNet-PS).
- Anotación y curación de datasets de *person search*: usar el ranking del modelo como preetiquetado para acelerar la revisión manual de coincidencias en grandes galerías.
- Recuperación visual en catálogos de rodaje o material de archivo: indexar fotogramas por identidad y consultar por caja de persona sin necesidad de reentrenamiento.
- Sistemas de vigilancia o análisis de vídeo (en entornos con base legal): vincular apariciones de una misma persona entre distintas cámaras o tomas mediante la galería de escenas.
- Evaluación comparativa de métodos de *person search*: servir como línea base ligera (0,1 GB) frente a variantes más pesadas de GLCNet+ o a métodos con re-ranking en tiempo de test.
- Integración en demostraciones o prototipos: con pesos de ~0,1 GB y carga vía `transformers`, es viable desplegarlo en espacios de Hugging Face o en una estación de trabajo con GPU de consumo para pruebas de concepto.
- Análisis de reparto o continuidad en producción audiovisual: comprobar la presencia consistente de un personaje a lo largo de una secuencia de escenas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de MovieNet-PS (galería de 2.000 imágenes; 1.000 consultas, una por identidad de test), en porcentaje, mayor es mejor, sin re-ranking en tiempo de test (como CBGM), evaluados con el código de GLCNet+ en su configuración por defecto (pesos bf16):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (galería de 2.000 imágenes) | 54,6 | 90,6 |

Nota de la model card: el registro de evaluación guardado con estos pesos se escribió durante el entrenamiento, con pesos float32 bajo autocast bf16, por lo que sus cifras difieren de la tabla en hasta 0,5.

No se han publicado resultados de benchmarks adicionales (comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~30,5 M de parámetros y pesos bf16, el fichero ronda los 0,1 GB, por lo que la huella en memoria es pequeña (del orden de unos cientos de MB incluyendo activaciones y el backbone DINOv3-S+).
- GPU recomendadas: no disponibles; cualquier GPU CUDA con suficiente memoria para el modelo y la galería debería ser viable. La model card no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: por el tamaño reducido de los pesos (~0,1 GB) es previsible que quepa en GPU de consumo, aunque la información disponible no lo confirma con cifras de VRAM medidas.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; también existe un espacio de demostración en Hugging Face (`ZhengPeng7/needle-in-the-crowd`). El `requirements.txt` fija `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0` (solo Hugging Face Inference Endpoints lo instala automáticamente). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles. La model card indica únicamente que la variante *lite* "runs faster" que la versión completa, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus_lite-MovieNet-PS_N10 | ~30,5 M | no disponible | mAP 54,6; top-1 90,6 (MovieNet-PS, galería 2.000) | MIT (pesos); datos CC BY-NC-SA 4.0 | Hugging Face (ZhengPeng7/GLCNet-Plus_lite-MovieNet-PS_N10) |
| GLCNet+ (versión completa, DINOv3-S+) | no disponible (~1 GB de pesos) | no disponible | no disponible en la información | MIT (según el ecosistema GLCNet+ de ZhengPeng7) | Hugging Face (búsqueda ZhengPeng7/GLCNet-Plus) |
| Otros modelos de *person search* | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos con métodos alternativos de *person search* (por ejemplo, over-the-horizon o métodos con re-ranking). La única comparación interna documentada es con la variante completa de GLCNet+: la *lite* reduce el tamaño de pesos de ~1 GB a ~0,1 GB y acelera la inferencia, con un coste de precisión que la model card no cuantifica.

## Limitaciones y advertencias

- Es un modelo de visión por computador especializado en *person search*: no procesa texto ni idiomas, y no tiene ventana de contexto textual.
- La precisión de la variante *lite* es inferior a la de GLCNet+ completo, según la propia model card; no se publica el diferencial exacto.
- Las métricas declaradas (mAP 54,6; top-1 90,6) no llevan re-ranking en tiempo de test y se obtuvieron con pesos bf16; el log de entrenamiento difiere en hasta 0,5 puntos.
- El conjunto de datos MovieNet-PS está bajo CC BY-NC-SA 4.0 (solo investigación o educación no comercial); aunque los pesos son MIT, el uso derivado de los datos de entrenamiento puede estar sujeto a restricciones.
- Riesgo de alucinación: no se documenta; al ser un modelo discriminativo de detección/reidentificación, el riesgo relevante es de falsos positivos o coincidencias erróneas en la galería, no de generación de contenido inventado.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del repositorio; verificar la procedencia antes de desplegar.
- El modelo se entrenó con un máximo de 10 instancias por identidad (N = 10) en 18.714 imágenes; su comportamiento en dominios muy distintos a escenas de película no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los sesgos propios del dataset fílmico de origen (sesgo de representación de identidades).
- Para uso comercial: la licencia MIT de los pesos no exime de las restricciones de la licencia de los datos de MovieNet-PS; se recomienda revisar el caso de uso antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus_lite-MovieNet-PS_N10
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Artículo (PDF): https://arxiv.org/pdf/2612.44197
- Material suplementario (PDF): https://drive.google.com/file/d/1YpXeU79xaI5uMS3spOFE7TRaomavGAO0/view
- Código: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Artículo del dataset (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
