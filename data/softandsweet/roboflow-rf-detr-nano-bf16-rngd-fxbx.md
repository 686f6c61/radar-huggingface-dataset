# softandsweet/roboflow-rf-detr-nano-bf16-rngd-fxbx

## Resumen

`softandsweet/roboflow-rf-detr-nano-bf16-rngd-fxbx` es un paquete de inferencia en BF16 del detector de objetos RF-DETR Nano de Roboflow, compilado y empaquetado para el acelerador NPU Furiosa RNGD mediante el runtime fxbX. No es un modelo de lenguaje: es un detector de objetos denso (pipeline `object-detection`) orientado a despliegue en hardware especifico, con pesos derivados de `Roboflow/rf-detr-nano` (commit `9f201577d9415f0378084748d27e68586e6b3600`, Apache-2.0).

El repositorio mantiene dos releases BF16. El mas reciente (`2026.4.0-bf16-384-dag3-fxbx1`) encadena tres unidades compiladas del SDK en un DAG ejecutado en el dispositivo, de modo que los tensores intermedios permanecen en la NPU. El resultado es un grafo neuronal de aproximadamente 3,8-4,1 ms por imagen (384x384, batch 1), unas 4,7-5 veces mas rapido que el release anterior, con un AP en COCO2017 val de 48,0377 frente a 48,0233 del modelo FP32 original.

