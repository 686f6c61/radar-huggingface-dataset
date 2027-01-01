# Younicorn/rf-detr-seg-large-ONNX

## Resumen

Younicorn/rf-detr-seg-large-ONNX es un repositorio de grafos ONNX del modelo Roboflow/rf-detr-seg-large, un detector y segmentador de instancias de la familia RF-DETR-Large. Lo publica el usuario Younicorn y su proposito es ofrecer todas las precisiones de cuantizacion en un unico paquete, con grafos y pesos externos (`*.onnx_data`) listos para cargar desde cualquier runtime de ONNX Runtime: Python, C++, C#, transformers.js o el navegador.

El repositorio cubre cinco precisiones (fp32, fp16, int16, int8 y q8), con tamanos que van de 131 MB a 36 MB por programa cargado. La publicacion es relevante para quienes necesitan desplegar segmentacion de instancias en entornos con recursos limitados o en navegador, porque ofrece variantes A16W8, W8A8 y int8 dinamico con fidelidad medida frente al grafo float32 (coseno de 0,970, 0,906 y 0,958 respectivamente). La arquitectura subyacente es la del modelo base Roboflow, del que no se proporcionan detalles tecnicos en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Roboflow/rf-detr-seg-large; familia RF-DETR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico) |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La ficha no incluye detalles sobre la arquitectura interna ni sobre el entrenamiento del modelo base Roboflow/rf-detr-seg-large: no se indica numero de parametros, composicion del dataset, numero de tokens o imagenes, ni si hubo etapas de ajuste fino. La informacion disponible se limita a que se trata de un modelo de vision para segmentacion de instancias (pipeline image-segmentation) y que los grafos publicados son conversiones a ONNX del modelo base, exportadas en cinco precisiones.

El ajuste tecnico destacable es el propio proceso de cuantizacion. Los grafos int16 usan activaciones int16 y pesos int8 (A16W8); los int8 usan cuantizacion estatica W8A8; y los q8 usan int8 dinamico en pesos y activaciones. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Segmentacion de instancias sobre imagenes, con grafo ONNX listo para ONNX Runtime.
- Inferencia en GPU (CUDA), CPU, WebGPU, WASM, NPU y WebNN segun la precision elegida.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o posterior (WebGPU y WASM).
- Carga directa desde Python, C++, C# y transformers.js.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente visual.

## Casos de uso

- Segmentacion de instancias en servidor con GPU: cargar `onnx/fp32` o `fp16` en ONNX Runtime con CUDA y procesar lotes de imagenes a unas 54,6 y 56,9 ejecuciones por segundo respectivamente en una RTX 4070 Ti.
- Despliegue en navegador sin backend: usar los grafos WASM (fp32, fp16, q8) con onnxruntime-web 1.30+ para segmentar imagenes en el cliente sin enviar datos al servidor.
- Procesado en CPU de bajo coste: emplear la variante int8 (1,8 ejecuciones/s en un Intel i7-8700K) o q8 (1,2 ejecuciones/s) para cargas moderadas sin GPU.
- Integracion en dispositivos con NPU: usar int16 o int8 en aceleradores compatibles con ONNX Runtime para reducir el consumo energetico.
- Vision por computador en pipelines C++ o C#: por ejemplo, inspeccion industrial o analisis de imagenes en aplicaciones de escritorio que ya usan ONNX Runtime.
- Aplicaciones web interactivas con WebGPU: usar fp16 o int16 en el navegador mediante el proveedor WebGPU propio de ONNX Runtime, con la advertencia de importar `onnxruntime-web/webgpu` 1.30+.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (mAP, IoU, etc.) en la informacion disponible. La model card si publica metricas de fidelidad y velocidad del proceso de cuantizacion, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 131 MB | referencia | 54,6 ejecuciones/s (GPU) | 741 MB |
| fp16 | 66 MB | 0,993 | 56,9 ejecuciones/s (GPU) | 457 MB |
| int16 | 42 MB | 0,970 | no disponible | no disponible |
| int8 | 42 MB | 0,906 | 1,8 ejecuciones/s (CPU) | 219 MB |
| q8 | 36 MB | 0,958 | 1,2 ejecuciones/s | 251 MB |

## Requisitos de hardware

- VRAM estimada: el grafo fp32 ocupa 741 MB de memoria de proceso en carga ligera; fp16, 457 MB; int8, 219 MB; q8, 251 MB. Un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: la medicion de referencia se hizo en una RTX 4070 Ti de 12 GB; el modelo cabe con holgura en cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior).
- Cabe en GPU consumer: si; el grafo fp32 de 131 MB y 741 MB de proceso cabe en GPUs de 4-8 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), TensorRT (para int8), WebNN y NPU segun precision.
- Latencia y throughput: 54,6 ejecuciones/s en GPU con fp32 y 56,9 con fp16; 1,8 ejecuciones/s en CPU con int8 y 1,2 con q8.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables (otros detectores/segmentadores en ONNX o modelos de la misma familia) en los datos proporcionados.

| Modelo | Parametros | Contexto | Fidelidad al original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-large-ONNX | no disponible | no disponible | 0,906-0,993 segun precision | Apache-2.0 | Hugging Face |
| Roboflow/rf-detr-seg-large | no disponible | no disponible | referencia | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni riesgos de alucinacion en la informacion disponible, aunque al tratarse de un modelo de segmentacion de imagenes la calidad depende de la distribucion de las imagenes de entrada.
- La cuantizacion reduce la fidelidad frente a float32: int8 baja a 0,906 y q8 a 0,958, lo que puede degradar la precision de las mascaras en casos dificiles.
- En navegador, importar el modulo `onnxruntime-web` estandar con el proveedor WebGPU antiguo puede dar salidas incorrectas con algunos grafos fp16; es necesario usar `onnxruntime-web/webgpu` 1.30 o posterior.
- Las medidas de velocidad y memoria se tomaron con ONNX Runtime 1.29 en un hardware concreto y en carga ligera; no son extrapolables a otros entornos.
- No se ofrecen datos sobre el entrenamiento, el dominio de aplicacion o los idiomas, por lo que la idoneidad en dominios especificos no esta verificada.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Roboflow/rf-detr-seg-large, del que este repositorio es una conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-large
