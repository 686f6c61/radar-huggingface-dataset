# Younicorn/rf-detr-seg-xlarge-ONNX

## Resumen

`Younicorn/rf-detr-seg-xlarge-ONNX` es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias `Roboflow/rf-detr-seg-xlarge`, publicado por el usuario Younicorn. No se trata de un modelo nuevo, sino de una conversion y cuantizacion del modelo base de Roboflow a distintos niveles de precision, pensada para su ejecucion con ONNX Runtime en Python, C++, C#, WebGPU, WASM, NPU y TensorRT.

El repositorio agrupa todas las precisiones en un unico espacio (`onnx/{component}_{precision}.onnx` con pesos externos en ficheros `*.onnx_data`), lo que permite a cualquier programa compatible con ONNX Runtime cargar los grafos directamente. La relevancia actual reside en la facilidad de despliegue en entornos de produccion heterogeneos: desde GPU de consumo hasta CPU, navegador o aceleradores NPU, manteniendo una fidelidad medida frente al grafo float32 de referencia.

El modelo base es un RF-DETR de segmentacion en su variante xlarge, con licencia Apache 2.0. El repositorio ocupa 0,8 GB e incluye variantes fp16, fp32, int16, int8 y q8, con tamanos por componente que van de 39 MB a 139 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (variante seg-xlarge del modelo base Roboflow/rf-detr-seg-xlarge) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base, mas alla de identificarlo como `rf-detr-seg-xlarge`, un detector-segmentador de la familia RF-DETR. Tampoco se proporcionan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que el trabajo publicado consiste exclusivamente en la exportacion del modelo a ONNX y su cuantizacion en varias precisiones.

Las innovaciones tecnicas documentadas son las propias del proceso de conversion: grafos separados por componente y precision, pesos externos junto a cada `.onnx`, y una variante de decodificador unificado o su par dividido (el usuario carga uno de los dos, no ambos). Se eliminaron las variantes que perdian calidad o no aportaban ganancia, y se publica el grafo float32 como referencia frente al que se mide la fidelidad de las demas precisiones.

## Capacidades

- Segmentacion de instancias sobre imagenes, heredada del modelo base `Roboflow/rf-detr-seg-xlarge`.
- Deteccion y segmentacion de objetos en un unico paso de inferencia por componente.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Seleccion de precision segun el objetivo: fp16 y fp32 para maxima fidelidad en GPU/CPU, int16 para NPU y WebNN, int8 para TensorRT y CPU, q8 para CPU y WASM.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Segmentacion de objetos en aplicaciones web: los grafos fp16 y fp32 pueden ejecutarse en WebGPU y WASM, lo que permite integrar la segmentacion directamente en el navegador con transformers.js sin backend propio.
- Procesado en CPU de bajo coste: la variante q8 (39 MB, 407 MB de memoria, 0,72 runs/s) y la int8 (45 MB, 354 MB de memoria, 1,0 runs/s) permiten desplegar segmentacion en servidores sin GPU o en dispositivos embebidos.
- Inferencia en GPU de consumo: con una RTX 4070 Ti (12 GB), la variante fp16 alcanza 47,8 runs/s con 691 MB de memoria, y la fp32 36,7 runs/s con 1.191 MB, adecuado para pipelines de vision en tiempo real.
- Aceleracion en NPU y TensorRT: las variantes int16 e int8 estan pensadas para NPU, WebNN y TensorRT, utiles en despliegues de borde con aceleradores dedicados.
- Integracion en aplicaciones de escritorio en C++ o C#: al ser grafos ONNX estandar con pesos externos, cualquier programa ONNX Runtime puede cargarlos sin dependencias de frameworks de deep learning.
- Prototipado y evaluacion comparativa de precisiones: el repositorio incluye el grafo float32 de referencia y medidas de fidelidad (coseno) por precision, lo que facilita elegir el compromiso calidad/velocidad/memoria antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (mAP, IoU, etc.) en la informacion disponible. El autor si publica medidas de fidelidad, velocidad y memoria de las precisiones frente al grafo float32, tomadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 70 MB | GPU, CPU, WebGPU, WASM | 0,986 | 47,8 runs/s (GPU) | 691 MB |
| fp32 | 139 MB | GPU, CPU, WebGPU, WASM | referencia | 36,7 runs/s (GPU) | 1.191 MB |
| int16 | 45 MB | NPU, CPU, WebNN, WASM | 0,977 | no disponible | no disponible |
| int8 | 45 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,928 | 1,0 runs/s | 354 MB |
| q8 | 39 MB | CPU, WASM | 0,964 | 0,72 runs/s | 407 MB |

Notas del autor: una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas; la memoria es la del proceso con carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (decodificador unificado o su par dividido, no ambos).

## Requisitos de hardware

- VRAM/memoria estimada: 691 MB con fp16, 1.191 MB con fp32, 354 MB con int8 y 407 MB con q8, segun las medidas del autor en carga ligera.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo moderna, dado el consumo de memoria inferior a 1,2 GB.
- CPU: las variantes int8 y q8 estan orientadas a CPU (1,0 y 0,72 runs/s medidas en un i7-8700K).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Latencia y throughput: 47,8 runs/s (fp16 en GPU), 36,7 runs/s (fp32 en GPU), 1,0 runs/s (int8 en CPU) y 0,72 runs/s (q8 en CPU); no se midieron velocidades para int16.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base `Roboflow/rf-detr-seg-xlarge`, del que este repositorio es una conversion a ONNX y cuantizacion; no se incluyen sus metricas de tarea para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-xlarge-ONNX | no disponible | no aplica (vision) | fidelidad 0,928-0,986 vs fp32; 47,8 runs/s fp16 en RTX 4070 Ti | Apache 2.0 | Hugging Face (ONNX) |
| Roboflow/rf-detr-seg-xlarge | no disponible | no aplica (vision) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de segmentacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un modelo de vision, los sesgos dependerian del dataset de entrenamiento del modelo base, no descrito en la model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos o segmentaciones imprecisas propios de un detector; no se aportan metricas de precision/recall.
- La variante int8 reduce la fidelidad a 0,928 frente al grafo float32, y q8 a 0,964; para tareas sensibles a la precision conviene usar fp16 (0,986) o fp32.
- Las medidas de velocidad y memoria se tomaron en un hardware concreto (RTX 4070 Ti e i7-8700K) y con carga ligera; lotes mayores o configuraciones por defecto de ONNX Runtime consumen mas memoria.
- No se midieron velocidad ni memoria para la variante int16.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se indican restricciones adicionales.
- El repositorio no incluye pipeline declarado en Hugging Face ni idiomas, por lo que la integracion debe hacerse manualmente con ONNX Runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xlarge
