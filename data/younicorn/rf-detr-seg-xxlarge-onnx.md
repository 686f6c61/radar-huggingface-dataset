# Younicorn/rf-detr-seg-xxlarge-ONNX

## Resumen

`Younicorn/rf-detr-seg-xxlarge-ONNX` es un repositorio de grafos ONNX cuantizados del modelo `Roboflow/rf-detr-seg-xxlarge`, un detector y segmentador de instancias basado en RF-DETR (Real-Time Detection Transformer). Lo publica el usuario Younicorn, no el autor original del modelo base, y su propósito es ofrecer el mismo modelo en múltiples precisiones (fp32, fp16, int16, q8 y q4) dentro de un único repositorio para su despliegue con ONNX Runtime en Python, C++, C#, navegador (WebGPU/WASM) o aceleradores NPU.

El modelo resuelve tareas de detección y segmentación de instancias sobre imágenes, con salida de máscaras por objeto, y está pensado para entornos donde no se quiere depender de PyTorch ni de un framework de entrenamiento: basta con cargar el grafo `.onnx` y sus pesos externos `.onnx_data`. El valor diferencial de esta publicación es la matriz de precisiones con métricas medidas de fidelidad, velocidad y memoria frente al grafo float32 de referencia.

El repositorio ocupa 0,9 GB en total, se publica bajo licencia Apache 2.0 heredada del modelo base y no incluye información sobre idiomas ni sobre parámetros del modelo. La información técnica disponible se limita a la model card del repositorio ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) para detección y segmentación de instancias; grafo exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8), q8 (int8 dinámico en pesos y activaciones), q4 (pesos de 4 bits con cómputo float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nomenclatura `onnx/{component}_{precision}.onnx` |

Precisiones publicadas, según la model card:

| Precisión | Tamaño | Ejecuta en | Fidelidad (similitud coseno vs. fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 141 MB | GPU, CPU, WebGPU, WASM | referencia | 20,7 runs/s (GPU) | 2.223 MB |
| fp16 | 71 MB | GPU, CPU, WebGPU, WASM | 0,981 | 34,4 runs/s (GPU) | 1.211 MB |
| int16 | 47 MB | NPU, CPU, WebNN, WASM | 0,987 | no medida | no medida |
| q8 | 41 MB | CPU, WASM | 0,964 | 0,44 runs/s | 767 MB |
| q4 | 31 MB | CPU, WASM | 0,923 | 0,58 runs/s | 1.150 MB |

## Arquitectura y entrenamiento

El modelo base es RF-DETR en su variante de segmentación `xxlarge`, una arquitectura de detección basada en transformer (DETR) orientada a tiempo real. Esta publicación no entrena el modelo: únicamente exporta y cuantiza los grafos del modelo base `Roboflow/rf-detr-seg-xxlarge` a ONNX, generando variantes en distintas precisiones numéricas y eliminando aquellas que perdían calidad o no aportaban mejora.

Los detalles de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO o cualquier otra técnica) no están disponibles en la información proporcionada. La model card indica que la fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales, y que una "run" corresponde a una llamada de todos los componentes sobre entradas grabadas. El grafo float32 de referencia también se publica en el repositorio.

## Capacidades

- Detección de objetos y segmentación de instancias sobre imágenes (pipeline `image-segmentation`).
- Generación de máscaras por instancia, no solo cajas delimitadoras.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o posterior).
- Ejecución en NPU y WebNN con la variante int16.
- Ejecución en CPU con las variantes q8 y q4.
- No dispone de capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de visión.

## Casos de uso

