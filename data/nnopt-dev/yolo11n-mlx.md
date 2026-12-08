# nnopt-dev/YOLO11n-MLX

## Resumen

YOLO11n-MLX es un port del modelo de deteccion de objetos Ultralytics YOLO11n (version `yolo11n.pt` v8.3.0) al framework MLX de Apple, desarrollado por nnopt-dev. El repositorio no contiene pesos propios: incluye una implementacion en Python con kernels Metal personalizados que ejecuta la inferencia del modelo original sobre la GPU de un Mac mini con chip M2 Pro, con precision FP16 y pesos fusionados con BatchNorm. El objetivo es ofrecer deteccion de objetos en dispositivo (on-device) sobre Apple Silicon, sin depender de CUDA ni de frameworks de terceros.

El modelo base es la variante "n" (nano) de la familia YOLO11 de Ultralytics, una arquitectura de deteccion de objetos en una sola pasada (single-stage detector) con backbone y cabeza de deteccion, orientada a baja latencia y despliegue en hardware modesto. El port mantiene la semantica del modelo original: entrada de imagen, salida de cajas delimitadoras con clase y confianza, con letterbox y NMS ejecutados en CPU.

La relevancia actual radica en que demuestra un flujo completo de portabilidad de un detector de objetos a MLX con verificacion contra el codigo de referencia (mAP@0.5 relativo del 100,0% respecto al original), con metricas concretas medidas en hardware real: 191 imagenes/s de throughput, 5,2 ms de latencia y 101 MB de memoria pico. Es un artefacto de ingenieria (port + pipeline de build) mas que un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector single-stage de Ultralytics), portado a MLX con kernels Metal personalizados |
| Parametros totales | no disponible (variante nano de YOLO11; el repositorio no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (pesos fusionados con BatchNorm); no se documentan otras precisiones |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa texto) |
| Licencia | AGPL-3.0 (con opcion de licencia Enterprise de Ultralytics) |
| Formato de pesos | No incluidos en el repo; `fetch.sh` descarga `yolo11n.pt` de Ultralytics y `build.sh` lo convierte a `build/yolo11n_fused.npz` |
| Framework de ejecucion | MLX 0.32.4 (GPU Metal) |
| Hardware verificado | Mac mini (M2 Pro), macOS, Apple Silicon arm64 |
| Modalidad | imagen -> objetos (deteccion) |
| Entrada de imagen | letterbox en CPU; NMS en CPU |

## Arquitectura y entrenamiento

El modelo subyacente es Ultralytics YOLO11n, un detector de objetos de una sola etapa con backbone convolucional y cabeza de prediccion de cajas y clases, entrenado por Ultralytics. Este repositorio no entrena ni ajusta el modelo: su aportacion es el port a MLX, que reimplementa la inferencia en Python con kernels Metal personalizados y ejecuta la red en FP16 sobre la GPU del M2 Pro, dejando el preprocesado (letterbox) y el postprocesado (NMS) en CPU. El pipeline de build descarga los pesos originales `yolo11n.pt` (v8.3.0), los fusiona con las capas BatchNorm y genera un fichero `.npz` que consume el runtime.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre si hubo tecnicas de alineacion como RLHF o DPO (no aplicables a un detector de objetos). La innovacion tecnica destacable es la portabilidad verificada: nnopt construyo la carpeta desde una copia limpia, la desplego en el dispositivo y la comparo contra el codigo de referencia del modelo sobre entradas ocultas, alcanzando un mAP@0.5 relativo del 100,0% respecto al original (umbral de aceptacion: al menos 95,0%). El trabajo corresponde al job NN-4DDEE6 de nnopt.

## Capacidades

