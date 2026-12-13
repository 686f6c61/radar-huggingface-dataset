# pobojar/dlp-ga10-mosquito-detection

## Resumen

El modelo `pobojar/dlp-ga10-mosquito-detection` es un sistema de detección y clasificación de mosquitos desarrollado por el usuario pobojar en el contexto de una competición (DLP 26T3, semana 10). No se trata de un único modelo de lenguaje, sino de un pipeline de visión por computador en dos etapas: un detector de objetos YOLO11m que localiza el mosquito en la imagen y un conjunto de cuatro clasificadores de imagen basados en timm (EVA02-L y ConvNeXt-L, cada uno entrenado dos veces) que determinan la especie entre seis categorías: *aegypti*, *albopictus*, *anopheles*, *culex*, *culiseta* y *japonicus/koreicus*.

El sistema está diseñado para una imagen con un solo mosquito. El detector devuelve la caja de mayor confianza y los clasificadores operan sobre un recorte ampliado de la foto original centrado en esa caja. La decisión final combina las probabilidades de los cuatro clasificadores, aplica TTA de 8 vistas (rotaciones de 90 grados y volteo horizontal) y una corrección de prior de clase para compensar el fuerte desbalanceo del dataset (por ejemplo, 3334 imágenes de *albopictus* frente a 35 de *aegypti*).

