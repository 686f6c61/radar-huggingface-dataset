# nnopt-dev/YOLO11n-MLX

## Resumen

YOLO11n-MLX es un port del modelo de deteccion de objetos Ultralytics YOLO11n (version `yolo11n.pt` v8.3.0) al runtime MLX de Apple, optimizado para ejecutarse en la GPU Metal de un Mac mini con chip M2 Pro. El trabajo de portabilidad y optimizacion lo ha realizado nnopt (nnopt.dev), una plataforma que emplea agentes de IA para adaptar modelos a hardware concreto, mientras que el modelo original pertenece a Ultralytics. No se trata de un modelo de lenguaje ni de un transformer generativo: es un detector de objetos convolucional de la familia YOLO, pensado para inferencia en el dispositivo (on-device).

El modelo resuelve el problema de ejecutar deteccion de objetos en tiempo real sobre hardware Apple Silicon sin depender de PyTorch ni de CUDA, aprovechando MLX 0.32.4 con kernels Metal personalizados y precision FP16. La relevancia actual radica en la creciente demanda de inferencia local en equipos de sobremesa y portatiles Mac, donde MLX ofrece una via nativa para aprovechar la GPU unificada.

La variante es la mas pequena de la familia YOLO11 (sufijo "n" de nano), lo que la hace adecuada para despliegues con requisitos estrictos de latencia y memoria. El repositorio incluye scripts de construccion, despliegue y verificacion, junto con un informe de resultados medidos en el dispositivo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de objetos (familia YOLO11, variante nano), portada a MLX con kernels Metal personalizados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (unica precision reportada); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision; las clases dependen del dataset COCO de YOLO11) |
| Licencia | AGPL-3.0 (con opcion de licencia Enterprise de Ultralytics) |
| Formato de pesos | `.npz` fusionado con BatchNorm (`build/yolo11n_fused.npz`), generado a partir de `yolo11n.pt` |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO11n de Ultralytics, un detector de objetos de una sola etapa basado en una red convolucional con cabecera de deteccion. El port a MLX mantiene la topologia original pero sustituye la ejecucion en PyTorch por operaciones MLX sobre Metal, incorporando kernels Metal personalizados para las partes criticas. El pipeline separa el preprocesado (letterbox) y el postprocesado (NMS) en CPU, mientras que la inferencia de la red se ejecuta en la GPU del M2 Pro en FP16.

Los pesos se obtienen descargando `yolo11n.pt` desde Ultralytics mediante `fetch.sh` y convirtiendolos a pesos fusionados con BatchNorm (`yolo11n_fused.npz`) mediante `build.sh`. No se ha reentrenado el modelo: se trata de un fine-tune/port del checkpoint oficial, por lo que los datos de entrenamiento son los del YOLO11n original de Ultralytics (no detallados en la informacion disponible). No se documenta RLHF, DPO ni innovaciones de decodificacion; la innovacion tecnica es la propia portabilidad a MLX con verificacion contra el codigo de referencia.

## Capacidades

