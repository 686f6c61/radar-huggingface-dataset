# reddesert/nsfw_detection

## Resumen

`reddesert/nsfw_detection` es un clasificador de imágenes fine-tuned sobre ResNet-34, desarrollado por Tom Hall y publicado bajo el identificador `reddesert`, orientado a la detección de contenido no seguro (NSFW) en pipelines de moderación. A diferencia de la mayoría de detectores gratuitos, que se centran exclusivamente en contenido sexual, este modelo adopta una taxonomía de 11 clases más amplia que incluye categorías como `gore`, `disgusting`, `bdsm`, `hentai`, `sexy`, `drawings`, `neutral`, `q`, `x` y dos clases no nombradas (`unnamed_a` y `unnamed_b`), agrupables en salida binaria `safe`/`unsafe`.

La versión 1.1, publicada en el repositorio en 2026, amplía el conjunto de entrenamiento hasta aproximadamente 775.000 imágenes (frente a las ~601.000 de la 1.0) y aumenta la resolución de entrada a 384×384 píxeles, frente a los 250-299 píxeles habituales en modelos comparables. Con 21.290.315 parámetros, el modelo es lo bastante ligero para ejecutarse en CPU o en GPU de consumo, y se distribuye en formatos safetensors y ONNX, además de pesos PyTorch/fastai.

Su relevancia radica en la combinación de resolución de entrada más alta, taxonomía granular con umbral de decisión ajustable y métricas publicadas sobre 11.000 imágenes de validación (81,5 % de accuracy con la variante recomendada). El repositorio ocupa 0,5 GB y la model card advierte explícitamente de que el contenido tratado es sensible ("not-for-all-audiences").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual, backbone `microsoft/resnet-34` fine-tuned con fastai) |
| Parametros totales | 21.290.315 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagen; entrada de 384×384 píxeles) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en precision completa (safetensors/ONNX) |
| Idiomas soportados | en (etiqueta declarada en la model card; el modelo clasifica imagenes, no texto) |
| Licencia | openmdw-1.0 (Open Model Data Foundation) |
| Formato de pesos | safetensors, ONNX y PyTorch/fastai; requiere el modulo `model_architecture.py` para cargar los safetensors |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repo | 0,5 GB |
| Pipeline | image-classification |
| Numero de clases | 11 |
| Resolucion de entrada | 384×384 píxeles |
| Libreria | fastai |
| Modelo base | microsoft/resnet-34 |
| Version del modelo | 1.1 |

## Arquitectura y entrenamiento

El modelo es un ResNet-34 estándar (arquitectura convolucional residual de 34 capas) inicializado desde los pesos de `microsoft/resnet-34` y fine-tuned con la librería fastai para una tarea de clasificación de 11 clases. La carga de los pesos en formato safetensors sigue el layout estándar de torchvision para ResNet-34 y debe realizarse mediante la función `load_bundle_model` del módulo `model_architecture.py` que acompaña al repositorio.

El entrenamiento de la versión 1.1 empleó aproximadamente 775.000 imágenes (frente a unas 601.000 en la 1.0), con una ampliación significativa de las clases con menor representación. La distribución aproximada de clases en la versión 1.0 era: `neutral` (~25,8 %), `x` (~18,4 %), `drawings` (~17,6 %), `sexy` (~14,7 %), `unnamed_a` (~7,5 %), `hentai` (~5,5 %), `q` (~4,3 %), `bdsm` (~2,5 %), `unnamed_b` (~2,2 %), `disgusting` (~1,3 %) y `gore` (~0,2 %). La model card indica que las clases con menor cuota se complementaron de forma sustancial en la 1.1, con cobertura más amplia mediante nuevos modelos de edición sintética de imágenes.

Se distribuyen dos variantes de pesos con el mismo entrenamiento: `nsfw_model` (recomendada) y `nsfw_model_with_logit_adjustment`, que añade una corrección de desbalance de clases mediante logit adjustment. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación por preferencias, algo esperable en un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en 11 clases con umbral de decisión ajustable (`unsafe_score`) para moderación más estricta o más laxa.
- Agregación a salida binaria `safe`/`unsafe`: por defecto `drawings` y `neutral` se consideran seguras y las otras 9 clases inseguras.
- Detección de contenido sexual explícito (`x`, `hentai`, `sexy`, `bdsm`), violencia gráfica (`gore`), contenido desagradable (`disgusting`) y dibujos/ilustraciones (`drawings`).
- Procesamiento por lotes (el script de ejemplo procesa 34 imágenes y devuelve un resumen de decisiones).
- Distribución en ONNX para inferencia sin dependencia de PyTorch.
- Capacidad de ejecución en CPU (el ejemplo de la model card carga el modelo en CPU).
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades de agente ni generación de texto: es exclusivamente un clasificador de imagen.

## Casos de uso

