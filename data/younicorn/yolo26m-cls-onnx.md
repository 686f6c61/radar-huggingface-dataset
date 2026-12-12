# Younicorn/yolo26m-cls-ONNX

## Resumen

yolo26m-cls-ONNX es una conversión a formato ONNX del modelo de clasificación de imágenes yolo26m-cls, publicado por el usuario Younicorn. El modelo original proviene de los assets oficiales de Ultralytics (repositorio de releases de GitHub) y esta pensado para tareas de clasificación de imágenes dentro de la familia YOLO. El repositorio empaqueta el grafo en dos precisiones (fp16 y una cuantización dinámica propietaria denominada Youni Dynamic) para que cualquier programa basado en ONNX Runtime pueda cargarlo directamente en Python, C++, C#, WebGPU o transformers.js.

La relevancia de esta ficha es doble: por un lado, ofrece una vía de despliegue de un clasificador YOLO sin depender del stack de PyTorch ni de Ultralytics; por otro, documenta una cuantización dinámica a 8.4 bits medios que, según el autor, multiplica por casi cuatro la velocidad de inferencia (de 27.3 a 100.5 items/s) con una fidelidad del 99 % respecto al grafo float32 de referencia. El repositorio es de tamano practicamente nulo (0.0 GB reportados) y no registra descargas ni likes en el momento de la consulta.

No se dispone de informacion sobre la arquitectura interna del modelo original, el numero de parametros, el contexto (no aplica, es un modelo de vision) ni los datos de entrenamiento. La model card se limita a describir el empaquetado ONNX, las precisiones disponibles y las metricas de velocidad y VRAM medidas en una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de imagenes de la familia YOLO, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 y yd-q8mf16 (Youni Dynamic, 8.4 bits de media) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo yolo26m-cls original en la documentacion disponible. Por la denominacion y la procedencia (assets oficiales de Ultralytics), se trata de un clasificador de imagenes de la familia YOLO, pero no se detalla si emplea un backbone CNN, un transformer visual o una arquitectura hibrida, ni el numero de capas o parametros.

Tampoco se documentan los datos de entrenamiento, el numero de imagenes, la composicion del dataset ni si hubo tecnicas de aumento o regularizacion. La unica informacion tecnica relevante es la del proceso de exportacion: el autor genera grafos ONNX en fp16 y en una cuantizacion dinamica propia (Youni Dynamic) que aplica 8.4 bits de media con computo en float16. Los grafos float32 de referencia no se publican, aunque se usan como patron para medir la fidelidad de las variantes. Las variantes que perdian calidad fueron eliminadas y no se listan.

## Capacidades

- Clasificacion de imagenes: el modelo asigna una clase a una imagen de entrada, evaluado sobre el dataset coco-cls segun la model card.
- Inferencia en multiples entornos: los grafos ONNX se cargan desde Python, C++, C#, WebGPU y transformers.js mediante ONNX Runtime.
- Ejecucion en CPU, GPU y wasm: la variante yd-q8mf16 puede correr en CPU y wasm, y en WebGPU cuando no hay MatMul a 8 bits.
- Precision configurable: dos variantes, fp16 (mayor fidelidad) y yd-q8mf16 (mayor velocidad y menor huella de VRAM).
- No se documentan capacidades de deteccion de objetos, segmentacion, tool calling, agentes ni procesamiento de lenguaje, al tratarse de un clasificador de vision.

## Casos de uso

- Clasificacion de imagenes en produccion sin PyTorch: el grafo ONNX se carga directamente en un runtime de ONNX Runtime, lo que simplifica el despliegue en servicios donde no se quiere arrastrar el stack de Ultralytics.
- Etiquetado automatizado de catalogos de imagenes: con 100.5 items/s en la variante yd-q8mf16 sobre una RTX 4070 Ti, es adecuado para preclasificar lotes grandes de imagenes antes de una revision humana.
- Filtrado previo en pipelines de vision: usar el clasificador como primera etapa para descartar o enrutar imagenes antes de modelos mas costosos de deteccion o segmentacion.
- Inferencia en el navegador: la variante yd-q8mf16 puede ejecutarse en wasm y WebGPU, lo que permite clasificar imagenes en cliente sin enviar datos al servidor.
- Despliegue en dispositivos con poca VRAM: la variante cuantizada consume 281 MB de VRAM y la fp16 317 MB, por lo que cabe en GPU de gama baja y en entornos con memoria limitada.
- Integracion en aplicaciones .NET o C++: al ser ONNX estandar, se puede incorporar en aplicaciones de escritorio o backend en C# o C++ mediante ONNX Runtime sin dependencias de Python.

## Benchmarks y rendimiento

Los unicos datos publicados son las mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, usando el dataset coco-cls. La calidad se expresa como fidelidad al grafo float32 (similitud coseno de las salidas sobre entradas reales).

| Precision | Tamano | Calidad (fidelidad a float32) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 23 MB | 100.00 % | 27.3 items/s | 317 MB |
| yd-q8mf16 | 14 MB | 99.00 % | 100.5 items/s | 281 MB |

No se han publicado resultados de benchmarks estandar (top-1, top-5 en ImageNet u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 317 MB para fp16 y 281 MB para yd-q8mf16, segun las mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime y CUDA; el autor midio en una RTX 4070 Ti. No se especifican modelos A100 o H100, aunque por el tamano del grafo deberian ser compatibles.
- Cabe en GPU de consumo: si, con amplio margen; 281-317 MB de VRAM permiten ejecutarlo en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, WebGPU y transformers.js; la variante yd-q8mf16 tambien en CPU y wasm.
- Latencia y throughput: 27.3 items/s en fp16 y 100.5 items/s en yd-q8mf16 sobre RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El autor no incluye comparaciones con otras variantes de YOLO ni con clasificadores alternativos, y no se han publicado metricas estandar que permitan situar el modelo frente a opciones como ResNet, EfficientNet o ViT. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo original ni del proceso de exportacion.
- Riesgo de alucinacion no aplica en sentido estricto, pero si existe riesgo de clasificaciones erroneas en imagenes fuera de la distribucion del dataset de entrenamiento, que no se detalla.
- La fidelidad de la variante yd-q8mf16 es del 99 % respecto a float32, por lo que hay una perdida de calidad medible frente al grafo de referencia.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial requiere cumplir sus condiciones, incluida la obligacion de liberar el codigo fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red.
- El repositorio no registra descargas ni likes, y el tamano reportado es de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que la medicion es imprecisa; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- No se especifican los idiomas ni el dominio de las clases del clasificador; la unica referencia es el dataset coco-cls.
- Los grafos float32 de referencia no se publican, lo que limita la verificacion independiente de la fidelidad reportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26m-cls-ONNX
- Modelo original (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-cls.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
