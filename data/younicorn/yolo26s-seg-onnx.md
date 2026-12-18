# Younicorn/yolo26s-seg-ONNX

## Resumen

Younicorn/yolo26s-seg-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias YOLO26s-seg de Ultralytics, publicado por el usuario Younicorn. El modelo original resuelve la tarea de segmentacion de imagenes (deteccion de objetos junto con su mascara de segmentacion) y esta empaquetado en dos precisiones (fp32 y fp16) para su ejecucion con ONNX Runtime en GPU, CPU, WebGPU y WASM. El repositorio ocupa 0,1 GB e incluye los pesos externos junto a cada grafo.

La relevancia del paquete reside en su portabilidad: al estar en formato ONNX, cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlo directamente, y las versiones fp16 permiten desplegar en navegador con WebGPU o WASM con onnxruntime-web 1.30 o superior. El autor ha medido fidelidad, velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

No se dispone de informacion sobre arquitectura interna, numero de parametros, datos de entrenamiento ni licencia distinta de la del modelo original, por lo que esos apartados se limitan a lo documentado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo YOLO26s-seg de Ultralytics exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible (no aplica, tarea de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,1 GB |
| Tamano por grafo | fp32: 43 MB; fp16: 22 MB |
| Pipeline | image-segmentation |
| Libreria | onnx |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento del modelo. Se indica que los grafos ONNX se generan a partir de `yolo26s-seg.pt`, publicado en los assets de Ultralytics, y que cada componente se exporta en dos precisiones (fp32 y fp16) con pesos externos almacenados junto al grafo. El grafo fp32 se publica como referencia y las variantes que perdian calidad o no aportaban mejora fueron eliminadas.

El autor reporta mediciones de fidelidad (similitud coseno de las salidas frente al grafo fp32) y de rendimiento en una RTX 4070 Ti con CUDA y en un i7-8700K para las precisiones orientadas a CPU. No se documentan innovaciones tecnicas adicionales ni detalles de entrenamiento, RLHF o composicion del dataset.

## Capacidades

- Segmentacion de imagenes: produce mascaras de segmentacion junto con las detecciones de objetos, segun el pipeline `image-segmentation`.
- Ejecucion multiplataforma: los grafos ONNX se cargan en Python, C++, C# y transformers.js mediante ONNX Runtime.
- Ejecucion en navegador: soporte de WebGPU (con onnxruntime-web 1.30 o superior y `executionProviders: ["webgpu"]`) y WASM.
- Precisiones optimizadas: fp16 reduce el tamano a 22 MB con una fidelidad del 99,81 % frente a fp32 en coco-seg.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al tratarse de un modelo de vision.

## Casos de uso

- Segmentacion de objetos en aplicaciones web: cargando el grafo fp16 con onnxruntime-web y WebGPU, se puede integrar la segmentacion directamente en el navegador sin backend, con 22 MB de descarga y 34,0 imagenes/s en la GPU de referencia.
- Procesado por lotes en servidor con CUDA: el grafo fp32 sobre ONNX Runtime con CUDA alcanza 34,5 imagenes/s en una RTX 4070 Ti, adecuado para pipelines de analisis de imagenes en produccion.
- Inferencia en CPU: las precisiones orientadas a CPU permiten desplegar segmentacion en equipos sin GPU (por ejemplo, el i7-8700K de referencia) con un consumo de memoria de 339-415 MB en carga ligera.
- Aplicaciones de escritorio en C# o C++: al ser ONNX, puede integrarse en aplicaciones nativas sin dependencias de Python, usando ONNX Runtime como motor de inferencia.
- Analisis de imagenes en entornos con memoria limitada: los grafos de 22-43 MB y el consumo de 339-415 MB permiten ejecutar en dispositivos con poca RAM.
- Prototipado y evaluacion de modelos de segmentacion: el grafo fp32 publicado como referencia permite comparar fidelidad de otras precisiones o motores de ejecucion.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad frente a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 43 MB | GPU, CPU, WebGPU, WASM | referencia | 34,5 imagenes/s (GPU) | 415 MB |
| fp16 | 22 MB | GPU, CPU, WebGPU, WASM | 99,81 % (coco-seg) | 34,0 imagenes/s (GPU) | 339 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas de velocidad o memoria no medidas en las condiciones propias de cada precision se dejan vacias en la tabla original.

## Requisitos de hardware

- VRAM estimada: no se reporta VRAM especifica; la memoria del proceso medida es de 415 MB (fp32) y 339 MB (fp16) en carga ligera.
- GPU recomendadas: el autor valida en NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se documentan otras GPU.
- GPU de consumo: si, cabe en GPU de consumo como la RTX 4070 Ti de referencia; el consumo de memoria de 339-415 MB sugiere compatibilidad con GPU de gama media y baja, aunque no se han medido.
- CPU: validado en Intel i7-8700K para las precisiones orientadas a CPU.
- Navegador: WebGPU y WASM con onnxruntime-web 1.30 o superior.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU y WASM en navegador.
- Latencia y throughput: 34,5 imagenes/s (fp32, GPU) y 34,0 imagenes/s (fp16, GPU) en la RTX 4070 Ti; no se reporta throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada para establecer una comparativa con cifras. Como referencia estructural, el propio modelo original `yolo26s-seg.pt` de Ultralytics es la fuente de estos grafos ONNX, pero no se han facilitado sus especificaciones ni resultados de benchmarks para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-seg-ONNX (este) | no disponible | no aplica | 34,5 img/s fp32 / 34,0 img/s fp16 (RTX 4070 Ti) | AGPL-3.0 | Hugging Face |
| yolo26s-seg.pt (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |
| Alternativas de segmentacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en uso en red y distribucion; debe revisarse antes de uso comercial o en productos propietarios.
- La model card advierte de un problema concreto en navegador: la importacion simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo y algunos grafos fp16 dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior) para WebGPU.
- La fidelidad del 99,81 % de fp16 frente a fp32 implica una pequena perdida de calidad respecto al grafo de referencia.
- Las mediciones de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma, al no ser un modelo de lenguaje.
- No se dispone de informacion sobre el rendimiento en CPU ni en GPU distintas de la RTX 4070 Ti.
- El repositorio tiene pocas descargas (87) y ningun like en el momento de la consulta; la validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-seg-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26s-seg.pt
