# Younicorn/rf-detr-seg-xlarge-ONNX

## Resumen

Younicorn/rf-detr-seg-xlarge-ONNX es un repositorio de grafos ONNX cuantizados del modelo Roboflow/rf-detr-seg-xlarge, un detector y segmentador de instancias basado en RF-DETR (Real-Time Detection Transformer) en su variante de tamano xlarge. Lo publica el usuario Younicorn y su proposito es ofrecer el modelo base listo para inferencia con ONNX Runtime en distintos backends (CPU, GPU con CUDA, WebGPU, WASM, WebNN, NPU y TensorRT) sin necesidad de convertir el modelo.

El repositorio agrupa en un solo lugar todas las precisiones disponibles (`fp32`, `fp16`, `int16`, `int8` estatica y `q8` dinamica) bajo la convencion de nombres `onnx/{componente}_{precision}.onnx`, con los pesos externos en ficheros `*.onnx_data` adyacentes. El modelo resuelve tareas de segmentacion de instancias sobre imagenes, con salida de detecciones y mascaras por objeto.

Es relevante para desarrolladores que despliegan vision por computador en entornos con recursos limitados: la precision `fp16` reduce el tamano a 70 MB con una fidelidad de 0,986 frente a `fp32`, `int8` baja a 45 MB con fidelidad 0,855 y `q8` a 39 MB con fidelidad 0,964, lo que permite ejecutar el modelo en navegador o en CPU de gama media. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), variante seg xlarge, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8), int8 estatica (W8A8), q8 dinamica (pesos y activaciones int8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); repo de 0,9 GB |

