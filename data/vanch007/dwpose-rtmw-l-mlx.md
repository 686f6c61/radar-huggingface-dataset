# vanch007/DWPose-RTMW-L-MLX

## Resumen

DWPose-RTMW-L-MLX es un paquete de pesos convertidos para Apple Silicon MLX del estimador de pose WholeBody RTMW-DW-X-L (133 puntos clave) y del detector de personas YOLOX-M HumanArt (640×640). Lo publica el desarrollador vanch007 como parte del proyecto mlx-dwpose, y su objetivo es permitir la ejecucion de un pipeline completo de estimacion de pose sin PyTorch ni ONNXRuntime, unicamente con MLX sobre chips de Apple.

El modelo no es un modelo de lenguaje: es un sistema de vision por computador para deteccion de puntos clave (keypoint detection), con pipeline tag `keypoint-detection`. Resuelve el problema de ejecutar DWPose (el estimador de referencia en tareas de control de pose para difusion, animacion y analisis de movimiento) en hardware Apple con aceleracion nativa, ofreciendo grafos de operadores estaticos en formato NHWC y pesos en safetensors.

La relevancia actual radica en su rendimiento medido en un Apple M3 Max: 10,36 ms por frame en fp16 para la pose (96,6 fps) y 24,45 ms para el detector (40,9 fps), con una aceleracion de 24,7x frente a rtmlib en CPU en un video de 32 frames. El repositorio ocupa 0,5 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMW-DW-X-L (SimCC con cabeza GAU) para pose + YOLOX-M para deteccion de personas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 mixto (backbone fp16 + cabeza SimCC/GAU fp32) y fp32 completo |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + grafos de operadores JSON (NHWC) |

## Arquitectura y entrenamiento

El componente de pose es RTMW-DW-X-L, un estimador WholeBody basado en la familia RTMPose de OpenMMLab MMPose, con decodificacion SimCC y cabeza GAU (Gated Attention Unit). Detecta 133 puntos clave en formato WholeBody (cuerpo, manos y cara), compatible con la convencion OpenPose-134. El detector es YOLOX-M entrenado sobre HumanArt (300 epocas, 8xb8), que localiza personas en imagenes de 640×640 antes de recortar y pasar cada instancia al estimador de pose.

Los pesos originales proceden de los checkpoints `rtmw-dw-x-l_simcc-cocktail14_270e-256x192_20231122` y `yolox_m_8xb8-300e_humanart-c2c7a14a` de MMPose e IDEA-Research DWPose. La conversion realizada por el autor transforma los tensores a formato NHWC y genera grafos de operadores estaticos para ejecucion sin PyTorch ni ONNXRuntime. No hay datos publicados sobre el numero de tokens ni sobre el proceso de entrenamiento en esta ficha; se trata de una redistribucion de pesos ya entrenados, no de un modelo entrenado de nuevo.

## Capacidades

- Deteccion de personas en imagen completa mediante YOLOX-M (640×640), con supresion de no maximos (NMS) posterior al grafo.
- Estimacion de pose WholeBody con 133 puntos clave: cuerpo, manos y rostro.
- Salida compatible con la convencion OpenPose-134, utilizable en pipelines de control de pose para difusion.
- Ejecucion por lotes (batch) con buen escalado: 445,2 fps a batch 16 y 393,1 fps a batch 64 en M3 Max con fp16.
- Procesamiento de video frame a frame (ejemplo end-to-end de 32 frames a 1032×576).
- Ejecucion nativa en Apple Silicon sin PyTorch ni ONNXRuntime.
- Paridad numerica verificada frente a ONNXRuntime CPU: error de punto clave de 0,000 px en fp32 y 0,040 px de media en fp16.
- No soporta tool calling, agentes ni capacidades multilingues; no es un modelo generativo de texto.

## Casos de uso

- Control de pose para difusion (ControlNet/OpenPose): el modelo genera esqueletos OpenPose-134 a partir de imagenes o video, que se usan como condicionamiento en pipelines de generacion de imagen o video. Su velocidad en M3 Max (96,6 fps en fp16) permite procesar secuencias en tiempo casi real.
- Analisis de movimiento y biomecanica: la deteccion de 133 puntos clave (incluidas manos y cara) permite medir angulos articulares y trayectorias en video de deporte o rehabilitacion sobre un Mac, sin GPU dedicada.
- Animacion y captura de movimiento en local: un estudio pequeno puede capturar la pose de un actor desde webcam o video y trasladarla a un rig 3D, ejecutando todo el pipeline en un Apple Silicon.
- Preprocesado de datasets de video: el modo batch (hasta 393 fps a batch 64) permite etiquetar grandes volumenes de frames con puntos clave de forma eficiente antes de entrenar otros modelos.
- Aplicaciones de realidad aumentada y filtros en tiempo real: la latencia de 10,36 ms por frame en pose y 24,45 ms en deteccion hace viable la inferencia interactiva en apps macOS/iOS con MLX.
- Investigacion en vision por computador: la paridad numerica con ONNXRuntime (error 0,000 px en fp32) permite usar estos pesos como referencia reproducible en experimentos de estimacion de pose sin depender de CUDA.
- Herramientas de fitness o ergonomia: analisis postural en video grabado con un portatil Apple, detectando desviaciones de la pose de referencia.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M3 Max (128 GiB, mlx 0.32.5), en subprocesos aislados:

