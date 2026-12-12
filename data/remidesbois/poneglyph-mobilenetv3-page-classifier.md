# Remidesbois/poneglyph-mobilenetv3-page-classifier

## Resumen

Poneglyph · MobileNetV3-Small es un clasificador de imagenes ligero (6 MB en formato ONNX) desarrollado por el usuario Remidesbois dentro del proyecto Poneglyph, una cadena de herramientas para el procesamiento automatico de manga. Su funcion es etiquetar cada pagina de un volumen de One Piece en una de cuatro categorias (portada, pagina de historia, anexo o sumario) para que las paginas no narrativas puedan filtrarse antes de las etapas de deteccion de paneles y OCR.

El modelo resuelve un problema concreto de los pipelines de digitalizacion de manga: no todas las paginas de un tomo contienen narracion, y enviar portadas, galerias de fan art o secciones SBS a un motor de OCR introduce ruido y errores en cascada. Con una arquitectura MobileNetV3-Small y una entrada de 224x224 pixeles, el clasificador es lo bastante pequeno para ejecutarse en el navegador mediante onnxruntime-web y en backend con onnxruntime.

La relevancia actual del modelo es acotada y muy especifica: no es un modelo de proposito general, sino un componente de un sistema mayor (Poneglyph) junto a modelos de deteccion de bocadillos, OCR y recuperacion de paginas. Su valor esta en el bajo coste computacional y en las metricas reportadas sobre un volumen completamente reservado (99,49 % de accuracy en el tomo 7 de One Piece), aunque con un conjunto de evaluacion muy pequeno y sesgado hacia la clase mayoritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible (se distribuye FP32 estatico) |
| Idiomas soportados | no disponible (clasificacion visual, sin procesamiento de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32 estatico) y checkpoint PyTorch (`final.pt`) |
| Entrada | Tensor `[1, 3, 224, 224]`, nombre `input` |
| Salida | Tensor `[1, 4]` de logits, nombre `logits` |
| Orden de clases | `['cover', 'story_page', 'annexe', 'summary']` |
| Preprocesado | Resize del lado corto a 256, center crop 224x224, normalizacion ImageNet (media `[0.485, 0.456, 0.406]`, desviacion `[0.229, 0.224, 0.225]`) |
| Tamano del repositorio | 0,0 GB (modelo ONNX de 6 MB) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3-Small, una red convolucional disenada para inferencia de bajo coste en dispositivos con recursos limitados. La entrada se procesa como imagen RGB de 224x224 pixeles y la salida es un vector de cuatro logits, uno por clase. El preprocesado es el estandar de ImageNet, aunque la model card no confirma si el backbone se inicializo con pesos preentrenados de ImageNet; solo constata que se usa esa normalizacion.

El entrenamiento se realizo sobre los tomos 1 a 6 de One Piece (1.219 paginas), reservando el tomo 7 (196 paginas) como conjunto de seleccion y evaluacion. La configuracion reportada incluye 8 epocas (3 de warm-up), batch size 64, learning rate 3e-4, weight decay 1e-4 y semilla 42. La model card indica explicitamente que no estan documentados el optimizador, las aumentaciones de datos, la ponderacion de perdida para compensar el fuerte desbalanceo de clases ni si el backbone partio de pesos preentrenados. El desbalanceo es notable: el 83 % de las paginas son de historia, mientras que las clases `cover` y `summary` cuentan con 62 y 7 ejemplos en total. Los pesos publicados se reentrenaron sobre todos los datos etiquetados excluyendo el tomo 7 durante las mismas 8 epocas, y no se almacena una puntuacion separada del tomo 7 para esos pesos reentrenados.

## Capacidades

- Clasificacion de paginas de manga en cuatro categorias: `cover` (portadas de volumen, portadas interiores, portadas de capitulo), `story_page` (paginas narrativas), `annexe` (SBS, galerias de fan art, notas del autor, paginas extra) y `summary` (indice o sumarios del volumen).
- Inferencia en navegador mediante `onnxruntime-web` y en backend mediante `onnxruntime`, gracias al formato ONNX estatico de 6 MB.
- Integracion como etapa de filtrado previa a pipelines de deteccion de paneles y OCR.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural: es exclusivamente un clasificador de imagenes.
- No tiene capacidades multilingues en el sentido textual; su unica entrada es una imagen.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni ninguna capacidad multimodal mas alla de la clasificacion visual.

## Casos de uso

- Filtrado previo en pipelines de OCR de manga: el clasificador descarta portadas, indices y secciones SBS antes de enviar las paginas al motor de OCR, reduciendo el ruido y el coste de procesamiento en las etapas posteriores.
- Digitalizacion y archivado de tomos: al etiquetar cada pagina, permite generar indices automaticos de un volumen y separar contenido narrativo de material complementario.
- Preprocesamiento para deteccion de paneles y orden de lectura: al aislar las paginas de historia, el detector de bocadillos y paneles de Poneglyph solo procesa las paginas relevantes, lo que simplifica la logica del pipeline.
- Ejecucion en el navegador para herramientas de lectura: con `onnxruntime-web` y un modelo de 6 MB, una aplicacion web puede clasificar paginas localmente sin enviar imagenes a un servidor, lo que resulta util para visores de manga con privacidad por diseno.
- Control de calidad de escaneos: detectar paginas que no encajan en ninguna categoria esperada (por ejemplo, una portada clasificada como pagina de historia) puede senalar errores de escaneo o desorden en el archivo CBZ.
- Clasificacion por lotes en entornos con CPU: al ser una MobileNetV3-Small, el modelo puede procesar volumenes completos en CPU sin GPU dedicada, lo que abarata el procesamiento de bibliotecas grandes.
- Prototipado de sistemas de analisis de manga: sirve como componente de referencia para experimentar con cadenas de vision y OCR en colecciones de One Piece antes de escalar a otros titulos.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los reportados por el autor sobre el tomo 7 de One Piece (196 paginas), completamente reservado durante el entrenamiento. Corresponden a la ejecucion de seleccion (mejor epoca 8); los pesos publicados se reentrenaron despues y no tienen una puntuacion separada almacenada.

