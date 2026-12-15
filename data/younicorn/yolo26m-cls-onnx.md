# Younicorn/yolo26m-cls-ONNX

## Resumen

Younicorn/yolo26m-cls-ONNX es un repositorio de grafos ONNX derivados del modelo de clasificacion de imagenes YOLO26m-cls publicado por Ultralytics. El autor (Younicorn) empaqueta en un unico repositorio las distintas precisiones del modelo convertidas a ONNX, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargarlas directamente sin depender del ecosistema PyTorch.

El paquete incluye dos precisiones activas: fp16 (23 MB) y fp32 (47 MB), junto con los pesos externos en ficheros `.onnx_data` que acompanan a cada grafo. Segun la model card, las variantes que perdian calidad o no aportaban ganancias fueron eliminadas. El modelo base es un clasificador de imagenes de la familia YOLO26 en su variante "m", orientado a tareas de vision por computador.

Su relevancia radica en la portabilidad: al estar en ONNX con precisiones reducidas, puede desplegarse en entornos sin GPU dedicada o en navegador, con un consumo de memoria medido de entre 303 MB (fp16) y 423 MB (fp32) en carga ligera. El repositorio tiene un tamano de 0,1 GB y muy poca traccion (54 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de la familia YOLO26 (variante m, clasificacion de imagenes); arquitectura interna detallada no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16, fp32 (variantes cuantizadas adicionales eliminadas por perdida de calidad) |
| Idiomas soportados | no disponible (clasificacion de imagenes; sin datos de etiquetas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx` + `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `yolo26m-cls.pt`, un clasificador de imagenes de la familia YOLO26 de Ultralytics en variante "m" (medium). Se desconoce el detalle de la arquitectura interna, el numero de parametros, el dataset de entrenamiento y si hubo tecnicas de ajuste como RLHF o destilacion; la model card no aporta esa informacion. El repositorio no contiene el modelo original en PyTorch, sino su exportacion a grafos ONNX en dos precisiones.

La innovacion tecnica del paquete es la conversion y verificacion de fidelidad: la model card reporta una similitud coseno del 100,00 % entre la salida del grafo fp16 y la del grafo fp32 de referencia sobre entradas reales, medida con ONNX Runtime 1.29. Las precisiones que perdian calidad o no aportaban mejora fueron descartadas. Se publica tambien el grafo fp32 como referencia.

## Capacidades

- Clasificacion de imagenes: el modelo asigna una clase a una imagen de entrada (tarea de image classification).
- Inferencia en multiples runtimes: cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en GPU, CPU, WebGPU y WASM, segun la precision.
- Precision reducida (fp16) con fidelidad reportada del 100,00 % respecto a fp32.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision generativa ni audio.
- Capacidades multilingues: no disponibles (modelo de vision, sin etiquetas documentadas).

## Casos de uso

- Clasificacion de imagenes en produccion web: el grafo fp16 (23 MB) puede cargarse en el navegador mediante transformers.js o WebGPU para clasificar imagenes del cliente sin enviar datos al servidor, con un consumo de memoria de 303 MB en carga ligera.
- Clasificacion en dispositivos sin GPU: el grafo fp32 o fp16 puede ejecutarse en CPU mediante ONNX Runtime, adecuado para entornos edge o servidores sin aceleracion, con 112,2 images/s (fp32) y 120,2 images/s (fp16) medidos en GPU.
- Integracion en aplicaciones C++ o C#: al ser ONNX, puede embeberse en aplicaciones de escritorio o servicios nativos sin dependencia de PyTorch.
- Filtrado y organizacion automatica de imagenes: clasificar lotes de imagenes para etiquetado previo o enrutamiento en pipelines de datos.
- Prototipado de sistemas de vision: usar el grafo fp32 como referencia y el fp16 para despliegue, aprovechando la fidelidad del 100,00 % reportada.
- Inferencia en navegador con WASM: para demos o herramientas ligeras que clasifiquen imagenes localmente sin backend.

## Benchmarks y rendimiento

La model card reporta mediciones de rendimiento y fidelidad en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 23 MB | GPU, CPU, WebGPU, WASM | coco-cls: fidelidad 100,00 % | 120,2 images/s (GPU) | 303 MB |
| fp32 | 47 MB | GPU, CPU, WebGPU, WASM | referencia float32 | 112,2 images/s (GPU) | 423 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores son mediciones de velocidad, memoria y fidelidad del propio autor, no de precision de clasificacion sobre un dataset de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida en carga ligera es de 303 MB (fp16) y 423 MB (fp32), que incluye el runtime y los pesos.
- GPU recomendadas: la model card solo referencia una RTX 4070 Ti (12 GB) como banco de pruebas; no se listan otras GPU.
- Cabe en GPU de consumo: si, segun las mediciones (RTX 4070 Ti); por tamano de pesos (23-47 MB) es plausible en cualquier GPU moderna, aunque no se documentan pruebas en otras.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Latencia y throughput: 120,2 images/s (fp16, GPU) y 112,2 images/s (fp32, GPU) en RTX 4070 Ti; no se reportan cifras para CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base `yolo26m-cls.pt` de Ultralytics seria el referente natural en PyTorch, pero no se aportan sus especificaciones ni resultados de clasificacion para comparar.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos o servicios en red puede exigir liberar el codigo fuente, por lo que conviene revisar el cumplimiento legal antes de produccion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas; no se reportan metricas de precision sobre datasets de referencia.
- Contexto e idioma: no aplica (modelo de vision); las etiquetas de clase no estan documentadas en la informacion disponible.
- Fidelidad reportada del 100,00 % en fp16: es una medicion del autor sobre entradas reales con similitud coseno, no una garantia de precision de clasificacion.
- Memoria: las cifras (303-423 MB) corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Traccion muy baja (54 descargas, 0 likes): no hay evidencia de uso en produccion ni soporte de la comunidad.
- Fecha de creacion y actualizacion en 2026: el repositorio es reciente y puede carecer de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-cls-ONNX
- Modelo base (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-cls.pt
