# Stax124/anime-pose-detection

## Resumen

Anime pose detection es un detector de pose corporal especializado en ilustración y anime, publicado por Stax124 bajo licencia Apache-2.0. El modelo localiza cada personaje de una imagen y coloca sobre él los 17 keypoints corporales del formato COCO, manteniéndose sobre las articulaciones en escorzos, ángulos extremos, ropa holgada y anatomía estilizada, escenarios donde los modelos de pose entrenados con fotografías pierden el rastro. Técnicamente es un RTMPose-x afinado sobre imágenes de anime etiquetadas a mano y emparejado con el detector de personas de anime de deepghs.

El repositorio (0,4 GB) distribuye tres artefactos: el modelo de keypoints en ONNX, el detector de personas en ONNX y un fichero safetensors en fp16 que empaqueta ambos para su uso en lunaflare. La entrada del modelo de keypoints es un recorte de persona RGB de 384×288 normalizado con media y desviación típica de ImageNet, y la salida son logits SimCC con 2 bins por píxel en los ejes x e y.

Es relevante para pipelines de generación de imágenes y vídeo (ControlNet, animación de personajes, rigging automático) donde los preprocesadores estándar como DWPose fallan por el dominio visual. No es un modelo de lenguaje: no genera texto ni soporta tool calling, y su ámbito se limita a la detección de pose corporal, sin manos, cara ni pies.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RTMPose-x (CNN con cabeza SimCC), fine-tuned; detector de personas YOLO-like de deepghs |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp32 (ONNX por defecto), fp16 (safetensors empaquetado) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (dos ficheros) y safetensors (fp16, ambos modelos en uno) |

## Arquitectura y entrenamiento

El modelo de keypoints es un RTMPose-x (variante body7, entrada 384×288, 17 keypoints) desarrollado originalmente por Tao Jiang, Peng Lu, Li Zhang, Ningsheng Ma, Rui Han, Chengqi Lyu, Yining Li y Kai Chen, y publicado por OpenMMLab bajo Apache-2.0. Stax124 parte del checkpoint `rtmpose-x_simcc-body7_pt-body7_700e-384x288-71d7b7e9_20230629.pth` y lo afina sobre un conjunto propio de 1.278 imágenes generadas con Nova Anime AM v6.0 de Crody, etiquetadas a mano con la regla de colocar una articulación solo cuando es al menos parcialmente visible. El dataset no se publica.

La cabeza de salida es SimCC: en lugar de mapas de calor, el modelo produce logits 1D por eje (`simcc_x` de forma `[batch, 17, 576]` y `simcc_y` de `[batch, 17, 768]`, 2 bins por píxel), y la posición del keypoint se obtiene del bin de mayor activación, con la puntuación calculada como el menor de los dos picos. El pipeline completo encadena el detector de personas de deepghs (entrada 640×640 letterboxed con gris 114, umbral recomendado 0,324, NMS con IoU 0,7) y el modelo de keypoints, que recibe cada caja rellenada un 25 % y ajustada a proporción 3:4 antes del recorte afín.

## Capacidades

- Detección de pose corporal con 17 keypoints COCO: nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos.
- Detección multi-persona: localiza todas las figuras de la imagen mediante el detector de personas integrado y estima la pose de cada una por separado.
- Robustez en dominio anime: mantiene las articulaciones bajo escorzos, ángulos extremos, ropa holgada y anatomía estilizada.
- Salida con puntuación por keypoint, útil para filtrar articulaciones ocluidas o mal estimadas (umbral sugerido de 0,3).
- Exportación ONNX lista para onnxruntime, con el mismo layout que la exportación oficial de RTMPose de mmpose.
- Integración nativa en lunaflare a través del fichero safetensors.
- No cubre manos, cara ni pies; no realiza generación de texto, razonamiento, código ni tool calling.

## Casos de uso

