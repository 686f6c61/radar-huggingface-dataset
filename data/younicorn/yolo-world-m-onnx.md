# Younicorn/yolo-world-m-ONNX

## Resumen

Younicorn/yolo-world-m-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO-World v2 en su variante mediana (yolov8m-worldv2), un detector de objetos abierto de la familia YOLO que combina deteccion clasica con capacidad de vocabulario abierto. El autor, Younicorn, publica el modelo convertido a distintos formatos de precision (fp32, fp16 e int16) para su uso directo con ONNX Runtime en Python, C++, C#, WebGPU y transformers.js. El repositorio tiene un tamano aproximado de 0,3 GB y se distribuye bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics.

El modelo resuelve la tarea de deteccion de objetos en imagenes con soporte de vocabulario abierto, lo que permite detectar categorias no vistas durante el entrenamiento mediante indicaciones textuales. La relevancia de esta ficha radica en que ofrece una alternativa lista para produccion fuera del ecosistema PyTorch, con pesos cuantizados y un grafo de referencia en float32. No se dispone de informacion sobre arquitectura detallada, parametros totales, longitud de contexto ni idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World v2 (variante mediana, yolov8m-worldv2); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX exportados a partir de `yolov8m-worldv2.pt`, el checkpoint oficial de Ultralytics para YOLO-World v2 en tamano mediano. La arquitectura subyacente es la de un detector YOLO con capacidad de vocabulario abierto, aunque la model card no detalla la composicion interna de capas, el numero de parametros ni el esquema de entrenamiento. Se ofrecen tres precisiones: fp32 (grafo de referencia), fp16 (pesos y computo en float16) e int16 (activaciones int16 con pesos int8). El autor indica que las variantes que perdian calidad o no aportaban mejora fueron eliminadas.

No se proporcionan datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO, algo esperable en un modelo de vision. Tampoco se describen innovaciones tecnicas adicionales mas alla de la exportacion a ONNX con pesos externos y la cuantizacion A16W8.

## Capacidades

- Deteccion de objetos en imagenes con vocabulario abierto (YOLO-World v2).
- Ejecucion en multiples entornos mediante ONNX Runtime: Python, C++, C#, WebGPU y WASM.
- Soporte de precision fp32, fp16 e int16 para distintos compromisos de calidad, velocidad y memoria.
- Compatibilidad con transformers.js para despliegue en navegador.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni agentes.
- No se documenta soporte multilingue ni modos especiales como thinking.

## Casos de uso

- Deteccion de objetos en produccion con ONNX Runtime: el modelo puede cargarse directamente en aplicaciones Python, C++ o C# para inferencia sobre imagenes, aprovechando la precision fp16 o int16 segun los requisitos de latencia y memoria.
- Despliegue en navegador: gracias a la compatibilidad con WebGPU, WASM y transformers.js, el grafo ONNX puede ejecutarse en el cliente sin servidor, util para aplicaciones web de analisis de imagen en tiempo real.
- Sistemas embebidos y edge: la variante int16 (29 MB) esta pensada para NPU, CPU, WebNN y WASM, lo que facilita su integracion en dispositivos con recursos limitados.
- Prototipado rapido de pipelines de vision: el grafo fp32 de referencia (114 MB) sirve como base para validar resultados y comparar frente a las versiones cuantizadas antes de pasar a produccion.
- Integracion en aplicaciones de escritorio: al soportar C# y C++ via ONNX Runtime, el modelo puede incorporarse en herramientas de escritorio que requieran deteccion de objetos sin dependencias de PyTorch.
- Evaluacion comparativa de precisiones: el repositorio permite medir el compromiso entre calidad (f1 en coco-val) y velocidad/memoria entre fp16, fp32 e int16 en un mismo entorno de ejecucion.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| fp16 | 57 MB | detection coco-val: f1 67,48 %; agreement 99,57 % | 37,1 imagenes/s (RTX 4070 Ti) | 351 MB |
| fp32 | 114 MB | detection coco-val: f1 67,47 % | 40,4 imagenes/s (RTX 4070 Ti) | 489 MB |
| int16 | 29 MB | detection coco-val: f1 68,10 %; agreement 97,21 % | no medido | no medido |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo float32. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 351 MB en fp16 y 489 MB en fp32 segun las mediciones del autor en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); por el tamano del modelo, cabe en cualquier GPU consumer moderna con CUDA.
- Cabe en consumer GPU: si, el modelo es muy ligero (57 MB en fp16, 114 MB en fp32) y se ejecuta en GPUs de gama media y baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), transformers.js, WebNN y NPU para la variante int16.
- Latencia y throughput: 37,1 imagenes/s en fp16 y 40,4 imagenes/s en fp32 sobre RTX 4070 Ti; no se midio velocidad para int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo-world-m-ONNX | no disponible | no disponible | f1 67,48 % (fp16) en coco-val | AGPL-3.0 | Hugging Face (ONNX) |
| yolov8m-worldv2.pt (Ultralytics) | no disponible | no disponible | no disponible en esta ficha | AGPL-3.0 | GitHub Ultralytics |
| Otros detectores YOLO-World en ONNX | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la unica referencia directa es el checkpoint original de Ultralytics del que deriva este repositorio.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de derivados; revisar antes de integrar en productos propietarios.
- No se documentan sesgos conocidos, pero al ser un detector de objetos hereda los sesgos del dataset de entrenamiento de YOLO-World v2, no detallado aqui.
- Riesgo de alucinacion en deteccion: como cualquier detector, puede producir falsos positivos y falsos negativos, especialmente en categorias de vocabulario abierto no vistas en entrenamiento.
- La variante int16 muestra una agreement del 97,21 % frente al grafo fp32, inferior a la del fp16 (99,57 %), por lo que puede degradar la fidelidad en casos limite.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento con indicaciones textuales en distintos idiomas.
- Las mediciones de velocidad y memoria corresponden a un entorno concreto (RTX 4070 Ti, ONNX Runtime 1.29); el rendimiento real puede variar en otros hardware y configuraciones.
- No se proporcionan datos de parametros, arquitectura interna ni contexto, lo que limita la evaluacion tecnica detallada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-m-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolov8m-worldv2.pt
- Repositorio Ultralytics: https://github.com/ultralytics/assets
