# Younicorn/rf-detr-nano-ONNX

## Resumen

`Younicorn/rf-detr-nano-ONNX` es una coleccion de grafos ONNX derivados de `Roboflow/rf-detr-nano`, un detector de objetos de la familia RF-DETR (Real-Time Detection Transformer) desarrollada por Roboflow. El repositorio empaqueta una misma arquitectura en multiples precisiones (fp32, fp16, int16, int8 y q8) para cubrir distintos escenarios de despliegue, desde GPU y CPU de servidor hasta navegador mediante WebGPU o WASM.

El modelo resuelve la necesidad de portar un detector transformer en tiempo real a entornos heterogeneos sin tener que reconvertir los pesos ni reescribir el pipeline en cada plataforma: los grafos se cargan directamente con ONNX Runtime en Python, C++, C# o transformers.js. La relevancia practica del repositorio es la comparativa medida de calidad, tamano, velocidad y memoria por precision, con la fidelidad cosine frente al grafo float32 como metrica explicita de degradacion.

La arquitectura subyacente es el detector RF-DETR en su variante nano, con pesos exportados en formato ONNX y ficheros de pesos externos (`*.onnx_data`). El repositorio ocupa 0,7 GB e incluye todas las variantes de precision y los grafos divididos por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) en variante nano; exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico (pesos y activaciones int8) |
| Idiomas soportados | no disponible (modelo de vision; sin idiomas de texto) |
| Licencia | apache-2.0 (heredada de Roboflow/rf-detr-nano) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), grafo unico o dividido por componente |
| Tarea | object-detection |
| Libreria | onnx (ONNX Runtime 1.29, onnxruntime-web 1.30 o superior para WebGPU y WASM) |

## Arquitectura y entrenamiento

El modelo base es `Roboflow/rf-detr-nano`, un detector de objetos de la familia DETR en su variante de tiempo real de Roboflow, exportado a ONNX por el autor del repositorio. El repositorio publica el grafo float32 como referencia y, a partir de el, las variantes cuantizadas o reducidas en precision; las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no aparecen listadas. Los grafos se organizan como `onnx/{component}_{precision}.onnx` con ficheros de pesos externos adyacentes, y pueden cargarse como decodificador fusionado o como par dividido.

No se dispone en la informacion proporcionada de datos sobre el numero de parametros, el volumen de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de etapas de RLHF o DPO. La cuantizacion aplicada cubre int16 con activaciones de 16 bits y pesos de 8 bits (A16W8), int8 estatico con pesos y activaciones de 8 bits (W8A8) y q8 dinamico con pesos y activaciones int8.

## Capacidades

- Deteccion de objetos en imagenes con el pipeline `object-detection` de Hugging Face.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js y navegador.
- Soporte de GPU mediante el proveedor CUDA de ONNX Runtime y de WebGPU en navegador con onnxruntime-web 1.30 o superior (`executionProviders: ["webgpu"]`).
- Soporte de WebNN y WASM para entornos sin GPU o en navegador.
- Ejecucion sobre NPU y TensorRT en las precisiones indicadas (int16 e int8).
- No dispone de tool calling, generacion de texto, capacidades de agentes ni razonamiento multi-paso, dado que es un modelo de vision.

## Casos de uso

- Despliegue en navegador con WebGPU: cargando la variante fp16 (55 MB) o fp32 (108 MB) mediante onnxruntime-web 1.30 o superior, se puede ejecutar deteccion en el cliente sin servidor de inferencia, con la advertencia de que el import `onnxruntime-web` antiguo puede dar salidas incorrectas en algunos grafos fp16 y conviene usar `onnxruntime-web/webgpu`.
- Inferencia en GPU de servidor: fp32 o fp16 sobre CUDA en una RTX 4070 Ti alcanza 83,3 y 85,8 ejecuciones por segundo respectivamente, resultados adecuados para procesar flujos de video o lotes de imagenes en tiempo real.
- Despliegue en CPU sin GPU: la variante int8 estatica (35 MB) ofrece 9,9 ejecuciones por segundo con 86 MB de memoria, util para servidores sin acelerador o dispositivos edge con CPU moderada.
- Dispositivos de bajo recurso: q8 dinamico (29 MB) con 5,9 ejecuciones por segundo y 121 MB de memoria permite ejecutar deteccion en entornos muy restringidos en almacenamiento y RAM.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar, se cargan desde aplicaciones nativas con ONNX Runtime sin dependencias de Python, adecuado para software de escritorio o sistemas embebidos.
- Ejecucion acelerada en NPU o TensorRT: las variantes int16 e int8 estan marcadas como compatibles con NPU y TensorRT, lo que permite integrarlas en pipelines de inferencia acelerada por hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica, en cambio, medidas de fidelidad frente al grafo float32, tamano, velocidad y memoria, tomadas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29, donde una ejecucion es una llamada de todos los componentes sobre las entradas registradas.

