# Younicorn/rtdetr-l-ONNX

## Resumen

rtdetr-l-ONNX es un repositorio de grafos ONNX del modelo RT-DETR-L (Real-Time Detection Transformer, variante large) de Ultralytics, publicado por el usuario Younicorn. No es un modelo entrenado desde cero, sino una conversión y cuantización del checkpoint oficial `rtdetr-l.pt` de Ultralytics a formato ONNX, con tres precisiones disponibles (fp32, fp16 e int16) en un mismo repositorio. Resuelve el problema de desplegar un detector de objetos transformer en entornos donde no se puede usar PyTorch: ONNX Runtime en Python, C++, C#, navegador (WebGPU/WASM) o aceleradores NPU.

El modelo es relevante porque RT-DETR es un detector end-to-end sin NMS (non-maximum suppression) que compite con la familia YOLO en velocidad y precisión, y esta conversión permite ejecutarlo en el navegador con onnxruntime-web 1.30 o superior. El repositorio ocupa 0,5 GB e incluye los grafos con pesos externos (`*.onnx_data`). La licencia es AGPL-3.0, heredada del checkpoint original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-L (Real-Time Detection Transformer, detector end-to-end sin NMS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (modelo de deteccion de objetos, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

RT-DETR es un detector de objetos basado en transformer (DETR-like) que elimina la necesidad de NMS mediante consultas de objeto (object queries) y matching bipartito durante el entrenamiento. La variante L (large) es la de mayor capacidad de la familia RT-DETR de Ultralytics. El repositorio no documenta el entrenamiento del modelo original: los datos de entrenamiento, número de tokens o imágenes, composición del dataset y si hubo etapas de refinamiento no están disponibles en la información proporcionada.

La innovación técnica de esta publicación concreta es la conversión a ONNX con tres precisiones y la publicación de pesos externos junto a los grafos. Según la model card, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales, con valores de 98,85 % para fp16 y 98,49 % para int16.

## Capacidades

- Deteccion de objetos en imagenes (pipeline `object-detection`), con salida end-to-end sin NMS.
- Ejecucion en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecucion en navegador con onnxruntime-web 1.30 o superior (import `onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`).
- Ejecucion en NPU y WebNN con la precision int16.
- Carga directa desde Python, C++, C# y transformers.js.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Deteccion de objetos en el navegador: usar el grafo fp16 o int16 con onnxruntime-web y WebGPU para detectar objetos en imagenes o video capturado por la camara sin enviar datos al servidor, con 34,5 imagenes/s en GPU segun la model card.
- Procesamiento por lotes en servidor con ONNX Runtime CUDA: desplegar el grafo fp32 en una GPU para pipelines de analisis de imagenes, con 33,8 imagenes/s medidos en una RTX 4070 Ti.
- Aplicaciones de escritorio en C# o C++: integrar el grafo ONNX en aplicaciones nativas sin dependencia de PyTorch, usando ONNX Runtime como runtime de inferencia.
- Despliegue en dispositivos con NPU o aceleradores WebNN: emplear la variante int16 (A16W8) para reducir el consumo de memoria y aprovechar aceleradores de bajo consumo.
- Sistemas de videovigilancia o conteo de objetos: el modelo end-to-end sin NMS simplifica el postprocesado y reduce la latencia en pipelines en tiempo real.
- Prototipado rapido en entornos sin GPU: ejecutar la variante fp16 o int16 en CPU con WASM para validar detecciones antes de pasar a produccion.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 131 MB | GPU, CPU, WebGPU, WASM | COCO-val F1 65,35 % | 33,8 img/s (GPU) | 541 MB |
| fp16 | 66 MB | GPU, CPU, WASM | COCO-val F1 65,48 %; acuerdo con fp32 98,85 % | 34,5 img/s (GPU) | 393 MB |
| int16 | 106 MB | NPU, CPU, WebNN, WASM | COCO-val F1 65,20 %; acuerdo con fp32 98,49 % | no disponible | no disponible |

La fidelidad se define como la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales. La memoria indicada corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada para inferencia: 541 MB de memoria de proceso con fp32 en carga ligera; 393 MB con fp16. No se publica el consumo de VRAM de int16.
- GPU recomendadas: los datos se midieron en una RTX 4070 Ti (12 GB); el modelo cabe holgadamente en cualquier GPU consumer con más de 1 GB de VRAM libre.
- Compatibilidad con GPU consumer: sí, cabe en GPUs consumer de gama media y baja, así como en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, CUDA), onnxruntime-web 1.30 o superior (WebGPU y WASM), WebNN y NPU para int16.
- Latencia y throughput: 33,8 imagenes/s con fp32 y 34,5 imagenes/s con fp16 en GPU (RTX 4070 Ti); no se publican datos de latencia ni throughput para int16 ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rtdetr-l-ONNX (este) | no disponible | no aplica | COCO-val F1 65,35 % (fp32) | AGPL-3.0 | ONNX en Hugging Face |
| RT-DETR-L original (Ultralytics) | no disponible | no aplica | referencia del que deriva este | AGPL-3.0 | checkpoint `.pt` en Ultralytics |
| Otros detectores YOLO de Ultralytics | no disponible | no aplica | no disponible en esta informacion | AGPL-3.0 | checkpoints en Ultralytics |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa con otras alternativas no está disponible.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios de red puede obligar a liberar el código fuente; revisar antes de integrar en productos propietarios.
- No se documentan sesgos del modelo; al ser un detector entrenado sobre COCO, su rendimiento en dominios fuera de distribución (imágenes médicas, satelitales, etc.) no está garantizado.
- Riesgo de falsos positivos y negativos inherente a la detección de objetos; la métrica publicada es F1 sobre COCO-val, no precisión ni recall desglosados.
- La variante int16 no tiene datos de velocidad ni memoria publicados, por lo que su rendimiento real en NPU o WebNN no está verificado en la información disponible.
- Los grafos usan pesos externos (`*.onnx_data`); es necesario cargar ambos archivos juntos y no solo el `.onnx`.
- En navegador, WebGPU requiere onnxruntime-web 1.30 o superior; versiones anteriores no son compatibles.
- No hay información sobre idiomas ni capacidades lingüísticas porque el modelo no las tiene.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/rtdetr-l-ONNX
- Checkpoint original RT-DETR-L de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/rtdetr-l.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
