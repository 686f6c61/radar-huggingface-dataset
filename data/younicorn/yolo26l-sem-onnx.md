# Younicorn/yolo26l-sem-ONNX

## Resumen

yolo26l-sem-ONNX es una distribucion en formato ONNX del modelo YOLO26L-sem publicado por Ultralytics, empaquetada por el usuario Younicorn. El repositorio contiene los grafos ONNX del modelo original en dos precisiones (`fp16` y `yd-q8mf16`), junto con los pesos externos necesarios para su carga en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js). No se trata de un modelo de lenguaje, sino de un modelo de vision por computador orientado a tareas de segmentacion semantica (`sem`), tal como indica el sufijo del nombre.

El modelo original es un checkpoint de la familia YOLO26 de Ultralytics, distribuido como asset oficial en su repositorio de GitHub. La contribucion de este repositorio es exclusivamente la conversion y cuantizacion a ONNX, no el entrenamiento ni la arquitectura base. El peso del repositorio es de aproximadamente 0,1 GB y la precision `fp16` ocupa 34 MB, mientras que la variante cuantizada `yd-q8mf16` ocupa 18 MB.

Su relevancia es practica: permite desplegar un modelo de segmentacion semantica en entornos donde no se dispone de PyTorch o donde se busca una inferencia ligera y portable. La licencia AGPL-3.0 heredada del modelo original es un factor determinante para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26L (familia Ultralytics YOLO26), tarea de segmentacion semantica; grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | `fp16` (float16 pesos y computo); `yd-q8mf16` (Youni Dynamic, 8,4 bits de media, computo float16) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo YOLO26L-sem de Ultralytics, un detector/segmentador de la familia YOLO26 en su variante `L` (large) especializada en segmentacion semantica. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, la composicion del dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si se aplicaron tecnicas de RLHF/DPO (no aplicables a vision). El autor de este repositorio no ha entrenado el modelo: solo ha convertido los pesos `.pt` originales a grafos ONNX.

La innovacion tecnica de este repositorio reside en el pipeline de cuantizacion. La variante `yd-q8mf16` emplea un esquema propietario denominado "Youni Dynamic" que promedia 8,4 bits y mantiene el computo en float16, lo que reduce el tamano del grafo de 34 MB a 18 MB con una fidelidad del 99,21 % respecto al grafo float32 de referencia. La variante `fp16` mantiene pesos y computo en float16 con una fidelidad del 99,92 %. Los grafos float32 de referencia no se publican. El autor indica que las variantes que perdian calidad fueron eliminadas en lugar de listarse.

## Capacidades

- Segmentacion semantica de imagenes: el sufijo `sem` y la metrica "vision coco-sem" indican que el modelo produce mapas de segmentacion semantica sobre imagenes, evaluados sobre un dataset derivado de COCO.
- Inferencia en GPU, CPU y WebAssembly: la variante `fp16` corre en GPU y WebGPU; la variante `yd-q8mf16` corre en GPU, CPU y wasm, con WebGPU cuando ningun MatMul se ejecuta a 8 bits.
- Portabilidad de runtime: los grafos ONNX se cargan directamente en cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js).
- Pesos externos: los grafos incluyen ficheros `*.onnx_data` junto a los `.onnx`, lo que requiere gestionar ambos ficheros en el despliegue.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue, por tratarse de un modelo de vision.

## Casos de uso