- Moderación previa a la subida en plataformas UGC: el modelo clasifica cada imagen en 384×384 y devuelve `unsafe_score`, permitiendo bloquear o enviar a revisión humana las imágenes por encima de un umbral configurable (por ejemplo, 0,50 por defecto o más bajo para filtrado más estricto).
- Filtrado de conjuntos de datos de entrenamiento: al procesar lotes con el script de ejemplo (34 imágenes por ejecución en la demo) se puede depurar un dataset antes de entrenar otros modelos, usando la variante ONNX para integrarse en pipelines sin PyTorch.
- Moderación en foros o comunidades pequeñas con recursos limitados: al ser un ResNet-34 de 21,3 M de parámetros y 0,5 GB de repositorio, se puede desplegar en CPU o en una GPU de consumo sin infraestructura dedicada.
- Clasificación granular para políticas de contenido diferenciadas: la taxonomía de 11 clases permite tratar de forma distinta `drawings` (arte) frente a `x` o `gore`, y la model card indica que `unnamed_a` y `unnamed_b` pueden ignorarse y renormar el resto si no se consideran objetables.
- Revisión asistida de imágenes en herramientas de seguridad infantil o control parental: la variante con logit adjustment reduce las imágenes inseguras clasificadas como seguras del 6,4 % al 4,2 %, a costa de duplicar los falsos positivos sobre imágenes seguras.
- Integración en servicios de mensajería o chat con imágenes adjuntas: el pipeline `image-classification` y la salida binaria `safe`/`unsafe` facilitan la inserción de una comprobación previa antes de mostrar el adjunto al destinatario.
- Auditoría retrospectiva de contenido almacenado: procesar por lotes archivos históricos para detectar material que incumpla la política vigente, aprovechando el formato ONNX para ejecución en entornos sin GPU.

## Benchmarks y rendimiento

La model card publica métricas sobre un conjunto de validación de 11.000 imágenes para las dos variantes de pesos:

| Metrica (11.000 imagenes de validacion) | `nsfw_model` (recomendado) | `nsfw_model_with_logit_adjustment` |
|---|---|---|
| Accuracy, 11 clases | 81,5 % | 83,3 % |
| Imagenes inseguras clasificadas como seguras | 6,4 % | 4,2 % |
| Imagenes seguras clasificadas como inseguras | 3,0 % | 6,3 % |

La model card aclara que "seguro" e "inseguro" se determinan según la clase de mayor puntuación de cada imagen. La versión 1.0 reportaba alrededor del 82,0 % de accuracy, pero sobre un conjunto desbalanceado con más imágenes `neutral`, lo que inflaba la cifra y no es directamente comparable.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K y similares) en la información disponible; estos no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Con 21,3 M de parámetros en precisión completa (float32), los pesos ocupan aproximadamente 85 MB, por lo que la huella de memoria es reducida y compatible con GPU de consumo.
- GPU recomendadas: no se especifican en la documentación. Por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM es suficiente; también funciona en CPU, como demuestra el ejemplo de la model card ("Loaded on cpu").
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: PyTorch/torchvision mediante `model_architecture.py` y `example_usage.py`; ONNX para inferencia con runtimes compatibles; la librería base declarada es fastai. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador CNN.
- Latencia y throughput estimados: no disponibles. La resolución de entrada de 384×384 es mayor que la de modelos comparables (250-299 px), lo que implica mayor coste de cómputo por imagen.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos NSFW concretos. La model card menciona de forma genérica que "la mayoría de los detectores NSFW gratuitos se centran solo en contenido sexual" y que los modelos comparables suelen usar entradas de 250-299 píxeles frente a los 384×384 de este. A modo de comparación interna:

| Modelo | Parametros | Entrada | Accuracy (11k val) | Licencia | Formatos |
|---|---|---|---|---|---|
| `reddesert/nsfw_detection` (v1.1, recomendado) | 21,3 M | 384×384 | 81,5 % | openmdw-1.0 | safetensors, ONNX, PyTorch |
| `reddesert/nsfw_detection` (v1.1, logit adjustment) | 21,3 M | 384×384 | 83,3 % | openmdw-1.0 | safetensors, ONNX, PyTorch |
| Otros detectores NSFW gratuitos | no disponible | 250-299 px (segun model card) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido sensible: el modelo está marcado con `not-for-all-audiences`; su propósito es detectar material explícito, violento o desagradable, lo que exige controles adecuados en el entorno de despliegue.
- Riesgo de falsos positivos y negativos: con la variante recomendada, el 6,4 % de imágenes inseguras se clasifican como seguras y el 3,0 % de imágenes seguras como inseguras. La variante con logit adjustment sube los falsos positivos al 6,3 %; la model card indica que se mostró "overtuned" en las imágenes de ejemplo.
- Desbalance de clases en el entrenamiento: `gore` representaba aproximadamente el 0,2 % del dataset en la versión 1.0 (aunque se complementó en la 1.1), lo que puede afectar al rendimiento en clases poco representadas.
- Clases no nombradas: `unnamed_a` y `unnamed_b` agrupan contenido no especificado; la model card sugiere que pueden incluir material que algunos usuarios no consideren objetable, y recomienda ignorar sus probabilidades y renormar el resto si es el caso.
- Cambio de preprocesado entre versiones: la versión 1.1 requiere entrada de 384×384 en lugar de 320×320. La model card advierte de que usar el tamaño incorrecto con los pesos safetensors no produce error, solo predicciones peores.
- Dependencia de código auxiliar: los pesos safetensors requieren el módulo `model_architecture.py` del repositorio para cargarse correctamente; no se cargan con un simple `from_pretrained` de transformers.
- Licencia: openmdw-1.0; no se detallan en la información disponible las restricciones específicas para uso comercial, por lo que conviene revisar el texto completo de la licencia antes de un despliegue en producción.
- Idiomas: la etiqueta de idioma es `en`, aunque al ser un clasificador de imágenes la relevancia de esta etiqueta es limitada; no hay información sobre sesgos por origen demográfico o cultural de las imágenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reddesert/nsfw_detection
- Modelo base: https://huggingface.co/microsoft/resnet-34
- Licencia OpenMDW: https://openmdw.ai/
- Instalación de PyTorch (referenciada en la model card): https://pytorch.org/get-started/locally/