| Metrica | Valor |
|---|---|
| Accuracy global | 99,49 % (195/196) |
| Macro F1 | 0,9845 |
| Validation loss | 0,0476 |

Metricas por clase:

| Clase | Soporte | Precision | Recall | F1 |
|---|---|---|---|---|
| `annexe` | 22 | 100,0 % | 100,0 % | 1,000 |
| `summary` | 1 | 100,0 % | 100,0 % | 1,000 |
| `story_page` | 164 | 99,39 % | 100,0 % | 0,997 |
| `cover` | 9 | 100,0 % | 88,89 % | 0,941 |

El unico error del conjunto de evaluacion es una pagina `cover` predicha como `story_page`. El autor no reporta ninguna linea base externa ni no aprendida; como referencia, un predictor de clase mayoritaria obtendria un 83,7 % (164/196) en el tomo 7. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; el modelo ONNX ocupa 6 MB en FP32 y cabe en cualquier GPU consumer o incluso en memoria de CPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU (`CPUExecutionProvider`) y en cualquier GPU compatible con onnxruntime; una RTX 4090 o A100 estarian sobredimensionadas para esta tarea.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna.
- Opciones de despliegue: `onnxruntime` en Python/C++/C#, `onnxruntime-web` en navegador, y conversion a otros runtimes (TensorRT, OpenVINO) si fuera necesario; el checkpoint `final.pt` permite exportar a otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la resolucion de entrada, se espera una latencia de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de clasificacion de paginas de manga. Como referencia de categoria, se puede comparar con clasificadores de imagenes genericos basados en MobileNetV3-Small, pero no hay datos de rendimiento de este modelo frente a ellos en la tarea concreta.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph MobileNetV3-Small page classifier | no disponible | 224x224 RGB | 99,49 % accuracy en tomo 7 de One Piece | MIT | Hugging Face |
| Clasificador MobileNetV3-Small generico (ImageNet) | no disponible | 224x224 RGB | no comparable (otra tarea) | variable | Amplia |
| Otros modelos Poneglyph (readernet, trocr, retrieval) | no disponible | variable | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno (196 paginas de un unico volumen) y esta fuertemente desbalanceado; las clases `summary` (1 ejemplo) y `cover` (9 ejemplos) tienen soporte insuficiente para extraer conclusiones robustas.
- El modelo esta entrenado exclusivamente con tomos 1 a 6 de One Piece; no hay evidencia de generalizacion a otros titulos, estilos de dibujo o idiomas.
- El recorte central de 224x224 sobre paginas verticales cubre solo la parte central de la pagina; la precision reportada aplica exactamente a ese preprocesado y puede degradarse con otros recortes o relaciones de aspecto.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea: el unico error observado fue una portada clasificada como pagina de historia, un tipo de fallo que puede colarse en el pipeline de OCR.
- No se documentan el optimizador, las aumentaciones ni la ponderacion de perdida, lo que dificulta la reproducibilidad del entrenamiento.
- Los pesos publicados se reentrenaron sobre todos los datos etiquetados excluyendo el tomo 7 y no tienen una puntuacion de evaluacion separada; las metricas reportadas corresponden a la ejecucion de seleccion, no a los pesos finales.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias y depende de datos derivados de tomos de manga cuyos derechos pertenecen a sus titulares; el uso comercial del modelo no exime de las obligaciones sobre el contenido original.
- No hay informacion sobre sesgos especificos ni sobre el comportamiento con paginas danadas, escaneos de baja calidad o formatos distintos de CBZ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-mobilenetv3-page-classifier
- Modelo ONNX: https://huggingface.co/Remidesbois/poneglyph-mobilenetv3-page-classifier/blob/main/page_type_classifier.onnx
- Checkpoint PyTorch: https://huggingface.co/Remidesbois/poneglyph-mobilenetv3-page-classifier/blob/main/final.pt
- Metadatos de preprocesado y clases: https://huggingface.co/Remidesbois/poneglyph-mobilenetv3-page-classifier/blob/main/page_type_classifier.metadata.json
- Metricas de entrenamiento y evaluacion: https://huggingface.co/Remidesbois/poneglyph-mobilenetv3-page-classifier/blob/main/metrics.json
- Modelo relacionado poneglyph-readernet: https://huggingface.co/Remidesbois/poneglyph-readernet
- Modelo relacionado poneglyph-trocr-large-fr: https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr
- Modelo relacionado poneglyph-f2llm-v2-160m-retrieval: https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval
