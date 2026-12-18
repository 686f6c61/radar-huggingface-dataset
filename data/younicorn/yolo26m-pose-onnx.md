# Younicorn/yolo26m-pose-ONNX

## Resumen

Younicorn/yolo26m-pose-ONNX es un paquete de grafos ONNX exportados a partir del modelo de estimacion de pose `yolo26m-pose.pt` de Ultralytics, publicado por el usuario Younicorn en Hugging Face. El repositorio agrupa varias precisiones del mismo modelo con el objetivo de que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js y entornos web) pueda cargarlas directamente sin depender del framework original.

El modelo resuelve la tarea de deteccion de puntos clave (keypoint detection), orientada a estimacion de pose humana: localiza personas en una imagen y predice las coordenadas de sus articulaciones. El repositorio incluye los pesos en formato ONNX con pesos externos (`*.onnx_data`), lo que permite cargas mas ligeras y compatibilidad amplia en navegador mediante WebGPU y WASM.

Su relevancia actual radica en la portabilidad: al estar exportado a ONNX y validado en GPU y CPU, se puede desplegar en entornos de produccion heterogeneos, incluidos clientes web, sin necesidad de reexportar el modelo original. El tamano del repositorio es de aproximadamente 0,2 GB y la licencia es AGPL-3.0, heredada del modelo base de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base YOLO pose de Ultralytics; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo base es `yolo26m-pose.pt`, distribuido por Ultralytics, y el repositorio contiene sus grafos ONNX exportados en dos precisiones: `fp32` (pesos y computo en float32) y `fp16` (pesos y computo en float16). Los grafos se organizan como `onnx/{component}_{precision}.onnx`, con los pesos externos almacenados en archivos `*.onnx_data` adyacentes.

Los datos de entrenamiento, el numero de tokens o imagenes, la composicion del dataset y si hubo tecnicas de ajuste como RLHF o DPO no estan disponibles en la informacion proporcionada. Tampoco se detallan innovaciones tecnicas concretas del exportador mas alla de la propia conversion a ONNX y la verificacion de fidelidad frente al grafo float32 de referencia.

## Capacidades

- Deteccion de puntos clave (keypoint detection) sobre imagenes, orientada a estimacion de pose humana.
- Inferencia en GPU mediante el proveedor CUDA de ONNX Runtime.
- Inferencia en CPU para las precisiones preparadas para ello.
- Ejecucion en navegador mediante ONNX Runtime Web con WebGPU (requiere onnxruntime-web 1.30 o superior) y WASM.
- Carga directa desde programas ONNX Runtime en Python, C++, C# y transformers.js.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Estimacion de pose en aplicaciones web: el grafo `fp16` (44 MB) puede cargarse en el navegador con onnxruntime-web 1.30 o superior usando el proveedor WebGPU, lo que permite estimar poses en cliente sin enviar imagenes a un servidor.
- Analisis de video deportivo: el modelo procesa imagenes a 45,0 imagenes/s en GPU (fp32) y 40,7 imagenes/s (fp16) sobre una RTX 4070 Ti, suficiente para seguimiento de pose en tiempo real en flujos de video.
- Control de calidad ergonomico en entornos industriales: la deteccion de articulaciones permite evaluar posturas de trabajadores en cadenas de montaje; el despliegue en CPU con fp32 o fp16 evita depender de GPU en planta.
- Aplicaciones de realidad aumentada y filtros: la inferencia en navegador con WASM o WebGPU habilita efectos que siguen el cuerpo del usuario sin backend dedicado.
- Prototipado e integracion en pipelines existentes: al ser ONNX, el modelo se integra en servicios C++, C# o Python que ya usen ONNX Runtime, sin necesidad de instalar PyTorch ni Ultralytics.
- Analisis de interaccion persona-objeto en investigacion: la salida de puntos clave sirve como entrada para modelos posteriores de reconocimiento de acciones o biomecanica, con la ventaja de que el grafo fp32 actua como referencia de fidelidad.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se resumen a continuacion. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). El tamano es lo que carga un programa (un decoder combinado o su par dividido, no ambos).

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 87 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 45,0 imagenes/s (GPU) | 561 MB |
| fp16 | 44 MB | GPU, CPU, WebGPU, WASM | vision coco-pose: fidelidad 100,00 % | 40,7 imagenes/s (GPU) | 389 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP o precisión de keypoints) en la informacion disponible. La model card indica que las variantes que perdian calidad o no aportaban mejora fueron eliminadas y no se listan.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona VRAM especifica; la model card indica memoria del proceso de 561 MB para fp32 y 389 MB para fp16 en carga ligera (un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas).
- GPU recomendadas: las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB); no se listan otras GPU recomendadas.
- Cabe en GPU de consumo: si, segun las mediciones en RTX 4070 Ti; el consumo de memoria del proceso (389-561 MB) es compatible con GPU de gama media y baja.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador, onnxruntime-web 1.30 o superior con WebGPU (`executionProviders: ["webgpu"]`) o WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 45,0 imagenes/s en GPU para fp32 y 40,7 imagenes/s en GPU para fp16; no se publican cifras de CPU ni de WebGPU/WASM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia, el propio modelo base `yolo26m-pose.pt` de Ultralytics es el origen del que se exportan estos grafos ONNX, pero no se incluyen metricas comparativas frente a otras alternativas de estimacion de pose.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que use el modelo; es un caveat importante para uso comercial y para integracion en productos propietarios. La licencia se hereda del modelo base de Ultralytics.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de detecciones erroneas de keypoints en imagenes con oclusion, baja resolucion o poses atipicas; no se documentan tasas de error.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin capacidades linguisticas.
- Compatibilidad web: la model card advierte de que el import `onnxruntime-web` simple mantiene el proveedor WebGPU antiguo, con el que algunos grafos `fp16` dan salidas incorrectas; es necesario onnxruntime-web 1.30 o superior importando `onnxruntime-web/webgpu`.
- Memoria: las cifras de memoria corresponden a carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Precisiones no disponibles: solo se publican fp32 y fp16; las variantes que perdian calidad o no aportaban mejora fueron eliminadas.
- Datos incompletos: no se documentan parametros, arquitectura interna, datos de entrenamiento ni metricas de precision de keypoints, lo que dificulta evaluar el modelo frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26m-pose-ONNX
- Modelo base YOLO pose de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-pose.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/
- ONNX Runtime Web (documentacion de WebGPU): no se proporciona enlace especifico en la informacion disponible.
