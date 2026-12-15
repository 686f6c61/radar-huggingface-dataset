# Younicorn/yolo26n-pose-ONNX

## Resumen

`yolo26n-pose-ONNX` es un repositorio de grafos ONNX derivados del modelo de estimacion de pose `yolo26n-pose.pt` de Ultralytics, publicado por el usuario Younicorn en Hugging Face. No es un modelo entrenado desde cero, sino una conversion a formato ONNX (con pesos externos `.onnx_data`) de un checkpoint de la familia YOLO26 en su variante `n` (nano) para la tarea de pose estimation, ofreciendo dos precisiones: `fp16` y `fp32`.

El objetivo del repositorio es facilitar el despliegue del modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) sin depender del ecosistema PyTorch ni de Ultralytics. La variante `fp16` ocupa 7 MB y la `fp32` 13 MB, lo que permite ejecucion en GPU, CPU, WebGPU y WASM con requisitos de memoria muy bajos (285-315 MB en carga ligera).

Su relevancia es practica: ofrece una version cuantizada (fp16) de un detector de puntos clave corporal con fidelidad medida frente al grafo float32 de referencia, util para aplicaciones de vision en tiempo real en entornos con recursos limitados. El modelo esta bajo licencia AGPL-3.0, heredada del original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante nano) para estimacion de pose, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16, fp32 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |
| Tamano del repositorio | 0.0 GB segun metadatos de Hugging Face (pesos en ficheros externos) |

## Arquitectura y entrenamiento

El modelo subyacente es `yolo26n-pose.pt`, un checkpoint de la familia YOLO26 de Ultralytics especializado en estimacion de pose (deteccion de personas y puntos clave corporales). La arquitectura concreta (backbone, neck y cabeza) no se detalla en la informacion proporcionada, aunque por la nomenclatura corresponde a la variante nano de la serie YOLO26, disenada para inferencia de baja latencia.

No se proporcionan datos sobre el entrenamiento original: numero de tokens o imagenes, composicion del dataset, tecnicas de aumento de datos ni si hubo etapas de ajuste fino. La conversion a ONNX se realizo exportando el grafo a dos precisiones (`fp16` y `fp32`), con pesos almacenados en ficheros externos `*.onnx_data`. Se indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. La fidelidad de `fp16` frente al grafo float32 se mide como similitud coseno de las salidas sobre entradas reales (91,46 % en el benchmark coco-pose).

## Capacidades

- Estimacion de pose humana: deteccion de personas y prediccion de puntos clave corporales (keypoints) sobre imagenes.
- Inferencia en multiples precisiones: `fp16` (pesos y computo en float16) y `fp32` (referencia).
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatibilidad con GPU (CUDA) y CPU.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al ser un modelo de vision puro.
- No se menciona soporte de vision multimodal ni audio.

## Casos de uso

- Analisis de movimiento deportivo: el modelo detecta puntos clave corporales en frames de video para calcular angulos articulares y trayectorias; su tamano reducido (7-13 MB) permite procesar video en tiempo real en equipos modestos.
- Seguridad y ergonomia en el puesto de trabajo: integrado en una camara industrial para detectar posturas de riesgo o caidas, ejecutando inferencia en CPU o GPU local sin enviar video a la nube.
- Control de calidad en linea de produccion: verificacion de gestos o posiciones de operarios en celdas de montaje mediante inferencia ONNX embebida en un sistema C++ o C#.
- Aplicaciones web en el navegador: gracias al soporte de WebGPU y WASM, puede ejecutarse en el cliente para estimacion de pose en tiempo real sin backend, usando transformers.js o ONNX Runtime Web.
- Prototipado rapido en investigacion: como baseline ligero de pose estimation en pipelines de vision por computador, al estar ya exportado a ONNX y ser cargable desde Python sin dependencias de PyTorch.
- Sistemas de interaccion gestual: deteccion de gestos y posturas para interfaces hombre-maquina en kioscos o dispositivos empotrados con recursos limitados.
- Analisis de video archivado: procesamiento por lotes de grabaciones para extraer esqueletos y alimentar modelos posteriores de reconocimiento de acciones.

## Benchmarks y rendimiento

Datos medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Calidad (fidelidad) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 7 MB | GPU, CPU, WebGPU, WASM | coco-pose: fidelidad 91,46 % | 42,0 imagenes/s (GPU) | 315 MB |
| `fp32` | 13 MB | GPU, CPU, WebGPU, WASM | referencia (float32) | 47,2 imagenes/s (GPU) | 285 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo. No se han publicado resultados de benchmarks estandar (mAP, OKS, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se reporta VRAM dedicada; el consumo de proceso medido es de 315 MB (`fp16`) y 285 MB (`fp32`) en carga ligera.
- GPU recomendadas: el autor midio sobre NVIDIA RTX 4070 Ti (12 GB) con CUDA; por el tamano del modelo, cabe en cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna; tambien en CPU (i7-8700K usado en las mediciones) y en WebGPU/WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM.
- Latencia y throughput: 42,0 imagenes/s en GPU con `fp16` y 47,2 imagenes/s en GPU con `fp32` (RTX 4070 Ti, ONNX Runtime 1.29).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolo26n-pose-ONNX` (este) | no disponible | no aplica | 42-47 img/s en RTX 4070 Ti; fidelidad fp16 91,46 % | AGPL-3.0 | Hugging Face, ONNX |
| `yolo26n-pose.pt` (Ultralytics) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub releases de Ultralytics |
| Otras variantes YOLO-pose (p. ej. YOLO11-pose, YOLOv8-pose) | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: uso comercial permitido solo si se cumple la obligacion de liberar el codigo fuente derivado bajo la misma licencia; es una restriccion importante para productos propietarios.
- Modelo de vision puro: no soporta texto, razonamiento ni tareas generativas.
- No se detallan sesgos del dataset de entrenamiento original; al depender de coco-pose, puede heredar sesgos de representacion de personas (pose, genero, etnia, condiciones de iluminacion).
- Riesgo de falsos positivos y falsos negativos en escenas con oclusion, multitudes o condiciones de baja luz, como es habitual en detectores de pose.
- La fidelidad `fp16` es del 91,46 % frente al float32, lo que implica una perdida de precision no despreciable en las salidas; conviene validar en el dominio de aplicacion antes de usar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no consta pipeline declarado; la madurez y el mantenimiento no estan garantizados.
- Los pesos se almacenan en ficheros externos `.onnx_data`; es necesario descargar el par completo (grafo + datos) para cargar el modelo.
- No se proporcionan datos de parametros, entrenamiento ni benchmarks estandar, lo que limita la evaluacion objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26n-pose-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-pose.pt
