# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N70

## Resumen
GLCNet-Plus-MovieNet-PS_N70 es un modelo de búsqueda de personas (person search) desarrollado por el usuario ZhengPeng7, correspondiente al método del artículo "Contextual Person Search with Extended Identity" (arXiv:2612.44197). Resuelve una tarea de recuperación visual compuesta: dado un recorte de una persona anclado a una imagen de consulta y una galería de imágenes de escenas, detecta todas las personas presentes en cada imagen de la galería y ordena las imágenes según la similitud de su mejor persona candidata con la consulta.

El modelo emplea un backbone DINOv3-L y ha sido entrenado sobre la partición de entrenamiento de MovieNet-PS con un máximo de 70 instancias por identidad (N = 70). La relevancia del modelo radica en su aplicación a escenarios de galerías de gran tamaño: en el protocolo de evaluación con galería de 2.000 imágenes obtiene un mAP del 67,0 % y un top-1 del 93,4 %, cifras competitivas para recuperación en una galería de dos mil candidatos.

Cuenta con aproximadamente 258 millones de parámetros, se distribuye en formato safetensors con pesos completos (backbone incluido) y licencia MIT para el código y los pesos, si bien los datos de entrenamiento y evaluación presentan una licencia no comercial (CC BY-NC-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (transformer de visión con atención global y gestión de contexto extendido) |
| Parametros totales | 258.033.277 (~258 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no definido en la model card) |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; el autor recomienda bf16 para inferecia (método `use_bf16_weights_for_inference()`) |
| Idiomas soportados | No disponibles; el modelo es de visión por computador y no procesa texto |
| Licencia | MIT (repositorio de pesos); datos MovieNet-PS: CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (pesos completos en `model.safetensors`, backbone incluido), código personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento
GLCNet+ es un modelo de búsqueda de personas que combina un backbone DINOv3-L con un módulo de extensión de identidad contextual. La entrada es un par compuesto por una imagen de consulta con la caja delimitadora de la persona objetivo y un conjunto de imágenes de galería. El modelo detecta las personas en cada imagen de galería y extrae embeddings de re-identificación para cada candidato, que se comparan mediante producto escalar con el embedding de la consulta. La puntuación de cada imagen de galería corresponde a la similitud del mejor candidato, y los resultados se ordenan de mayor a menor puntuación.

El entrenamiento se realizó sobre la partición de entrenamiento de MovieNet-PS (N = 70), compuesta por 92.043 imágenes procedentes de películas, con un máximo de 70 instancias por identidad. Se aplicaron 10 épocas, según el calendario del código de GLCNet+, y estos son los pesos guardados en la época 10. La evaluación se realizó sobre el protocolo de test de MovieNet-PS con galería de 2.000 imágenes (44.520 imágenes, 1.000 consultas, una por identidad de test). No hay datos explícitos sobre número de tokens de entrenamiento, composición del dataset o técnicas de RLHF/DPO; al tratarse de un modelo de visión, dichos conceptos no aplican directamente.

## Capacidades
- Búsqueda de personas en galerías de imágenes: localiza y puntúa personas candidatas en cada imagen de galería.
- Detección de personas: devuelve las cajas delimitadoras de todas las personas detectadas en cada imagen.
- Re-identificación de personas (re-ID): genera embeddings de identidad para comparar y ordenar candidatos.
- Ranking de imágenes de galería por similitud con la consulta, con emparejamiento del mejor candidato por imagen.
- Gestión de contexto extendido (extended identity) para incorporar información contextual más allá del recorte estrictamente personal.
- Despliegue offline con pesos completos (backbone incluido) en un único archivo safetensors.
- Uso en entornos compatibles con Hugging Face Inference Endpoints (`endpoints_compatible`).
- No procesa texto ni idiomas; es exclusivamente un modelo de visión.

## Casos de uso
- Búsqueda de personas en catálogos cinematográficos y archivos de vídeo: con 93,4 % de top-1 en galería de 2.000 imágenes, el modelo permite recuperar escenas donde aparece un actor concreto usando una sola imagen de referencia anclada a un fotograma, reduciendo la revisión manual de material audiovisual.
- Aplicaciones de seguridad y videovigilancia en entornos controlados: detección y localización de una persona en un conjunto amplio de fotogramas o fotografías, con cajas delimitadoras para su posterior verificación. Requiere cumplir las licencias no comerciales de los datos de entrenamiento.
- Digitalización de fondos fotográficos históricos: ordenación de archivos con miles de retratos o escenas para agilizar procesos de catalogación y localización de sujetos concretos, apoyándose en la ventana de galería de 2.000 imágenes evaluada.
- Investigación en búsqueda de personas y re-identificación: el modelo sirve de línea base para experimentos con MovieNet-PS y otros datasets, permitiendo reproducir el protocolo de evaluación publicado y comparar métodos de re-ranking (por ejemplo, CBGM) frente al resultado base.
- Sistemas de recomendación visual sobre contenido audiovisual: extracción de relaciones persona-escena para etiquetado automático y generación de metadatos de referencia (por ejemplo, "esta escena incluye al personaje X").
- Pipelines de análisis de personajes en películas o series: seguimiento de la presencia de un personaje a lo largo de secuencias con cambios de plano, cámara y vestuario, aprovechando la robustez del backbone DINOv3-L.
- Verificación de re-identificación en procesos de control de acceso (entorno cerrado): comprobación de coincidencia entre una consulta y una galería de imágenes de acceso, siempre que se respeten las condiciones de licencia de los datos.

## Benchmarks y rendimiento
Los resultados deben interpretarse como declarados por el autor del modelo (campo `verified: false` en el model-index) y evaluados con el código de GLCNet+ en configuración por defecto (pesos bf16):

| Dataset / protocolo | Metrica | Valor (%) |
|---|---|---|
| MovieNet-PS (galería de 2.000 imágenes, test) | mAP | 67,0 |
| MovieNet-PS (galería de 2.000 imágenes, test) | top-1 | 93,4 |

Nota de la model card: el registro de evaluación guardado con estos pesos se generó durante el entrenamiento con pesos float32 bajo bf16 autocast, por lo que puede diferir hasta 0,5 puntos de la tabla. No se publican resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,5 GB con pesos en bf16 (258 M parámetros × 2 bytes), más el coste de activaciones y del preprocesado de imágenes (no cuantificado en la model card; previsiblemente menos de 2 GB en inferencia típica).
- Puede ejecutarse en GPU consumer (por ejemplo, RTX 3060, RTX 4070, RTX 4090) dado su tamaño reducido; no se documentan requisitos mínimos específicos.
- Compatible con CPU mediante `use_bf16_weights_for_inference()` antes de mover los tensores a CUDA.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `torch`, `torchvision`, `timm`, `transformers`), Hugging Face Inference Endpoints. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de visión con código personalizado).
- Latencia y throughput no disponibles en la información proporcionada.
- Versiones verificadas por el autor: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.
- Tamaño del repositorio: 2,0 GB.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables de búsqueda de personas con igual arquitectura (backbone DINOv3-L) ni de sus métricas en MovieNet-PS en la información proporcionada. Los benchmarks publicados en la model card no incluyen comparación con alternativas. Se puede apuntar a otros métodos citados en la documentación del contexto de GLCNet+ (por ejemplo, técnicas de re-ranking como CBGM, que se mencionan expresamente como no aplicadas), pero sin cifras disponibles para elaborar una tabla comparativa.

