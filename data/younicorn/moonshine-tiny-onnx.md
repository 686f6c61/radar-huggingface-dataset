# Younicorn/moonshine-tiny-ONNX

## Resumen

`Younicorn/moonshine-tiny-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático de voz `UsefulSensors/moonshine-tiny`, publicada por el usuario Younicorn. El repositorio reúne en un único paquete el grafo de referencia en float32 junto con cuatro variantes cuantizadas (fp16, fp8, int16 y una cuantización dinámica propia de 4,5 bits denominada `yd-q4sf16`), todas ellas cargables directamente desde cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, ONNX Runtime Web).

El valor diferencial de esta ficha no está en el modelo base, sino en el empaquetado: permite ejecutar un sistema de transcripción de voz en entornos muy limitados (navegador con WebGPU o WASM, CPU sin GPU, NPU) con pesos de entre 45 MB y 109 MB y una huella de memoria de proceso entre 389 MB y 575 MB. El modelo base está orientado exclusivamente al inglés y se distribuye bajo licencia MIT, lo que facilita su integración en productos comerciales.

Al tratarse de una conversión y no de un modelo entrenado desde cero, las capacidades, la arquitectura y los datos de entrenamiento son los heredados de `moonshine-tiny`; esta ficha documenta ambos niveles, indicando explícitamente qué datos provienen de la model card de la conversión y cuáles no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: moonshine-tiny) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (dinamica, 4,5 bits de media) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (pesos externos en ficheros `*.onnx_data`) |
| Tarea | automatic-speech-recognition |
| Libreria | onnx |
| Tamano del repositorio | 0,7 GB |
| Modelo base | UsefulSensors/moonshine-tiny |
| Descargas / likes | 84 / 0 |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base `moonshine-tiny` ni sus datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si se documenta es la topologia de la conversion: el repositorio expone un grafo de referencia en float32 del que derivan las demas precisiones, con pesos almacenados en ficheros externos `*.onnx_data` junto a cada `onnx/{componente}_{precision}.onnx`. El decoder puede cargarse como grafo unificado o como par dividido, y el tamano reportado corresponde a una de esas dos opciones, no a ambas.

La innovacion tecnica de esta publicacion es la precision `yd-q4sf16` ("Youni Dynamic"), una cuantizacion dinamica de 4,5 bits de media con computo en float16, que reduce el peso a 45 MB frente a los 109 MB del grafo fp32. Las variantes que perdian calidad o no aportaban ganancia fueron descartadas por el autor y no aparecen listadas. La fidelidad de cada variante se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1,0 = identico).

## Capacidades

- Reconocimiento automatico de voz (ASR) en ingles, con salida de transcripcion.
- Ejecucion multirruntime: cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en navegador mediante WebGPU y WASM con `onnxruntime-web` 1.30 o superior.
- Ejecucion en CPU sin GPU (precisones fp32, fp16, int16 y yd-q4sf16) y en NPU (int16, WebNN).
- Ejecucion en GPU con CUDA (fp32, fp16, fp8, yd-q4sf16) y en TensorRT (fp8).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de pensamiento; el modelo es exclusivamente de transcripcion.

## Casos de uso

- Transcripcion en el navegador sin backend: cargando el grafo `yd-q4sf16` (45 MB) con `onnxruntime-web` 1.30+ y el proveedor WebGPU, se puede transcribir audio de usuario directamente en el cliente, evitando enviar grabaciones a un servidor y reduciendo costes de infraestructura.
- Subtitulado offline en aplicaciones de escritorio: el grafo fp16 (55 MB) o yd-q4sf16 (45 MB) cabe en el instalador de una aplicacion de escritorio y se ejecuta en CPU, lo que permite generar subtitulos sin conexion en equipos sin GPU dedicada.
- Procesamiento por lotes en servidor con GPU: el grafo fp32 o fp16 sobre CUDA alcanza 25,8x y 25,6x tiempo real respectivamente, adecuado para transcribir grandes volumenes de grabaciones (por ejemplo, archivos de atencion al cliente) en pipelines batch.
- Despliegue en dispositivos de borde con NPU: la variante int16 (A16W8, fidelidad 1,000 respecto a float32) esta pensada para NPU, CPU, WebNN y WASM, lo que la hace apta para hardware embebido con acelerador de inferencia.
- Transcripcion de bajo consumo en movil o IoT: con 389-471 MB de memoria de proceso en carga ligera y velocidades superiores a 23x tiempo real en GPU, el modelo puede alimentar asistentes de voz locales con requisitos de memoria moderados.
- Servicio de transcripcion en TensorRT: la variante fp8 (47 MB, fidelidad 0,995, 27,4x tiempo real) esta orientada a TensorRT y CUDA, adecuada para maximizar throughput en servidores NVIDIA con cargas concurrentes.
- Integracion en pipelines de accesibilidad: transcripcion de audio a texto en herramientas de accesibilidad que se ejecutan en el propio dispositivo del usuario, aprovechando la licencia MIT para distribucion comercial.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor de la conversion y se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se expresa como WER en fleurs-en (menor es mejor) o como fidelidad coseno frente a float32 (1 = identico).

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en 13,27 % | 25,8x tiempo real (GPU) | 575 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en 13,12 % | 25,6x tiempo real (GPU) | 471 MB |
| fp8 | 47 MB | TensorRT, CUDA | fidelidad a float32 0,995 | 27,4x tiempo real | 389 MB |
| int16 | 109 MB | NPU, CPU, WebNN, WASM | fidelidad a float32 1,000 | no disponible | no disponible |
| yd-q4sf16 | 45 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en 15,52 % | 23,3x tiempo real (GPU) | 391 MB |

Notas de la model card: la velocidad y memoria de fp8 corresponden a su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16; la memoria es la del proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es el de un programa que carga un decoder unificado o su par dividido, no ambos. Las celdas vacias indican que esa precision no se midio en sus propias condiciones.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM de GPU; se publica memoria de proceso en carga ligera, entre 389 MB (fp8) y 575 MB (fp32).
- GPU recomendadas: la medicion de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; fp8 requiere TensorRT o CUDA.
- GPU de consumo: si, el modelo cabe holgadamente en cualquier GPU de consumo moderna; el propio autor lo midio en una RTX 4070 Ti y los pesos son de 45-109 MB.
- CPU: ejecutable en CPU (i7-8700K usado como referencia) en las precisiones fp32, fp16, int16 y yd-q4sf16.
- Navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior; con el import plano `onnxruntime-web` (proveedor WebGPU antiguo) las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos fp16 dan salidas incorrectas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, ONNX Runtime Web (WebGPU/WASM), TensorRT (fp8), WebNN (int16).
- Latencia y throughput: 25,8x tiempo real (fp32, GPU), 25,6x (fp16, GPU), 27,4x (fp8, TensorRT), 23,3x (yd-q4sf16, GPU). No se publican cifras para CPU ni para int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad ASR | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-ONNX (yd-q4sf16) | no disponible | no disponible | WER fleurs-en 15,52 % | MIT | ONNX |
| Younicorn/moonshine-tiny-ONNX (fp16) | no disponible | no disponible | WER fleurs-en 13,12 % | MIT | ONNX |
| UsefulSensors/moonshine-tiny | no disponible | no disponible | no disponible en esta ficha | MIT | no disponible |
| Whisper tiny (referencia de categoria) | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | MIT | no disponible |

La comparacion con Whisper tiny se incluye solo como referencia de categoria (modelos ASR de ~40-100 MB); no se dispone en la informacion proporcionada de sus cifras de parametros, contexto, WER ni formato para una comparacion cuantitativa rigurosa. Frente al modelo base `UsefulSensors/moonshine-tiny`, la conversion ONNX anade cinco precisiones seleccionadas, pesos externos y soporte de ejecucion en navegador, a costa de un repositorio de 0,7 GB que contiene todas las variantes.

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); no hay soporte multilingue documentado.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada; en ASR el riesgo tipico es la insercion de texto inexistente en audio ruidoso o silencioso, pero no hay datos especificos para este modelo.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Perdida de calidad por cuantizacion: `yd-q4sf16` empeora el WER de 13,12-13,27 % a 15,52 % (unas 2,3-2,4 puntos), por lo que no es adecuada si la precision de transcripcion es critica; para esos casos usar fp16 o fp32.
- Compatibilidad en navegador: con el import plano `onnxruntime-web` (proveedor WebGPU antiguo) las capas de 8 bits de `yd-q4sf16` no cargan y algunos grafos fp16 producen salidas incorrectas; es obligatorio `onnxruntime-web` 1.30+ y el import `onnxruntime-web/webgpu`.
- Memoria: las cifras publicadas son de carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia: MIT, permisiva para uso comercial, heredada de `UsefulSensors/moonshine-tiny`.
- Repositorio: 0,7 GB por contener todas las precisiones; en produccion conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
