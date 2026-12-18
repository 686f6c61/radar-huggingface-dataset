# Younicorn/yolo-nas-l-ONNX

## Resumen

Younicorn/yolo-nas-l-ONNX es un repositorio de grafos ONNX derivados del modelo de deteccion de objetos YOLO-NAS-L (variante grande), publicado por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una conversion a ONNX del checkpoint oficial `yolo_nas_l.pt` distribuido por Ultralytics en su repositorio de assets. El repositorio empaqueta varias precisiones numericas (fp32, fp16 e int16 con activaciones int16 y pesos int8, A16W8) en un unico lugar, con pesos externos adjuntos (`*.onnx_data`), de modo que cualquier runtime de ONNX puede cargarlos directamente.

La relevancia practica del repositorio radica en la portabilidad: los grafos ONNX funcionan en Python, C++, C# o navegador mediante onnxruntime-web (WebGPU y WASM a partir de la version 1.30), lo que permite desplegar deteccion de objetos en entornos sin PyTorch. El autor reporta fidelidad frente al grafo fp32 medida como similitud coseno y F1 sobre COCO-val, con una perdida de calidad muy reducida en int16 (F1 72,67 % frente a 72,75 % en fp32) y una reduccion de tamano de 178 MB a 46 MB.

El repositorio ocupa 0,4 GB, tiene 87 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia AGPL-3.0, heredada del checkpoint original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-NAS-L (detector de objetos de una etapa, familia YOLO-NAS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,4 GB |
| Pipeline | object-detection |
| Libreria | onnx |

## Arquitectura y entrenamiento

YOLO-NAS es una familia de detectores de objetos de una etapa presentada por Deci AI, que combina bloques de atencion con bloques de convolucion y utiliza tecnicas de entrenamiento con cuantizacion consciente (QAT) y destilacion. El checkpoint `yolo_nas_l.pt` es la variante grande de la familia y se distribuye en el repositorio de assets de Ultralytics. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se empleo RLHF o DPO; al tratarse de un modelo de vision, esos conceptos no aplican directamente.

La innovacion de este repositorio concreto no esta en el entrenamiento, sino en la conversion y empaquetado de precisiones. El autor publica el grafo fp32 como referencia y construye a partir de el las variantes fp16 e int16, descartando las que perdian calidad o no aportaban ganancia. La variante int16 usa activaciones int16 con pesos int8 (A16W8), orientada a NPU, CPU, WebNN y WASM. Los pesos se almacenan en ficheros externos `*.onnx_data` junto a cada grafo `onnx/{component}_{precision}.onnx`.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes y clases) segun el pipeline object-detection.
- Ejecucion en GPU, CPU, WebGPU y WASM mediante ONNX Runtime.
- Soporte en navegador con onnxruntime-web 1.30 o posterior; para WebGPU es necesario importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.
- Tres precisiones seleccionables segun el compromiso entre tamano, velocidad y fidelidad.
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues, vision multimodal, audio o modo de razonamiento; no aplican a un detector de objetos.

## Casos de uso

- Deteccion de objetos en el navegador: el grafo int16 o fp16 puede cargarse con onnxruntime-web (WebGPU o WASM) para ejecutar inferencia en cliente sin backend, util en aplicaciones web que procesan imagenes del usuario localmente.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8) esta pensada para NPU, CPU, WebNN y WASM, lo que permite integrar deteccion en equipos de borde con aceleradores de bajo consumo.
- Pipelines de vision en C++ o C#: al ser ONNX estandar, el grafo se carga directamente en aplicaciones de escritorio o servicios nativos sin dependencia de PyTorch.
- Servicio de inferencia en GPU con CUDA: la variante fp32 alcanza 31,8 imagenes/s en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, adecuada para procesamiento por lotes de imagenes en servidor.
- Prototipado y validacion de precisiones: el repositorio incluye el grafo fp32 de referencia y las variantes cuantizadas, lo que facilita comparar fidelidad (similitud coseno) y F1 sobre COCO-val antes de elegir una precision para produccion.
- Integracion en aplicaciones de analisis de imagen con requisitos de licencia copyleft: al estar bajo AGPL-3.0, encaja en proyectos que ya aceptan esa licencia y necesitan un detector con pesos ONNX listos para usar.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = identico). El tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos).

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 178 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 72,75 % | 31,8 imagenes/s (GPU) | 637 MB |
| fp16 | 89 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 71,26 %; agreement 99,81 % | 24,7 imagenes/s (GPU) | 431 MB |
| int16 | 46 MB | NPU, CPU, WebNN, WASM | detection coco-val: F1 72,67 %; agreement 97,24 % | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP por clase o latencia en CPU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta 637 MB de memoria de proceso en carga ligera para fp32 y 431 MB para fp16 en una RTX 4070 Ti; un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, con 637 MB (fp32) o 431 MB (fp16) de memoria de proceso en carga ligera, cualquier GPU consumer con al menos 1 GB libre es suficiente.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o posterior para WebGPU y WASM, y proveedores NPU, CPU y WebNN para la variante int16.
- Latencia y throughput: 31,8 imagenes/s en GPU para fp32 y 24,7 imagenes/s en GPU para fp16; no se reportan cifras para int16 ni para CPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, otras variantes de YOLO-NAS, YOLOv8 o YOLO11) para construir una comparativa con parametros, contexto, rendimiento y licencia. Los unicos datos disponibles son los del propio repositorio.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en servicios en red puede obligar a liberar el codigo fuente, por lo que debe revisarse antes de integrarlo en produccion.
- El modelo es un detector de objetos generico entrenado sobre COCO; el rendimiento en dominios especificos (medico, industrial, satelital) no esta garantizado.
- La variante fp16 presenta una caida de F1 de 72,75 % a 71,26 % respecto a fp32, y la variante int16 tiene un agreement del 97,24 % frente al grafo fp32; conviene validar la precision elegida con datos propios.
- En navegador, la importacion `onnxruntime-web` sin el sufijo `/webgpu` usa el proveedor WebGPU antiguo, con el que algunos grafos fp16 dan salidas incorrectas; es necesario onnxruntime-web 1.30 o posterior y el import correcto.
- No se dispone de informacion sobre sesgos, tasas de falsos positivos por clase ni comportamiento en imagenes de baja resolucion o condiciones adversas.
- El repositorio tiene un uso muy bajo (87 descargas, 0 likes) y no cuenta con validacion de la comunidad; conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo-nas-l-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_l.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