- Detección y segmentación en producción sin PyTorch: el grafo ONNX se carga directamente en un servicio C++ o C# con ONNX Runtime, evitando dependencias de framework de entrenamiento y reduciendo el tamaño del contenedor de despliegue.
- Aplicaciones web en el navegador: con `onnxruntime-web` 1.30 o posterior y el proveedor WebGPU, se puede ejecutar la variante fp16 (71 MB) en cliente para segmentar imágenes subidas por el usuario sin enviar datos al servidor.
- Procesamiento en dispositivos con NPU: la variante int16 (47 MB, fidelidad 0,987) está pensada para aceleradores NPU y WebNN, adecuada para edge computing con restricciones de consumo.
- Servicios en CPU de bajo coste: las variantes q8 (41 MB, 767 MB de memoria) y q4 (31 MB) permiten desplegar segmentación en servidores sin GPU, a costa de una velocidad de 0,44 y 0,58 runs/s respectivamente.
- Análisis de imágenes por lotes en GPU: la variante fp16 alcanza 34,4 runs/s en una RTX 4070 Ti, aproximadamente 1,66 veces la velocidad de fp32 (20,7 runs/s) con una fidelidad de 0,981, lo que la hace adecuada para pipelines de visión por lotes.
- Integración en aplicaciones de escritorio o móviles con transformers.js: el formato ONNX con pesos externos permite cargar el modelo en entornos JavaScript sin backend Python.
- Control de calidad visual y conteo de objetos: al ser un modelo de segmentación de instancias, puede usarse para contar y delimitar objetos en imágenes industriales o de inventario, eligiendo la precisión según el presupuesto de memoria y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de fidelidad, velocidad y memoria de las variantes cuantizadas frente al grafo fp32, medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a CPU). No hay datos de MMLU, HumanEval, GSM8K ni métricas de detección como mAP o AP de máscaras.

## Requisitos de hardware

- VRAM estimada: no disponible como VRAM explícita; la model card reporta memoria del proceso en carga ligera: 2.223 MB (fp32), 1.211 MB (fp16), 767 MB (q8) y 1.150 MB (q4). Para int16 no se reporta memoria.
- GPU recomendadas: la medición de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB); no se indican otras GPU probadas.
- Cabe en GPU de consumo: sí, según los datos de memoria, todas las variantes caben en una GPU de 12 GB como la RTX 4070 Ti; no hay datos para GPU con menos VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o posterior con WebGPU o WASM, WebNN y NPU para int16.
- Latencia y throughput: fp32 20,7 runs/s (GPU), fp16 34,4 runs/s (GPU), q8 0,44 runs/s (CPU), q4 0,58 runs/s (CPU). Para int16 no se midió velocidad. Una "run" es una llamada de todos los componentes sobre entradas grabadas.
- Nota: un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo de memoria.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación más directa disponible es entre las propias precisiones del repositorio:

| Variante | Tamaño | Fidelidad vs. fp32 | Velocidad | Memoria | Plataformas |
|---|---|---|---|---|---|
| fp32 | 141 MB | referencia | 20,7 runs/s (GPU) | 2.223 MB | GPU, CPU, WebGPU, WASM |
| fp16 | 71 MB | 0,981 | 34,4 runs/s (GPU) | 1.211 MB | GPU, CPU, WebGPU, WASM |
| int16 | 47 MB | 0,987 | no medida | no medida | NPU, CPU, WebNN, WASM |
| q8 | 41 MB | 0,964 | 0,44 runs/s (CPU) | 767 MB | CPU, WASM |
| q4 | 31 MB | 0,923 | 0,58 runs/s (CPU) | 1.150 MB | CPU, WASM |

## Limitaciones y advertencias

- Es un repositorio de conversión y cuantización, no un modelo entrenado por el publicador; la calidad final depende del modelo base `Roboflow/rf-detr-seg-xxlarge`.
- La variante q4 reduce la fidelidad a 0,923 frente a fp32, la más baja de todas; puede ser insuficiente para tareas que requieran máscaras precisas.
- Las variantes q8 y q4 están pensadas para CPU y WASM y su throughput es bajo (0,44 y 0,58 runs/s), no apto para tiempo real en CPU.
- En navegador, la model card advierte de que el import plano de `onnxruntime-web` mantiene un proveedor WebGPU antiguo en el que algunos grafos fp16 dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o posterior) y crear la sesión con `executionProviders: ["webgpu"]`.
- No hay información sobre sesgos, dominios de entrenamiento, rendimiento por clase ni comportamiento fuera de distribución; no se debe asumir robustez en dominios no evaluados.
- No hay datos de parámetros totales ni de arquitectura detallada más allá de la referencia a RF-DETR, lo que limita el análisis de escalado y requisitos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Roboflow/rf-detr-seg-xxlarge` antes de desplegar en producción.
- El repositorio tiene 81 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xxlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xxlarge
