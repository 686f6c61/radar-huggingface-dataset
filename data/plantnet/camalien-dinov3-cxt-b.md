# PlantNet/Camalien-DINOv3-CXT-B

## Resumen

CamAlien-DINOv3-CXT-B es un modelo de clasificación multietiqueta de especies vegetales desarrollado por Pl@ntNet (PlantNet), pensado para la monitorización de biodiversidad en carreteras mediante imágenes captadas desde vehículos. Se construye sobre una arquitectura ConvNeXt-B inicializada con pesos preentrenados de DINOv3 (`timm/convnext_base.dinov3_lvd1689m`) y se distribuye a través de la librería `timm`.

El modelo destila el conocimiento de un pipeline de Pl@ntNet basado en tiling multiescala, computacionalmente costoso, en un único pase forward de ConvNeXt-B. Su salida cubre 77.463 clases de flora global, cada una con una probabilidad de presencia independiente, lo que permite detectar simultáneamente varias especies en una misma imagen. En el conjunto de evaluación CamAlien alcanza 0,696 mAP y 0,921 mAUROC macro-promediado sobre 35 taxones.

Su relevancia actual radica en la eficiencia para despliegue en el borde: una implementación optimizada con TensorRT procesa aproximadamente 12,5 imágenes por segundo en una Jetson AGX Orin, incluyendo decodificación JPEG y preprocesado, lo que lo hace adecuado para sistemas de alerta temprana de especies invasoras embarcados en vehículos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-B (red convolucional), inicializada con pesos DINOv3 |
| Parametros totales | no disponible (arquitectura ConvNeXt-B; el repositorio ocupa 2,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada: imagen RGB redimensionada a lado mayor de 1036 px) |
| Tipos de cuantizacion | no disponible (la model card menciona inferencia FP16 con LayerNorm en FP32 para estabilidad numérica) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades de texto) |
| Licencia | dinov3-license (licencia DINOv3 de Meta) |
| Formato de pesos | no disponible explícitamente; librería `timm` (compatible con safetensors/PyTorch vía timm) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional ConvNeXt-B como backbone, inicializada a partir de los pesos preentrenados de DINOv3 (`timm/convnext_base.dinov3_lvd1689m`). La tarea es clasificación multietiqueta: la cabeza de salida produce 77.463 clases correspondientes a la flora global, cada una con una probabilidad de presencia independiente. La entrada es una imagen RGB redimensionada manteniendo la relación de aspecto hasta un lado mayor de 1036 píxeles.

El entrenamiento se basa en destilación de conocimiento: se transfiere el comportamiento de un pipeline de Pl@ntNet con tiling multiescala (el "teacher") a un único pase forward del modelo ConvNeXt-B. La model card no detalla el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de visión). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Identificación multietiqueta de especies vegetales: detecta simultáneamente varias especies en una misma imagen, con una probabilidad independiente por clase sobre 77.463 taxones de flora global.
- Aplicación específica evaluada: identificación de plantas invasoras en imágenes de carretera captadas desde vehículos.
- Procesamiento de imagen RGB con redimensionado a lado mayor de 1036 píxeles preservando relación de aspecto.
- Inferencia eficiente en el borde: un único pase forward de ConvNeXt-B, con implementación optimizada en TensorRT.
- Visualización de explicabilidad mediante Grad-CAM (regiones de la imagen que contribuyen a la puntuación de una especie objetivo).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe (es un modelo puramente de visión).

## Casos de uso

- Monitorización de biodiversidad en carretera: el modelo procesa imágenes captadas por vehículos en movimiento y genera registros candidatos de especies que, combinados con marcas de tiempo y coordenadas geográficas, alimentan un flujo de seguimiento de biodiversidad.
- Alertas tempranas de especies invasoras: al identificar taxones invasores en imágenes de carretera, permite activar avisos en sistemas de gestión ambiental y priorizar inspecciones de campo.
- Despliegue embarcado en vehículos (edge AI): con ~12,5 imágenes/s en Jetson AGX Orin, es adecuado para unidades de cómputo a bordo que analizan el entorno en tiempo real sin depender de la nube.
- Investigación en ecología y cartografía vegetal: la salida multietiqueta sobre flora global sirve para estudios de distribución de especies y presencia en hábitats viarios.
- Integración en pipelines de visión con `timm`: al cargarse vía la librería `timm`, puede incorporarse a flujos de inferencia existentes en PyTorch para experimentación y evaluación.
- Sistemas de inspección ambiental automatizada: combinado con datos de GPS y series temporales, permite construir mapas de presencia de invasoras para administraciones y gestores de infraestructuras.
- Análisis con explicabilidad: el uso de Grad-CAM permite auditar qué regiones de la imagen motivan una detección, útil en validación científica y revisión de falsos positivos.

