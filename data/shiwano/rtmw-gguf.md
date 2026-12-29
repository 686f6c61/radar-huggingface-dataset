# shiwano/rtmw-gguf

## Resumen

RTMW-L 384×288 es un modelo de estimación de pose de cuerpo completo (whole-body pose estimation) para múltiples personas, capaz de predecir 133 puntos clave (keypoints) por individuo según el estándar COCO-WholeBody. El modelo original fue desarrollado por el equipo de MMPose (OpenMMLab) y esta versión en GGUF la publica el usuario shiwano como adaptador para el runtime imaging.cpp, partiendo del port de akore a pesos safetensors.

La relevancia de este repositorio es práctica: traduce un modelo de investigación (RTMW-L) a un formato de inferencia ligero (GGUF) ejecutable fuera de PyTorch, con dos cuantizaciones (F32 y F16) de 218,7 MiB y 109,4 MiB respectivamente, lo que permite integrarlo en pipelines de visión por computador sin dependencias de framework pesado. Además de detectar los keypoints, genera una imagen OpenPose RGB a resolución completa pensada como condicionamiento de ControlNet.

El modelo trabaja a una resolución de entrada fija de 384×288 por caja de persona y devuelve un JSON con las coordenadas y puntuaciones de los 133 puntos en píxeles de la imagen original. No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido habitual, por lo que varias filas de la tabla siguiente se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de estimación de pose con decodificación SimCC (RTMW, familia RTMPose), multi-persona por cajas |
| Parametros totales | No disponible de forma explícita en la información proporcionada; tamaño del repo 0,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 384×288 por caja) |
| Cuantizacion | F32 (218,7 MiB) y F16 (109,4 MiB); en F16 los pesos de convolución y lineales se guardan en F16 y el resto en F32 |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime imaging.cpp, basado en ggml) |
| Puntos clave | 133 keypoints COCO-WholeBody por persona |
| Salida | poses.json con triples [x, y, score] por keypoint e imagen openpose.png RGB para ControlNet |

## Arquitectura y entrenamiento

RTMW (Real-Time Multi-person 2D and 3D Whole-body Pose Estimation) es una evolución de la familia RTMPose orientada a estimación de pose de cuerpo completo en tiempo real. Esta variante, RTMW-L con entrada 384×288, predice 133 keypoints por persona (cuerpo, rostro y manos) y se recomienda usarla junto a un detector de personas externo, como RF-DETR Nano, que proporcione las cajas de cada individuo. Cada caja se procesa una sola vez, sin flip testing.

Los pesos derivan del checkpoint oficial de OpenMMLab (rtmw-dw-x-l_simcc-cocktail14_270e-384x288-20231122.pth, entrenado 270 épocas sobre el dataset Cocktail14) y fueron portados por akore a safetensors; después, shiwano los convirtió a GGUF con el script `dwpose.py` de imaging.cpp, plegando las capas de batch normalization en las convoluciones. Los 728 tensores de entrada coincidieron con el checkpoint de OpenMMLab. Las puntuaciones de los keypoints se calculan como el pico SimCC más pequeño dividido por 8 y recortado al rango [0, 1], de acuerdo con la configuración de origen. En el repositorio se publican sumas de verificación SHA-256 para model.safetensors, los dos GGUF y el checkpoint original.

## Capacidades

- Estimación de pose de cuerpo completo con 133 keypoints por persona (cuerpo, rostro y manos) según COCO-WholeBody.
- Soporte multi-persona mediante una caja por individuo, con bordes derecho e inferior exclusivos en coordenadas de píxel de la imagen original.
- Detección sobre imagen completa cuando no se aportan cajas (caja por defecto única).
- Generación de una imagen OpenPose RGB a resolución completa utilizable como condicionamiento de ControlNet.
- Control granular del dibujo de la imagen esqueleto: umbral de puntuación (`--score-threshold`, por defecto 0,3) y supresión de cuerpo, rostro o manos (`--no-body`, `--no-face`, `--no-hands`).
- Salida estructurada en JSON con coordenadas y puntuaciones en píxeles originales, en el orden de las cajas de entrada.
- Ejecución en CPU/GPU sin PyTorch mediante el runtime imaging.cpp (ggml).
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Transformación de imágenes a pose para ControlNet: el modelo genera directamente `openpose.png` a resolución completa, que se pasa como condicionamiento a un flujo de difusión para controlar la postura de figuras generadas en ilustración, vídeo o diseño de personajes.
- Animación de avatares y captura de movimiento: a partir de fotogramas de vídeo, cada caja detectada produce 133 keypoints que alimentan rigs de cuerpo completo, incluyendo manos y rostro, en pipelines de motion capture de bajo coste.
- Análisis deportivo y biomecánico: extraer ángulos articulares y trayectorias de keypoints (con la puntuación de confianza por punto para filtrar frames dudosos) en rodajes de entrenamiento, running o levantamiento de pesas.
- Herramientas de edición de imagen y retoque: aplicar una pose de referencia de una persona sobre otra mediante ControlNet, manipulando la imagen de esqueleto con `--no-face` o `--no-hands` para condicionar solo el cuerpo.
- Filtrado y anotación automática de datasets de visión: generar etiquetas de 133 keypoints en JSON para imágenes nuevas y preentrenar o evaluar detectores de pose, aprovechando la salida estructurada y el formato GGUF ligero.
- Aplicaciones en tiempo real en dispositivos modestos: al ocupar apenas 109,4 MiB en F16 y ejecutarse sobre ggml, es viable integrar estimación de pose en aplicaciones de escritorio o embebidas con CPU, como gimnasios virtuales o interfaces gestuales con cámara.
- Ergonomía y evaluación postural en puesto de trabajo: combinar con un detector de personas para procesar imágenes de oficina y medir posturas, usando el umbral de puntuación para descartar detecciones de baja confianza.
- Reconstrucción de escenas multi-persona: con un detector como RF-DETR Nano que aporte las cajas, procesar una imagen con varias personas y obtener un objeto JSON por individuo en el orden de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión (AP, mAP ni errores de keypoint) ni datos de latencia o throughput; únicamente referencia el paper de RTMW para el modelo de origen.

