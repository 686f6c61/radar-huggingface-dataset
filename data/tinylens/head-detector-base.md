# tinylens/head-detector-base

## Resumen

tinylens/head-detector-base es un modelo de deteccion de objetos especializado en localizar cabezas humanas en imagenes, independientemente de la orientacion de la persona: rostros frontales, perfiles y nucas. Lo desarrolla el usuario tinylens y se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. Su proposito principal es servir como componente de anonimizacion y privacidad: detecta donde hay cabezas para poder difuminarlas antes de publicar o procesar una imagen, sin realizar reconocimiento facial ni identificar a nadie.

Tecnicamente es un fine-tuning del detector D-FINE small (ustc-community/dfine-small-coco), una arquitectura de deteccion end-to-end basada en transformers con decodificacion DETR-like. Cuenta con 10.248.621 parametros y se ofrece en tres formatos: safetensors para transformers (DFineForObjectDetection), ONNX fp32 de 45 MB y ONNX int8 cuantizado dinamicamente de 30 MB. La entrada es una imagen RGB redimensionada a 640x640 sin preservar la relacion de aspecto, y la salida son 300 propuestas con puntuaciones sigmoideas y cajas normalizadas.

El modelo resulta relevante porque combina un rendimiento competitivo (AP de 46,69 en Open Images V7) con un tamano reducido y una licencia permisiva, algo poco habitual en detectores de cabezas, donde abundan modelos con AGPL-3.0 o licencias no comerciales. Ademas incluye un hermano menor de 3,7M de parametros y una demo en el navegador que permite difuminar cabezas localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE small (detector transformer end-to-end, DETR-like) |
| Parametros totales | 10.248.621 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 ONNX (45 MB), int8 ONNX con cuantizacion dinamica (30 MB), safetensors fp32 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de `ustc-community/dfine-small-coco`, un detector D-FINE preentrenado en COCO. D-FINE es una familia de detectores que refina la prediccion de cajas mediante distribuciones de probabilidad continuas (Fine Distribution Refinement) y emplea un decodificador transformer con consultas aprendidas, siguiendo la estela de DETR y RT-DETR pero con mejoras en la calidad de localizacion y en la eficiencia. El fine-tuning se realizo a 640x640 durante 12.000 pasos con lotes de 16, optimizador AdamW con learning rate 0,0002, warmup de 1.000 pasos, recortes aleatorios del 70-100% por lado en la mitad de las imagenes y volteos horizontales. Se conservo el checkpoint con mejor AP de validacion.

Los datos de entrenamiento son las primeras 29.999 imagenes (por ID) de las 52.964 imagenes de entrenamiento de Open Images V7 en las que la presencia o ausencia de cabezas humanas esta verificada por anotadores y ninguna contiene cajas de tipo group-of. Las anotaciones son CC BY 4.0 sobre imagenes CC BY 2.0. El modelo int8 se genero mediante cuantizacion dinamica que solo afecta a las multiplicaciones de matrices, con activaciones cuantizadas en tiempo de ejecucion. Todo el entrenamiento se ejecuto en una unica RTX 5070 Ti.

## Capacidades

- Deteccion de cabezas humanas desde cualquier angulo: rostros frontales, perfiles y parte trasera de la cabeza.
- Deteccion de objetos en imagenes RGB con entrada fija de 640x640 (sin preservar aspecto).
- Salida de hasta 300 detecciones con puntuacion sigmoidea y cajas en formato centro-x, centro-y, ancho, alto normalizados.
- Inferencia via ONNX Runtime (fp32 o int8) o via transformers con `DFineForObjectDetection`, sin codigo remoto.
- Capacidad de servir como base para pipelines de anonimizacion (difuminado o pixelado de cabezas).
- No realiza reconocimiento facial ni identificacion de personas: solo localiza la region de la cabeza.
- Capacidades multilingues: no aplica (modelo puramente visual).

## Casos de uso

- Anonimizacion de imagenes antes de publicarlas: el modelo detecta todas las cabezas y un paso posterior aplica desenfoque o pixelado, cumpliendo requisitos de privacidad en medios, redes sociales o datasets publicos.
- Cumplimiento de RGPD en pipelines de datos: integrado como etapa previa al almacenamiento de imagenes captadas en espacios publicos, permite eliminar identificadores biometricos sin necesidad de reconocimiento facial.
- Procesamiento de datasets de investigacion: para publicar corpus de imagenes (por ejemplo, de vision artificial) con las personas anonimizadas de forma automatica y verificable.
- Moderacion de contenido en plataformas: deteccion de cabezas para localizar personas en imagenes enviadas por usuarios y aplicar politicas de difuminado o revision.
- Sistemas de videovigilancia con privacidad por diseno: el modelo puede ejecutarse en tiempo real sobre fotogramas para difuminar cabezas antes de que las imagenes salgan del dispositivo, con la version int8 (30 MB) apta para hardware modesto.
- Herramientas de edicion fotografica: deteccion automatica de cabezas para recorte inteligente, enfoque selectivo o aplicacion de filtros localizados.
- Analisis de aforo y densidad: conteo aproximado de personas en una escena a partir de las cabezas detectadas, util en estudios de ocupacion o analitica de espacios.
- Preprocesado para tareas posteriores de vision: las cajas de cabeza sirven como regiones de interes para modelos de analisis de pose, emociones o seguimiento, sin exponer la identidad.

## Benchmarks y rendimiento

Evaluacion sobre 7.997 imagenes del split de test de Open Images V7 (7.972 cajas de cabeza), con AP estilo COCO (IoU 0.50:0.95). Los modelos comparados no se entrenaron en Open Images, por lo que la comparacion favorece al modelo evaluado (home advantage reconocido por el autor).

