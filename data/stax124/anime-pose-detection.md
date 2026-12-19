# Stax124/anime-pose-detection

## Resumen
Anime pose detection es un detector de pose corporal (keypoint detection) especializado en personajes de anime e ilustración, desarrollado por el usuario Stax124. Se trata de un fine-tune de RTMPose-x sobre 1.278 imágenes de anime etiquetadas manualmente, pensado para mantener el seguimiento de las articulaciones en escenarios donde los modelos entrenados con fotografías fallan: escorzos, ángulos extremos, ropa holgada y anatomía estilizada. El modelo localiza cada personaje de la imagen y coloca sobre él los 17 keypoints corporales del formato COCO.

El repositorio se distribuye en formato ONNX (dos modelos separados: detector de personas y estimador de keypoints) y en un único archivo safetensors en fp16 que agrupa ambos modelos para su uso desde lunaflare. El pipeline incluye el detector de personas de anime de deepghs (`person_detect_v1.3_s.onnx`) y el modelo de keypoints `anime-pose-rtmpose-x-v1.onnx`, con entradas de 640×640 para detección y 384×288 para keypoints.

Es relevante para pipelines de generación de imágenes (ControlNet, OpenPose) y animación de personajes, donde los preprocesadores estándar como DWPose pierden las articulaciones en anatomía estilizada. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMPose-x (SimCC, basado en transformer/CNN híbrido de MMPose) + detector de personas de deepghs |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye fp16 en safetensors y ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y safetensors (fp16) |

## Arquitectura y entrenamiento
El modelo de keypoints es un fine-tune de RTMPose-x (variante body7, entrada 384×288, 17 keypoints) de OpenMMLab/MMPose. RTMPose emplea una representación SimCC (Simulated Coordinate Classification), que predice la posición de cada keypoint como logits discretizados a 2 bins por píxel en los ejes X e Y, en lugar de mapas de calor. La salida del modelo son `simcc_x` con forma `[batch, 17, 576]` y `simcc_y` con forma `[batch, 17, 768]`.

El entrenamiento se realizó sobre 1.278 imágenes generadas con Nova Anime AM v6.0 (de Crody) y etiquetadas manualmente, colocando cada articulación solo cuando es al menos parcialmente visible. El dataset no está publicado. El detector de personas asociado es `person_detect_v1.3_s.onnx` de deepghs, sin modificar, con entrada 640×640 RGB en rango 0–1 con letterbox gris (114) y salida `[1, 5, 8400]` con cajas y puntuación de persona (umbral recomendado 0.324). No se dispone de información sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO (no aplica a un modelo de visión).

## Capacidades
- Detección de pose corporal con 17 keypoints COCO por personaje (nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos).
- Detección de múltiples personajes en una misma imagen mediante el detector de personas incluido.
- Robustez en anatomía estilizada, escorzos, ángulos extremos y ropa holgada, donde los modelos entrenados con fotos pierden el seguimiento.
- Salida con puntuación de confianza por keypoint (mínimo de los dos picos de SimCC); un joint se considera visible con score >= 0.3.
- No incluye keypoints de manos, cara ni pies (solo cuerpo).
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso
- Preprocesado para ControlNet/OpenPose en generación de imágenes: el modelo produce esqueletos de pose precisos sobre personajes de anime que se usan como condicionamiento en pipelines de difusión, evitando que el esqueleto se rompa en poses estilizadas.
- Animación de personajes 2D: extracción de keypoints por fotograma para rigging y animación de ilustraciones, aprovechando la estabilidad en ángulos extremos.
- Herramientas de dibujo asistido: superposición de guías de pose sobre bocetos o ilustraciones para artistas, con detección automática de múltiples personajes.
- Análisis de composición de ilustraciones: extracción de poses de un dataset de imágenes de anime para estudiar distribución de posturas o entrenar modelos de generación condicionada.
- Integración en lunaflare: el archivo safetensors se ofrece como detector de pose recomendado en la ventana Models de lunaflare, con ambos modelos en un único fp16.
- Pipelines de visión en producción con ONNX Runtime: despliegue ligero en CPU o GPU sin dependencias de PyTorch, usando los dos archivos ONNX y el código de ejemplo de la model card.
- Etiquetado asistido de datasets: generación automática de keypoints preliminares sobre imágenes de anime para revisión manual posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye ocho imágenes comparativas cualitativas (assets/comparison-01.jpg a comparison-08.jpg) frente a DWPose (RTMPose-l) y al RTMPose-x original, pero sin métricas numéricas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0.4 GB en total (ONNX + safetensors fp16).
- GPU recomendadas: no disponible. Al ser un modelo de visión de tamaño moderado (RTMPose-x, entrada 384×288), es probable que quepa en GPU consumer, pero no se confirma en la información.
- Cabe en consumer GPU: no disponible (sin datos explícitos).
- Opciones de despliegue: ONNX Runtime (ejemplo Python con numpy, pillow y onnxruntime en la model card); lunaflare con el archivo safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anime pose detection (este) | RTMPose-x fine-tune anime | 17 COCO (cuerpo) | Apache-2.0 | Hugging Face (ONNX + safetensors) |
| DWPose (RTMPose-l) | RTMPose-l, preprocesador ControlNet | 17 COCO (cuerpo) | Apache-2.0 | GitHub IDEA-Research |
| RTMPose-x original | RTMPose-x body7 | 17 COCO (cuerpo) | Apache-2.0 | OpenMMLab/MMPose |

La comparativa cualitativa de la model card muestra que este modelo mantiene las articulaciones donde DWPose y el RTMPose-x original las pierden en imágenes de anime. No hay datos numéricos comparativos disponibles.

## Limitaciones y advertencias
- Solo detecta keypoints de cuerpo: no hay manos, cara ni pies.
- Entrenado con 1.278 imágenes generadas con Nova Anime AM v6.0; el dataset no está publicado, lo que limita la reproducibilidad y puede introducir sesgo hacia ese estilo de generación.
- Las articulaciones solo se etiquetan cuando son al menos parcialmente visibles; las ocluidas pueden recibir scores bajos (umbral de visibilidad 0.3).
- Riesgo de fallo en estilos de anime muy alejados del dataset de entrenamiento o en anatomía no humana.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las licencias de los modelos base (RTMPose-x de OpenMMLab, Apache-2.0, y el detector de deepghs).
- El repositorio indica que las nuevas versiones se añaden como `-v2`, `-v3`, etc., sin reemplazar archivos existentes; hay que fijar la versión en producción.
- No hay métricas de benchmarks publicadas; la validación es únicamente cualitativa.

## Enlaces
- Hugging Face: https://huggingface.co/Stax124/anime-pose-detection
- RTMPose (MMPose): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- MMPose: https://github.com/open-mmlab/mmpose
- DWPose: https://github.com/IDEA-Research/DWPose
- Nova Anime AM v6.0 (dataset de entrenamiento): https://civitai.com/models/2604424/nova-anime-am?modelVersionId=3395337
- Paper referenciado (arXiv:2303.07399): https://arxiv.org/abs/2303.07399
