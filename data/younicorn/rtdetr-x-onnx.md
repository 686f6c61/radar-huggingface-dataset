# Younicorn/rtdetr-x-ONNX

## Resumen

Younicorn/rtdetr-x-ONNX es un repositorio de grafos ONNX derivados del modelo RT-DETR-X (Real-Time Detection Transformer, variante extra-large) publicado por Ultralytics. El autor, Younicorn, empaqueta en un unico repositorio distintas precisiones del modelo listas para ejecutarse con cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js), sin necesidad de framework de entrenamiento. El modelo resuelve deteccion de objetos en tiempo real con arquitectura transformer end-to-end, eliminando la necesidad de NMS posterior.

El repositorio se centra en la portabilidad y el despliegue eficiente: incluye precisiones fp16 (133 MB) e int16 (236 MB, con activaciones int16 y pesos int8, esquema A16W8). El paquete completo ocupa 0,6 GB e incluye pesos externos junto a los grafos. La relevancia actual radica en que permite ejecutar un detector transformer de ultima generacion en GPU, CPU, NPU, WebNN y WASM, incluyendo navegador con onnxruntime-web 1.30 o superior.

La licencia es AGPL-3.0, heredada del checkpoint original de Ultralytics, lo que condiciona su uso en productos propietarios. El modelo no incluye idiomas ni capacidades de texto: es puramente de vision por computador para deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-X (Real-Time Detection Transformer, transformer end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | fp16 (float16), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (modelo de deteccion de objetos, sin idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es RT-DETR-X, un detector de objetos basado en transformer que combina un backbone convolucional con un decoder transformer para producir predicciones directas de cajas y clases sin post-procesamiento NMS. La variante "x" corresponde a la escala extra-large del checkpoint original de Ultralytics (`rtdetr-x.pt`).

El repositorio no entrena el modelo: exporta el checkpoint a grafos ONNX en dos precisiones. La precision fp16 usa pesos y computo en float16; la int16 emplea activaciones int16 con pesos int8 (A16W8), orientada a NPU, CPU, WebNN y WASM. Los grafos float32 de referencia se usan para construir las variantes pero no se publican. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o proceso de ajuste del checkpoint original en la informacion proporcionada.

## Capacidades

- Deteccion de objetos en imagenes (pipeline object-detection).
- Inferencia end-to-end sin NMS posterior, propia de la arquitectura RT-DETR.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte en navegador con WebGPU y WASM (onnxruntime-web 1.30 o superior).
- Ejecucion en GPU (CUDA), CPU, NPU y WebNN segun la precision.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de servidor: el grafo fp16 alcanza 31,1 imagenes/s en una RTX 4070 Ti, adecuado para analisis de video con baja latencia.
- Despliegue en navegador sin backend: la precision fp16 corre en WASM/WebGPU con onnxruntime-web 1.30 o superior, permitiendo deteccion en cliente sin enviar imagenes al servidor.
- Vision en dispositivos edge con NPU: la precision int16 (A16W8) esta pensada para NPU, CPU, WebNN y WASM, con 236 MB de tamano.
- Integracion en pipelines C++ o C#: los grafos ONNX se cargan directamente desde cualquier runtime ONNX, sin dependencias de PyTorch.
- Sistemas de vigilancia y conteo de objetos: la salida end-to-end sin NMS simplifica el post-procesamiento en produccion.
- Prototipado rapido con transformers.js: el modelo se integra en aplicaciones JavaScript sin conversiones adicionales.
- Analisis de imagenes en entornos con memoria limitada: fp16 ocupa 491 MB en proceso bajo carga ligera, viable en GPUs consumer de 12 GB.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 133 MB | GPU, CPU, WASM | coco-val f1 66,85 %; agreement 99,37 % | 31,1 imagenes/s (GPU) | 491 MB |
| int16 | 236 MB | NPU, CPU, WebNN, WASM | coco-val f1 67,05 %; agreement 98,48 % | no disponible | no disponible |

La "fidelity" se mide como similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = identico). La velocidad y memoria no medidas en las condiciones propias de cada precision aparecen vacias en la model card.

## Requisitos de hardware

- VRAM estimada: 491 MB en fp16 bajo carga ligera; int16 no reportado.
- GPU recomendadas: RTX 4070 Ti (12 GB) medida por el autor; cualquier GPU con CUDA y al menos ~1 GB libre para fp16.
- Cabe en GPU consumer: si, en fp16 con 491 MB de memoria de proceso.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ para WebGPU/WASM, WebNN para NPU.
- Latencia y throughput: 31,1 imagenes/s en GPU con fp16 (RTX 4070 Ti); int16 sin dato de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rtdetr-x-ONNX | no disponible | no aplica | coco-val f1 66,85 % (fp16) | AGPL-3.0 | Hugging Face, ONNX |
| Younicorn/rtdetr-l-ONNX | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face, ONNX |
| deepghs/yolos (rtdetr-x ONNX) | no disponible | no aplica | no disponible | no disponible | Hugging Face, ONNX |

La comparativa se limita a variantes del mismo modelo y exportaciones ONNX de RT-DETR; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan al uso comercial en productos propietarios; debe revisarse antes de integrar en produccion.
- Modelo exclusivamente de vision: no procesa texto ni mantiene contexto conversacional.
- No se publican los grafos float32 de referencia, solo fp16 e int16.
- La precision int16 no tiene datos de velocidad ni memoria medidos en sus condiciones propias.
- El rendimiento reportado (31,1 imagenes/s) corresponde a una RTX 4070 Ti; en hardware inferior la velocidad sera menor.
- Riesgo de sesgos y alucinaciones de deteccion inherente al checkpoint original de Ultralytics, no evaluado en la model card.
- El repositorio tiene 82 descargas y 0 likes; validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/rtdetr-x-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/rtdetr-x.pt
- Repositorio relacionado (rtdetr-l-ONNX): https://huggingface.co/Younicorn/rtdetr-l-ONNX
- Exportacion ONNX alternativa: https://huggingface.co/deepghs/yolos
- Despliegue ONNXRuntime RT-DETR (C++/Python): https://github.com/CVHub520/rtdetr-onnxruntime-deploy
