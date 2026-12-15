# Younicorn/rtdetr-l-ONNX

## Resumen

`Younicorn/rtdetr-l-ONNX` es un repositorio de grafos ONNX derivados del modelo de deteccion de objetos RT-DETR-L publicado por Ultralytics, preparado para ejecutarse en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, WebGPU, WASM). El autor, Younicorn, empaqueta en un unico repositorio tres precisiones distintas del mismo modelo (`fp16`, `fp32` e `int16`), junto con sus pesos externos, para facilitar el despliegue en entornos heterogeneos sin necesidad de reconvertir el modelo original.

El modelo resuelve deteccion de objetos en imagenes (clase COCO) con una arquitectura transformer end-to-end sin NMS, y su relevancia radica en que ofrece una alternativa lista para produccion frente al `.pt` de PyTorch, con metricas de fidelidad medidas frente al grafo de referencia en float32. El repositorio ocupa aproximadamente 0,5 GB e incluye todas las precisiones en un solo lugar, lo que simplifica la seleccion segun el hardware objetivo (GPU, CPU, NPU o WebGPU).

No se trata de un modelo de lenguaje, sino de un modelo de vision por computador, por lo que las secciones de contexto, idiomas y generacion de texto no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-L (transformer de deteccion de objetos end-to-end, sin NMS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16, fp32, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es RT-DETR-L, un detector de objetos basado en transformer (Real-Time DEtection TRansformer) que elimina la necesidad de supresion de no maximos (NMS) mediante un decodificador con consultas aprendidas. El repositorio no incluye informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre procesos de ajuste fino o RLHF; estos datos corresponden al modelo original de Ultralytics y no se detallan en la model card.

La contribucion tecnica del repositorio es la exportacion a ONNX en tres precisiones, con pesos externos alojados junto a cada grafo. Se midio la fidelidad de cada precision frente al grafo float32 de referencia mediante similitud coseno sobre entradas reales, y se descartaron las variantes que perdian calidad o no aportaban ganancia. El grafo float32 de referencia tambien se publica.

## Capacidades

- Deteccion de objetos en imagenes sobre las clases del conjunto COCO.
- Ejecucion en multiples backends ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de precision fp16 para GPU, CPU, WebGPU y WASM.
- Soporte de precision int16 (A16W8) orientada a NPU, CPU, WebNN y WASM.
- Inferencia sin NMS gracias a la naturaleza end-to-end de RT-DETR.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Deteccion de objetos en aplicaciones web en el navegador: el grafo `fp16` puede cargarse con transformers.js o WebGPU/WASM, permitiendo inferencia local sin servidor y sin enviar imagenes a la nube.
- Sistemas de vigilancia y analisis de video en tiempo real: con 34,5 imagenes/s en GPU (RTX 4070 Ti) en `fp16`, es adecuado para pipelines de video con deteccion por fotograma.
- Despliegue en dispositivos edge con NPU: la precision `int16` (A16W8) esta pensada para NPU, CPU, WebNN y WASM, lo que facilita la inferencia en hardware de bajo consumo.
- Integracion en aplicaciones de escritorio en C++ o C#: al ser ONNX con pesos externos, cualquier programa ONNX Runtime puede cargar los grafos directamente sin dependencias de PyTorch.
- Procesamiento por lotes en servidor con CPU: las precisiones `fp16` e `int16` permiten ejecutar deteccion en CPU cuando no hay GPU disponible, con un consumo de memoria medido de 393 MB en `fp16`.
- Prototipado y validacion de modelos de vision: al publicarse el grafo `fp32` de referencia y las metricas de fidelidad, sirve como base para comparar cuantizaciones y verificar perdidas de calidad antes de desplegar.
- Automatizacion de inventario o conteo de objetos en imagenes: la deteccion COCO cubre categorias comunes (personas, vehiculos, animales, objetos cotidianos) utiles en tareas de conteo y clasificacion visual.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (COCO-val) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| `fp16` | 66 MB | f1 65,48 %; agreement 98,85 % | 34,5 imagenes/s | 393 MB |
| `fp32` | 131 MB | f1 65,35 % | 33,8 imagenes/s | 541 MB |
| `int16` | 106 MB | f1 65,20 %; agreement 98,49 % | no disponible | no disponible |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se expresa como similitud coseno frente al grafo float32 (1 = identico). Los datos de velocidad y memoria de `int16` no se midieron en sus condiciones propias.

## Requisitos de hardware

- VRAM estimada: el proceso consume 393 MB en `fp16` y 541 MB en `fp32` en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA y ONNX Runtime es valida. No se especifican requisitos minimos.
- Cabe en GPU de consumo: si, con margen amplio, dado el bajo consumo de memoria medido.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 34,5 imagenes/s en `fp16` y 33,8 imagenes/s en `fp32` sobre RTX 4070 Ti; no hay datos de latencia ni de throughput para `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/rtdetr-l-ONNX` | no disponible | no aplica | f1 65,48 % (fp16, COCO-val) | AGPL-3.0 | ONNX en Hugging Face |
| RT-DETR-L original (Ultralytics) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | `.pt` en GitHub de Ultralytics |
| Otros detectores ONNX (YOLO, etc.) | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere evaluacion legal o licencia alternativa de Ultralytics.
- Modelo de vision: no genera texto ni razona; no debe usarse para tareas de lenguaje.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la deteccion puede producir falsos positivos y falsos negativos, especialmente en clases poco representadas de COCO.
- La precision `int16` no tiene datos publicados de velocidad ni memoria en sus condiciones propias.
- El consumo de memoria medido corresponde a carga ligera; lotes grandes o configuraciones por defecto de ONNX Runtime pueden aumentar el uso de memoria.
- No se detallan sesgos del modelo ni limitaciones de idioma porque no aplican a un detector de objetos.
- Los pesos externos (`*.onnx_data`) deben descargarse junto al grafo; no se pueden cargar de forma aislada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rtdetr-l-ONNX
- Modelo original RT-DETR-L de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/rtdetr-l.pt