| Modelo | Parametros | Contexto | mAP MovieNet-PS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N70 | ~258 M | No aplica (visión) | 67,0 % (galería 2.000) | MIT (pesos) / CC BY-NC-SA 4.0 (datos) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Los datos de entrenamiento y evaluación (MovieNet-PS) están bajo licencia CC BY-NC-SA 4.0 (uso no comercial, investigación o educación), por lo que el uso comercial de modelos derivados puede verse restringido a pesar de que los pesos se publiquen con licencia MIT; debe evaluarse la licencia aplicable al caso de producción.
- Resultados de benchmark declarados por el autor sin verificación independiente (`verified: false`).
- El modelo no ha sido evaluado en idiomas ni tareas de texto; no dispone de capacidades de procesamiento lingüístico.
- Riesgo de falsos positivos y de alucinación de correspondencias en galerías muy grandes, escenas con oclusiones o personas de apariencia similar; la puntuación de similitud no es una garantía de identidad.
- La evaluación se ha realizado con galería de 2.000 imágenes; el rendimiento puede degradarse con galerías de mayor tamaño.
- Requiere código personalizado (`trust_remote_code=True`), lo que implica confiar en el código del repositorio y revisar su procedencia en producción.
- Las versiones de dependencias son específicas y recientes (`transformers==5.25.1`, `torch==2.14.1`); la compatibilidad con versiones más antiguas no está garantizada.
- No se han documentado sesgos demográficos ni análisis de equidad; los datos de origen son escenas de películas, lo que puede sesgar la distribución de apariencias y contextos.
- No dispone de cuantizaciones oficiales documentadas, por lo que un despliegue en entornos con restricciones de precisión requeriría validación adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N70
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Artículo (arXiv): https://arxiv.org/pdf/2612.44197
- Material suplementario (PDF): https://drive.google.com/file/d/1YpXeU79xaI5uMS3spOFE7TRaomavGAO0/view
- Código en GitHub: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos de GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Artículo MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