| Modelo y backend | Batch 1 | Batch 16 | Batch 64 | Carga en frio |
|---|---:|---:|---:|---:|
| DWPose ONNXRuntime CPU | 37,45 ms (26,7 fps) | 614,50 ms (26,0 fps) | — | 0,048 s |
| DWPose ONNXRuntime CoreML | 14,97 ms (66,8 fps) | 65,86 ms (243,0 fps) | — | 2,837 s |
| DWPoseMLX fp16 | 10,36 ms (96,6 fps) | 35,94 ms (445,2 fps) | 162,80 ms (393,1 fps) | 0,007 s |
| YOLOX-M ONNXRuntime CPU | 329,63 ms (3,03 fps) | — | — | 0,024 s |
| YOLOX-M ONNXRuntime CoreML | fallo (formas incompatibles) | — | — | — |
| YOLOXMLX fp16 | 24,45 ms (40,9 fps) | 192,47 ms (83,1 fps; 84,7 fps a b=8) | — | 0,005 s |

Video end-to-end de 32 frames a 1032×576 (YOLOX-M + RTMW-DW-X-L a OpenPose-134): rtmlib en CPU 2,15 fps frente a WholebodyMLX fp16 por lotes 53,13 fps (aceleracion de 24,7x).

Paridad numerica frente a ONNXRuntime CPU (16 frames, 2.054 puntos clave validos):

| Variante | Metrica | Resultado |
|---|---|---|
| DWPoseMLX fp32 | SimCC max_abs (x / y) | 1,22e-5 / 1,90e-5 |
| DWPoseMLX fp32 | Error de punto clave (media / mediana / max) | 0,000 / 0,000 / 0,000 px |
| DWPoseMLX fp16 (cabeza fp32) | Error de punto clave (media / mediana / max) | 0,040 / 0,000 / 4,90 px |
| YOLOXMLX fp32 | IoU de bbox (min / media) | 0,999999 / 1,000000 |
| YOLOXMLX fp16 | IoU de bbox (min / media) | 0,999626 / 0,999854 |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (probado en M3 Max con 128 GiB). No hay soporte para GPU NVIDIA ni CUDA.
- VRAM/memoria unificada: los pesos ocupan 110,37 MiB (pose fp16), 218,10 MiB (pose fp32), 48,50 MiB (detector fp16) y 96,67 MiB (detector fp32); el consumo total en memoria unificada es reducido y cabe en cualquier Mac con Apple Silicon.
- GPU recomendadas: chips de la familia M (M1, M2, M3, M4) con MLX; el rendimiento medido corresponde a M3 Max.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no aplica a GPU dedicadas de consumo (RTX 4090, etc.) por la dependencia de MLX.
- Opciones de despliegue: MLX (mlx 0.32.5 probado) mediante el paquete `mlx-dwpose`; tambien existe la ruta original con ONNXRuntime (CPU o CoreML) y rtmlib, aunque con menor rendimiento.
- Latencia y throughput: 10,36 ms/frame en pose fp16 (96,6 fps) y 24,45 ms/frame en deteccion (40,9 fps) a batch 1; 53,13 fps end-to-end en video de 32 frames; carga en frio de 0,007 s y 0,005 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Puntos clave | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWPose-RTMW-L-MLX (este) | no disponible | 133 (WholeBody) | no aplica | Apache 2.0 | Hugging Face + GitHub (MLX) |
| DWPose original (IDEA-Research) | no disponible | 133 (WholeBody) | no aplica | Apache 2.0 | GitHub + PyTorch/ONNX |
| RTMPose de MMPose | no disponible | variable (cuerpo, manos, cara) | no aplica | Apache 2.0 | MMPose (PyTorch) |
| OpenPose | no disponible | 135 (BODY_25 + manos + cara) | no aplica | no disponible | Repositorio original (Caffe) |

La ventaja diferencial de este paquete es la ejecucion nativa en MLX con aceleracion frente a ONNXRuntime, manteniendo paridad numerica con la implementacion de referencia. No se dispone de datos comparativos de precision (mAP) frente a los modelos originales en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de vision, no de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Dependencia exclusiva de MLX y Apple Silicon; no es ejecutable en GPU NVIDIA ni en CPU x86 sin la ruta alternativa de ONNXRuntime.
- El rendimiento medido corresponde a un M3 Max; en chips M1 o M2 el throughput sera inferior y no se han publicado cifras para esos casos.
- La variante fp16 introduce un error maximo de 4,90 px en puntos clave frente a fp32; para aplicaciones que requieran precision subpixel estricta conviene usar fp32.
- El detector YOLOX-M falla en CoreML por incompatibilidad de formas (documentado por el autor); la ruta CoreML no es fiable para el detector.
- Riesgo de fallos en escenas con oclusiones, personas muy pequenas o poses extremas, inherente a los estimadores de pose de una sola etapa; no se han publicado evaluaciones de robustez en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar los avisos de atribucion a OpenMMLab MMPose e IDEA-Research DWPose.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad mas alla de los datos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/DWPose-RTMW-L-MLX
- Repositorio del paquete MLX: https://github.com/vanch007/mlx-dwpose
- Pesos originales DWPose: https://github.com/IDEA-Research/DWPose
- OpenMMLab MMPose: https://github.com/open-mmlab/mmpose
