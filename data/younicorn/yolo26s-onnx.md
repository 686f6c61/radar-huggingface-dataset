# Younicorn/yolo26s-ONNX

## Resumen

yolo26s-ONNX es un repositorio de grafos ONNX exportados a partir del modelo de deteccion de objetos yolo26s, publicado por el usuario Younicorn. Incluye el grafo de referencia en float32 y una variante en float16, organizados como `onnx/{component}_{precision}.onnx` con los pesos externos en ficheros `*.onnx_data` adyacentes. El objetivo es facilitar el despliegue directo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), incluido el navegador mediante WebGPU y WASM.

El modelo resuelve la tarea de deteccion de objetos sobre imagenes, con una huella muy reducida (39 MB en fp32, 20 MB en fp16) y un rendimiento medido de 49,0 imagenes/s en GPU para fp32 y 36,7 imagenes/s para fp16 sobre una NVIDIA RTX 4070 Ti. Su relevancia actual radica en que permite ejecutar deteccion de objetos en entornos sin GPU dedicada o directamente en el cliente web, con una fidelidad verificada frente al grafo float32 de referencia (similitud coseno del 90,70 % en fp16).

La licencia AGPL-3.0 heredada del modelo original de Ultralytics condiciona su uso en productos comerciales cerrados, un aspecto critico a evaluar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de objetos (familia YOLO, yolo26s); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (variantes que perdian calidad o no aportaban nada fueron eliminadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su pertenencia a la familia YOLO (yolo26s) y de que se trata de un modelo de deteccion de objetos. El repositorio no contiene el modelo entrenado en si, sino sus grafos ONNX exportados desde el checkpoint original `yolo26s.pt` publicado por Ultralytics.

No se proporcionan datos sobre el numero de tokens, la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision). La innovacion tecnica destacable del repositorio es la exportacion sistematica a ONNX con soporte de pesos externos, lo que permite cargar los grafos en ONNX Runtime 1.29 en GPU (CUDA) y CPU, y en el navegador con onnxruntime-web 1.30 o superior mediante los proveedores WebGPU y WASM. El autor indica que las variantes que perdian calidad o no aportaban mejoria fueron descartadas, y que el grafo float32 se publica como referencia de la que derivan las demas precisiones.

## Capacidades

- Deteccion de objetos en imagenes (pipeline `object-detection`).
- Inferencia en GPU con CUDA, en CPU y en navegador mediante WebGPU y WASM.
- Ejecucion desde multiples lenguajes a traves de ONNX Runtime: Python, C++, C# y transformers.js.
- Variante fp16 con menor huella de memoria (20 MB frente a 39 MB) y fidelidad del 90,70 % respecto al grafo float32.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en el navegador: el modelo puede cargarse con onnxruntime-web 1.30 o superior usando el proveedor WebGPU (`executionProviders: ["webgpu"]`) o WASM, lo que permite procesar imagenes en el cliente sin enviar datos a un servidor, adecuado para aplicaciones de privacidad estricta.
- Vigilancia y analitica de video en el borde: con 49,0 imagenes/s en GPU para fp32 y 36,7 imagenes/s para fp16 sobre una RTX 4070 Ti, el modelo es apto para pipelines de deteccion en tiempo real en equipos de gama media.
- Procesamiento por lotes en CPU: la variante fp32 corre en CPU y en WebGPU/WASM, lo que permite desplegar deteccion en servidores sin GPU dedicada para tareas de indexado o etiquetado offline.
- Integracion en aplicaciones de escritorio en C# o C++: al ser un grafo ONNX estandar, puede incrustarse en aplicaciones nativas mediante ONNX Runtime sin dependencias de frameworks de aprendizaje profundo completos.
- Prototipado rapido en Python: cualquier programa de ONNX Runtime puede cargar los grafos directamente, lo que simplifica la experimentacion y la comparacion de precisiones (fp32 frente a fp16) sin reentrenar.
- Sistemas de control de calidad industrial: la huella reducida (39 MB en fp32, 381 MB de memoria en proceso) permite ejecutar deteccion en dispositivos con recursos limitados para inspeccion visual de piezas.

## Benchmarks y rendimiento

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 39 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 69,26 % | 49,0 imagenes/s (GPU) | 381 MB |
| fp16 | 20 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 71,28 %; agreement con fp32: 90,70 % | 36,7 imagenes/s (GPU) | 295 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29: la GPU con CUDA y la CPU para las precisiones disenadas para ella. La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano indicado es el que carga un programa (un decodificador fusionado o su par dividido, no ambos). Las celdas de velocidad o memoria vacias no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM dedicada; la memoria de proceso medida es de 381 MB en fp32 y 295 MB en fp16 en carga ligera.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB); por la huella reducida, cualquier GPU con soporte CUDA deberia ser suficiente.
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano de 39 MB (fp32) y 20 MB (fp16).
- Opciones de despliegue: ONNX Runtime 1.29 (GPU con CUDA y CPU), onnxruntime-web 1.30 o superior (WebGPU y WASM), y cualquier runtime compatible con ONNX en Python, C++, C# o transformers.js.
- Latencia y throughput: 49,0 imagenes/s en GPU para fp32 y 36,7 imagenes/s para fp16 sobre RTX 4070 Ti; no se publican cifras de CPU ni de WebGPU/WASM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El repositorio no incluye comparativas frente a otras variantes de YOLO ni frente a modelos de deteccion alternativos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos comerciales cerrados requiere evaluacion legal, ya que la licencia proviene del modelo original de Ultralytics.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y falsos negativos propios de la deteccion de objetos; la calidad medida es f1 69,26 % en fp32 sobre coco-val.
- La variante fp16 presenta una fidelidad del 90,70 % respecto al grafo fp32, por lo que puede degradar detecciones en casos limite.
- En el navegador, la importacion simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, con el que algunos grafos fp16 producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior) para el proveedor WebGPU actual.
- No se dispone de informacion sobre sesgos, dominio de entrenamiento ni cobertura de clases mas alla del conjunto coco-val.
- El repositorio no incluye el modelo entrenado ni documentacion de entrenamiento; solo los grafos exportados.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26s.pt
