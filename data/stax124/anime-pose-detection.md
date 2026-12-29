# Stax124/anime-pose-detection

## Resumen

Anime pose detection es un detector de pose corporal especializado en imagenes de anime e ilustracion, publicado por el usuario Stax124 en Hugging Face. Se trata de un RTMPose-x (variante body7, 384x288, 17 keypoints) afinado sobre imagenes de anime etiquetadas a mano, y se distribuye junto con el detector de personas de anime de deepghs (person_detect_v1.3_s.onnx) para formar un pipeline completo de deteccion de personajes y keypoints.

El modelo resuelve un problema concreto: los estimadores de pose entrenados con fotografias pierden el seguimiento de las articulaciones en escorzos, angulos extremos, ropa holgada y anatomia estilizada tipica del anime. La ficha del autor muestra comparativas frente a DWPose (RTMPose-l, el preprocesador habitual de ControlNet) y frente al RTMPose-x original, sobre imagenes no vistas durante el entrenamiento.

Es relevante ahora para flujos de generacion de imagen controlada (ControlNet/OpenPose), animacion 2D y analisis de ilustraciones, donde los modelos genericos fallan. El repositorio ocupa 0,4 GB e incluye pesos ONNX y safetensors, con 97 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMPose-x (estimacion de keypoints con cabecera SimCC), fine-tune de body7 a 384x288 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX y safetensors fp16) |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y safetensors (fp16) |

Entradas y salidas del keypoint model: entrada `input` de forma `[batch, 3, 384, 288]` (recorte RGB de persona normalizado con media ImageNet 123.675, 116.28, 103.53 y desviacion 58.395, 57.12, 57.375); salidas `simcc_x` `[batch, 17, 576]` y `simcc_y` `[batch, 17, 768]`, logits SimCC a 2 bins por pixel, con el mismo layout que la exportacion ONNX de RTMPose en mmpose.

Detector de personas: entrada `[1, 3, 640, 640]` RGB en rango 0-1, letterbox con gris (114); salida `[1, 5, 8400]` con cajas (centro y tamano) y puntuacion de persona; umbral recomendado 0,324.

## Arquitectura y entrenamiento

El modelo de keypoints parte de RTMPose-x (body7, 17 keypoints, resolucion 384x288) desarrollado por Tao Jiang, Peng Lu, Li Zhang, Ningsheng Ma, Rui Han, Chengqi Lyu, Yining Li y Kai Chen, y publicado por OpenMMLab en mmpose bajo Apache-2.0. RTMPose utiliza una cabecera SimCC que predice coordenadas como clasificacion por bins (2 bins por pixel), de ahi las dimensiones 576 y 768 de las salidas. El detector de personas es el anime person detector de deepghs, incluido sin modificaciones.

El conjunto de entrenamiento del fine-tune consta de 1.278 imagenes generadas con Nova Anime AM v6.0 de Crody, etiquetadas manualmente. Solo se anota una articulacion cuando es al menos parcialmente visible. El dataset no se ha publicado. No se ha informado de parametros totales, numero de tokens (no aplica) ni de fases de RLHF o DPO, que no corresponden a este tipo de modelo.

## Capacidades

