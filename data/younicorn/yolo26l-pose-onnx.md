# Younicorn/yolo26l-pose-ONNX

## Resumen

yolo26l-pose-ONNX es un repositorio de grafos ONNX derivados del modelo Ultralytics yolo26l-pose.pt, orientado a la estimacion de poses (keypoints) sobre imagenes. Lo publica el usuario Younicorn y su proposito es ofrecer el modelo en formatos ONNX listos para consumir desde cualquier runtime compatible (Python, C++, C#, transformers.js, WebGPU, WASM), evitando la conversion manual desde PyTorch.

El repositorio empaqueta dos precisiones (`fp16` y `fp32`) con pesos externos (`*.onnx_data`), lo que permite cargar el grafo directamente en ONNX Runtime. El modelo base es la variante "l" (large) de la familia yolo26-pose de Ultralytics, pensada para deteccion de puntos clave corporales. Por su tamano compacto (53 MB en fp16, 105 MB en fp32) es adecuado para despliegues en GPU de consumo, CPU e incluso navegador.

Es relevante ahora porque facilita el despliegue de estimacion de pose en entornos de produccion sin dependencias de PyTorch, con metricas de fidelidad y rendimiento medidas y publicadas por el autor. No obstante, la informacion disponible es escasa: no se detallan parametros, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: yolo26l-pose de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 y fp32 (grafos ONNX) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. El modelo es la variante "l" de la familia yolo26-pose de Ultralytics, orientada a estimacion de pose (deteccion de keypoints). El repositorio solo contiene los grafos ONNX exportados, no la arquitectura interna ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.).

La innovacion tecnica destacable es el empaquetado de precisiones en un unico repositorio con pesos externos, junto con metricas de fidelidad (similitud coseno frente al grafo fp32) y de rendimiento medidas por el autor. Segun la model card, las variantes que perdian calidad o no aportaban mejora fueron eliminadas.

## Capacidades

- Estimacion de pose sobre imagenes (deteccion de keypoints corporales), segun el nombre del modelo base yolo26l-pose.
- Ejecucion en multiples runtimes ONNX: Python, C++, C#, transformers.js.
- Compatibilidad con GPU (CUDA), CPU, WebGPU y WASM.
- Dos precisiones disponibles: fp16 (53 MB) y fp32 (105 MB).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (modelo de vision).
- Capacidades especiales (thinking mode, vision, audio): vision (estimacion de pose).

## Casos de uso

- Analisis deportivo automatizado: el modelo puede extraer keypoints corporales de fotogramas de video para calcular angulos articulares y posturas, gracias a su ejecucion en GPU de consumo con 35,5 imagenes/s en fp16.
- Control de calidad ergonomico en entornos industriales: se integraria en un pipeline ONNX Runtime sobre CPU o GPU para detectar posturas incorrectas de operarios en tiempo real.
- Aplicaciones web de fitness: al ser compatible con WebGPU y WASM, el modelo puede ejecutarse en el navegador sin backend, ofreciendo estimacion de pose en cliente con el grafo fp16 de 53 MB.
- Sistemas de interaccion hombre-maquina: los keypoints permitirian reconocer gestos o movimientos corporales en aplicaciones de realidad aumentada o interfaces gestuales.
- Investigacion en vision por computador: el grafo fp32 de referencia (105 MB) sirve como base para comparar o validar otras implementaciones de estimacion de pose.
- Despliegue en dispositivos con recursos limitados: la version fp16 (385 MB de memoria en carga ligera) cabe en GPUs de consumo como la RTX 4070 Ti (12 GB) o incluso en CPU, segun las mediciones del autor.
- Pipelines de analisis de video en produccion: al cargarse directamente en ONNX Runtime sin PyTorch, se simplifica la dependencia en entornos C++ o C#.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 53 MB | GPU, CPU, WebGPU, WASM | vision coco-pose: fidelidad 100,00 % | 35,5 imagenes/s (GPU) | 385 MB |
| fp32 | 105 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 36,0 imagenes/s (GPU) | 539 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La memoria corresponde al proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 385 MB en fp16 y 539 MB en fp32 en carga ligera (medido por el autor en proceso completo).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue el equipo de medicion; por el tamano reducido, cabe en cualquier GPU con CUDA y al menos ~1 GB de VRAM.
- Cabe en GPU de consumo: si, incluida la RTX 4070 Ti y modelos inferiores con suficiente memoria; tambien en CPU, WebGPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con soporte de CUDA para GPU.
- Latencia y throughput estimados: 35,5 imagenes/s en fp16 y 36,0 imagenes/s en fp32 sobre RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base yolo26l-pose de Ultralytics es la referencia natural, pero no se incluyen sus especificaciones ni metricas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica directamente (modelo de vision), pero no se documentan tasas de error en keypoints.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no se documentan limitaciones de resolucion de entrada.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que impone obligaciones de distribucion del codigo fuente en caso de uso en red; debe revisarse antes de uso comercial.
- Caveats para produccion: las metricas de memoria corresponden a carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo. No se detallan parametros, arquitectura interna ni datos de entrenamiento, lo que dificulta la evaluacion exhaustiva.
- El repositorio tiene pocas descargas (42) y 0 likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-pose-ONNX
- Modelo base (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-pose.pt