Es relevante ahora porque demuestra cómo combinar modelos preentrenados en iNaturalist21 (EVA02-L y ConvNeXt-L) con un detector YOLO11 en un pipeline de ensemble para una tarea de clasificación fina de especies, alcanzando 0,92 mAP en la clasificación pública de la competición. El repositorio ocupa 2,0 GB e incluye pesos en safetensors (fp16) para los clasificadores y pesos `.pt` para el detector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLO11m (Ultralytics) + ensemble de 4 clasificadores timm (EVA02-L y ConvNeXt-L) |
| Parametros totales | no disponible (no se indica el recuento agregado; el repo pesa 2,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Pesos de clasificadores en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (detector derivado de YOLO11); clasificadores sujetos a las licencias de los checkpoints timm base |
| Formato de pesos | safetensors (clasificadores, fp16) y `.pt` (detector YOLO11m) |

## Arquitectura y entrenamiento

El pipeline consta de dos componentes. El detector es un YOLO11m de Ultralytics afinado sobre las seis clases de mosquito, con entrada de 640 px y 50 épocas, entrenado con DDP sobre 2 GPUs T4. Cada clase se sobremuestrea hasta un mínimo de 400 imágenes para mitigar el desbalanceo. En inferencia se usa `imgsz=640`, `conf=0.001` y `augment=True`, y se conserva la caja de mayor confianza independientemente de su clase.

Los clasificadores son cuatro modelos timm: EVA02-L con entrada de 336 px y ConvNeXt-L con entrada de 384 px, cada uno entrenado dos veces (una sobre el 90 % de las imágenes etiquetadas y otra sobre las 7500 imágenes completas). Se entrenan 10 épocas con AdamW, decaimiento de learning rate por capas, label smoothing de 0,1 y fp16, muestreando clases en proporción a la raíz cuadrada de su frecuencia. En inferencia, cada clasificador promedia el softmax sobre 8 vistas (rot90 de 0 a 3 y sus volteos horizontales), se promedian las probabilidades de los cuatro clasificadores y se aplica una corrección de prior de clase mediante `q = softmax(log p − 0.5 · log(prior_counts))` con `prior_counts = [35, 3334, 59, 3312, 460, 300]`. La confianza final es `max q · det_conf^0.5`. El recorte se construye tomando un cuadrado de 2·L centrado en la caja (L = lado largo en píxeles), redimensionado a 576 px, del que se extrae el cuadrado central de 1,3·L (374 px) que se redimensiona al tamaño de entrada del clasificador.

## Capacidades

- Detección de objetos: localización de un mosquito por imagen mediante YOLO11m con caja normalizada `(xc, yc, w, h)` y confianza de detección.
- Clasificación de especies: seis clases (*aegypti*, *albopictus*, *anopheles*, *culex*, *culiseta*, *japonicus/koreicus*) mediante ensemble de cuatro clasificadores.
- Test-time augmentation: 8 vistas por clasificador (rotaciones de 90 grados y volteo horizontal).
- Corrección de prior de clase para compensar el desbalanceo extremo del dataset.
- Manejo de imágenes sin detección: si el detector no encuentra caja, se usa una caja por defecto `(0.5, 0.5, 0.5, 0.5)` con confianza 0.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Vigilancia entomológica automatizada: el pipeline puede procesar trampas de mosquitos fotografías y clasificar la especie para programas de control de vectores, usando la detección YOLO11m y el ensemble de clasificadores para distinguir especies morfológicamente similares.
- Monitorización de especies invasoras: *albopictus* y *japonicus/koreicus* son especies de interés sanitario; el sistema permite alertar sobre su presencia a partir de imágenes de campo con una precisión reportada del 97,6 % en el split de validación.
- Salud pública y epidemiología: la identificación de *aegypti* y *anopheles* (vectores de dengue, zika y malaria) permite priorizar intervenciones en zonas geográficas concretas a partir de capturas fotográficas.
- Investigación académica en clasificación fina: el repositorio incluye el código de entrenamiento (`training/train.py`), la configuración (`training/experiment.toml`) y las métricas de validación, lo que facilita reproducir o adaptar el pipeline a otras especies.
- Integración en aplicaciones móviles de ciencia ciudadana: el detector YOLO11m es ligero y los clasificadores operan sobre recortes pequeños (336/384 px), lo que permite desplegar el pipeline en dispositivos con recursos limitados o en servidores modestos.
- Automatización de conteo y triaje en laboratorio: el sistema puede preclasificar imágenes de trampas o muestras antes de la revisión manual por entomólogos, reduciendo el volumen de imágenes que requieren inspección experta.
- Docencia y formación: el pipeline sirve como ejemplo completo de detección más clasificación con ensemble, TTA y corrección de prior, útil para cursos de visión por computador aplicada.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| mAP en leaderboard público | 0,92 | Puntuación del envío del autor en la competición |
| Precisión de especie (media de los dos clasificadores del split 90 %) | 97,6 % | Split de validación retenido de 760 imágenes |
| Tasa de caja correcta (IoU ≥ 0,5) | 0,953 | Mismo split de validación |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de visión específico y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo pesa 2,0 GB; los clasificadores están en fp16 y el detector YOLO11m es relativamente ligero, por lo que el pipeline completo podría caber en GPUs consumer con 8-12 GB de VRAM, aunque no se confirma en la documentación.
- GPU recomendadas: el entrenamiento se realizó con 2× T4 en DDP; para inferencia se puede usar cualquier GPU con suficiente VRAM para cargar YOLO11m más los cuatro clasificadores (EVA02-L y ConvNeXt-L en fp16).
- Cabe en GPU consumer: probablemente sí en tarjetas con 8 GB o más (RTX 3060/4060/4070, etc.), aunque no está confirmado.
- Opciones de despliegue: inferencia nativa con Ultralytics (`YOLO`) y timm más safetensors, tal como muestra el código de carga de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pobojar/dlp-ga10-mosquito-detection | Detector YOLO11m + ensemble timm | no disponible | no aplica | 0,92 mAP (leaderboard), 97,6 % precisión de especie | AGPL-3.0 | Hugging Face |
| YOLO11m (Ultralytics) | Detector de objetos genérico | no disponible en la información | no aplica | no disponible | AGPL-3.0 | Ultralytics / Hugging Face |
| EVA02-L (timm, iNat21) | Clasificador de imagen | no disponible en la información | no aplica | no disponible | ver model card de timm | Hugging Face (timm) |
| ConvNeXt-L (timm, iNat21) | Clasificador de imagen | no disponible en la información | no aplica | no disponible | ver model card de timm | Hugging Face (timm) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Diseñado para una imagen con un solo mosquito: el pipeline conserva solo la caja de mayor confianza, por lo que no maneja bien imágenes con múltiples individuos.
- Solo seis especies: cualquier mosquito de otra especie se clasificará erróneamente en una de las seis clases.
- Fuerte desbalanceo de clases en el dataset original (de 35 a 3334 imágenes por clase), mitigado con sobremuestreo y corrección de prior, pero con riesgo residual de sesgo hacia las clases mayoritarias.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza cuando la imagen está fuera de distribución (especies no contempladas, imágenes de baja calidad, recortes mal encuadrados).
- Entrenado únicamente con datos de la competición; no se documenta la composición geográfica ni la diversidad de condiciones de captura, lo que puede limitar la generalización.
- Licencia AGPL-3.0 para el detector (derivado de YOLO11): uso comercial sujeto a las obligaciones de copyleft de dicha licencia. Los clasificadores heredan las licencias de los checkpoints timm base, que deben consultarse.
- El modelo no es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- El rendimiento reportado (0,92 mAP) corresponde al leaderboard de la competición y puede no reproducirse en dominios distintos.
- Las métricas de `training/metrics.json` para los clasificadores entrenados sobre todas las imágenes son solo una comprobación de sanidad, ya que esos modelos vieron el split de validación durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/pobojar/dlp-ga10-mosquito-detection
- Modelo base EVA02-L (timm): https://huggingface.co/timm/eva02_large_patch14_clip_336.merged2b_ft_inat21
- Modelo base ConvNeXt-L (timm): https://huggingface.co/timm/convnext_large_mlp.laion2b_ft_augreg_inat21
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