- Deteccion de personajes de anime en una imagen y colocacion de 17 keypoints corporales COCO por personaje.
- Keypoints en orden COCO: nariz, ojos izquierdo y derecho, orejas, hombros, codos, munecas, caderas, rodillas y tobillos.
- Robusta ante escorzos, angulos extremos, ropa holgada y anatomia estilizada, segun la comparativa cualitativa del autor.
- Uso solo de cuerpo: no detecta manos, cara ni pies.
- Salida con puntuacion por articulacion (el menor de los dos picos SimCC); el umbral de 0,3 se propone en el codigo de ejemplo para considerar una articulacion visible.
- Integracion en lunaflare, que ofrece el archivo safetensors como detector de pose recomendado.
- Inferencia en navegador disponible a traves del Space del autor.
- No tiene capacidades de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Generacion de imagen controlada con ControlNet/OpenPose: el modelo produce el esqueleto de 17 keypoints que alimenta el preprocesador de ControlNet para personajes de anime, sustituyendo a DWPose cuando la entrada es ilustracion.
- Animacion 2D y rigging: extraer keypoints por personaje sobre una ilustracion para inicializar huesos o guias de movimiento en herramientas de animacion.
- Analisis de ilustraciones en pipelines de curaduria: filtrar o clasificar imagenes por pose detectada (por ejemplo, poses de accion o de cuerpo completo) en lotes de cientos de imagenes.
- Revision de calidad de datasets generados: comprobar si una imagen generada contiene una persona con pose valida y articulaciones visibles antes de entrar en un dataset de entrenamiento.
- Composicion de escenas multi-personaje: el detector de personas separa cada character y el modelo asigna keypoints individuales, util en escenas con varios personajes superpuestos.
- Interaccion en tiempo real en navegador: el Space del autor y el export ONNX permiten pruebas sin GPU dedicada y despliegue ligero en entornos web.
- Preprocesado en herramientas de edicion de imagen: proporcionar guias de pose al usuario para corregir manualmente la postura antes de regenerar con difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye ocho comparativas visuales frente a DWPose (RTMPose-l) y al RTMPose-x original sobre imagenes no vistas durante el entrenamiento, con las mismas cajas de persona, pero sin metricas numericas (PCK, AP u otras).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con ONNX de 0,4 GB de repositorio, la inferencia es ligera; ambos modelos (detector de personas y keypoint model) caben en memoria de una GPU consumer.
- GPU recomendadas: no indicadas. Por tamano de archivos y entrada 384x288, ejecucion en CPU con onnxruntime es viable para lotes pequenos; una GPU consumer (serie RTX) acelera el procesado por lotes.
- Compatibilidad con GPU consumer: si, segun el tamano de los ONNX incluidos; no se especifica modelo minimo.
- Opciones de despliegue: onnxruntime en Python (ejemplo en la model card), lunaflare mediante el archivo safetensors, y Space en navegador. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Keypoints | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stax124/anime-pose-detection | RTMPose-x (fine-tune anime) | 17 COCO (cuerpo) | 384x288 | Apache-2.0 | ONNX y safetensors en HF, Space web |
| RTMPose-x body7 (OpenMMLab) | RTMPose | 17 COCO (cuerpo) | 384x288 | Apache-2.0 | checkpoint en mmpose (modelo base del fine-tune) |
| DWPose (RTMPose-l) | RTMPose-l | 17 COCO (cuerpo; DWPose completo incluye mas) | no disponible en la informacion | Apache-2.0 (por mmpose) | IDEA-Research/DWPose; preprocesador habitual de ControlNet |
| deepghs anime person detector | Detector de personas de anime | no aplica (cajas de persona) | 640x640 | no disponible en la informacion | Incluido como person_detect_v1.3_s.onnx |

Rendimiento comparativo: solo hay comparativa visual cualitativa del autor frente a DWPose y RTMPose-x; no hay metricas numericas publicadas.

## Limitaciones y advertencias

- Solo cuerpo: no detecta keypoints de manos, cara ni pies.
- Entrenado exclusivamente con 1.278 imagenes generadas con Nova Anime AM v6.0 y etiquetadas a mano; el dataset no se publica y el dominio es limitado.
- No es un modelo de texto: no tiene capacidades de generacion lingueistica, razonamiento ni soporte de herramientas.
- Posible deriva fuera del dominio: imagenes fotograficas, 3D, estilos realistas o personajes muy no humanos pueden degradar la precision.
- Los keypoints solo se anotan cuando son parcialmente visibles, por lo que articulaciones ocultas no reciben puntuacion fiable.
- Licencia Apache-2.0 heredada del RTMPose-x de OpenMMLab; el detector de personas de deepghs no especifica licencia en la informacion disponible, conviene revisarla antes de uso comercial.
- Umbrales recomendados (0,324 para deteccion de persona; 0,3 para visibilidad de articulacion en el ejemplo) son heuristica del autor y pueden requerir ajuste por caso.
- Los archivos nuevos se publican como -v2, -v3 sin reemplazar los existentes; conviene fijar version en produccion.
- El codigo de ejemplo depende de numpy, pillow y onnxruntime; no se ofrecen pesos alternativos ni cuantizaciones especificas.

## Enlaces

- Hugging Face: https://huggingface.co/Stax124/anime-pose-detection
- Space de demo: https://huggingface.co/spaces/Stax124/anime-pose-detection
- RTMPose (mmpose): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- OpenMMLab mmpose: https://github.com/open-mmlab/mmpose
- DWPose: https://github.com/IDEA-Research/DWPose
- Nova Anime AM (dataset base): https://civitai.com/models/2604424/nova-anime-am?modelVersionId=3395337
- Paper de referencia (arxiv): https://arxiv.org/abs/2303.07399