| Modelo | Parametros | Licencia | AP | AP50 | AP small | ms/imagen en CPU |
|---|---|---|---|---|---|---|
| tinylens/head-detector-small fp32 | 3,7M | Apache-2.0 | 44,41 | 72,20 | 14,58 | 22 |
| tinylens/head-detector-small int8 | 3,7M | Apache-2.0 | 44,46 | 72,20 | 14,73 | 24 |
| **tinylens/head-detector-base fp32** | 10,2M | Apache-2.0 | 46,69 | 74,27 | 16,46 | 54 |
| **tinylens/head-detector-base int8** | 10,2M | Apache-2.0 | 46,68 | 74,29 | 16,44 | 50 |
| wesjos YOLO26n CrowdHuman | 2,5M | AGPL-3.0 + CC-BY-NC-4.0 | 36,37 | 64,80 | 16,69 | 18 |
| wesjos YOLO11n | 2,6M | AGPL-3.0 | 13,49 | 24,56 | 4,43 | 13 |
| wesjos YOLO11s | 9,4M | AGPL-3.0 | 14,29 | 26,48 | 6,09 | 26 |
| wesjos YOLO11m | 20,1M | AGPL-3.0 | 13,88 | 25,25 | 6,14 | 72 |
| wesjos YOLOv8n | 3,0M | AGPL-3.0 | 14,65 | 25,78 | 5,02 | 14 |
| wesjos YOLOv8s | 11,1M | AGPL-3.0 | 15,28 | 27,91 | 5,95 | 28 |
| wesjos YOLOv8m | 25,9M | AGPL-3.0 | 15,16 | 26,92 | 4,67 | 65 |

El unico apartado donde el modelo int8 queda por detras de un comparado es AP small (16,44 frente a 16,69 del YOLO26n de CrowdHuman). Los criterios de aceptacion se fijaron antes del entrenamiento: alcanzar el mejor AP de todos los comparados (36,37) y que la version int8 quedara a menos de 1 punto del fp32. Ambas condiciones se cumplieron en la primera y unica ejecucion de test.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 ONNX (modelo de 45 MB) y aun menor en int8 (30 MB); el cuello de botella es la memoria de activaciones, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y tambien en GPUs integradas o de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante), e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado para fp32 e int8), transformers con `DFineForObjectDetection`, exportacion a otros runtimes ONNX compatibles; no se menciona soporte directo en vLLM, llama.cpp u Ollama (no aplican a vision).
- Latencia y throughput estimados: 50-54 ms por imagen en CPU con ONNX Runtime segun la tabla del autor; en GPU la latencia seria de pocos milisegundos (no se publican cifras concretas de GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP (Open Images V7) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/head-detector-base | 10,2M | 640x640 | 46,69 | Apache-2.0 | Hugging Face, ONNX + safetensors |
| tinylens/head-detector-small | 3,7M | 640x640 | 44,41 | Apache-2.0 | Hugging Face, ONNX + safetensors |
| wesjos YOLO26n CrowdHuman | 2,5M | 640x640 | 36,37 | AGPL-3.0 + CC-BY-NC-4.0 | Hugging Face, PyTorch (.pt) |
| wesjos YOLO11s | 9,4M | 640x640 | 14,29 | AGPL-3.0 | Hugging Face, PyTorch (.pt) |

La ventaja principal del modelo frente a los YOLO de wesjos es la licencia Apache-2.0 (los YOLO usan AGPL-3.0, y el de CrowdHuman ademas CC-BY-NC-4.0, lo que prohibe uso comercial) y un AP notablemente superior en el test de Open Images. Como contrapartida, los modelos de wesjos estan entrenados en estilos de imagen distintos (vigilancia aerea o CrowdHuman) y probablemente rindan mejor en esos dominios especificos, como advierte el propio autor.

## Limitaciones y advertencias

- El test de evaluacion es de Open Images V7, el mismo dataset de entrenamiento, por lo que las cifras tienen ventaja de dominio; el rendimiento en otros dominios puede ser inferior.
- El conjunto de test excluye cajas group-of, de modo que el comportamiento en multitudes densas no esta evaluado y probablemente sea peor.
- El modelo detecta cabezas, no personas completas ni identidades; no debe usarse para reconocimiento facial.
- Riesgo de falsos positivos en objetos con forma de cabeza (maniquies, retratos, esculturas) y de falsos negativos en cabezas muy pequenas (AP small de solo 16,44).
- La entrada se redimensiona a 640x640 sin preservar la relacion de aspecto, lo que puede distorsionar imagenes muy panoramicas o muy verticales.
- No se documentan sesgos demograficos, pero al entrenarse en Open Images (Flickr, CC BY 2.0) puede heredar sesgos de composicion del dataset (mayor presencia de ciertos grupos, iluminaciones y angulos).
- La model card original esta truncada en la seccion de limitaciones; no se dispone del texto completo.
- Licencia Apache-2.0 permite uso comercial, pero las imagenes de entrenamiento son CC BY 2.0 y las anotaciones CC BY 4.0; conviene revisar obligaciones de atribucion si se redistribuye el modelo junto con datos.
- No dispone de datos publicados sobre latencia en GPU ni sobre throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/head-detector-base
- Modelo hermano (small): https://huggingface.co/tinylens/head-detector-small
- Demo en el navegador: https://huggingface.co/spaces/tinylens/head-detector
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Codigo de datos, entrenamiento, evaluacion y exportacion: https://github.com/DenDen047/agent-earning/tree/main/head_detect
- Modelo comparado YOLO26n CrowdHuman: https://huggingface.co/wesjos/YOLO26n-Crowdhuman-Head-Detection
- Modelos comparados YOLO de wesjos: https://huggingface.co/wesjos/YOLO-head-detection
