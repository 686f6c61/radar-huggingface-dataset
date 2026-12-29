# shiwano/dwpose-gguf

## Resumen

DWPose-L 384×288 es un modelo de estimación de pose de cuerpo completo (whole-body pose estimation) convertido al formato GGUF para su uso con imaging.cpp, una implementación ligera de inferencia de imagen. El modelo original, DWPose, lo desarrolla el equipo IDEA-Research y estima 133 keypoints COCO-WholeBody por persona, cubriendo cuerpo, manos y rostro. Esta versión GGUF la publica el usuario shiwano y está pensada para ejecutar la inferencia sin depender de PyTorch.

La relevancia de esta ficha radica en que se trata de una conversión de formato, no de un modelo nuevo: el interés está en que permite desplegar DWPose-L en entornos ligeros mediante imaging.cpp, con pesos en F32 (128,2 MiB) o F16 (64,1 MiB). El modelo se usa habitualmente como fuente de mapas OpenPose para ControlNet en pipelines de generación de imagen, y también para tareas de análisis de movimiento y detección de keypoints.

Al ser un modelo de visión y no un LLM, no dispone de ventana de contexto, capacidades de generación de texto ni soporte multilingüe en el sentido habitual; su entrada son imágenes y su salida son coordenadas de keypoints y una imagen OpenPose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de estimación de pose (DWPose-L, destilación en dos etapas); no disponible el detalle de capas |
| Parametros totales | No disponible (el tamaño del repo es de 0,2 GB; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | F32 y F16 (en GGUF); no se ofrecen cuantizaciones de menor precisión |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (f32: 128,2 MiB; f16: 64,1 MiB) |

## Arquitectura y entrenamiento

DWPose-L es un estimador de pose de cuerpo completo basado en una arquitectura de destilación en dos etapas descrita en el artículo "Effective Whole-body Pose Estimation with Two-stages Distillation" (Yang et al., arXiv:2307.15880). El modelo predice 133 keypoints COCO-WholeBody por persona, incluyendo puntos del cuerpo, las manos y el rostro. La resolución de trabajo indicada en el nombre del archivo es 384×288.

La conversión a GGUF realizada por shiwano pliega las capas de normalización por lotes (batch normalization) dentro de las convoluciones. El archivo F32 almacena todos los parámetros en F32; el archivo F16 almacena los pesos de convolución y lineales en F16 y mantiene el resto de parámetros en F32. El estado de entrenamiento se omite en la conversión. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni el uso de técnicas de ajuste como RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Estimación de pose de cuerpo completo con 133 keypoints COCO-WholeBody por persona (cuerpo, manos y rostro).
- Detección de múltiples personas mediante el suministro de una caja delimitadora (box) por persona en píxeles de la imagen original.
- Generación de una imagen OpenPose en RGB a la resolución de entrada, utilizable como imagen de control para ControlNet.
- Salida en JSON con un array de personas en el orden de las cajas, donde cada array `keypoints` contiene 133 triples `[x, y, score]` en coordenadas de píxel originales.
- Umbral de score configurable (por defecto 0,3) y opciones para omitir capas de dibujo: `--no-face`, `--no-hands` y `--no-body`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Control de pose para ControlNet en generación de imagen: el modelo produce `openpose.png` a la resolución de entrada, que se usa directamente como imagen de control para condicionar la generación de figuras humanas con la pose deseada.
- Análisis de movimiento y biomecánica: la salida JSON con 133 keypoints por persona y sus scores permite medir ángulos articulares y trayectorias en vídeo o secuencias de imágenes.
- Aplicaciones de fitness y rehabilitación: la detección de keypoints de cuerpo, manos y rostro permite evaluar posturas y corregir ejercicios en tiempo real o en diferido.
- Animación y captura de movimiento: los keypoints extraídos pueden alimentar rigs 2D/3D o herramientas de animación para transferir movimiento de una persona a un personaje.
- Escenas con múltiples personas: el soporte de una caja por persona permite procesar grupos y mantener la correspondencia de keypoints por individuo en el orden de las cajas.
- Integración en pipelines ligeros sin PyTorch: al estar en GGUF y ejecutarse con imaging.cpp, se puede desplegar en entornos con recursos limitados o sin dependencias de deep learning pesadas.
- Detección de keypoints faciales y de manos: las opciones de capas (`--no-face`, `--no-hands`, `--no-body`) permiten aislar solo las regiones de interés según la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los pesos es de 128,2 MiB (F32) y 64,1 MiB (F16), por lo que el consumo de memoria es reducido.
- GPU recomendadas: no disponible; el modelo es lo suficientemente pequeño para ejecutarse en GPU de consumo.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (64-128 MiB), aunque no se especifican modelos concretos.
- Opciones de despliegue: imaging.cpp (requiere una build con la arquitectura `dwpose-l-384`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.
- Detector de personas: para escenas con varias personas se recomienda un detector separado, como RF-DETR Nano (shiwano/rf-detr-gguf).

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWPose-L 384×288 (esta versión GGUF) | Estimación de pose de cuerpo completo | 133 (COCO-WholeBody) | GGUF (F32/F16) | Apache 2.0 | Hugging Face (shiwano/dwpose-gguf) |
| DWPose original (yzd-v/DWPose) | Estimación de pose de cuerpo completo | 133 (COCO-WholeBody) | PyTorch (.pth) | Apache 2.0 | Hugging Face (yzd-v/DWPose) |
| RF-DETR Nano (shiwano/rf-detr-gguf) | Detección de personas (complementario) | No aplica (detección de cajas) | GGUF | No disponible en la información | Hugging Face (shiwano/rf-detr-gguf) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: el rendimiento depende del modelo base DWPose y de la fidelidad de la conversión a GGUF.
- La conversión pliega batch normalization en convoluciones y omite el estado de entrenamiento; no se garantiza equivalencia numérica exacta con el original en PyTorch.
- Solo se ofrecen precisiones F32 y F16; no hay cuantizaciones de menor precisión para reducir aún más el tamaño.
- Requiere una build específica de imaging.cpp con la arquitectura `dwpose-l-384`; no es compatible con otros runtimes GGUF genéricos como llama.cpp.
- Para múltiples personas es necesario un detector de personas externo y suministrar una caja por persona; el modelo no detecta personas por sí solo.
- La resolución de trabajo es 384×288; no se dispone de información sobre el comportamiento a otras resoluciones.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de keypoints falsos o imprecisos en oclusiones, poses extremas o imágenes de baja calidad; el umbral de score (0,3 por defecto) mitiga parcialmente este efecto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- No se dispone de información sobre sesgos demográficos del modelo base.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/shiwano/dwpose-gguf
- Modelo base DWPose: https://huggingface.co/yzd-v/DWPose
- Pesos originales (dw-ll_ucoco_384.pth): https://huggingface.co/yzd-v/DWPose/blob/1a7144101628d69ee7a3768d1ee3a094070dc388/dw-ll_ucoco_384.pth
- Repositorio imaging.cpp: https://github.com/shiwano/imaging.cpp
- Implementación DWPose (IDEA-Research): https://github.com/IDEA-Research/DWPose/tree/0232d66f420f411451d277905a08ff8d541dc78e
- Artículo (arXiv:2307.15880): https://arxiv.org/abs/2307.15880
- Detector de personas RF-DETR Nano: https://huggingface.co/shiwano/rf-detr-gguf