| Precision | Tamano | Plataformas | Fidelidad (cosine vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 108 MB | GPU, CPU, WebGPU, WASM | referencia | 83,3 ejecuciones/s (GPU) | 391 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1,000 | 85,8 ejecuciones/s (GPU) | 283 MB |
| int16 | 35 MB | NPU, CPU, WebNN, WASM | 0,994 | no disponible | no disponible |
| int8 | 35 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,952 | 9,9 ejecuciones/s (CPU) | 86 MB |
| q8 | 29 MB | CPU, WASM | 0,970 | 5,9 ejecuciones/s | 121 MB |

## Requisitos de hardware

- En GPU: la variante fp32 requiere el mayor consumo medido, 391 MB de memoria de proceso en carga ligera, mientras que fp16 baja a 283 MB.
- En CPU: int8 estatica ocupa 86 MB y q8 dinamico 121 MB, ambos muy por debajo de las variantes de GPU.
- GPU recomendada segun las mediciones publicadas: NVIDIA RTX 4070 Ti (12 GB) con CUDA, utilizada por el autor como referencia de los datos de velocidad.
- Cabe en GPU de consumo: el repositorio demuestra su funcionamiento en una RTX 4070 Ti con las variantes fp32 y fp16; no se han publicado medidas en otras GPU de consumo.
- Despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior con proveedores WebGPU, WASM o WebNN, y soporte adicional de NPU y TensorRT en las precisiones compatibles.
- Latencia y throughput: 83,3 ejecuciones/s con fp32 y 85,8 con fp16 en GPU; 9,9 ejecuciones/s con int8 y 5,9 con q8 en CPU; el resto no fue medido en sus condiciones especificas.
- Nota de memoria: los valores son los del proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-nano-ONNX | no disponible | no aplica (vision) | 83,3-85,8 ejecuciones/s en GPU (fp32, fp16); 9,9 ejecuciones/s en CPU (int8) | apache-2.0 | Hugging Face, formato ONNX, 107 descargas, 0 likes |
| Roboflow/rf-detr-nano | no disponible | no aplica (vision) | no disponible | apache-2.0 | Hugging Face, modelo base original |
| Otras exportaciones ONNX de detectores DETR | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

El modelo comparativo principal es el base original de Roboflow, que no dispone en la informacion disponible de datos de rendimiento propios; las ventajas documentadas del repositorio ONNX son la cuantizacion en cinco precisiones, las medidas de fidelidad, velocidad y memoria y la portabilidad a navegador y sistemas nativos.

## Limitaciones y advertencias

- Sesgos: no se dispone de informacion sobre los sesgos del modelo base ni sobre el dataset de entrenamiento utilizado.
- Alucinacion: al ser un detector de objetos, el riesgo se traduce en detecciones falsas o cajas mal localizadas; la variante int8 estatica reduce la fidelidad a 0,952 y q8 a 0,970 frente a 1,000 de fp16, por lo que la precision numerica afecta a la calidad de deteccion.
- La variante fp16 en navegador puede producir salidas incorrectas si se usa el proveedor WebGPU del import antiguo `onnxruntime-web`; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- No se han publicado medidas de velocidad ni memoria para int16, lo que impide estimar su rendimiento en produccion.
- Licencia apache-2.0 heredada de Roboflow/rf-detr-nano: permite uso comercial, pero conviene revisar tambien los terminos del modelo base original.
- Los graficos y pesos externos (`*.onnx_data`) deben conservarse junto al grafo; el tamano de 0,7 GB del repositorio incluye todas las variantes y no corresponde a una sola ejecucion.
- No existen datos publicados de idiomas ni de contexto porque el modelo no procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web (WebGPU y WASM): https://www.npmjs.com/package/onnxruntime-web
