# Younicorn/yolo-world-x-ONNX

## Resumen

Younicorn/yolo-world-x-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO-World v2 en su variante extra-large (yolov8x-worldv2), un detector de objetos de vocabulario abierto. Lo publica el usuario Younicorn y no es un modelo de lenguaje, sino un modelo de vision por computador exportado a ONNX con varias precisiones (fp32, fp16 e int16) y pesos externos.

El repositorio agrupa en un unico lugar todas las precisiones disponibles, con nombres del tipo `onnx/{component}_{precision}.onnx`, de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. La relevancia actual reside en que permite desplegar deteccion de objetos de vocabulario abierto en entornos muy diversos (GPU, CPU, WebGPU, WASM, NPU) con un modelo cuantizado de tamano reducido.

El modelo base es YOLOv8x-World v2 de Ultralytics, que combina un backbone YOLOv8x con capacidades de deteccion guiada por texto. El repositorio ocupa aproximadamente 0,5 GB e incluye el grafo de referencia en float32 junto con las versiones optimizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8x-World v2 (detector de objetos de vocabulario abierto) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 (float32), fp16 (float16), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv8x-World v2, un detector de objetos de una etapa basado en la arquitectura YOLOv8 en su variante extra-large, adaptado para deteccion de vocabulario abierto. Este tipo de modelos permite detectar categorias especificadas mediante texto, no solo las clases fijas de COCO. El repositorio no documenta el entrenamiento del modelo base: los datos de entrenamiento, el numero de tokens o imagenes y si hubo tecnicas de ajuste fino no estan disponibles en la informacion proporcionada.

La aportacion del repositorio es la exportacion a ONNX en tres precisiones, con pesos externos junto a cada grafo. Segun la model card, las variantes que perdian calidad o no aportaban nada fueron eliminadas. Se mide la fidelidad como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La version int16 usa activaciones int16 y pesos int8 (A16W8), pensada para NPU, CPU, WebNN y WASM.

## Capacidades

- Deteccion de objetos en imagenes con vocabulario abierto (categorias definidas por texto).
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Compatibilidad con GPU (CUDA), CPU, WebGPU, WASM, NPU y WebNN segun la precision.
- Tres niveles de precision intercambiables: fp32 como referencia, fp16 para GPU/CPU/WebGPU/WASM e int16 para NPU/CPU/WebNN/WASM.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en servidor con GPU: la version fp16 alcanza 33,5 imagenes/s en una RTX 4070 Ti con ONNX Runtime 1.29 y CUDA, adecuada para pipelines de analisis de video en tiempo casi real.
- Despliegue en navegador: la version fp16 es compatible con WebGPU y WASM, lo que permite ejecutar deteccion de objetos en el cliente sin servidor.
- Inferencia en CPU de bajo coste: la version int16 (74 MB) esta pensada para CPU, NPU y WebNN, util en dispositivos edge o entornos sin GPU.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar, se cargan directamente desde C# o C++ con ONNX Runtime sin dependencias de Python.
- Deteccion de vocabulario abierto en catalogos o inventarios: al ser un modelo YOLO-World, permite especificar categorias por texto para tareas de conteo o localizacion de objetos personalizados.
- Prototipado rapido con transformers.js: la compatibilidad con transformers.js facilita pruebas en entornos JavaScript sin infraestructura adicional.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 146 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 67,85 %; agreement 99,51 % | 33,5 imagenes/s (GPU) | 505 MB |
| fp32 | 292 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 67,87 % | 31,8 imagenes/s (GPU) | 791 MB |
| int16 | 74 MB | NPU, CPU, WebNN, WASM | detection coco-val: f1 68,20 %; agreement 97,41 % | no disponible | no disponible |

La fidelidad (agreement) se mide como similitud coseno frente al grafo float32. La memoria corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida es de 505 MB (fp16) y 791 MB (fp32) en carga ligera.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Compatibilidad consumer: si, cabe en GPU consumer como la RTX 4070 Ti citada; las versiones int16 y fp16 tambien estan orientadas a CPU, NPU y WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN.
- Latencia y throughput: 33,5 imagenes/s en fp16 y 31,8 imagenes/s en fp32 sobre RTX 4070 Ti; int16 sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo-world-x-ONNX | no disponible | no aplica | f1 67,85-68,20 % en coco-val | AGPL-3.0 | Hugging Face (ONNX) |
| yolov8x-worldv2.pt (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |
| Otras exportaciones ONNX de YOLO-World | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere evaluacion legal.
- Riesgo de alucinacion o falsos positivos propio de detectores de vocabulario abierto: las categorias definidas por texto pueden producir detecciones erroneas.
- La fidelidad de int16 (agreement 97,41 %) es inferior a la de fp16 (99,51 %) frente al grafo float32.
- No se documentan sesgos del modelo base ni composicion de datos de entrenamiento.
- Los datos de velocidad y memoria corresponden a un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y pueden variar en otras configuraciones.
- Repositorio con muy poca adopcion (40 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-x-ONNX
- Modelo base (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolov8x-worldv2.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
- Busqueda web sin resultados relevantes adicionales (solo se devolvio la portada de France 24, no relacionada con el modelo).
