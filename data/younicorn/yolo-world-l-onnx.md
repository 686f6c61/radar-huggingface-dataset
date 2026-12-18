# Younicorn/yolo-world-l-ONNX

## Resumen

Younicorn/yolo-world-l-ONNX es un repositorio de grafos ONNX derivados de YOLO-World v2 en su variante large (yolov8l-worldv2.pt), un modelo de deteccion de objetos de vocabulario abierto desarrollado por Ultralytics. El repositorio no entrena un modelo nuevo: exporta el checkpoint original a ONNX en tres precisiones (fp32, fp16 e int16 con cuantizacion A16W8) para que cualquier runtime compatible con ONNX Runtime pueda cargarlo directamente en Python, C++, C#, WebGPU o WASM.

El valor practico reside en la cuantizacion: el grafo int16 ocupa 48 MB frente a los 188 MB del fp32, con una similitud coseno del 97,49 % respecto al grafo de referencia y un F1 de 67,76 % en COCO-val, ligeramente por encima del fp32 (67,55 %). La variante fp16 reduce el tamano a 94 MB manteniendo un F1 de 67,61 % y una concordancia del 99,72 %.

El modelo resuelve deteccion de objetos con vocabulario abierto (clases definidas por texto, no fijas a las 80 clases de COCO) en entornos de despliegue ligero, incluido navegador. Es relevante para quien necesite inferencia de deteccion sin GPU dedicada o en el edge, con la advertencia de que la licencia AGPL-3.0 impone obligaciones copyleft en uso en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World v2 large (detector YOLOv8l con rama de texto para vocabulario abierto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX exportados desde `yolov8l-worldv2.pt`, el checkpoint publicado por Ultralytics en su release de assets. YOLO-World v2 es un detector de objetos de vocabulario abierto: combina el backbone y la cabeza de deteccion de la familia YOLOv8 con una rama que incorpora representaciones de texto para permitir consultas por clase definidas en tiempo de inferencia, en lugar de depender exclusivamente de un conjunto fijo de categorias.

No se ha realizado entrenamiento adicional ni fine-tuning en este repositorio; el trabajo consiste en la exportacion a ONNX y la cuantizacion. Se publican tres precisiones: fp32 (pesos y computo en float32, grafo de referencia), fp16 (pesos y computo en float16) e int16 (activaciones int16 con pesos int8, esquema A16W8 orientado a NPU, CPU, WebNN y WASM). Segun la model card, las variantes que perdian calidad o no aportaban ganancia fueron descartadas y no se listan.

## Capacidades

- Deteccion de objetos en imagenes con vocabulario abierto: las clases se especifican como texto en lugar de estar limitadas a un conjunto cerrado.
- Inferencia en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en navegador con onnxruntime-web 1.30 o superior; la model card advierte que la importacion `onnxruntime-web` estandar mantiene el proveedor WebGPU antiguo y puede producir salidas incorrectas en algunos grafos fp16, por lo que recomienda `onnxruntime-web/webgpu`.
- Ejecucion en CPU y en NPU para las precisiones int16 y fp16.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Deteccion en navegador sin backend: el grafo fp16 (94 MB) o int16 (48 MB) puede cargarse con onnxruntime-web y ejecutarse por WebGPU o WASM, lo que permite procesar imagenes en el cliente sin enviar datos a un servidor.
- Vigilancia y analitica de video en edge: el grafo int16 cabe en dispositivos con NPU o CPU modesta y mantiene un F1 de 67,76 % en COCO-val, adecuado para conteo de personas o vehiculos en camaras IP con computo limitado.
- Etiquetado asistido de datasets: al admitir vocabulario abierto, se pueden definir clases especificas de un dominio (por ejemplo, tipos concretos de producto o de defecto) y preanotar imagenes antes de la revision humana.
- Control de calidad en linea de produccion: el modelo puede integrarse en un pipeline C++ o C# con ONNX Runtime para inspeccionar piezas en cinta transportadora, usando fp16 en GPU o int16 en NPU.
- Aplicaciones de escritorio multiplataforma: la exportacion ONNX con pesos externos permite distribuir un unico artefacto cargable desde C#, C++ o Python sin dependencias de PyTorch.
- Prototipado rapido de deteccion personalizada: el grafo fp32 de referencia (188 MB, F1 67,55 %) sirve para validar resultados antes de pasar a las variantes cuantizadas en produccion.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 188 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 67,55 % | 37,9 imagenes/s (GPU) | 675 MB |
| fp16 | 94 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 67,61 %; concordancia con fp32: 99,72 % | 34,6 imagenes/s (GPU) | 445 MB |
| int16 | 48 MB | NPU, CPU, WebNN, WASM | detection coco-val: F1 67,76 %; concordancia con fp32: 97,49 % | no disponible | no disponible |

La model card indica que la velocidad y la memoria no medidas en las condiciones propias de cada precision aparecen vacias; en el caso de int16 no se reportan. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Requisitos de hardware

- VRAM estimada: 675 MB de memoria de proceso para fp32, 445 MB para fp16 en carga ligera; no se reporta cifra para int16.
- GPU recomendadas: el autor valido en RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA para ONNX Runtime es apta dado el reducido consumo.
- Cabe en GPU de consumo: si, con margen amplio; el grafo int16 (48 MB) y el fp16 (94 MB) son adecuados para GPUs de gama media y baja.
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js; onnxruntime-web 1.30 o superior para WebGPU y WASM; WebNN para int16.
- Latencia y throughput: 37,9 imagenes/s en fp32 y 34,6 imagenes/s en fp16 sobre RTX 4070 Ti; sin datos para int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo-world-l-ONNX (int16) | no disponible | no aplica | F1 67,76 % COCO-val | AGPL-3.0 | ONNX, 48 MB |
| yolov8l-worldv2.pt (original Ultralytics) | no disponible | no aplica | referencia fp32: F1 67,55 % COCO-val | AGPL-3.0 | PyTorch |
| YOLOv8l estandar (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | PyTorch, ONNX |

No se dispone en la informacion proporcionada de datos de benchmarks de otras alternativas de deteccion de vocabulario abierto (como Grounding DINO o OWL-ViT), por lo que la comparativa se limita al checkpoint original y a la familia YOLOv8.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en red o distribucion del modelo o de obras derivadas obliga a liberar el codigo fuente bajo la misma licencia; es restrictiva para productos comerciales cerrados.
- El modelo no es un modelo de lenguaje: no soporta instrucciones en texto libre, tool calling ni razonamiento; las clases se definen mediante la rama de texto del propio detector.
- La cuantizacion int16 reduce la concordancia con fp32 al 97,49 %, lo que puede traducirse en diferencias en cajas o clases en casos limite; conviene validar sobre el dominio concreto antes de produccion.
- En navegador, la model card advierte de salidas incorrectas en algunos grafos fp16 si se usa la importacion `onnxruntime-web` antigua; es obligatorio onnxruntime-web 1.30 o superior con `onnxruntime-web/webgpu`.
- Los pesos externos (`*.onnx_data`) deben distribuirse junto al grafo; no es un unico fichero autocontenido.
- No se publican datos de sesgo, robustez frente a dominios no vistos ni comportamiento multilingue de las consultas de texto.
- El rendimiento reportado (F1 ~67,5-67,8 % en COCO-val) corresponde al checkpoint original de Ultralytics; no hay evaluacion independiente en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-l-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolov8l-worldv2.pt
- Ultralytics: https://github.com/ultralytics/ultralytics
