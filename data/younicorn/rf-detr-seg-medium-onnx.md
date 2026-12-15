# Younicorn/rf-detr-seg-medium-ONNX

## Resumen

rf-detr-seg-medium-ONNX es un repositorio de grafos ONNX derivados del modelo Roboflow/rf-detr-seg-medium, un modelo de deteccion y segmentacion de objetos basado en RF-DETR (Real-time Detection Transformer). Lo publica el usuario Younicorn y su proposito es ofrecer el modelo base en multiples precisiones (fp32, fp16, int16, int8 y q8) dentro de un mismo repositorio, con pesos externos en formato `.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, etc.) pueda cargarlos directamente.

El modelo resuelve tareas de deteccion de objetos y segmentacion de instancias en tiempo real, y su relevancia radica en la portabilidad: al estar en ONNX y con versiones cuantizadas, puede desplegarse en GPU, CPU, WebGPU, WASM, NPU, TensorRT y WebNN sin depender de frameworks especificos como PyTorch. El repositorio ocupa 0,8 GB e incluye todas las precisiones, aunque el peso de cada grafo individual oscila entre 35 MB (q8) y 130 MB (fp32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion y segmentacion (RF-DETR, familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Roboflow/rf-detr-seg-medium pertenece a la familia RF-DETR, una arquitectura de deteccion de objetos basada en transformer (heredera de la linea DETR) que incorpora una cabeza de segmentacion de instancias. El repositorio aqui descrito no contiene el entrenamiento original, sino la exportacion a ONNX del modelo ya entrenado por Roboflow, con varias precisiones generadas a partir del grafo float32 de referencia.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de vision). La innovacion tecnica destacable de este repositorio es la publicacion conjunta de todas las precisiones con metricas de fidelidad frente al grafo float32, medida como similitud coseno de las salidas sobre entradas reales.

## Capacidades

- Deteccion de objetos en imagenes (localizacion con cajas delimitadoras).
- Segmentacion de instancias (mascaras por objeto).
- Inferencia en tiempo real: hasta 62,2 ejecuciones por segundo en GPU con fp16.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Cuantizacion seleccionable segun el compromiso entre calidad, velocidad y memoria.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Deteccion de objetos en produccion con GPU: usar la variante fp16 (66 MB, 62,2 runs/s en RTX 4070 Ti) para pipelines de vision por computador en tiempo real con buena fidelidad (0,957 respecto a float32).
- Despliegue en navegador: emplear fp16 o fp32 con WebGPU o WASM mediante transformers.js para aplicar deteccion y segmentacion en el cliente sin backend.
- Inferencia en CPU de bajo coste: usar q8 (35 MB, 1,6 runs/s, 167 MB de memoria) o int8 (41 MB, 2,9 runs/s, 148 MB) en servidores sin GPU o dispositivos embebidos.
- Aceleracion en NPU o TensorRT: usar int16 (A16W8, fidelidad 1,000) o int8 estatico para despliegues con hardware especializado que requiera grafos cuantizados.
- Segmentacion de instancias en flujos de analisis de imagen: aprovechar la cabeza de segmentacion del modelo base para generar mascaras por objeto en tareas de conteo, medicion o inspeccion.
- Integracion en aplicaciones C++ o C#: cargar los grafos ONNX directamente en aplicaciones de escritorio o sistemas industriales sin dependencias de Python.
- Evaluacion comparativa de precisiones: usar el grafo fp32 como referencia y las metricas de fidelidad publicadas para elegir la precision adecuada en funcion de los requisitos de calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de deteccion o segmentacion (como COCO mAP) en la informacion disponible. La model card solo proporciona metricas de fidelidad, velocidad y memoria de las distintas precisiones:

| Precision | Tamano | Ejecucion | Fidelidad (similitud coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 66 MB | GPU, CPU, WebGPU, WASM | 0,957 | 62,2 runs/s (GPU) | 375 MB |
| fp32 | 130 MB | GPU, CPU, WebGPU, WASM | referencia | 55,2 runs/s (GPU) | 571 MB |
| int16 | 41 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 41 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,926 | 2,9 runs/s | 148 MB |
| q8 | 35 MB | CPU, WASM | 0,985 | 1,6 runs/s | 167 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; una ejecucion corresponde a una llamada de cada componente sobre entradas grabadas. La memoria indicada es la del proceso en carga ligera.

## Requisitos de hardware

- VRAM estimada: 375 MB en fp16 y 571 MB en fp32 en carga ligera (segun la model card); el resto de precisiones se midio en CPU.
- GPU recomendadas: la medicion de referencia usa una RTX 4070 Ti (12 GB); por el tamano reducido de los grafos, cabe en practicamente cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: si, en modelos como RTX 4070 Ti y similares, con margen amplio.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput estimados: 62,2 runs/s en fp16 y 55,2 runs/s en fp32 sobre RTX 4070 Ti; 2,9 runs/s en int8 y 1,6 runs/s en q8 en CPU (i7-8700K).

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rf-detr-seg-medium-ONNX | Deteccion y segmentacion (RF-DETR) | ONNX | fp32, fp16, int16, int8, q8 | apache-2.0 | Hugging Face (45 descargas) |
| Roboflow/rf-detr-seg-medium | Deteccion y segmentacion (RF-DETR) | PyTorch (modelo base) | no disponible | apache-2.0 | Hugging Face |
| Otros modelos DETR de segmentacion | Deteccion y segmentacion | no disponible | no disponible | no disponible | no disponible |

El modelo base Roboflow/rf-detr-seg-medium es el origen directo de este repositorio; la diferencia principal es el formato (PyTorch frente a ONNX con multiples precisiones). No se dispone de datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No se han publicado metricas de calidad de deteccion o segmentacion (mAP) en la informacion disponible; solo se reporta fidelidad respecto al grafo float32.
- La precision int8 pierde calidad (fidelidad 0,926) y la q8 tambien (0,985), por lo que conviene validar en el caso de uso concreto.
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- El modelo es puramente de vision: no soporta texto, idiomas, tool calling ni agentes.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base Roboflow/rf-detr-seg-medium; conviene revisar las condiciones del modelo original.
- El repositorio tiene muy pocas descargas (45) y ningun like, por lo que la validacion comunitaria es escasa.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios distintos a los de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-medium-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-medium
