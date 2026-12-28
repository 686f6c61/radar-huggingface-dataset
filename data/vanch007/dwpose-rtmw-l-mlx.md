# vanch007/DWPose-RTMW-L-MLX

## Resumen

DWPose-RTMW-L-MLX es un paquete de checkpoints convertidos a MLX para la estimación de pose de cuerpo completo (WholeBody) con 133 puntos clave, pensado para ejecutarse de forma nativa en Apple Silicon sin depender de PyTorch ni de ONNX Runtime. Lo publica el desarrollador vanch007 y empaqueta dos modelos: el estimador de pose RTMW-DW-X-L (derivado de OpenMMLab MMPose y de IDEA-Research DWPose) y el detector de personas YOLOX-M HumanArt a 640×640, ambos con grafos estáticos de operadores en formato NHWC.

El problema que resuelve es la inferencia de pose sobre hardware de Apple: los pipelines habituales de DWPose (rtmlib, ONNX Runtime con ejecución CPU o CoreML) tienen latencias altas o fallos en algunos grafos, mientras que esta conversión a MLX reduce el tiempo de carga en frío a milisegundos y multiplica el rendimiento. Según las mediciones del autor en un M3 Max de 128 GiB, el pipeline completo sobre un vídeo de 32 fotogramas a 1032×576 pasa de 2,15 fps en rtmlib CPU a 53,13 fps con WholebodyMLX en fp16 por lotes, una aceleración de 24,7×.

