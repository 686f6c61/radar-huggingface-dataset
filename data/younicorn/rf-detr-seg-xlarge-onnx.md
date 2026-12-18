# Younicorn/rf-detr-seg-xlarge-ONNX

## Resumen

`Younicorn/rf-detr-seg-xlarge-ONNX` es un paquete de grafos ONNX cuantizados del modelo de segmentación de instancias `Roboflow/rf-detr-seg-xlarge`, publicado por el usuario Younicorn. No es un modelo nuevo: es una conversión a ONNX del modelo base de Roboflow, con varias precisiones numéricas empaquetadas en un mismo repositorio (`onnx/{componente}_{precision}.onnx`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El interés del repositorio está en la matriz de precisiones ofrecida (fp32, fp16, int16, int8 y q8) con métricas de fidelidad respecto al grafo fp32, tamaño y velocidad medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. El grafo fp32 ocupa 139 MB y el q8 baja a 39 MB, lo que permite desplegar segmentación de instancias en CPU, NPU, WebGPU y WASM.

La licencia es Apache 2.0, heredada del modelo base. El repositorio completo pesa 0,8 GB y tiene 78 descargas en el momento de la consulta. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni benchmarks de la tarea de segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: RF-DETR, detector/segmentador basado en transformer según su nombre; no se detalla en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico (pesos y activaciones int8) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Pipeline | image-segmentation (segmentación de instancias) |
| Librería | onnx |
| Tamano del repo | 0,8 GB |
| Modelo base | Roboflow/rf-detr-seg-xlarge |
| Descargas / likes | 78 / 0 |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo base `Roboflow/rf-detr-seg-xlarge` ni sus datos de entrenamiento, número de tokens o proceso de ajuste. El nombre del modelo indica que pertenece a la familia RF-DETR de Roboflow, orientada a detección y segmentación de instancias, pero no se aportan detalles técnicos verificables.

Lo que sí se documenta es el proceso de conversión y cuantización: cada componente del modelo se exporta a ONNX en cinco precisiones, con pesos externos adyacentes. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. El grafo fp32 se publica como referencia de la que derivan las demás precisiones.

## Capacidades

- Segmentación de instancias en imágenes (pipeline `image-segmentation`).
- Inferencia en múltiples backends: GPU con CUDA, CPU, NPU, TensorRT, WebNN, WebGPU y WASM.
- Ejecución en navegador mediante `onnxruntime-web` 1.30 o posterior; para WebGPU es necesario importar `onnxruntime-web/webgpu` y crear la sesión con `executionProviders: ["webgpu"]`.
- Ejecución desde Python, C++, C# y transformers.js al ser grafos ONNX estándar.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentación de objetos en aplicaciones web sin servidor: los grafos fp16 o q8 pueden cargarse en el navegador con `onnxruntime-web` (WASM o WebGPU) para segmentar imágenes subidas por el usuario sin enviar datos a un backend.
- Procesamiento por lotes en CPU en entornos sin GPU: la precisión int8 estática alcanza 1,0 runs/s en un Intel i7-8700K con 354 MB de memoria, adecuada para pipelines offline donde el throughput no es crítico.
- Despliegue en dispositivos con NPU: las variantes int16 (A16W8) e int8 (W8A8) están pensadas para NPU, WebNN y TensorRT, lo que permite integrar la segmentación en equipos de borde.
- Integración en aplicaciones de escritorio en C# o C++: al ser ONNX estándar con pesos externos, cualquier programa con ONNX Runtime puede cargar los grafos sin dependencias de Python.
- Prototipado rápido con equilibrio calidad/velocidad: fp16 ofrece fidelidad 0,986 respecto a fp32 y 47,8 runs/s en GPU, un punto intermedio razonable frente a los 36,7 runs/s de fp32.
- Validación de calidad de cuantización: el repositorio publica la fidelidad (similitud coseno) de cada precisión frente a fp32, lo que permite elegir la precisión mínima aceptable para una aplicación concreta antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de la tarea (mAP, IoU, etc.) en la información disponible. Sí se publican métricas de fidelidad, velocidad y memoria de cada precisión, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 139 MB | GPU, CPU, WebGPU, WASM | referencia | 36,7 runs/s (GPU) | 1.191 MB |
| fp16 | 70 MB | GPU, CPU, WebGPU, WASM | 0,986 | 47,8 runs/s (GPU) | 691 MB |
| int16 | 45 MB | NPU, CPU, WebNN, WASM | 0,977 | no disponible | no disponible |
| int8 | 45 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,928 | 1,0 runs/s (CPU) | 354 MB |
| q8 | 39 MB | CPU, WASM | 0,964 | 0,72 runs/s | 407 MB |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = idéntico); la memoria es la que ocupa el proceso con carga ligera; un run es una llamada de todos los componentes sobre entradas grabadas; los huecos vacíos no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: el grafo fp32 ocupa 139 MB de pesos y 1.191 MB de memoria de proceso en carga ligera; fp16 baja a 70 MB de pesos y 691 MB de memoria. No se especifica VRAM mínima dedicada.
- GPU recomendadas: los datos se midieron en una RTX 4070 Ti de 12 GB; no se documentan requisitos para A100, H100 u otras GPU.
- GPU de consumo: sí cabe en GPU de consumo; el propio autor mide en una RTX 4070 Ti. No se aportan datos para GPU de gama inferior.
- CPU: int8 estática corre a 1,0 runs/s y q8 a 0,72 runs/s en un Intel i7-8700K; int16 y q8 están orientados a CPU y WASM.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js), `onnxruntime-web` 1.30 o posterior para navegador (WebGPU y WASM), TensorRT para int8, WebNN para int16/int8.
- Latencia y throughput: 36,7 runs/s en GPU con fp32 y 47,8 runs/s con fp16; 1,0 runs/s en CPU con int8 y 0,72 runs/s con q8. No se midieron velocidades para int16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el modelo base del que derivan estos grafos:

| Modelo | Formato | Precisiones | Licencia | Notas |
|---|---|---|---|---|
| Roboflow/rf-detr-seg-xlarge | no disponible | no disponible | apache-2.0 | Modelo base original |
| Younicorn/rf-detr-seg-xlarge-ONNX | ONNX con pesos externos | fp32, fp16, int16, int8, q8 | apache-2.0 | Conversión cuantizada del anterior |

No se conocen alternativas comparables con datos verificables en la información disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni tasas de error del modelo base; no hay benchmarks de segmentación (mAP, IoU) en la información disponible.
- La cuantización introduce pérdida de fidelidad: int8 estática baja a 0,928 de similitud coseno frente a fp32 y q8 a 0,964; para aplicaciones sensibles a la precisión de las máscaras conviene validar con datos propios.
- En navegador, la importación simple `onnxruntime-web` mantiene un proveedor WebGPU antiguo en el que algunos grafos fp16 dan salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` (1.30 o posterior) para WebGPU.
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- No se midieron velocidad ni memoria para int16, por lo que no hay datos de rendimiento de esa precisión.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del modelo base y conviene revisar sus condiciones originales.
- El modelo es de visión (segmentación de instancias); no soporta texto, idiomas ni razonamiento, y no debe evaluarse como modelo de lenguaje.
- El repositorio tiene 78 descargas y 0 likes; es una conversión de terceros, no oficial de Roboflow, por lo que la validación de calidad corre a cargo del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xlarge