- Segmentacion semantica en produccion sobre GPU de gama media: con la variante `fp16` y 433 MB de VRAM, el modelo procesa 41,8 items/s en una RTX 4070 Ti, lo que permite integrarlo en pipelines de analisis de imagen en tiempo casi real.
- Despliegue en navegador mediante WebGPU: la variante `fp16` corre en WebGPU y la `yd-q8mf16` en wasm, lo que habilita segmentacion de imagenes en el cliente sin backend, util para aplicaciones de edicion fotografica o previsualizacion.
- Procesamiento en CPU sin GPU: la variante `yd-q8mf16` esta disenada para ejecutarse en CPU, adecuada para entornos de servidor sin acelerador o para dispositivos edge con recursos limitados.
- Integracion en aplicaciones .NET o C++: al ser ONNX puro, puede cargarse desde C# o C++ con ONNX Runtime, lo que facilita su inclusion en aplicaciones de escritorio o sistemas embebidos.
- Prototipado rapido en Python: cualquier script con `onnxruntime` puede cargar el grafo y obtener segmentaciones sin instalar PyTorch ni Ultralytics, reduciendo dependencias en entornos de investigacion.
- Automatizacion de anotacion de datasets: el modelo puede pre-segmentar imagenes para acelerar el etiquetado semantico en proyectos de vision, con la salvedad de que su calidad debe validarse contra el modelo original.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Ejecuta en | Calidad (vision coco-sem) | Velocidad | VRAM |
|---|---|---|---|---|---|
| `fp16` | 34 MB | GPU, WebGPU | fidelidad 99,92 % | 41,8 items/s | 433 MB |
| `yd-q8mf16` | 18 MB | GPU, CPU, wasm | fidelidad 99,21 % | 46,0 items/s | 419 MB |

La metrica de calidad es la fidelidad al grafo float32 (similitud coseno de las salidas sobre entradas reales, donde 1 equivale a identico). No se han publicado resultados de benchmarks de tarea (mAP, mIoU u otras metricas de segmentacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 433 MB con `fp16` y 419 MB con `yd-q8mf16`, medidos en RTX 4070 Ti.
- GPU recomendadas: el autor ha validado en una RTX 4070 Ti (12 GB); por el bajo consumo de VRAM, cualquier GPU con al menos 1 GB libre deberia ser suficiente, aunque no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: si, con amplio margen; 433 MB de VRAM es compatible con practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# o transformers.js; WebGPU para navegador; wasm para la variante cuantizada.
- Latencia y throughput: 41,8 items/s con `fp16` y 46,0 items/s con `yd-q8mf16` en RTX 4070 Ti, segun el autor. No se han publicado latencias en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio modelo original `yolo26l-sem.pt` de Ultralytics es la alternativa directa (formato PyTorch, requiere la libreria Ultralytics), pero no se han publicado datos comparativos de rendimiento entre ambos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-sem-ONNX (`fp16`) | no disponible | no aplica | 41,8 items/s en RTX 4070 Ti; fidelidad 99,92 % | AGPL-3.0 | Hugging Face |
| yolo26l-sem-ONNX (`yd-q8mf16`) | no disponible | no aplica | 46,0 items/s en RTX 4070 Ti; fidelidad 99,21 % | AGPL-3.0 | Hugging Face |
| yolo26l-sem.pt (original) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o despliegue en red que exponga el modelo a terceros puede obligar a liberar el codigo fuente bajo la misma licencia; es un caveat critico para produccion.
- Modelo de vision, no de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso; cualquier caso de uso linguistico queda fuera de alcance.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en dominios distintos de COCO.
- Riesgo de alucinacion en segmentacion: como todo modelo de vision, puede producir mascaras incorrectas o incompletas en imagenes fuera de distribucion; la fidelidad del 99,21 % de la variante cuantizada es respecto al float32, no una garantia de precision absoluta.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad de forma independiente.
- Pesos externos: los ficheros `*.onnx_data` deben acompanar a los `.onnx`; un empaquetado incorrecto provoca fallos de carga.
- Sin descargas ni likes: el repositorio no tiene traccion ni validacion comunitaria; conviene verificar el modelo antes de usarlo en produccion.
- Fecha de creacion futura (2026-12-12) en los metadatos: dato anomalo que sugiere que la informacion del repositorio puede no ser fiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26l-sem-ONNX
- Modelo original (asset oficial de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-sem.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