Su relevancia radica en que demuestra una ruta de cuantizacion y compilacion a BF16 para NPUs Furiosa RNGD con perdida de precision practicamente nula en deteccion y una mejora de latencia de casi un orden de magnitud, manteniendo la matematica de coordenadas en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion (RF-DETR Nano, familia DETR con atencion deformable); ejecutado como DAG de 3 runnables del SDK en Furiosa RNGD |
| Parametros totales | no disponible (pesos originales `model.safetensors` de aproximadamente 122 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 384x384) |
| Tipos de cuantizacion | BF16 (matematica de coordenadas en FP32) |
| Idiomas soportados | no aplica (deteccion de objetos sobre imagenes; sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete `.fxbx` compilado (release actual); `model.safetensors` FP32 descargado aparte en el release anterior |

## Arquitectura y entrenamiento

El modelo base es RF-DETR Nano de Roboflow, un detector de objetos basado en transformer con atencion deformable y propuestas en dos etapas que refina cajas en FP32. En este paquete, la red se divide en tres runnables del SDK (backbone y propuestas, capa 0 del decoder, capa 1 del decoder y cabezas) ejecutados por el DAG de runnables de fxbX, lo que evita salidas de tensores intermedios a CPU.

La adaptacion tecnica clave consiste en reescribir el muestreo de atencion deformable como un producto matricial de pesos bilineales en lugar de `grid_sample`, ya que el compilador global del SDK no podia planificar ese operador. La matematica de coordenadas (embedding posicional sinusoidal, offsets de muestreo, propuestas en dos etapas y refinamiento final de cajas) se calcula en FP32; el resto de la red opera en BF16. Los pesos BF16 convertidos van incluidos en el paquete. No se documenta el numero de tokens de entrenamiento ni el dataset de preentrenamiento del modelo base; la evaluacion reportada se realiza sobre COCO2017 val (5.000 imagenes). No se menciona RLHF, DPO ni tecnicas de alineacion, al no ser un modelo generativo de texto.

## Capacidades

- Deteccion de objetos en imagenes con salida de cajas `box_xyxy` en pixeles originales, etiqueta de clase, `class_id` y puntuacion de confianza.
- Entrada de imagen de tamano arbitrario, redimensionada internamente al perfil fijo de 384x384.
- Postprocesado configurable: umbral de confianza (`threshold`, rango 0..1) y numero maximo de detecciones (`top_k`, rango 1..300).
- Inferencia por lotes de tamano 1 (`batch 1`).
- Servicio HTTP local mediante `fxbx serve` con endpoint `POST /predict`, que recibe la ruta absoluta de una imagen en el host servidor.
- Ejecucion con validacion de consumidor limpio (`forge_fxbex.runtime_checks`), sin recompilacion y sin fallback a CPU del SDK; traza oficial con 8 tareas en NPU y 0 eventos de ruta CPU.
- No dispone de endpoint de subida de imagenes; la imagen debe existir en el host de servicio.
- No se proporciona hook de ejecucion para LoRA del detector.

## Casos de uso

- Inspeccion visual en linea: el modelo puede procesar imagenes a 384x384 en aproximadamente 4 ms de grafo neuronal, adecuado para inspeccion industrial o control de calidad en cadenas con requisitos de baja latencia sobre acelerador Furiosa RNGD.
- Vigilancia y analitica de video: con una mediana de 13,03 ms por peticion HTTP en una muestra de 512x512 (p95 de 41,97 ms), es viable procesar flujos de camaras en servidores con NPU dedicada.
- Servicio de deteccion en red interna: el endpoint `POST /predict` de `fxbx serve` permite integrar la deteccion en aplicaciones existentes que ya tengan las imagenes en disco en el host de inferencia.
- Prototipado de despliegues en NPU: sirve como referencia reproducible de compilacion BF16 con DAG de runnables para equipos que porten otros detectores a Furiosa RNGD.
- Monitorizacion de escenas con postprocesado ajustable: el control de `threshold` y `top_k` permite adaptar el equilibrio entre sensibilidad y carga de postprocesado segun el caso.
- Evaluacion comparativa de cuantizacion: util para medir el impacto de BF16 frente al FP32 original con una diferencia de AP de +0,0144 puntos en COCO2017 val, como base para decidir estrategias de cuantizacion en produccion.
- Deteccion en aplicaciones con restricciones de licencia permisiva: al ser Apache-2.0, puede embeberse en productos comerciales sin obligaciones de apertura de codigo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| COCO2017 val AP (5.000 imagenes, maxDets 100) | 48,0377 (FP32 original: 48,0233; +0,0144) |
| COCO2017 val AP50 | 67,1306 (FP32 original: 67,1124) |
| Latencia de grafo neuronal (release actual, 384x384, batch 1) | 3,826-4,082 ms (release anterior: 18,976-18,996 ms) |
| Latencia HTTP residente (muestra 512x512, mediana) | 13,03 ms; p95 41,97 ms |
| Release anterior (`merged86`) | 18,79 ms; AP 47,9804 (-0,0429 frente a FP32) |
| Aceleracion frente a FP32 emparejado | aproximadamente 4,7-5x (release actual); aproximadamente 11,04x (release anterior) |

Los datos de latencia excluyen la primera llamada, tres calentamientos, preprocesado y postprocesado de imagen, y carga. La evaluacion de calidad es una unica medida, no una garantia.

## Requisitos de hardware

- Acelerador obligatorio: NPU Furiosa RNGD; el paquete no incluye las librerias del SDK.
- Entorno probado: Python 3.11.18, Furiosa Torch/TCC 2026.4.0, Torch 2.10.0+cpu, fxbX 0.10.2.
- VRAM estimada: no disponible (no se documenta huella de memoria; el repo ocupa 0,2 GB).
- GPU recomendadas: no aplica; el paquete `.fxbx` esta compilado para RNGD y no se indica ruta de ejecucion en GPU convencional.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte en RTX 4090 u otras GPU.
- Opciones de despliegue: `fxbx run RF-DETR-Nano-BF16 --sample` para ejecucion de ejemplo y `fxbx serve Roboflow/rf-detr-nano@2026.4.0-bf16-384-dag3-fxbx1 --port 8000` para servicio HTTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Consideracion de entorno: si una configuracion de fxbX apunta a otro interprete, debe exportarse `FXBEX_WORKER_PYTHON` con la ruta del interprete activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `softandsweet/roboflow-rf-detr-nano-bf16-rngd-fxbx` (este) | no disponible (~122 MB en safetensors) | 384x384 fijo | COCO2017 val AP 48,0377; 3,8-4,1 ms en NPU | Apache-2.0 | Hugging Face (paquete `.fxbx`) |
| `Roboflow/rf-detr-nano` (FP32) | no disponible (~122 MB) | 384x384 | COCO2017 val AP 48,0233 en CPU | Apache-2.0 | Hugging Face |
| `softandsweet/roboflow-rf-detr-nano-rngd-fxbx` (FP32 en RNGD) | no disponible | 384x384 | comparativa directa frente a la version BF16 | Apache-2.0 | Hugging Face |
| Release anterior `2026.4.0-bf16-384-merged86-fxbx1` | no disponible | 384x384 | AP 47,9804; 18,79 ms | Apache-2.0 | Hugging Face (mismo repo) |

No se dispone de datos de otros detectores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware Furiosa RNGD y del SDK Furiosa Torch/TCC 2026.4.0 y fxbX 0.10.2; el paquete no incluye librerias del SDK y no se documenta ruta alternativa en GPU o CPU.
- Entrada fija a 384x384: imagenes de mayor resolucion se redimensionan, lo que puede degradar la deteccion de objetos pequenos.
- No hay endpoint de subida de imagenes; la imagen debe residir en el host del servicio, lo que condiciona arquitecturas de despliegue.
- No se proporciona hook de ejecucion para LoRA del detector, por lo que no es posible aplicar adaptadores sin recompilar.
- El rendimiento HTTP depende de otra carga en el servidor; la mediana y el p95 reportados son de una unica muestra.
- La evaluacion de calidad es una sola medida en COCO2017 val y no constituye garantia de rendimiento en dominios distintos.
- El release anterior no cumple un criterio estricto de no reduccion de AP (-0,0429 puntos), por lo que debe preferirse el release actual si la precision es critica.
- No existen datos de sesgos, alucinacion o multilingue aplicables, al tratarse de un detector de objetos y no de un modelo de lenguaje.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones estandar de atribucion y aviso de cambios, que figuran en `licenses/NOTICE.txt`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/softandsweet/roboflow-rf-detr-nano-bf16-rngd-fxbx
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano (commit `9f201577d9415f0378084748d27e68586e6b3600`)
- Distribucion FP32 en RNGD: https://huggingface.co/softandsweet/roboflow-rf-detr-nano-rngd-fxbx
- Guia de uso del release actual: https://huggingface.co/softandsweet/roboflow-rf-detr-nano-bf16-rngd-fxbx/blob/main/releases/2026.4.0-bf16-384-dag3-fxbx1/e265ea22a0e08fb313acc53d8be50e6495f83c5bc237dd3b48fa2cd6a06a09f5/USAGE.md
- Descarga del paquete actual: https://huggingface.co/softandsweet/roboflow-rf-detr-nano-bf16-rngd-fxbx/resolve/9a334701db7f7456b2f0157e830376df9db1a196/releases/2026.4.0-bf16-384-dag3-fxbx1/e265ea22a0e08fb313acc53d8be50e6495f83c5bc237dd3b48fa2cd6a06a09f5/RF-DETR-Nano-BF16.fxbx
- Guia de uso del release anterior: https://huggingface.co/softandsweet/roboflow-rf-detr-nano-bf16-rngd-fxbx/blob/main/releases/2026.4.0-bf16-384-merged86-fxbx1/ccf62616012ae4264da6a5eddc8e3a7ed39e5452c1d2aa02888186ac6b880e02/USAGE.md
- Descarga del release anterior: https://huggingface.co/softandsweet/roboflow-rf-detr-nano-bf16-rngd-fxbx/resolve/cdc01a8ad888126e97a66f2d36926403189638fd/releases/2026.4.0-bf16-384-merged86-fxbx1/ccf62616012ae4264da6a5eddc8e3a7ed39e5452c1d2aa02888186ac6b880e02/RF-DETR-Nano-BF16.fxbx
