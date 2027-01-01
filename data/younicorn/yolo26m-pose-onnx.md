# Younicorn/yolo26m-pose-ONNX

## Resumen

Younicorn/yolo26m-pose-ONNX es un paquete de grafos ONNX exportados a partir del modelo Ultralytics `yolo26m-pose.pt`, orientado a la deteccion de keypoints (estimacion de pose humana). Lo publica el usuario Younicorn en Hugging Face y su objetivo es ofrecer el modelo listo para ejecutarse en cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) sin depender del ecosistema completo de Ultralytics.

Es relevante porque consolida en un solo repositorio las precisiones `fp32` y `fp16` con sus pesos externos (`*.onnx_data`), facilitando el despliegue en entornos muy heterogeneos: desde servidores con GPU CUDA hasta navegadores mediante WebGPU o WASM (requiere onnxruntime-web 1.30 o superior). El tamano total del repositorio es de 0,2 GB.

No se dispone de informacion sobre arquitectura interna, parametros o dataset de entrenamiento en la documentacion proporcionada; el modelo es una exportacion ONNX de un checkpoint preentrenado de Ultralytics, no un entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX del checkpoint `yolo26m-pose.pt` de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de vision/keypoint-detection, no es un LLM) |
| Tipos de cuantizacion | fp32, fp16 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del checkpoint original `yolo26m-pose.pt`. El repositorio contiene exclusivamente grafos ONNX exportados del modelo de Ultralytics, con dos precisiones disponibles (`fp32` y `fp16`), cada una con sus pesos externos adyacentes (`*.onnx_data`). El modelo se distribuye para inferencia, sin codigo de entrenamiento, sin dataset declarado y sin detalles sobre el procedimiento de produccion del checkpoint original.

El autor indica que las variantes que perdian calidad o no aportaban ganancias fueron eliminadas, de modo que solo se publican las dos precisiones mencionadas, ademas del grafo `fp32` de referencia a partir del cual se construyen las demas.

## Capacidades

- Deteccion de keypoints (estimacion de pose humana) sobre imagenes, con salida de clusters de keypoints segun la pipeline `keypoint-detection`.
- Inferencia en GPU con provider CUDA de ONNX Runtime (rendimiento medido: 45,0 imagenes/s en fp32 y 40,7 imagenes/s en fp16 sobre una RTX 4070 Ti).
- Inferencia en CPU con ONNX Runtime (precisones "hechas para ello" segun la model card; no se publican cifras de velocidad en CPU).
- Ejecucion en navegador mediante WebGPU (usando `onnxruntime-web/webgpu` 1.30+ y `executionProviders: ["webgpu"]`) y via WASM.
- Integracion en programas ONNX Runtime en Python, C++, C# y transformers.js.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, coherente con que el pipeline es de vision.

## Casos de uso

- Analisis de video para estimacion de pose en tiempo real: con 45 imagenes/s en fp32 sobre GPU consumer, el grafo puede procesar flujos de video a 30 fps en un solo hilo de inferencia sin necesidad de frameworks adicionales.
- Aplicaciones web de fitness o rehabilitacion: ejecutando el grafo `fp16` (44 MB) con WebGPU o WASM en el navegador, se pueden detectar poses del usuario sin enviar imagenes al servidor.
- Integracion en pipelines de vision en produccion: al cargarse directamente en ONNX Runtime (Python o C++), se puede incrustar en servicios existentes sin dependencia del SDK de Ultralytics, reduciendo la huella del entorno.
- Sistemas embebidos con CPU: el grafo `fp16` y el soporte WASM permiten ejecutar la deteccion en dispositivos sin GPU dedicada, siempre que ONNX Runtime tenga backend disponible.
- Prototipado en C# o .NET: la disponibilidad de grafos ONNX permite consumir el modelo desde aplicaciones de escritorio .NET sin reentrenar ni convertir pesos.
- Investigacion sobre keypoint detection: disponer de las versiones `fp32` y `fp16` con fidelidad medida permite comparar el impacto de la precision numerica en el rendimiento final del detector.
- Educacion y demos en navegador: transformers.js y onnxruntime-web 1.30+ habilitan demos de estimacion de pose sin backend.

## Benchmarks y rendimiento

La informacion proporcionada no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, COCO mAP, etc.). El autor publica metricas operativas de las precisiones:

| Precision | Tamano | Plataformas | Calidad | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp32` | 87 MB | GPU, CPU, WebGPU, WASM | referencia (fidelidad a fp32) | referencia | 45,0 imagenes/s (GPU) | 561 MB |
| `fp16` | 44 MB | GPU, CPU, WebGPU, WASM | coco-pose: fidelidad 100,00 % | 1,000 | 40,7 imagenes/s (GPU) | 389 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con Intel i7-8700K y ONNX Runtime 1.29. La fidelidad se define como la similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = identicas). La memoria indicada corresponde al consumo en carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

No se han publicado resultados de benchmarks estandar de deteccion (por ejemplo, mAP sobre COCO) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se reporta VRAM dedicada, pero el consumo total del proceso es de 561 MB con `fp32` y 389 MB con `fp16` en condiciones de carga ligera.
- GPU recomendadas: el autor midio sobre NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA y ONNX Runtime CUDA es compatible en principio, aunque no se publican pruebas en otros modelos.
- Ejecucion en GPU consumer: si, el modelo cabe en la RTX 4070 Ti usada en las mediciones; el consumo de 389-561 MB sugiere que cabria en GPUs consumer con 4 GB o mas, aunque no se aportan pruebas.
- Ejecucion en CPU: soportada por ONNX Runtime en CPU; no se publican velocidades para ese escenario.
- Ejecucion en navegador: WebGPU con onnxruntime-web 1.30+ y WASM con cualquiera de las importaciones disponibles.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web (WebGPU/WASM). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: 45,0 imagenes/s en GPU con `fp32` y 40,7 imagenes/s con `fp16` (RTX 4070 Ti, ONNX Runtime 1.29).

## Comparativa con modelos similares

La informacion proporcionada no incluye modelos comparables de la misma categoria ni resultados de benchmarks que permitan situarlo frente a alternativas. Se indica, por tanto, **no disponible**.

## Limitaciones y advertencias

- Licencia AGPL-3.0: hereda la licencia del `yolo26m-pose.pt` de Ultralytics. Implica obligaciones copyleft para uso en red y puede no ser adecuada para productos propietarios cerrados sin revision legal.
- No se documenta el dataset de entrenamiento ni la composicion del mismo, lo que impide evaluar sesgos conocidos por genero, edad, tono de piel o contexto cultural.
- Riesgo de alucinacion en keypoints: al no publicarse metricas mAP ni tasas de fallo sobre COCO u otros conjuntos, no se puede cuantificar la fiabilidad de las detecciones.
- No hay idiomas soportados porque el modelo no es de lenguaje natural; la fila del apartado de idiomas queda como "no disponible" por ese motivo.
- En navegador, el uso de WebGPU con `onnxruntime-web` 1.30+ es requisito: la importacion `onnxruntime-web` sin `/webgpu` usa el provider WebGPU antiguo y puede producir salidas incorrectas con algunos grafos `fp16`.
- El repositorio solo publica las precisiones `fp32` y `fp16`; cuantizaciones como INT8 no estan disponibles.
- El tamano del repo es de 0,2 GB pero los pesostienen un peso en disco menor por precision; conviene revisar que se descarga (grafo + `*.onnx_data` asociado).
- No se proporcionan datos sobre latencia en CPU ni sobre comportamiento en lotes grandes.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-pose-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-pose.pt
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