## Requisitos de hardware

- VRAM estimada: mínima. Los archivos GGUF pesan 218,7 MiB (F32) y 109,4 MiB (F16), por lo que la huella de pesos es inferior a 0,25 GB; el pico real depende de los búferes de activación a 384×288 por caja y de los frames procesados.
- GPU recomendadas: cualquier GPU con suficiente memoria libre (desde GTX 1060 o RTX 2060 en adelante); no requiere A100 ni H100 para funcionar, aunque pueden acelerar el procesamiento por lotes.
- Cabe en GPU de consumo: sí, con amplio margen, en RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU.
- Opciones de despliegue: runtime imaging.cpp (CLI `imaging-cli`), basado en ggml; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada. El repo declara `--box` para varias personas y procesa cada caja una sola vez sin flip testing, lo que reduce el coste frente a inferencias con flip.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RTMW-L 384×288 GGUF (este repo) | Pose whole-body multi-persona | 133 | 384×288 | GGUF (F32/F16) | Apache 2.0 | Hugging Face (shiwano/rtmw-gguf) |
| RTMW-L 384×288 safetensors (akore) | Pose whole-body multi-persona | 133 | 384×288 | safetensors | Apache 2.0 | Hugging Face (akore/rtmw-l-384x288) |
| RTMW-DW-X-L checkpoint OpenMMLab | Pose whole-body multi-persona | 133 | 384×288 | .pth (PyTorch) | Apache 2.0 | OpenMMLab / mmpose |
| RF-DETR Nano GGUF (shiwano) | Detección de objetos (personas) | No aplica | Imagen completa | GGUF | No disponible | Hugging Face (shiwano/rf-detr-gguf) |

La diferencia entre las tres primeras versiones es exclusivamente de formato y runtime, no de arquitectura: todas comparten el mismo checkpoint de origen (mismas sumas de verificación del .pth y de model.safetensors). No se dispone de benchmarks comparativos que permitan ordenarlas por rendimiento.

## Limitaciones y advertencias

- Resolución de entrada fija de 384×288 por caja: personas muy pequeñas o recortes mal ajustados degradan la precisión; el detector de cajas es determinante.
- No realiza detección de personas: sin cajas externas, aplica una sola caja a la imagen completa, lo que falla con múltiples personas.
- Cada caja se ejecuta sin flip testing, a diferencia de configuraciones de investigación que promedian con imagen invertida.
- Sesgos: al entrenarse sobre Cocktail14 (datasets de poses de laboratorio/benchmarks), puede rendir peor en posturas extremas (contorsión, deportes acrobáticos) o en individuos con oclusiones severas, minorías visibles u oclusiones por ropa, sin datos publicados que cuantifiquen el sesgo.
- Riesgo de falsos positivos: los keypoints con puntuación baja pueden corresponder a partes no visibles; se recomienda filtrar con `--score-threshold` (por defecto 0,3) y usar la puntuación por punto.
- Sin capacidades lingüísticas ni de razonamiento: no es apto para tareas de texto, diálogo ni agentes.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso; el modelo base y el runtime deben cumplir también sus respectivas licencias.
- Modelo recién publicado (creado el 28 de diciembre de 2026) con 0 descargas y 0 likes: madurez y comunidad aún no verificadas.
- El tamaño de parámetros no se declara explícitamente en la información proporcionada; el tamaño del repo (0,3 GB) incluye los ficheros safetensors de conversión y los GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shiwano/rtmw-gguf
- Modelo base (port de akore): https://huggingface.co/akore/rtmw-l-384x288
- Configuración del modelo base: https://huggingface.co/akore/rtmw-l-384x288/blob/b9c6ee33a186e3becb1ca8c2ed596bb22d14b1a4/config.json
- Pesos safetensors del modelo base: https://huggingface.co/akore/rtmw-l-384x288/blob/b9c6ee33a186e3becb1ca8c2ed596bb22d14b1a4/model.safetensors
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Detector complementario RF-DETR Nano GGUF: https://huggingface.co/shiwano/rf-detr-gguf
- Paper RTMW: https://arxiv.org/abs/2407.08634
- Checkpoint OpenMMLab RTMW-DW-X-L: https://download.openmmlab.com/mmpose/v1/projects/rtmw/rtmw-dw-x-l_simcc-cocktail14_270e-384x288-20231122.pth
- Repositorio MMPose (OpenMMLab): https://github.com/open-mmlab/mmpose/tree/759b39c13fea6ba094afc1fa932f51dc1b11cbf9
