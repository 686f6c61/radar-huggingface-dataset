# pictograph/pg-persons-m

## Resumen

PG-Persons-M es un modelo de segmentacion de instancias basado en la arquitectura RF-DETR Seg Medium, desarrollado por Pictograph y publicado en Hugging Face bajo licencia MIT. Su tarea es detectar y segmentar personas en imagenes, devolviendo mascaras poligonales con cajas delimitadoras y puntuaciones de confianza para cada instancia. El modelo se distribuye en formato ONNX con un archivo de configuracion asociado y un tamano de repositorio de 0,1 GB.

El modelo es un fine-tuning de Roboflow/rf-detr-seg-medium sobre un conjunto de 8.659 imagenes, con una unica clase ("person"). Acepta entradas de 432x432 en precision FP32 y reporta un mAP de 36,4 % y un mAP@50 de 66,9 % sobre su conjunto de evaluacion. Su relevancia practica radica en que ofrece una solucion ligera y desplegable en local o via API para tareas de segmentacion de personas en tiempo real, con soporte directo mediante el SDK de Pictograph y ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg Medium (detector transformer con cabeza de segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (pesos ONNX en FP32); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`pg-persons-m.onnx`) + `config.json` |

## Arquitectura y entrenamiento

PG-Persons-M se construye sobre RF-DETR Seg Medium, un detector transformer (DETR) orientado a tiempo real que incorpora una cabeza de segmentacion de instancias. El modelo espera imagenes de 432x432 en formato NCHW float32 y opera en precision FP32. La salida son instancias segmentadas con poligonos, cajas delimitadoras y confianza.

El fine-tuning se realizo durante 10 epocas sobre un dataset de 8.659 imagenes, con batch size de 4 y learning rate de 0,0002. El modelo tiene una unica clase de salida: indice 0 = "person". La version publicada es la 1.0.0. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de aumento de datos especificas.

## Capacidades

- Segmentacion de instancias de personas en imagenes: devuelve mascaras poligonales (anillo exterior con coordenadas x,y), cajas delimitadoras y puntuacion de confianza por instancia.
- Deteccion de multiples instancias de persona en una misma imagen (clase unica "person").
- Inferencia en local via ONNX Runtime o mediante el SDK de Pictograph, que aplica el preprocesado y postprocesado exactos del modelo.
- Despliegue como endpoint alojado o en navegador a traves de la plataforma Pictograph.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision dedicado).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio o texto generativo.

## Casos de uso

- **Conteo y localizacion de personas en imagenes**: el modelo devuelve una instancia por persona con su mascara poligonal y caja delimitadora, lo que permite contar personas y obtener su posicion exacta en la escena. Es adecuado por su salida estructurada (poligonos + bounding boxes) y su bajo coste de inferencia en ONNX.
- **Analitica de aforo en comercios o espacios publicos**: integrado en un pipeline de vision por computador, puede procesar fotogramas o imagenes fijas para estimar ocupacion. Su input de 432x432 y ejecucion en CPU via ONNX Runtime lo hacen viable en dispositivos sin GPU dedicada.
- **Moderacion y privacidad de contenido**: permite detectar y enmascarar personas en imagenes antes de publicarlas o almacenarlas, usando las mascaras poligonales para aplicar desenfoque o recorte selectivo sobre cada instancia detectada.
- **Preprocesado para pipelines de reidentificacion o seguimiento**: las cajas delimitadoras y mascaras por persona sirven como entrada a modulos posteriores de tracking o analisis de pose, reduciendo el coste de deteccion en cada etapa.
- **Prototipado rapido con SDK de Pictograph**: el SDK aplica preprocesado y postprocesado exactos, lo que permite obtener resultados en pocas lineas de codigo para validar ideas o demos en navegador o via API alojada.
- **Despliegue en entornos con recursos limitados**: al distribuirse como ONNX en FP32 con un repo de 0,1 GB, puede ejecutarse en CPU con ONNX Runtime o en GPUs consumer, lo que facilita su integracion en aplicaciones de borde o servidores modestos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluacion (no verificados):

| Metrica | Valor |
|---|---|
| mAP | 0,3641 (36,4 %) |
| mAP@50 | 0,6689 (66,9 %) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (por ejemplo, mAP@75, precision/recall o latencia).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; el repo ocupa 0,1 GB en FP32, por lo que la huella de memoria es reducida (del orden de cientos de MB incluyendo activaciones a 432x432). Debe considerarse una estimacion orientativa, no un dato del autor.
- **GPU recomendadas**: no se especifican. Por el tamano y la resolucion de entrada, es ejecutable en GPUs consumer (por ejemplo, RTX 3060/4060 o superiores) y en GPUs de centro de datos (A100, H100) sin requerimientos especiales.
- **Cabe en GPU consumer**: si, previsiblemente en cualquier GPU consumer con al menos unos pocos GB de VRAM; no se documenta el minimo exacto.
- **Opciones de despliegue**: ONNX Runtime (CPU o GPU), SDK de Pictograph (`pip install "pictograph[inference]"`), API alojada de Pictograph y despliegue como endpoint siempre activo en la plataforma.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es Roboflow/rf-detr-seg-medium, del que PG-Persons-M es un fine-tuning; no se han facilitado metricas de ese modelo base ni de alternativas como Mask R-CNN o YOLO-seg para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-Persons-M | no disponible | no aplica | mAP 36,4 % / mAP@50 66,9 % | MIT | Hugging Face (ONNX) |
| Roboflow/rf-detr-seg-medium (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Alternativas de segmentacion de personas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Clase unica**: el modelo solo detecta la clase "person"; no reconoce otras categorias de objetos.
- **Riesgo de alucinacion y falsos positivos**: como todo detector, puede producir detecciones espurias o mascaras imprecisas en escenas con oclusiones, personas parcialmente visibles o condiciones de iluminacion adversas; el mAP de 36,4 % indica margen de mejora en precision global.
- **Resolucion fija**: la entrada esta fijada a 432x432, lo que limita la precision en objetos pequenos o escenas de alta resolucion sin reescalado.
- **Metricas no verificadas**: los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.
- **Licencia MIT**: permite uso comercial y modificacion con atribucion; no obstante, el modelo base Roboflow/rf-detr-seg-medium tiene su propia licencia que debe revisarse antes de uso comercial en produccion.
- **Sesgos**: no se documentan analisis de sesgo; el rendimiento puede variar segun la demografia, el tipo de escena y la distribucion del dataset de entrenamiento (8.659 imagenes).
- **Dependencia de postprocesado**: la decodificacion de salidas es especifica de la arquitectura; usar el SDK de Pictograph o replicar el postprocesado correctamente es imprescindible para obtener resultados validos.
- **Sin soporte multilingue ni de texto**: no aplica a tareas de lenguaje; es exclusivamente un modelo de vision.

## Enlaces

- Hugging Face: https://huggingface.co/pictograph/pg-persons-m
- Pagina del modelo en Pictograph: https://pictograph.io/models/pictograph-research/pg-persons-m
- Organizacion Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentacion del SDK: https://pictograph.io/docs
- Guia de inferencia local: https://pictograph.io/docs/local-inference
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-medium
- Licencia MIT: https://opensource.org/license/mit