- Deteccion de objetos en imagenes: devuelve cajas delimitadoras con clase y confianza para las categorias del modelo YOLO11n original.
- Inferencia en dispositivo sobre GPU Apple Silicon mediante MLX y kernels Metal personalizados.
- Ejecucion en FP16 con pesos fusionados con BatchNorm.
- Preprocesado letterbox y NMS en CPU, integrados en el runtime del port.
- Ejecucion por lotes mediante repeticion (`--repeat`) y salida estructurada en JSON (`--out`), con fichero de metricas (`--metrics`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un detector de vision, no un modelo de lenguaje.
- No soporta generacion de texto, codigo, matematicas, vision multimodal ni audio.
- Capacidades multilingues: no aplica.

## Casos de uso

- Deteccion de objetos en tiempo real en macOS: el runtime procesa imagenes a 191 img/s con 5,2 ms de latencia en un M2 Pro, adecuado para prototipos de vision en local sin GPU dedicada.
- Preprocesado en pipelines de analitica de video: al ejecutarse en la GPU integrada del Mac, permite procesar fotogramas en un Mac mini como nodo de borde sin depender de CUDA.
- Validacion de portabilidad de modelos: sirve como referencia para equipos que quieran portar otros detectores Ultralytics a MLX siguiendo el mismo pipeline fetch/build/deploy.
- Pruebas de integracion en CI sobre Apple Silicon: el script `run.sh` con `--image`, `--repeat` y `--metrics` facilita la comprobacion automatizada de que el port sigue coincidiendo con el modelo de referencia.
- Monitorizacion de flotas de Mac mini: el bajo consumo de memoria pico (101 MB) permite ejecutar el detector junto a otros procesos en el mismo equipo.
- Benchmarking de hardware Apple: las metricas de throughput, latencia y tiempo de carga (171 ms) permiten comparar el rendimiento de distintos chips M-series frente a la implementacion de referencia.
- Educacion y experimentacion: el codigo Python con kernels Metal es un ejemplo didactico de como llevar un detector convolucional a MLX.

## Benchmarks y rendimiento

Resultados verificados por nnopt en un Mac mini (M2 Pro), comparados contra el codigo de referencia del modelo original sobre entradas ocultas:

| Metrica | Valor | Umbral / referencia |
|---|---|---|
| mAP@0.5 vs referencia | 100,0% | Umbral minimo 95,0% (precision original) |
| Throughput | 191 imagenes/s | no disponible comparativa |
| Latencia | 5,2 ms | no disponible comparativa |
| Tiempo de carga | 171 ms | no disponible comparativa |
| Memoria pico | 101 MB | no disponible comparativa |

No se han publicado resultados de benchmarks estandar (COCO mAP absoluto, FPS en otras GPU) en la informacion disponible. Los datos anteriores son relativos al modelo de referencia y especificos del hardware verificado.

## Requisitos de hardware

- VRAM estimada: 101 MB de memoria pico en el M2 Pro con FP16 (memoria unificada de Apple Silicon).
- GPU recomendadas: Apple Silicon con soporte Metal; verificado en Mac mini con M2 Pro. No se documenta compatibilidad con otras GPU (NVIDIA, AMD) ni con chips M-series distintos del M2 Pro.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no aplica a GPU de consumo NVIDIA/AMD porque el runtime es MLX/Metal.
- Opciones de despliegue: runtime propio del port (scripts `fetch.sh`, `build.sh`, `deploy.sh`, `run.sh`) sobre MLX 0.32.4. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Requisitos de software: macOS en Apple Silicon, Python arm64 >= 3.10, `curl` y, opcionalmente, un compilador de C.
- Latencia y throughput: 5,2 ms por imagen y 191 img/s en el M2 Pro verificado; tiempo de carga de 171 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-MLX (este) | no disponible (variante nano) | imagen; deteccion | 191 img/s, 5,2 ms, 101 MB pico en M2 Pro; mAP@0.5 relativo 100% | AGPL-3.0 | Hugging Face (nnopt-dev/YOLO11n-MLX) |
| Ultralytics YOLO11n (original) | no disponible (variante nano) | imagen; deteccion | Referencia del port; sin metricas publicadas en esta informacion | AGPL-3.0 / Enterprise | Hugging Face (Ultralytics/YOLO11) |
| Otros ports MLX de YOLO | no disponible | imagen; deteccion | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada. La unica comparacion documentada es contra el codigo de referencia del propio YOLO11n.

## Limitaciones y advertencias

- El repositorio no incluye pesos: requiere ejecutar `fetch.sh` para descargar `yolo11n.pt` de Ultralytics y `build.sh` para convertirlo; sin conexion o sin acceso al modelo base, el port no funciona.
- Solo verificado en Mac mini (M2 Pro) con macOS y MLX 0.32.4; el rendimiento en otros chips Apple Silicon u otras versiones de MLX no esta documentado.
- El runtime depende de kernels Metal personalizados y de un compilador de C opcional; la portabilidad a otros entornos no esta garantizada.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede exigir la publicacion del codigo fuente; Ultralytics ofrece una licencia Enterprise para casos que no puedan cumplir la AGPL.
- Es un detector de objetos: no genera texto, no razona y no soporta tool calling ni agentes; no debe evaluarse como un modelo de lenguaje.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen falsos positivos y falsos negativos propios del detector YOLO11n original.
- Sesgos: heredados del entrenamiento original de YOLO11n (no documentados en esta informacion); pueden afectar a clases poco representadas o dominios distintos del dataset de entrenamiento.
- El mAP@0.5 del 100% es relativo al codigo de referencia, no una medida absoluta de calidad sobre un dataset publico.
- No se documentan idiomas, contexto ni cuantizaciones adicionales porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnopt-dev/YOLO11n-MLX
- Carpeta del port: https://huggingface.co/nnopt-dev/YOLO11n-MLX/tree/main/m2pro-gpu-fp16
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Plataforma nnopt: https://nnopt.dev
