# Younicorn/yolo-world-l-ONNX

## Resumen

YOLO-World L ONNX es un paquete de grafos ONNX exportados a partir de los pesos oficiales de YOLOv8l-worldv2 de Ultralytics, un detector de objetos de vocabulario abierto (open-vocabulary) basado en la arquitectura YOLOv8 en su variante "large". El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (`fp16`, `fp32` e `int16` A16W8), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los modelos directamente sin depender de PyTorch.

El modelo resuelve deteccion de objetos con vocabulario abierto: en lugar de limitarse a las 80 clases de COCO, acepta indicaciones textuales o embeddings de texto para detectar categorias arbitrarias, lo que lo hace util en pipelines de vision por computador donde las clases cambian con frecuencia o no estan predefinidas. La relevancia actual radica en su portabilidad: al estar en ONNX con pesos externos y con variantes cuantizadas, puede desplegarse en GPU, CPU, WebGPU, WASM y NPU sin reentrenamiento.

El repositorio ocupa aproximadamente 0,5 GB, no incluye informacion de pipeline ni de idiomas, y se distribuye bajo licencia AGPL-3.0, heredada de los pesos originales de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8l-worldv2 (detector de objetos de vocabulario abierto, familia YOLOv8 large) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, fp32, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de texto dependen del codificador de texto asociado) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un export ONNX de `yolov8l-worldv2.pt`, el checkpoint oficial de Ultralytics para YOLO-World v2 en tamano large. YOLO-World combina un backbone y una cabeza de deteccion de la familia YOLOv8 con un modulo de alineacion texto-imagen que permite condicionar la deteccion mediante indicaciones textuales o embeddings de texto, habilitando deteccion de vocabulario abierto. Al ser un export, la arquitectura interna no se modifica respecto al checkpoint original; el repositorio solo redistribuye los grafos en distintas precisiones.

No se proporcionan en la informacion disponible datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector). La innovacion tecnica destacable del paquete es la publicacion simultanea de tres precisiones con pesos externos y la medicion de fidelidad frente al grafo float32 de referencia mediante similitud coseno sobre entradas reales.

## Capacidades

- Deteccion de objetos de vocabulario abierto: acepta indicaciones textuales o embeddings para detectar categorias no restringidas a COCO.
- Deteccion en imagenes con precisiones fp16, fp32 e int16 (A16W8), seleccionables segun el hardware objetivo.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y NPU.
- Salida de detecciones (cajas y clases) comparable a la del grafo float32 de referencia, con fidelidad medida por similitud coseno.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo de vision puro.
- No se documentan capacidades multilingues; el manejo de texto depende del codificador de texto que acompanie al uso de YOLO-World.

## Casos de uso

- Deteccion de objetos en produccion con clases personalizadas: el modelo puede detectar categorias definidas por texto en tiempo de ejecucion, lo que permite adaptar el inventario de clases sin reentrenar y desplegar el grafo ONNX en servidores con ONNX Runtime.
- Inferencia en el navegador: la variante fp16 es compatible con WebGPU y WASM, por lo que puede ejecutarse en clientes web para tareas de vision sin enviar imagenes a un servidor.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8) esta pensada para NPU, CPU, WebNN y WASM, adecuada para edge computing con recursos limitados.
- Procesamiento por lotes en CPU: las variantes int16 y fp16 reducen el tamano del modelo (48 MB y 94 MB respectivamente) y permiten ejecutar deteccion en equipos sin GPU dedicada.
- Integracion en pipelines C++ o C#: al ser grafos ONNX con pesos externos, pueden cargarse directamente en aplicaciones nativas sin dependencias de PyTorch.
- Prototipado rapido de sistemas de vision: la disponibilidad de fp32 de referencia (188 MB) permite validar resultados frente a las versiones cuantizadas antes de elegir la precision de produccion.
- Analisis de imagenes en entornos con requisitos de portabilidad: el formato ONNX facilita mover el mismo modelo entre GPU, CPU y aceleradores sin cambiar el codigo de inferencia.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 94 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 67,61 %; agreement 99,72 % | 34,6 imagenes/s (GPU) | 445 MB |
| fp32 | 188 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 67,55 % | 37,9 imagenes/s (GPU) | 675 MB |
| int16 | 48 MB | NPU, CPU, WebNN, WASM | detection coco-val: f1 67,76 %; agreement 97,49 % | no disponible | no disponible |

La fidelidad ("agreement") es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La memoria indicada corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: 445 MB para fp16 y 675 MB para fp32 en carga ligera segun las mediciones del autor; int16 no tiene memoria medida.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU de referencia usada en las mediciones; cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre deberia poder ejecutar fp16 y fp32.
- Cabe en GPU de consumo: si, las variantes fp16 y fp32 caben holgadamente en GPUs de consumo con 4 GB o mas; int16 esta orientada a NPU y CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 34,6 imagenes/s en GPU para fp16 y 37,9 imagenes/s para fp32, medidos en RTX 4070 Ti; no hay datos de latencia ni throughput para int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World L ONNX (este) | no disponible | no aplica | f1 67,61 % en coco-val (fp16) | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8l-worldv2 (Ultralytics, PyTorch) | no disponible | no aplica | referencia float32 del export | AGPL-3.0 | GitHub / Ultralytics |
| YOLOv8l (deteccion cerrada COCO) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente; revisar implicaciones legales antes de produccion.
- Riesgo de alucinacion: como detector de vocabulario abierto, puede producir detecciones falsas para etiquetas de texto ambiguas o poco representadas.
- La calidad se ha medido solo en coco-val; no hay datos de rendimiento en dominios especializados.
- La variante int16 presenta un agreement del 97,49 % frente al float32, inferior al 99,72 % de fp16; puede degradar detecciones en casos limite.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible.
- El modelo no incluye el codificador de texto; el uso de indicaciones textuales requiere componentes adicionales de YOLO-World no incluidos en este repositorio.
- Los pesos externos (`*.onnx_data`) deben distribuirse junto al grafo ONNX; cargar solo el `.onnx` producira errores.
- No hay informacion sobre parametros totales ni sobre el proceso de entrenamiento del checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-l-ONNX
- Pesos originales (YOLOv8l-worldv2): https://github.com/ultralytics/assets/releases/latest/download/yolov8l-worldv2.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
