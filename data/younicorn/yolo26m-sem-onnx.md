# Younicorn/yolo26m-sem-ONNX

## Resumen

yolo26m-sem-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26m-sem publicado por Ultralytics, distribuido por el usuario Younicorn. No se trata de un modelo de lenguaje, sino de un modelo de vision por computador orientado a tareas de segmentacion (el sufijo "sem" apunta a segmentacion semantica) dentro de la familia YOLO. El repositorio empaqueta el modelo en dos precisiones: fp16 y una cuantizacion dinamica propia denominada yd-q8mf16, con pesos externos adjuntos en ficheros .onnx_data.

La relevancia de este repositorio es practica: ofrece el modelo listo para ejecutarse en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js), sin necesidad de convertir los pesos desde PyTorch. Las mediciones del autor se realizaron sobre una NVIDIA RTX 4070 Ti con ONNX Runtime 1.29, con tamanos de 27 MB (fp16) y 14 MB (yd-q8mf16), y velocidades en torno a 52-57 items/s.

La informacion disponible es muy limitada: el repositorio no incluye model card detallada de arquitectura, no declara idiomas, no publica benchmarks de tareas estandar y no especifica el dataset de entrenamiento. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m-sem (familia YOLO de Ultralytics, vision); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16; yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo en float16) |
| Idiomas soportados | no disponible (modelo de vision, sin salida textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (.onnx_data) |

## Arquitectura y entrenamiento

El modelo subyacente es yolo26m-sem.pt, publicado en el repositorio de assets de Ultralytics. Por la nomenclatura de la familia YOLO, se trata de una red convolucional de deteccion/segmentacion de una sola etapa, en la variante de tamano "m" (medium) y con cabecera de segmentacion semantica ("sem"). No se dispone de informacion sobre el numero de capas, el backbone exacto, el dataset de entrenamiento ni el numero de imagenes o epocas utilizadas.

El repositorio no aporta detalles sobre el proceso de entrenamiento (funcion de perdida, aumentos de datos, destilacion). La unica informacion tecnica sobre el proceso de conversion es que los grafos float32 sirvieron como referencia para generar las variantes fp16 y yd-q8mf16, y que las variantes que perdian calidad fueron descartadas en lugar de publicarse. La cuantizacion yd-q8mf16 es una tecnica propietaria del autor ("Youni Dynamic") que aplica 8,4 bits de media manteniendo el computo en float16.

## Capacidades

- Segmentacion semantica de imagenes (tarea principal, segun el sufijo "sem" y la metrica "coco-sem" citada por el autor).
- Inferencia en GPU, CPU y WebAssembly; la variante fp16 tambien en WebGPU.
- Compatibilidad con cualquier programa que use ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion con pesos externos, lo que permite cargar el grafo y sus datos por separado.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de lenguaje natural.
- No se documentan capacidades multimodales mas alla de la vision.

## Casos de uso

- Segmentacion de imagenes en pipelines de produccion: el grafo ONNX se carga directamente en ONNX Runtime sin conversion previa desde PyTorch, lo que simplifica el despliegue en servicios backend escritos en Python, C++ o C#.
- Procesamiento en el navegador: la variante fp16 puede ejecutarse en WebGPU y la yd-q8mf16 en wasm, lo que permite segmentar imagenes en el cliente sin enviar datos a un servidor, util para privacidad.
- Analisis de imagenes en aplicaciones de escritorio: con 14-27 MB de pesos, el modelo cabe en aplicaciones ligeras y puede distribuirse junto al binario.
- Prototipado rapido de tareas de segmentacion: al estar disponible en ONNX con dos precisiones, permite comparar calidad y velocidad sin entrenar ni convertir el modelo.
- Despliegue en dispositivos con recursos limitados: la variante yd-q8mf16 reduce el tamano a la mitad (14 MB) y usa unos 415 MB de VRAM, lo que la hace apta para GPUs modestas o ejecucion en CPU.
- Integracion en herramientas de anotacion o preetiquetado: el modelo puede generar mascaras semanticas preliminares que un humano revisa despues, acelerando la creacion de datasets.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son mediciones de fidelidad, velocidad y VRAM sobre una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (fidelidad a float32, coco-sem) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 27 MB | 99,92 % | 51,9 items/s | 427 MB |
| yd-q8mf16 | 14 MB | 98,99 % | 56,9 items/s | 415 MB |

No se han publicado resultados de benchmarks estandar (mAP, mIoU u otras metricas de la tarea) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 427 MB para fp16 y 415 MB para yd-q8mf16 (medidos en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime; el autor midio sobre RTX 4070 Ti. No se especifican otras GPU.
- Cabe en GPU de consumo: si, con un consumo de VRAM inferior a 0,5 GB en ambas precisiones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), WebGPU para fp16, WebAssembly para yd-q8mf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: 51,9 items/s (fp16) y 56,9 items/s (yd-q8mf16) en la RTX 4070 Ti, segun el autor.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de segmentacion en la informacion proporcionada para establecer una comparativa fiable de parametros, contexto o rendimiento. La unica referencia es el modelo original yolo26m-sem.pt de Ultralytics, del que este repositorio es una conversion a ONNX.

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| yolo26m-sem-ONNX | ONNX | fp16, yd-q8mf16 | AGPL-3.0 | Hugging Face |
| yolo26m-sem.pt (original) | PyTorch | float32 (referencia) | AGPL-3.0 | Assets de Ultralytics |

## Limitaciones y advertencias

- La informacion publicada es minima: no hay model card con arquitectura, dataset ni metricas de tarea, lo que dificulta evaluar su calidad real mas alla de la fidelidad a float32.
- La fidelidad del 98,99 % de yd-q8mf16 es una similitud coseno frente al grafo float32, no una metrica de precision de la tarea; puede ocultar degradaciones localizadas.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad.
- La licencia AGPL-3.0 es copyleft fuerte: el uso en servicios en red puede obligar a liberar el codigo del servicio; conviene revisarlo antes de un despliegue comercial.
- No se declaran sesgos, pero al ser un modelo de vision entrenado por Ultralytics, hereda los sesgos de su dataset de entrenamiento, no documentado aqui.
- Riesgo de alucinacion en el sentido de segmentaciones erroneas en imagenes fuera de la distribucion de entrenamiento; no hay datos para cuantificarlo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-12), por lo que no hay validacion de la comunidad.
- No se especifican los idiomas ni el dominio de aplicacion; el uso en produccion requiere validacion propia sobre datos representativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26m-sem-ONNX
- Modelo original (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-sem.pt
- Repositorio de Ultralytics: https://github.com/ultralytics