Tabla de precisiones publicada por el autor (medida en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 139 MB | GPU, CPU, WebGPU, WASM | referencia | 36,7 runs/s (GPU) | 1.191 MB |
| `fp16` | 70 MB | GPU, CPU, WebGPU, WASM | 0,986 | 47,8 runs/s (GPU) | 691 MB |
| `int16` | 45 MB | NPU, CPU, WebNN, WASM | 0,977 | no disponible | no disponible |
| `int8` | 45 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,855 | 0,96 runs/s (CPU) | 352 MB |
| `q8` | 39 MB | CPU, WASM | 0,964 | 0,72 runs/s (CPU) | 407 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales; una "run" equivale a una llamada de todos los componentes del modelo sobre entradas grabadas. Las celdas vacias en velocidad o memoria no se midieron en las condiciones propias de esa precision.

## Arquitectura y entrenamiento

El modelo subyacente es RF-DETR en su variante seg xlarge de Roboflow, un detector transformer de tipo DETR orientado a deteccion y segmentacion de instancias en tiempo real, con cabecera de mascaras por objeto. Este repositorio no entrena el modelo: exporta el checkpoint original a grafos ONNX y genera versiones cuantizadas por precision, verificando que cada variante mantenga calidad (fidelidad coseno frente a fp32) o gane rendimiento; las variantes que perdian calidad o no aportaban mejora fueron eliminadas y no se listan.

El autor proporciona los grafos divididos por componentes y pesos externos `*.onnx_data`, de modo que un mismo repositorio sirve para distintos runtimes y proveedores de ejecucion. En navegador, la tabla distingue WebGPU (proveedor WebGPU propio de ONNX Runtime, requiriendo `onnxruntime-web/webgpu` 1.30 o superior) y WASM (funciona con cualquiera de las dos importaciones). No se detallan datos de entrenamiento, numero de tokens de imagen ni si hubo ajuste con RLHF/DPO; esa informacion pertenece al modelo base Roboflow y no consta en la informacion disponible.

## Capacidades

- Segmentacion de instancias en imagenes: devuelve detecciones con mascaras por objeto.
- Deteccion de objetos integrada en la misma pasada del modelo Transformer.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador con WebGPU (onnxruntime-web 1.30+) y WASM.
- Ejecucion en aceleradores dedicados: NPU, WebNN y TensorRT en las precisiones indicadas.
- Cuantizacion configurable por precision para equilibrar calidad, tamano y velocidad.
- No consta soporte de tool calling, agentes, texto generativo, audio ni razonamiento multilingue; es una red de vision.

## Casos de uso

- Segmentacion en el navegador con WebGPU: cargar el grafo `fp16` (70 MB, fidelidad 0,986, 47,8 runs/s en GPU) desde `onnxruntime-web/webgpu` para aplicar mascaras de instancias sobre imagenes subidas por el usuario sin servidor.
- Deteccion y segmentacion en CPU de bajo consumo para edge: usar `int8` (45 MB, 352 MB de memoria, 0,96 runs/s) o `q8` (39 MB) en dispositivos sin GPU para pipelines de analisis offline.
- Despliegue con TensorRT en servidores de inferencia: emplear la variante `int8` estatica, pensada para TensorRT, en servicios que priorizan throughput con presupuesto de memoria reducido.
- Aplicaciones de conteo y segmentacion en entornos embebidos con NPU: la variante `int16` (45 MB, fidelidad 0,977) esta orientada a NPU y WebNN, adecuada para dispositivos con aceleradores de baja precision.
- Automatizacion en C# o C++ sin cadena de Python: consumir los grafos ONNX directamente desde aplicaciones de escritorio o herramientas internas con ONNX Runtime, aprovechando los ficheros `*.onnx_data` que acompanan a cada grafo.
- Prototipado rapido en Python con `transformers.js` o `onnxruntime`: comparar precisiones con un mismo codigo y medir el compromiso calidad/velocidad antes de fijar una variante en produccion, usando `fp32` como referencia (36,7 runs/s en GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Lo unico medido es la fidelidad coseno frente a `fp32` y la velocidad en runs/s recogidas en la tabla de precisiones de la seccion de especificaciones.

## Requisitos de hardware

- Memoria en proceso (carga ligera, segun el autor): 1.191 MB con `fp32`, 691 MB con `fp16`, 352 MB con `int8`, 407 MB con `q8`. Un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU utilizada en las mediciones: NVIDIA RTX 4070 Ti de 12 GB (CUDA). Cabe sobradamente en tarjetas consumer; no se indican minimos, pero los datos de memoria sugieren que cualquier GPU con varios GB de VRAM ejecuta `fp32` y `fp16`.
- Aceleradores alternativos: NPU, WebNN y TensorRT segun precision (`int8` en NPU, TensorRT, CPU, WebNN y WASM; `int16` en NPU, CPU, WebNN y WASM).
- CPU de referencia: Intel i7-8700K. En CPU, `int8` rinde 0,96 runs/s y `q8` 0,72 runs/s; la variante `int16` no tiene medicion publicada.
- Navegador: WebGPU para `fp32` y `fp16` con `onnxruntime-web/webgpu` 1.30 o superior; WASM funciona en todas las precisiones con cualquiera de las dos importaciones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web, transformers.js, TensorRT y WebNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision ONNX.
- Latencia y throughput: los unicos datos son las cifras de runs/s ya citadas; no hay mediciones por imagen ni de latencia p50/p99.

## Comparativa con modelos similares

| Modelo | Arquitectura | Precisiones | Tamano | Fidelidad / rendimiento | Licencia |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-xlarge-ONNX | RF-DETR seg xlarge en ONNX | fp32, fp16, int16, int8, q8 | 39-139 MB | Hasta 47,8 runs/s en GPU (fp16); fidelidad 0,964-0,986 | apache-2.0 |
| Roboflow/rf-detr-seg-xlarge | RF-DETR seg xlarge original | Pesos del modelo base | no disponible | Referencia de calidad del original | apache-2.0 |
| Younicorn/rf-detr-seg-ONNX (otras variantes) | RF-DETR seg en otros tamanos | no disponible | no disponible | no disponible | no disponible |
| Mask R-CNN / YOLO-seg (ONNX) | Detectores clasicos con segmentacion | FP32/FP16/INT8 habitualmente | no disponible | no disponible | variables (AGPL o Apache) |

La comparativa fiable se limita al modelo base Roboflow, del que este repositorio es una exportacion cuantizada; no hay datos publicados en la informacion disponible para comparar precision ni velocidad con otros detectores segmentadores.

## Limitaciones y advertencias

- Modelo de vision sin capacidades de texto: no tiene ventana de contexto ni soporte de herramientas ni de agentes.
- Las variantes cuantizadas degradan la calidad respecto a `fp32`: `int8` estatica cae a una fidelidad de 0,855, frente a 0,986 de `fp16` y 0,964 de `q8`; elegir `int8` solo si la perdida de precision es aceptable.
- Las mediciones de velocidad y memoria corresponden a un entorno concreto (RTX 4070 Ti y i7-8700K con ONNX Runtime 1.29) y a una carga ligera; en produccion con batch grande o pool de memoria por defecto los consumos son mayores.
- La variante `int16` no tiene datos de velocidad ni de memoria publicados.
- En navegador, la importacion simple `onnxruntime-web` mantiene un proveedor WebGPU antiguo que puede producir salidas incorrectas en algunos grafos `fp16`; hay que usar `onnxruntime-web/webgpu` 1.30 o superior.
- No se especifican sesgos, riesgo de alucinacion ni limitaciones de idioma; son propios del modelo base Roboflow y no constan en la informacion disponible.
- Licencia apache-2.0 heredada del modelo base: uso comercial permitido con las condiciones de la licencia; se debe revisar el modelo original por si anade terminos adicionales.
- El repositorio pesa 0,9 GB porque contiene todas las precisiones; en produccion conviene descargar solo los componentes de la precision elegida.
- No se han publicado resultados de benchmarks de deteccion o segmentacion (por ejemplo, mAP) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xlarge
- Documentacion de onnxruntime-web (WebGPU): no disponible en la informacion proporcionada
- Articulo o blog del autor sobre la exportacion: no disponible
- Repositorio de codigo asociado: no disponible
