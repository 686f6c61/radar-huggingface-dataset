# Younicorn/rf-detr-seg-large-ONNX

## Resumen

rf-detr-seg-large-ONNX es un repositorio de exportaciones ONNX del modelo Roboflow/rf-detr-seg-large, un modelo de deteccion y segmentacion de objetos basado en RF-DETR (Real-Time Detection Transformer). Lo publica el usuario Younicorn y agrupa en un unico repositorio varias precisiones del grafo (fp32, fp16, int16, int8 y q8) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

El modelo base, RF-DETR-Seg-Large, es un detector-segmentador de la familia DETR con arquitectura transformer, desarrollado por Roboflow. La exportacion a ONNX y su cuantizacion buscan reducir el tamano y el coste de inferencia para despliegues en produccion, incluyendo GPU, CPU, WebGPU, WASM y NPU. El repositorio ocupa 0,8 GB e incluye todas las precisiones en un solo lugar.

Es relevante ahora porque facilita integrar un modelo de segmentacion de instancias de calidad en pipelines heterogeneos sin depender de PyTorch, con metricas de fidelidad y rendimiento medidas por el autor en una RTX 4070 Ti y un Intel i7-8700K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DETR (RF-DETR, deteccion y segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Roboflow/rf-detr-seg-large pertenece a la familia RF-DETR de Roboflow, que adapta la arquitectura DETR (Detection Transformer) para deteccion y segmentacion de instancias en tiempo real. La exportacion ONNX mantiene la estructura del grafo en cinco precisiones: fp32 como referencia, fp16 con pesos y computo en float16, int16 con activaciones int16 y pesos int8 (A16W8), int8 estatico (W8A8) y q8 dinamico con pesos y activaciones int8.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si hubo tecnicas de ajuste como RLHF o DPO, ya que el repositorio solo documenta la exportacion y cuantizacion. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que el grafo fp32 se publica como referencia para construir el resto.

## Capacidades

- Deteccion de objetos y segmentacion de instancias sobre imagenes, heredadas del modelo base RF-DETR-Seg-Large.
- Inferencia en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y NPU.
- Ejecucion en GPU (CUDA), CPU y aceleradores especializados segun la precision elegida.
- Cuantizacion seleccionable por precision para equilibrar fidelidad, tamano y velocidad.
- No dispone de generacion de texto, razonamiento linguistico, tool calling ni capacidades de agentes, al ser un modelo de vision.

## Casos de uso

- Segmentacion de instancias en produccion sobre GPU: usando la variante fp16 (66 MB, 56,9 ejecuciones/s en RTX 4070 Ti) se obtiene una fidelidad de 0,993 respecto a fp32, adecuada para pipelines de vision por computador en tiempo real.
- Despliegue en navegador con WebGPU o WASM: las variantes fp16 y fp32 son compatibles con WebGPU y WASM, lo que permite ejecutar segmentacion en cliente sin servidor backend.
- Inferencia en CPU de bajo coste: la variante q8 (36 MB, 251 MB de memoria, 1,2 ejecuciones/s) o int8 (42 MB, 218 MB, 1,9 ejecuciones/s) permiten desplegar en servidores sin GPU con requisitos de memoria reducidos.
- Integracion en aplicaciones C++ o C#: al ser grafos ONNX estandar con pesos externos, se cargan directamente en aplicaciones nativas sin dependencia de PyTorch.
- Aceleracion en NPU: las variantes int16 e int8 estan pensadas para NPU, WebNN y TensorRT, utiles en dispositivos de borde con aceleradores dedicados.
- Prototipado y validacion de fidelidad: el grafo fp32 publicado como referencia permite comparar la calidad de las variantes cuantizadas antes de elegir una para produccion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad (similitud coseno respecto a fp32), velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 66 MB | GPU, CPU, WebGPU, WASM | 0,993 | 56,9 ejecuciones/s (GPU) | 457 MB |
| fp32 | 131 MB | GPU, CPU, WebGPU, WASM | referencia | 54,6 ejecuciones/s (GPU) | 741 MB |
| int16 | 42 MB | NPU, CPU, WebNN, WASM | 0,970 | no disponible | no disponible |
| int8 | 42 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,921 | 1,9 ejecuciones/s | 218 MB |
| q8 | 36 MB | CPU, WASM | 0,958 | 1,2 ejecuciones/s | 251 MB |

Una ejecucion equivale a una llamada de todos los componentes sobre entradas grabadas. No se han publicado resultados de benchmarks de deteccion o segmentacion (mAP, IoU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el autor reporta memoria del proceso en carga ligera: 741 MB (fp32), 457 MB (fp16), 251 MB (q8) y 218 MB (int8).
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: si, con las variantes fp16 (66 MB) y fp32 (131 MB) en una RTX 4070 Ti; no hay datos de otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT (para int8).
- Latencia y throughput: 56,9 ejecuciones/s (fp16, GPU), 54,6 ejecuciones/s (fp32, GPU), 1,9 ejecuciones/s (int8) y 1,2 ejecuciones/s (q8); no se detalla si las cifras de int8 y q8 son en CPU.

## Comparativa con modelos similares

| Modelo | Formato | Precisiones | Licencia | Tamano | Notas |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-large-ONNX | ONNX | fp32, fp16, int16, int8, q8 | Apache 2.0 | 0,8 GB (repo) | Exportacion cuantizada de RF-DETR-Seg-Large |
| Roboflow/rf-detr-seg-large | no disponible | no disponible | Apache 2.0 | no disponible | Modelo base original |
| Otras exportaciones ONNX de detectores DETR | ONNX | no disponible | variable | no disponible | no disponible |

No se dispone de datos de rendimiento de deteccion o segmentacion para comparar con alternativas; la comparativa se limita a formato, precisiones y licencia.

## Limitaciones y advertencias

- Al ser una exportacion cuantizada, las variantes int8 (fidelidad 0,921) y q8 (0,958) pierden calidad respecto a fp32; conviene validar la precision requerida antes de usarlas en produccion.
- No se han publicado metricas de deteccion o segmentacion (mAP, IoU) en la informacion disponible, por lo que el rendimiento real de la tarea no esta cuantificado.
- No hay informacion sobre sesgos del modelo base ni sobre la composicion del dataset de entrenamiento.
- El modelo es de vision, sin capacidades linguisticas ni de generacion de texto.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Roboflow/rf-detr-seg-large; conviene revisar las condiciones del modelo original.
- El repositorio tiene pocas descargas (39) y ningun like, lo que indica un uso limitado y poca validacion comunitaria.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-large