Es relevante ahora porque permite ejecutar localmente, en un portátil o un Mac de sobremesa, tareas de captura de movimiento, animación y análisis de vídeo con una precisión numérica prácticamente equivalente a la implementación de referencia en ONNX Runtime. La distribución se hace en safetensors con licencia Apache 2.0 y un tamaño total de repositorio de unos 0,5 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador de pose RTMW-DW-X-L con cabeza SimCC/GAU y detector YOLOX-M, convertidos a grafos estáticos NHWC para MLX |
| Parametros totales | No disponible en la documentación proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 256×192 para la pose y 640×640 para el detector) |
| Tipos de cuantizacion | fp16 mixto (backbone en fp16 y cabeza en fp32) y fp32 completo |
| Idiomas soportados | No disponible (modelo de visión, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors más ficheros JSON de grafo de operadores estáticos (rtmw_dw_x_l_graph.json y yolox_m_graph.json) |

Ficheros incluidos y tamaños:

| Fichero | Precision | Tamano (MiB) |
|---|---|---|
| rtmw_dw_x_l_fp16.safetensors | Mixta (fp16 backbone + fp32 SimCC/GAU) | 110,37 |
| rtmw_dw_x_l_fp32.safetensors | fp32 completo | 218,10 |
| rtmw_dw_x_l_graph.json | — | 0,13 |
| yolox_m_fp16.safetensors | Mixta (fp16 backbone/neck + fp32 head/grid) | 48,50 |
| yolox_m_fp32.safetensors | fp32 completo | 96,67 |
| yolox_m_graph.json | — | 0,10 |

## Arquitectura y entrenamiento

El estimador de pose es RTMW-DW-X-L, un modelo de MMPose entrenado para estimación de pose de cuerpo completo con 133 puntos clave, que siguen la convención de salida OpenPose-134. La cabeza de predicción es de tipo SimCC con módulo GAU, y el checkpoint original se denomina `rtmw-dw-x-l_simcc-cocktail14_270e-256x192_20231122`, lo que indica una entrada de 256×192 y 270 épocas sobre el conjunto Cocktail14. El detector de personas es YOLOX-M HumanArt, checkpoint `yolox_m_8xb8-300e_humanart-c2c7a14a`, entrenado 300 épocas sobre HumanArt con entrada de 640×640.

La innovación principal de este paquete no está en el entrenamiento sino en la conversión a MLX: los pesos se reorganizan a formato NHWC con grafos de operadores estáticos precompilados, lo que elimina la necesidad de PyTorch y ONNX Runtime en tiempo de ejecución. Los pesos del backbone van en fp16 mientras que las cabezas sensibles (SimCC/GAU y la rejilla de detección de YOLOX) se mantienen en fp32, una mezcla que conserva prácticamente la paridad numérica del original. La conversión añade el paso de NMS fuera del grafo del detector.

## Capacidades

- Estimación de pose de cuerpo completo con 133 puntos clave, con salida compatible con el formato OpenPose-134.
- Detección de personas en imagen a 640×640 mediante YOLOX-M, con cajas delimitadoras antes de NMS.
- Inferencia por lotes (batch 1, 8, 16 y 64 en las mediciones) con grafos estáticos precompilados.
- Ejecución sin PyTorch ni ONNX Runtime, únicamente con MLX sobre Apple Silicon.
- Conversión directa a esqueleto renderizado sobre la imagen mediante `draw_openpose` y modo `--skeleton-only` en la CLI.
- Procesamiento de vídeo fotograma a fotograma o por lotes para pipelines de captura de movimiento.
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento multimodal; su única tarea es la detección de puntos clave y personas.

## Casos de uso

- Captura de movimiento en local para animación 3D: el pipeline WholebodyMLX procesa vídeo a 53,13 fps en un M3 Max, suficiente para previsualizar y extraer esqueletos de 133 puntos sin subir el material a la nube, con la ventaja de privacidad y de coste cero en GPU externa.
- Control de personajes en generación de vídeo o imagen (ControlNet, AnimateDiff y similares): la salida OpenPose-134 es directamente consumible por estos pipelines, y la conversión MLX permite precalcular las poses de un conjunto de vídeos en un Mac antes de pasar a la generación.
- Análisis biomecánico y ergonomía en investigación: la paridad numérica con ONNX Runtime (error medio de 0,000 px en fp32 y 0,040 px en fp16) permite usar los resultados en estudios donde la reproducibilidad con el pipeline de referencia es un requisito.
- Aplicaciones de fitness y rehabilitación en dispositivo: el modelo cabe en 110,37 MiB en fp16, lo que lo hace viable dentro de aplicaciones de escritorio para Mac que necesitan estimación de postura en tiempo real sin servidor.
- Edición y postproducción de vídeo: la CLI `mlx-dwpose image input.jpg -o skeleton.jpg --skeleton-only` permite generar máscaras de esqueleto de forma por lotes desde scripts, integrándose en un flujo de trabajo de rotoscopia o generación de overlays.
- Detección y seguimiento de personas en archivos de vigilancia o deportivos: YOLOX-M MLX a 40,9 fps en batch 1 y 83,1 fps en batch 16 da el detector de primer nivel, que se puede combinar con el estimador de pose o usar por separado.
- Investigación sobre modelos de visión en Apple Silicon: el paquete sirve como referencia de conversión a MLX con grafos estáticos NHWC, aprovechable para portar otros modelos de MMPose con esta metodología.

## Benchmarks y rendimiento

### Rendimiento en Apple M3 Max (128 GiB, mlx 0.32.5)

| Modelo y backend | Batch = 1 | Batch = 16 | Batch = 64 | Carga en frio |
|---|---:|---:|---:|---:|
| DWPose ONNXRuntime CPU | 37,45 ms (26,7 fps) | 614,50 ms (26,0 fps) | — | 0,048 s |
| DWPose ONNXRuntime CoreML | 14,97 ms (66,8 fps) | 65,86 ms (243,0 fps) | — | 2,837 s |
| DWPoseMLX fp16 | 10,36 ms (96,6 fps) | 35,94 ms (445,2 fps) | 162,80 ms (393,1 fps) | 0,007 s |
| YOLOX-M ONNXRuntime CPU | 329,63 ms (3,03 fps) | — | — | 0,024 s |
| YOLOX-M ONNXRuntime CoreML | Fallo (forma {1,1,1,8400,8400} frente a {1,8400}) | — | — | — |
| YOLOXMLX fp16 | 24,45 ms (40,9 fps) | 192,47 ms (83,1 fps; 84,7 fps con b=8) | — | 0,005 s |

Pipeline completo sobre vídeo de 32 fotogramas a 1032×576 (YOLOX-M + RTMW-DW-X-L a OpenPose-134): rtmlib en CPU 2,15 fps frente a WholebodyMLX fp16 por lotes 53,13 fps, una aceleración de 24,7×.

### Paridad numérica frente a ONNXRuntime CPU (16 fotogramas, 2.054 puntos clave válidos)

| Variante | Metrica | Resultado |
|---|---|---|
| DWPoseMLX fp32 | SimCC max_abs (x / y) | 1,22e-5 / 1,90e-5 |
| DWPoseMLX fp32 | Error de punto clave (medio / mediana / max) | 0,000 / 0,000 / 0,000 px |
| DWPoseMLX fp16 (cabeza FP32) | Error de punto clave (medio / mediana / max) | 0,040 / 0,000 / 4,90 px |
| YOLOXMLX fp32 | BBox IoU (min / medio) | 0,999999 / 1,000000 |
| YOLOXMLX fp16 | BBox IoU (min / medio) | 0,999626 / 0,999854 |

No se han publicado resultados de benchmarks de precisión estándar (AP de COCO, OKS, etc.) en la información disponible; las cifras anteriores son de paridad numérica y latencia, no de calidad absoluta del estimador.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con MLX (mediciones realizadas en Apple M3 Max de 128 GiB con mlx 0.32.5). No hay soporte para GPU NVIDIA ni CPU x86 en este paquete.
- Memoria: el checkpoint de pose fp16 ocupa 110,37 MiB y el fp32 218,10 MiB; el detector ocupa 48,50 MiB en fp16 y 96,67 MiB en fp32. El consumo total es bajo, aunque las pruebas con batch 64 requieren más memoria unificada por las activaciones del grafo estático.
- Cabe en cualquier Mac con Apple Silicon; los resultados de rendimiento publicados corresponden a un M3 Max, y no se han publicado cifras para M1, M2, M3 base o M4.
- Opciones de despliegue: paquete de Python `mlx-dwpose` (instalable con `pip install git+https://github.com/vanch007/mlx-dwpose.git`) y CLI `mlx-dwpose`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (no procede para un modelo de visión).
- Latencia: 10,36 ms por imagen (96,6 fps) en batch 1 con el estimador fp16 y 24,45 ms (40,9 fps) con el detector fp16 en M3 Max; carga en frío de 5 a 7 ms.
- El autor indica que las mediciones se hicieron en subprocesos aislados y que `pmset -g therm` no mostró avisos de temperatura ni de rendimiento, con una carga media del sistema de 8,03 a 11,37 durante la prueba.

## Comparativa con modelos similares

| Aspecto | DWPose-RTMW-L-MLX | DWPose RTMW-DW-X-L original (ONNX/rtmlib) | YOLOX-M HumanArt (PyTorch) |
|---|---|---|---|
| Puntos clave | 133 (WholeBody, salida OpenPose-134) | 133 | No aplica (detección) |
| Backend | MLX nativo (Apple Silicon) | ONNX Runtime (CPU/CoreML) | PyTorch |
| Licencia | Apache 2.0 | Apache 2.0 (MMPose) | Apache 2.0 |
| Rendimiento en M3 Max | 96,6 fps (pose, b=1), 40,9 fps (detector, b=1) | 26,7 fps (pose, b=1) en CPU; CoreML falla en el detector | No medido en esta comparativa |
| Carga en frío | 5–7 ms | 24–48 ms en CPU; 2,84 s en CoreML | No disponible |
| Ejecución sin PyTorch | Sí | Parcial (ONNX Runtime) | No |
| Formato de pesos | safetensors + JSON de grafo | ONNX | PyTorch/ONNX |

No se han incluido otros estimadores de pose (MediaPipe, MoveNet, ViTPose) porque la información proporcionada no contiene datos de comparación con ellos.

## Limitaciones y advertencias

- Restricción de plataforma: requiere Apple Silicon y MLX; no funciona en GPU NVIDIA, en CPU x86 ni en Linux sin MLX.
- Las mediciones publicadas corresponden exclusivamente a un M3 Max de 128 GiB; el rendimiento en otras variantes de chip no está documentado y puede ser considerablemente menor.
- El detector YOLOX-M en ONNX Runtime CoreML falla con un error de formas en la salida de la rejilla; no se ha verificado el comportamiento con CoreML desde este paquete, que no lo usa.
- Los grafos estáticos asumen entradas y formas fijas; es probable que requieran tamaño de entrada concreto (640×640 para YOLOX-M y 256×192 para el estimador) y no admiten resolución dinámica sin regenerar el grafo. Este extremo no está documentado de forma explícita.
- Precisión cuantizada: en fp16 el error máximo de punto clave observado respecto a ONNX Runtime es de 4,90 px, con media de 0,040 px; para aplicaciones que necesiten exactitud milimétrica debe usarse fp32.
- El modelo hereda los sesgos y los fallos del entrenamiento de MMPose y HumanArt: no se han publicado evaluaciones de sesgo, rendimiento por piel o por género, ni límites de ocupación en escenas congestionadas.
- Aplicaciones sensibles: la estimación de pose a partir de vídeo tiene implicaciones de privacidad y de protección de datos; el procesamiento local en Mac es un punto a favor, pero no elimina las obligaciones legales del usuario.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero obliga a conservar el aviso de licencia y la atribución a OpenMMLab MMPose e IDEA-Research DWPose.
- No se documentan limitaciones idiomáticas ni de dominio porque el modelo no procesa texto.
- Número reducido de descargas (75) y ausencia de likes en el momento de la consulta: el paquete es reciente (creado en diciembre de 2026) y su ecosistema de usuarios es todavía pequeño.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/DWPose-RTMW-L-MLX
- Repositorio del paquete MLX: https://github.com/vanch007/mlx-dwpose
- DWPose upstream (IDEA-Research): https://github.com/IDEA-Research/DWPose
- OpenMMLab MMPose: https://github.com/open-mmlab/mmpose
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X (Twitter): https://x.com/vanchYe