- Preprocesado para ControlNet: el modelo genera el mapa de pose que alimenta el condicionamiento de un pipeline de difusión para ilustración, sustituyendo a DWPose cuando la imagen de referencia es anime.
- Rigging automático de personajes: extraer los 17 keypoints de un boceto o ilustración para colocar un esqueleto 2D antes de animar en herramientas de cut-out.
- Animación de personajes por interpolación de poses: detectar la pose en fotogramas clave y en fotogramas intermedios para construir una secuencia coherente de movimiento.
- Búsqueda y filtrado de ilustraciones por pose: indexar un catálogo de imágenes por configuración corporal para recuperación visual o moderación de contenido.
- Herramientas de dibujo asistido: mostrar una plantilla de esqueleto sobre la ilustración del usuario para corregir proporciones o sugerir la posición de las extremidades.
- Etiquetado semiautomático de datasets: preanotar keypoints en corpus de anime para revisión humana, reduciendo el coste de anotación manual.
- Análisis de composición en ilustración: medir la distribución de poses en un portafolio o en un conjunto de referencias para estudiar tendencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye ocho comparativas visuales cualitativas frente a DWPose (RTMPose-l) y al RTMPose-x original, con las mismas cajas de persona para los tres modelos, pero no aporta métricas numéricas como AP o PCK.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,4 GB; la inferencia en fp32 de ambos modelos ONNX requiere del orden de 1 GB o menos de memoria, y la versión fp16 en safetensors aún menos.
- GPU recomendadas: cualquier GPU con soporte CUDA para onnxruntime; no requiere A100 ni H100. Una RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para uso no interactivo.
- Opciones de despliegue: onnxruntime (Python, C++, C#), y el fichero safetensors a través de lunaflare. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anime pose detection (este) | RTMPose-x afinado en anime | 17 COCO, cuerpo | 384×288 | Apache-2.0 | ONNX y safetensors en Hugging Face |
| DWPose (RTMPose-l) | RTMPose-l, preprocesador habitual de ControlNet | 17 COCO, cuerpo | variable | Apache-2.0 | Repositorio IDEA-Research |
| RTMPose-x original | RTMPose-x body7 | 17 COCO, cuerpo | 384×288 | Apache-2.0 | Checkpoint en download.openmmlab.com |

La diferencia principal frente a DWPose y al RTMPose-x original es el dominio de entrenamiento: los dos últimos se entrenan con fotografías y pierden articulaciones en ilustraciones estilizadas, mientras que este modelo se afina específicamente sobre anime. En cuanto a parámetros y latencia, la información disponible no permite una comparación numérica.

## Limitaciones y advertencias

- Solo detecta pose corporal: no hay keypoints de manos, cara ni pies, lo que lo inutiliza para tareas que requieran gestos finos o expresiones faciales.
- El dataset de afinado son 1.278 imágenes generadas con un modelo concreto (Nova Anime AM v6.0) y no se publica; puede haber sesgo hacia ese estilo visual y menor robustez en otros estilos de ilustración.
- Riesgo de estimaciones incorrectas en oclusiones severas, personajes no humanos o anatomía muy alejada de la convención humana; la puntuación por keypoint debe usarse para filtrar.
- El detector de personas tiene un umbral recomendado de 0,324; personajes pequeños o parcialmente fuera de encuadre pueden no detectarse.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las licencias de los componentes heredados (RTMPose de OpenMMLab y el detector de deepghs) antes de redistribuir.
- Los ficheros existentes no se reemplazan: las versiones nuevas se publican como `-v2`, `-v3`, etc., por lo que conviene fijar la versión en producción.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stax124/anime-pose-detection
- RTMPose (OpenMMLab/mmpose): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- Checkpoint base RTMPose-x body7: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-x_simcc-body7_pt-body7_700e-384x288-71d7b7e9_20230629.pth
- DWPose: https://github.com/IDEA-Research/DWPose
- Modelo de generación usado para el dataset (Nova Anime AM v6.0): https://civitai.com/models/2604424/nova-anime-am?modelVersionId=3395337
- Paper de referencia citado en los tags (arXiv:2303.07399): https://arxiv.org/abs/2303.07399
