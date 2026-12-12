# Younicorn/yolo26s-seg-ONNX

## Resumen

yolo26s-seg-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias yolo26s-seg publicado por Ultralytics. El autor, Younicorn, distribuye el modelo convertido a formato ONNX con pesos en precision fp16, pensado para su carga directa en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, entre otros). El modelo original resuelve la tarea de segmentacion de objetos sobre imagenes, una de las tareas clasicas de la familia YOLO orientada a vision por computador en tiempo real.

El repositorio se publica bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics, y se distribuye con pesos externos en ficheros `*.onnx_data` junto al grafo principal. La unica precision publicada en el momento de la ficha es fp16, con un tamano de 22 MB y un rendimiento medido de 18,8 elementos por segundo sobre una NVIDIA RTX 4070 Ti con 12 GB de VRAM. No se han publicado datos sobre el numero de parametros, la longitud de contexto (no aplica a un modelo de vision) ni los idiomas soportados, ya que se trata de un modelo de segmentacion de imagenes y no de un modelo de lenguaje.

La relevancia de este repositorio reside en la portabilidad: al ofrecer el grafo en ONNX con pesos fp16, permite desplegar el modelo de segmentacion en entornos donde no se dispone de PyTorch, como aplicaciones .NET, navegadores con WebGPU o pipelines de inferencia basados en ONNX Runtime. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de instancias de la familia YOLO, derivado de yolo26s-seg de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 en pesos y computo); el autor indica que las variantes que perdian calidad fueron eliminadas y no se publican |
| Idiomas soportados | no disponible (no aplica a un modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de su pertenencia a la familia YOLO de Ultralytics para segmentacion de instancias. Se trata de un modelo de vision por computador que produce mascaras de segmentacion ademas de las detecciones de objetos habituales, pero no se especifican en la model card el numero de capas, el backbone, el mecanismo de atencion ni la composicion del dataset de entrenamiento. Tampoco se indica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, dado que no es un modelo de lenguaje.

La innovacion tecnica destacable de este repositorio es la conversion a ONNX con pesos fp16 y la organizacion del repositorio en torno a la ruta `onnx/{component}_{precision}.onnx`, con pesos externos en ficheros `*.onnx_data` adyacentes. Segun el autor, los grafos float32 son la referencia a partir de la cual se construyen los demas y no se publican. La calidad de la variante fp16 se mide como fidelidad al grafo float32 mediante similitud coseno sobre entradas reales, con un 99,81 % en el dataset coco-seg.

## Capacidades

- Segmentacion de instancias sobre imagenes: genera mascaras por objeto ademas de las detecciones, segun la tarea propia de yolo26s-seg.
- Inferencia en multiples runtimes: al ser un grafo ONNX, se puede cargar desde Python, C++, C#, transformers.js y cualquier programa compatible con ONNX Runtime.
- Ejecucion en GPU y WebGPU en la variante fp16, segun la tabla de precisiones del autor.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al no tratarse de un modelo de lenguaje.
- No se documentan modos especiales como thinking mode, vision-lenguaje o audio.

## Casos de uso

- Segmentacion de objetos en pipelines de vision industrial: el grafo ONNX fp16 de 22 MB se puede integrar en un sistema de inspeccion de calidad sobre lineas de produccion, cargandolo con ONNX Runtime en C++ o C# sin dependencia de PyTorch.
- Procesamiento de imagenes en aplicaciones .NET: al distribuirse como ONNX, se puede invocar desde C# mediante ONNX Runtime para tareas de segmentacion en aplicaciones de escritorio o servicios backend.
- Inferencia en navegador con WebGPU: la variante fp16 esta indicada para ejecutarse en WebGPU, lo que permite desplegar segmentacion de imagenes en el cliente sin servidor dedicado.
- Prototipado rapido en Python: cualquier script que use ONNX Runtime puede cargar el grafo directamente para validar la segmentacion sobre un conjunto de imagenes antes de integrarlo en produccion.
- Despliegue en entornos con GPU de consumo: con 437 MB de VRAM medidos en una RTX 4070 Ti, cabe en tarjetas graficas de gama media para tareas de segmentacion en tiempo real.
- Integracion en pipelines de analisis de imagenes medicas o de satelite: el modelo puede servir como componente de segmentacion dentro de un flujo mayor, siempre que la licencia AGPL-3.0 sea compatible con el proyecto.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son los de la tabla de precisiones, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 22 MB | GPU, WebGPU | vision coco-seg: fidelidad 99,81 % | 18,8 elementos/s | 437 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de segmentacion de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: 437 MB en la variante fp16, medidos sobre una RTX 4070 Ti con 12 GB.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti; cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre deberia poder ejecutar la variante fp16, aunque no se documentan pruebas en otros modelos.
- Cabe en GPU de consumo: si, con 437 MB de VRAM la variante fp16 es apta para tarjetas de gama media y baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) con CUDA o WebGPU; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: 18,8 elementos por segundo en la RTX 4070 Ti con ONNX Runtime 1.29 y CUDA, segun el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El repositorio no incluye tablas comparativas con otras variantes de YOLO ni con modelos de segmentacion alternativos, y no se han publicado datos de benchmarks que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial del modelo esta sujeto a las obligaciones de esta licencia copyleft, que exige distribuir el codigo fuente de las modificaciones y puede afectar a la integracion en productos propietarios.
- Solo se publica la variante fp16: el autor indica que las variantes que perdian calidad fueron eliminadas, por lo que no hay opciones de cuantizacion adicionales disponibles en este repositorio.
- Los grafos float32 de referencia no se publican, lo que limita la verificacion independiente de la fidelidad declarada.
- No se documentan sesgos conocidos ni riesgo de alucinacion, al no ser un modelo de lenguaje; sin embargo, como modelo de vision, puede fallar en escenas con oclusiones, objetos pequenos o condiciones de iluminacion adversas, aunque no se detallan en la model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- No se especifican los datasets de evaluacion mas alla de coco-seg para la medida de fidelidad, ni se detalla el procedimiento de medida de velocidad y VRAM.
- La fecha de creacion del repositorio (2026-12-12) es posterior a la fecha habitual de publicacion de modelos YOLO, lo que conviene verificar antes de adoptarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26s-seg-ONNX
- Modelo original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-seg.pt
