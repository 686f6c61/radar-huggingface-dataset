# Younicorn/yolo26x-sem-ONNX

## Resumen

yolo26x-sem-ONNX es una distribucion en formato ONNX del modelo yolo26x-sem, un detector de objetos de la familia YOLO publicado por Ultralytics en su repositorio de assets. El autor del repositorio, Younicorn, no entrena ni modifica el modelo original: se limita a exportar los grafos a ONNX en dos precisiones (fp16 y una cuantizacion dinamica propia denominada yd-q8mf16) para que cualquier runtime de ONNX Runtime pueda cargarlos sin depender de PyTorch.

El problema que resuelve es el de despliegue: el checkpoint original en `.pt` exige el ecosistema Ultralytics y PyTorch, mientras que estos grafos ONNX se cargan directamente desde Python, C++, C#, o transformers.js, lo que facilita integrar la deteccion en servicios web, aplicaciones de escritorio o entornos edge. El repositorio incluye pesos externos (`.onnx_data`) junto a cada grafo.

La relevancia es acotada: se trata de un artefacto de conversion, no de un modelo nuevo, con cero descargas y cero likes en el momento de la consulta. No hay model card con datos de entrenamiento, idiomas ni benchmarks mas alla de las metricas de fidelidad y velocidad que reporta el autor. El prefijo "sem" en el nombre sugiere una variante de segmentacion semantica, pero la informacion disponible no lo confirma de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia YOLO, detector de objetos; el autor no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo en float16) |
| Idiomas soportados | no disponible (modelo de vision; no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original: el autor no documenta el numero de capas, el mecanismo de atencion ni el diseno del cabezal de deteccion. Por el nombre y la procedencia (assets de Ultralytics), se trata de un modelo convolucional de la familia YOLO orientado a deteccion de objetos, pero no hay confirmacion tecnica en la informacion proporcionada.

Tampoco hay datos sobre el entrenamiento: ni numero de tokens o imagenes, ni composicion del dataset, ni si hubo ajuste fino con RLHF u otra tecnica. Lo unico documentado es el proceso de exportacion: los grafos float32 sirven de referencia y no se publican; a partir de ellos se generan las variantes fp16 (pesos y computo en float16) y yd-q8mf16 (cuantizacion dinamica a 8,4 bits de media con computo en float16). El autor indica que las variantes que perdian calidad fueron eliminadas en lugar de listarse.

## Capacidades

- Deteccion de objetos sobre imagenes, segun la tarea del modelo original de Ultralytics (el sufijo "sem" apunta a una variante de segmentacion semantica, sin confirmar en la informacion disponible).
- Inferencia en GPU, CPU y wasm segun la precision: fp16 corre en GPU y WebGPU; yd-q8mf16 corre en GPU, CPU y wasm, y en WebGPU cuando ningun MatMul esta a 8 bits.
- Carga directa desde cualquier programa de ONNX Runtime: Python, C++, C#, transformers.js.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues ni modo de razonamiento extendido.

## Casos de uso

- Deteccion de objetos en servicios web: cargando el grafo yd-q8mf16 con ONNX Runtime en el backend, se puede procesar cada imagen en CPU sin GPU dedicada, lo que abarata el coste por peticion en entornos con trafico moderado.
- Inferencia en el navegador: la variante yd-q8mf16 puede ejecutarse en wasm y, cuando ningun MatMul esta a 8 bits, en WebGPU, lo que permite deteccion en cliente con transformers.js sin enviar imagenes al servidor.
- Aplicaciones de escritorio en C# o C++: al ser ONNX puro, se integra en aplicaciones .NET o nativas sin arrastrar PyTorch ni el paquete Ultralytics.
- Procesamiento por lotes en GPU de gama media: la variante fp16 alcanza 16,7 items/s con 852 MB de VRAM en una RTX 4070 Ti, adecuada para pipelines de anotacion o preetiquetado de datasets.
- Despliegue en dispositivos edge con CPU: la variante cuantizada a 8,4 bits y 40 MB de peso cabe en entornos con memoria limitada y no requiere acelerador.
- Prototipado rapido de pipelines de vision: el repositorio agrupa todas las precisiones en un solo lugar, lo que simplifica comparar latencia y calidad antes de fijar una variante en produccion.
- Integracion en sistemas de videovigilancia o control de calidad industrial donde se requiera un detector generico y se prefiera evitar dependencias de framework.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad, velocidad y VRAM medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo la precision CPU-only. La calidad se expresa como fidelidad al grafo float32 (similitud coseno de las salidas sobre entradas reales, 1 = identico) para la tarea vision coco-sem.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 75 MB | GPU, WebGPU | fidelidad 99,93 % | 16,7 items/s | 852 MB |
| yd-q8mf16 | 40 MB | GPU, CPU, wasm (WebGPU si ningun MatMul a 8 bits) | fidelidad 99,29 % | 42,2 items/s | 693 MB |

No se han publicado resultados de benchmarks estandar (mAP en COCO, latencia por imagen en milisegundos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 852 MB para fp16 y 693 MB para yd-q8mf16, medidos en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre; el autor valida en RTX 4070 Ti. Para WebGPU, una GPU integrada o dedicada con soporte de navegador es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta o integrada moderna, dado el tamano de 40-75 MB de pesos.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; ejecucion en CPU, GPU (CUDA) y wasm.
- Latencia y throughput: 16,7 items/s en fp16 y 42,2 items/s en yd-q8mf16 sobre RTX 4070 Ti, segun el autor; no hay datos de latencia por item ni de rendimiento en CPU.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento, ni licencia de alternativas). La comparacion se limita a las dos precisiones del propio repositorio:

| Variante | Tamano | Calidad (fidelidad) | Velocidad | VRAM | Plataformas |
|---|---|---|---|---|---|
| fp16 | 75 MB | 99,93 % | 16,7 items/s | 852 MB | GPU, WebGPU |
| yd-q8mf16 | 40 MB | 99,29 % | 42,2 items/s | 693 MB | GPU, CPU, wasm, WebGPU condicional |

## Limitaciones y advertencias

- Es un artefacto de exportacion, no un modelo entrenado por el autor: la calidad depende enteramente del checkpoint original de Ultralytics, que no se documenta en el repositorio.
- No hay informacion sobre sesgos del modelo original ni sobre el dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en dominios distintos a COCO.
- Riesgo de alucinacion en el sentido de detecciones falsas positivas: no hay metricas de precision o recall publicadas que permitan acotarlo.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en un servicio en red obliga a liberar el codigo fuente del servicio, lo que puede ser incompatible con productos propietarios.
- El repositorio tiene cero descargas y cero likes, creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni de validacion por terceros.
- Los grafos float32 de referencia no se publican, lo que impide reproducir las mediciones de fidelidad.
- La variante yd-q8mf16 solo usa WebGPU cuando ningun MatMul esta a 8 bits; en caso contrario cae a wasm o CPU, con la penalizacion de rendimiento correspondiente.
- No hay datos de idiomas, contexto ni soporte de texto: no debe confundirse con un modelo de lenguaje pese a la ficha generica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26x-sem-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-sem.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
