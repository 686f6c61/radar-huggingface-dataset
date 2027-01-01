# Younicorn/yolo-nas-l-ONNX

## Resumen

Younicorn/yolo-nas-l-ONNX es un repositorio de grafos ONNX derivados de YOLO-NAS-L, un detector de objetos de la familia YOLO-NAS. El autor, Younicorn, publica una conversion a ONNX en tres precisiones (fp32, fp16 e int16) con pesos externos en archivos `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los modelos directamente.

El modelo resuelve la tarea de deteccion de objetos y su relevancia radica en la distribucion de variantes cuantizadas en un unico repositorio con datos medidos de fidelidad frente al grafo float32 (similitud coseno de las salidas) y de rendimiento en una RTX 4070 Ti de 12 GB. La variante int16 combina activaciones int16 con pesos int8 (A16W8) y reduce el tamano a 46 MB manteniendo una fidelidad de 0,999 respecto a fp32.

El repositorio ocupa 0,4 GB y se publica bajo licencia AGPL-3.0, la misma del checkpoint original `yolo_nas_l.pt` de Ultralytics. No se proporcionan datos sobre arquitectura interna, numero de parametros ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-NAS-L (familia YOLO-NAS; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16 y pesos int8, A16W8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos `*.onnx_data` |

Notas de las variantes segun la model card:

| Precision | Tamano | Ejecuta en | Calidad (COCO-val) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 178 MB | GPU, CPU, WebGPU, WASM | f1 72,75 % | referencia | 31,8 imagenes/s (GPU) | 637 MB |
| fp16 | 89 MB | GPU, CPU, WebGPU, WASM | f1 71,26 %; agreement 99,81 % | 1,000 | 24,7 imagenes/s (GPU) | 431 MB |
| int16 | 46 MB | NPU, CPU, WebNN, WASM | f1 72,67 %; agreement 97,24 % | 0,999 | no disponible | no disponible |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria indicada corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del detector: solo indica que los grafos ONNX se derivan de `yolo_nas_l.pt`, publicado en los assets de Ultralytics, y que las variantes conservadas son aquellas que no perdian calidad o que aportaban alguna ventaja. Las variantes descartadas por perdida de calidad o por no aportar nada fueron eliminadas y no se listan.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre tecnicas de ajuste como RLHF o DPO, que no aplican a un detector de objetos. La innovacion tecnica destacable del repositorio es la publicacion conjunta de las tres precisiones con metricas de fidelidad frente al grafo float32, asi como la indicacion de que en navegador WebGPU y WASM requieren onnxruntime-web 1.30 o posterior.

## Capacidades

- Deteccion de objetos en imagenes mediante el pipeline `object-detection`.
- Ejecucion en GPU, CPU, WebGPU, WASM, NPU y WebNN segun la precision elegida.
- Carga directa desde cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en navegador con WebGPU (importando `onnxruntime-web/webgpu` y creando la sesion con `executionProviders: ["webgpu"]`) y con WASM.
- Tres niveles de precision intercambiables (fp32, fp16, int16 A16W8) con fidelidad medida frente al grafo de referencia.
- Soporte de tool calling, agentes, razonamiento multi-paso, generacion de texto y capacidades multilingues: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Deteccion de objetos en navegador: cargar la variante fp16 (89 MB) o int16 (46 MB) con onnxruntime-web 1.30 o superior usando el proveedor WebGPU, para procesar imagenes localmente sin enviar datos a un servidor.
- Vigilancia y analitica de video en CPU: desplegar la variante int16 en un servidor sin GPU con ONNX Runtime y WASM, aprovechando su tamano reducido y su fidelidad de 0,999 frente a fp32.
- Inferencia en GPU de sobremesa: usar fp32 o fp16 en una RTX 4070 Ti, donde la model card mide 31,8 y 24,7 imagenes/s respectivamente, para aplicaciones de vision en tiempo casi real.
- Integracion en aplicaciones de escritorio en C++ o C#: enlazar ONNX Runtime y cargar los grafos con sus archivos `*.onnx_data` para anadir deteccion de objetos sin dependencias de Python.
- Procesamiento por lotes en pipelines de datos: ejecutar fp32 en GPU para obtener la maxima calidad (f1 72,75 % en COCO-val) en tareas de etiquetado o auditoria offline.
- Despliegue en dispositivos con NPU: emplear la variante int16, disenada para NPU, CPU, WebNN y WASM, en equipos de borde con aceleradores de inferencia.
- Evaluacion comparativa de cuantizacion: usar las metricas de fidelidad y agreement publicadas para decidir entre fp16 e int16 segun el equilibrio entre tasa de acierto (f1) y recursos disponibles.

## Benchmarks y rendimiento

| Precision | Metrica | Valor |
|---|---|---|
| fp32 | detection coco-val f1 | 72,75 % |
| fp32 | velocidad GPU (RTX 4070 Ti) | 31,8 imagenes/s |
| fp16 | detection coco-val f1 | 71,26 % |
| fp16 | agreement coco-val-agreement | 99,81 % |
| fp16 | velocidad GPU (RTX 4070 Ti) | 24,7 imagenes/s |
| int16 | detection coco-val f1 | 72,67 % |
| int16 | agreement coco-val-agreement | 97,24 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP) en la informacion disponible.

## Requisitos de hardware

- Memoria en carga ligera segun la model card: 637 MB en fp32 y 431 MB en fp16; para int16 no se indica el consumo de memoria.
- Tamano de los pesos: 178 MB en fp32, 89 MB en fp16 y 46 MB en int16, sin contar los archivos `*.onnx_data`.
- Ejecucion en GPU: fp32 y fp16 en CUDA; mediciones realizadas en una NVIDIA RTX 4070 Ti de 12 GB.
- Ejecucion en CPU: las tres precisiones segun la tabla de la model card; mediciones realizadas en un Intel i7-8700K.
- Ejecucion en navegador: fp32 y fp16 con WebGPU y WASM; int16 con WASM. Se requiere onnxruntime-web 1.30 o posterior para que WebGPU funcione correctamente con fp16.
- Otras plataformas: int16 soporta NPU y WebNN.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web) con CUDA, CPU, WebGPU, WASM, NPU o WebNN.
- Throughput medido: 31,8 imagenes/s (fp32) y 24,7 imagenes/s (fp16) en RTX 4070 Ti con ONNX Runtime 1.29. No hay datos de latencia ni de throughput en CPU ni para int16.
- No se proporcionan recomendaciones de GPU concretas (A100, H100, RTX 4090); los unicos datos de hardware corresponden a la RTX 4070 Ti y al i7-8700K empleados en las mediciones.

## Comparativa con modelos similares

| Modelo | Formato | Tamanos disponibles | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo-nas-l-ONNX | ONNX (fp32, fp16, int16) | 178 MB, 89 MB, 46 MB | f1 72,75 % / 71,26 % / 72,67 % en COCO-val | AGPL-3.0 | Hugging Face |
| yolo_nas_l.pt (Ultralytics assets) | PyTorch | no disponible | referencia del que derivan los grafos ONNX | AGPL-3.0 | GitHub (Ultralytics) |
| Otros modelos YOLO-NAS / YOLO | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye datos de benchmarks, parametros ni licencias de alternativas que permitan una comparativa numerica; solo se ha identificado el checkpoint original de Ultralytics como origen de los grafos ONNX.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede exigir la publicacion del codigo fuente derivado. Es la misma licencia del checkpoint original.
- El repositorio no documenta sesgos conocidos del modelo ni de sus datos de entrenamiento.
- Existe riesgo de falsos positivos y negativos propio de un detector con f1 de 72,75 % en COCO-val; la precision int16 presenta un agreement del 97,24 % frente a fp32, inferior al 99,81 % de fp16.
- En navegador, la importacion simple de `onnxruntime-web` usa un proveedor WebGPU antiguo en el que algunos grafos fp16 dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` en version 1.30 o posterior.
- La variante int16 no tiene mediciones de velocidad ni de memoria publicadas.
- El consumo de memoria aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- No se proporcionan parametros totales, arquitectura interna ni idiomas, lo que limita la evaluacion tecnica detallada.
- El modelo no es de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni conversacion multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-nas-l-ONNX
- Checkpoint original YOLO-NAS-L: https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_l.pt
- Documentacion de onnxruntime-web (WebGPU): no disponible
