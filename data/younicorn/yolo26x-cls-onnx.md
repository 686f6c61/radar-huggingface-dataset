# Younicorn/yolo26x-cls-ONNX

## Resumen

yolo26x-cls-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26x-cls, un clasificador de imagenes de la familia Ultralytics YOLO. Lo publica el usuario Younicorn y su proposito es ofrecer los pesos del modelo original en formato ONNX listo para produccion, en dos precisiones (fp16 y una cuantizacion dinamica propia denominada yd-q8mf16), con pesos externos adjuntos para que cualquier runtime de ONNX Runtime pueda cargarlos directamente.

El modelo resuelve la tarea de clasificacion de imagenes (image classification, sufijo `-cls`), no deteccion ni segmentacion. El repositorio no incluye la model card original de Ultralytics ni detalles de arquitectura, entrenamiento o dataset mas alla de la referencia al checkpoint `yolo26x-cls.pt` alojado en las releases de GitHub de Ultralytics. El tamano del repo es de 0,1 GB y los grafos publicados ocupan entre 32 MB y 59 MB.

Es relevante para desarrolladores que necesitan ejecutar un clasificador YOLO de ultima generacion fuera del ecosistema PyTorch: en C++, C#, WebGPU o transformers.js, con cuantizacion que reduce el peso a la mitad manteniendo, segun el autor, fidelidad del 100 % respecto al grafo float32 en el dataset coco-cls.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal convolucional YOLO de clasificacion, inferida del nombre `-cls`; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (float16 pesos y computo); yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo float16) |
| Idiomas soportados | no disponible (modelo de vision; sin etiquetas de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se publica informacion sobre la arquitectura interna del modelo original `yolo26x-cls.pt` en la model card proporcionada. Por la nomenclatura de Ultralytics, se trata de un clasificador de imagenes de la familia YOLO26 en su variante `x` (la de mayor capacidad de la gama), pero no se detallan capa a capa, numero de parametros ni innovaciones de atencion o convolucion.

Tampoco se especifican los datos de entrenamiento (numero de imagenes, composicion del dataset, si hubo destilacion o ajuste fino). El unico dato de evaluacion aportado es la fidelidad de los grafos ONNX respecto al grafo float32 de referencia sobre entradas reales, medida como similitud coseno: 100,00 % tanto para fp16 como para yd-q8mf16 en el dataset coco-cls. El grafo float32 de referencia no se publica.

La innovacion tecnica destacable es la cuantizacion propietaria "Youni Dynamic" (yd-q8mf16), que aplica 8,4 bits de media manteniendo computo en float16, lo que permite ejecucion en CPU y wasm ademas de GPU, con la salvedad de que WebGPU solo es compatible cuando ninguna MatMul esta a 8 bits.

## Capacidades

- Clasificacion de imagenes: asigna una clase a una imagen de entrada (tarea `-cls` de Ultralytics).
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js y otros lenguajes con binding de ONNX Runtime.
- Aceleracion GPU y WebGPU en la variante fp16; CPU y wasm en la variante yd-q8mf16.
- Pesos externos (`*.onnx_data`) para grafos de mayor tamano, cargables directamente por el runtime.
- No se documentan capacidades de deteccion, segmentacion, vision-lenguaje, tool calling ni agentes; el modelo es exclusivamente de clasificacion.
- No se documentan capacidades multilingues (no procesa texto).

## Casos de uso

- Clasificacion de imagenes en produccion sobre infraestructura sin PyTorch: el grafo ONNX fp16 (59 MB) se carga en ONNX Runtime con CUDA o WebGPU, eliminando la dependencia del framework de entrenamiento y simplificando el despliegue en contenedores.
- Moderacion de contenido visual en el navegador: la variante yd-q8mf16 (32 MB) funciona en wasm, lo que permite clasificar imagenes en el cliente sin enviar datos al servidor, util para privacidad y latencia.
- Etiquetado automatico de catalogos de producto: el modelo clasifica imagenes y asigna categorias a gran escala; con 101,0 items/s en la variante cuantizada sobre una RTX 4070 Ti, un lote de 100 000 imagenes se procesa en menos de 17 minutos.
- Preprocesado en pipelines de vision por computador: usar el clasificador como filtro previo para descartar o enrutar imagenes antes de un detector o segmentador mas costoso, aprovechando su bajo consumo de VRAM (297-367 MB).
- Integracion en aplicaciones .NET o C++ nativas: al ser ONNX puro, se enlaza directamente en aplicaciones de escritorio o servicios C# sin interop con Python.
- Prototipado rapido en el navegador con transformers.js: la variante cuantizada permite demos interactivas de clasificacion de imagenes sin backend.
- Clasificacion en dispositivos de borde con CPU: la variante yd-q8mf16 esta disenada para ejecutarse en CPU, lo que habilita despliegues en hardware sin GPU dedicada.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de fidelidad y velocidad sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (coco-cls) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 59 MB | fidelidad 100,00 % | 55,3 items/s | 367 MB |
| yd-q8mf16 | 32 MB | fidelidad 100,00 % | 101,0 items/s | 297 MB |

No se han publicado resultados de benchmarks estandar (accuracy top-1/top-5 en ImageNet, etc.) en la informacion disponible. La "calidad" reportada es fidelidad respecto al grafo float32, no precision absoluta del clasificador.

## Requisitos de hardware

- VRAM estimada: 367 MB para fp16 y 297 MB para yd-q8mf16 en la RTX 4070 Ti de referencia.
- GPU recomendadas: cualquier GPU con soporte CUDA o WebGPU; la medicion se hizo en RTX 4070 Ti (12 GB), pero el consumo es tan bajo que cabe en GPUs de gama media y baja.
- Cabe en GPU de consumo: si, con amplio margen (menos de 400 MB de VRAM).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), transformers.js con WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput: 55,3 items/s en fp16 y 101,0 items/s en yd-q8mf16 sobre la GPU de referencia; no se aportan latencias por item ni mediciones en CPU.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-cls-ONNX (este) | Clasificacion de imagenes | no disponible | no aplica | AGPL-3.0 | ONNX fp16 y cuantizado |
| yolo26x-cls.pt (original) | Clasificacion de imagenes | no disponible | no aplica | AGPL-3.0 | PyTorch via releases de Ultralytics |
| Otros clasificadores YOLO de Ultralytics | Clasificacion de imagenes | no disponible | no aplica | AGPL-3.0 | PyTorch y exportaciones ONNX |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- No se publican metricas de precision absoluta del clasificador (top-1/top-5); la fidelidad del 100 % solo indica que los grafos ONNX reproducen el float32, no que el modelo sea preciso.
- El grafo float32 de referencia no se publica, por lo que no es posible verificar la fidelidad de forma independiente.
- La cuantizacion yd-q8mf16 tiene una limitacion funcional: WebGPU solo funciona cuando ninguna MatMul esta a 8 bits, lo que puede forzar a CPU o wasm en algunos navegadores.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el codigo fuente o adquirir una licencia alternativa de Ultralytics.
- No se documentan sesgos del modelo ni composicion del dataset de entrenamiento; el riesgo de clasificacion erronea en dominios distintos al de entrenamiento no puede evaluarse.
- No hay informacion sobre idiomas ni etiquetas de clase soportadas mas alla de la referencia a coco-cls en las mediciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin senales de validacion por la comunidad.
- El modelo es exclusivamente de clasificacion: no sirve para deteccion, segmentacion ni tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-cls-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-cls.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