- Deteccion de objetos en imagenes (entrada imagen, salida cajas delimitadoras con clase y confianza).
- Inferencia en el dispositivo sobre GPU Apple Silicon (Metal) mediante MLX.
- Ejecucion en FP16 con memoria pico reportada de 101 MB.
- Procesamiento por lotes y repeticion de inferencias mediante flags (`--repeat`) para medir throughput.
- Salida en JSON (`--out out.json`) y metricas (`--metrics m.json`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de escritorio para macOS: el modelo alcanza 191 imagenes/s y 5,2 ms de latencia en un M2 Pro, lo que permite procesar video en directo o flujos de camara sin salir del equipo.
- Preprocesado en pipelines de vision locales: integrado en herramientas de edicion de imagen o catalogacion automatica que necesitan etiquetar objetos en lotes de fotos en un Mac sin conexion a la nube.
- Prototipado rapido de sistemas de vision en Apple Silicon: los scripts `fetch.sh`, `build.sh` y `deploy.sh` permiten montar un entorno reproducible en minutos, util para validar ideas antes de escalar a otros hardware.
- Automatizacion de control de calidad visual en entornos de fabricacion o retail con equipos Mac mini: la baja huella de memoria (101 MB) y el arranque rapido (171 ms) facilitan el despliegue en nodos ligeros.
- Analisis de imagenes en el borde (edge computing) con privacidad de datos: al ejecutarse on-device, las imagenes no abandonan el equipo, adecuado para sectores con requisitos de confidencialidad.
- Benchmarking y comparacion de rendimiento de modelos de vision en hardware Apple: el repositorio incluye un kit de verificacion que compara la salida contra el codigo de referencia, util para evaluar portes alternativos.

## Benchmarks y rendimiento

Resultados medidos por nnopt en un Mac mini (M2 Pro) con MLX 0.32.4 en FP16:

| Metrica | Valor |
|---|---|
| mAP@0.5 frente a referencia | 100,0 % (umbral minimo 95,0 %, precision original) |
| Throughput | 191 imagenes/s |
| Latencia | 5,2 ms |
| Tiempo de carga | 171 ms |
| Memoria pico | 101 MB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (COCO mAP, FPS en otras GPUs) mas alla de la comparacion contra el codigo de referencia del propio modelo.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 101 MB de memoria pico en el dispositivo de referencia (M2 Pro, memoria unificada).
- GPU recomendadas: Apple Silicon con soporte Metal; el port esta verificado en Mac mini (M2 Pro). No se documenta compatibilidad con otras GPU Apple (M1, M3, M4) ni con GPU NVIDIA/AMD.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: MLX 0.32.4 con kernels Metal personalizados; scripts `fetch.sh`, `build.sh`, `deploy.sh` y `run.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput: 5,2 ms y 191 imagenes/s en el M2 Pro de referencia; tiempo de carga de 171 ms.
- Requisitos de software: macOS sobre Apple Silicon, Python arm64 >= 3.10, `curl` y, opcionalmente, compilador de C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-MLX (este) | no disponible (variante nano) | no aplica | 191 img/s, 5,2 ms, mAP@0.5 100 % vs referencia en M2 Pro | AGPL-3.0 | Hugging Face (nnopt-dev) |
| Ultralytics YOLO11n (original) | no disponible (variante nano) | no aplica | No medido en esta informacion; referencia del port | AGPL-3.0 / Enterprise | Hugging Face (Ultralytics) y GitHub |
| Otros portes MLX de YOLO | no disponible | no aplica | no disponible | variable | no disponible |

La comparacion con alternativas fuera de la familia YOLO11 (por ejemplo, otros detectores ligeros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en deteccion de objetos; no genera texto, codigo ni mantiene conversaciones.
- Verificado unicamente en Mac mini con M2 Pro y MLX 0.32.4; el comportamiento en otros chips Apple o versiones de MLX no esta documentado.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en productos distribuidos o servicios en red puede exigir liberar el codigo fuente; Ultralytics ofrece una licencia Enterprise alternativa.
- El modelo hereda los sesgos y limitaciones del dataset de entrenamiento de YOLO11n de Ultralytics (no detallados aqui), incluida la posibilidad de falsos positivos y negativos en clases poco representadas.
- Riesgo de degradacion en imagenes con condiciones de iluminacion, oclusion o resolucion distintas a las del entrenamiento original.
- El port depende de scripts de construccion y de la descarga de pesos desde Ultralytics; cambios en el repositorio original pueden romper la reproducibilidad.
- No se documentan garantias de soporte ni mantenimiento por parte de nnopt.
- El pipeline mezcla GPU (red) y CPU (letterbox y NMS), por lo que el rendimiento extremo a extremo puede variar segun la carga de CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnopt-dev/YOLO11n-MLX
- Carpeta del port verificado: https://huggingface.co/nnopt-dev/YOLO11n-MLX/tree/main/m2pro-gpu-fp16
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Plataforma nnopt: https://nnopt.dev
- Licencia del repositorio: https://huggingface.co/nnopt-dev/YOLO11n-MLX/blob/main/LICENSE