## Benchmarks y rendimiento

Evaluación sobre 1.960 imágenes de carretera de ocho regiones de estudio y 35 especies invasoras con al menos dos imágenes positivas:

| Modelo | mAP | mAUROC |
|---|---:|---:|
| Pl@ntNet teacher tiling | 0,675 | 0,869 |
| CXT-B-1036 (este modelo) | 0,696 | 0,921 |

Rendimiento de despliegue en el borde (NVIDIA Jetson AGX Orin Developer Kit de 64 GB, modo MAXN con relojes máximos, JetPack 5.1.2 y TensorRT 8.5.2, FP16 con LayerNorm en FP32):

| Configuración | Tiempo de procesado | Throughput |
|---|---:|---:|
| Pipeline CXT-B-1036 optimizado | 79,7 ms/imagen | 12,55 imágenes/s |

El tiempo incluye decodificación JPEG y preprocesado en el pipeline optimizado. Para una imagen fuente de 4096 × 3000, la entrada a ConvNeXt fue de aproximadamente 1036 × 758 píxeles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,7 GB y la inferencia en FP16 reduce el consumo respecto a FP32.
- GPU recomendadas: NVIDIA Jetson AGX Orin (validada, 64 GB, MAXN, TensorRT 8.5.2) para despliegue en el borde; en servidor, cualquier GPU NVIDIA compatible con TensorRT/PyTorch.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del backbone ConvNeXt-B y el formato FP16, es plausible en GPUs de consumo modernas, aunque la model card no lo confirma.
- Opciones de despliegue: `timm` (PyTorch) para carga e inferencia; TensorRT para la implementación optimizada validada en Jetson AGX Orin. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: 79,7 ms/imagen y 12,55 imágenes/s en Jetson AGX Orin en las condiciones del benchmark.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CamAlien-DINOv3-CXT-B | ConvNeXt-B (DINOv3) | Imagen, lado mayor 1036 px | 0,696 mAP / 0,921 mAUROC (35 taxones) | dinov3-license | Hugging Face (PlantNet) |
| Pl@ntNet teacher tiling | Pipeline multiescala con tiling | Imagen multiescala | 0,675 mAP / 0,869 mAUROC | no disponible | Pipeline de Pl@ntNet |
| Otros modelos de identificación vegetal | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa documentada es frente al pipeline teacher de Pl@ntNet, sobre el que el modelo mejora en mAP (0,696 frente a 0,675) y en mAUROC (0,921 frente a 0,869) con un único pase forward. No se han publicado comparaciones con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Cobertura geográfica y taxonómica limitada: la evaluación cubre un conjunto reducido de taxones y regiones de estudio; el rendimiento para otras especies, hábitats, estaciones, cámaras y áreas geográficas no está establecido.
- Riesgo de falsos positivos y negativos: al ser un clasificador multietiqueta sobre 77.463 clases, las probabilidades deben tratarse como candidatos y combinarse con verificación posterior en flujos de monitorización.
- Sesgos potenciales: no se documentan sesgos específicos, pero la dependencia de las condiciones de captura (cámaras, iluminación, época del año) puede introducir sesgos no evaluados.
- Restricciones de licencia: se distribuye bajo la licencia DINOv3 de Meta; es necesario revisar sus términos para usos comerciales y requisitos de atribución antes de producción.
- Caveat de despliegue: la estabilidad numérica en FP16 requiere mantener LayerNorm en FP32, según la model card; debe respetarse en implementaciones TensorRT.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento ni soporte multilingüe; su uso está restringido a visión por computador.

## Enlaces

- Hugging Face: https://huggingface.co/PlantNet/Camalien-DINOv3-CXT-B
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Modelo base: https://huggingface.co/timm/convnext_base.dinov3_lvd1689m
