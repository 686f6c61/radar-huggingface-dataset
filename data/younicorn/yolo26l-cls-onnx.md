# Younicorn/yolo26l-cls-ONNX

## Resumen

`yolo26l-cls-ONNX` es un repositorio de grafos ONNX exportados del modelo de clasificación de imágenes `yolo26l-cls.pt` de Ultralytics. Lo publica el usuario de Hugging Face Younicorn y su propósito es ofrecer el modelo en formatos listos para inferencia con ONNX Runtime desde cualquier lenguaje (Python, C++, C#, transformers.js), sin necesidad de dependencias de PyTorch.

El repositorio agrupa varias precisiones en un mismo espacio (`onnx/{component}_{precision}.onnx`, con pesos externos en ficheros `*.onnx_data`), de modo que el desarrollador elige entre fp16 y fp32 según sus restricciones de memoria y velocidad. El modelo es una red de clasificación de imágenes (tarea `cls`), no un detector ni un modelo de lenguaje: no procesa texto ni tiene ventana de contexto.

Es relevante porque simplifica el despliegue en entornos de producción y en el navegador (WebGPU, WASM) al eliminar la dependencia del framework de origen, y porque documenta métricas de fidelidad, velocidad y memoria medidas en hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de imágenes YOLO (variante `l`, tarea `cls`); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (solo estas dos precisiones publicadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un grafo ONNX derivado del checkpoint `yolo26l-cls.pt` publicado en las releases de assets de Ultralytics. La tarea es clasificación de imágenes (etiqueta `cls`), y la variante `l` indica un tamaño grande dentro de la familia YOLO. La arquitectura interna concreta (capas, bloques, número de parámetros) no se detalla en la información proporcionada.

No se dispone de datos sobre el conjunto de entrenamiento, número de tokens o imágenes, composición del dataset, ni sobre si hubo ajuste fino, RLHF o técnicas similares. La model card únicamente documenta el proceso de exportación a ONNX y las mediciones de fidelidad, velocidad y memoria de cada precisión. La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

## Capacidades

- Clasificación de imágenes: asigna una clase a una imagen de entrada (tarea `cls`).
- Inferencia multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecución en GPU con CUDA y en CPU, según la precisión elegida.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No soporta tool calling, function calling ni flujos de agentes.
- No incluye modo de razonamiento, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en el navegador: el grafo fp16 (28 MB) puede cargarse con ONNX Runtime Web en WebGPU o WASM, permitiendo clasificar imágenes en el cliente sin enviar datos a un servidor.
- Servicio de clasificación en producción con backend en C++ o C#: al ser un grafo ONNX estándar, se integra en aplicaciones nativas sin dependencias de PyTorch.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes antes de pasarlas a etapas más costosas del pipeline.
- Clasificación por lotes en CPU: la variante fp32 (57 MB) o fp16 pueden ejecutarse en CPU con ONNX Runtime para procesos offline donde no hay GPU disponible.
- Clasificación en dispositivos con GPU de gama media: con 315 MB de memoria en fp16 y 101,6 imágenes/s en una RTX 4070 Ti, es adecuado para servidores modestos con alta concurrencia.
- Prototipado y evaluación de modelos de visión: el grafo fp32 sirve como referencia de fidelidad para comparar otras precisiones o exportaciones.
- Integración en pipelines de visión dentro de aplicaciones de escritorio o móviles que ya usan ONNX Runtime como runtime único.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de fidelidad, velocidad y memoria, no benchmarks de precisión de clasificación (no se aportan métricas como top-1 o top-5 en ImageNet).

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 28 MB | GPU, CPU, WebGPU, WASM | vision coco-cls: fidelidad 100,00 % | 101,6 imagenes/s (GPU) | 315 MB |
| fp32 | 57 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 89,6 imagenes/s (GPU) | 445 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria indicada corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: 315 MB en fp16 y 445 MB en fp32 en carga ligera (medido en el proceso completo).
- GPU recomendadas: cualquier GPU con soporte CUDA; las mediciones publicadas usan una RTX 4070 Ti de 12 GB.
- Cabe en cualquier GPU de consumo actual, incluidas las de gama baja, dado su tamaño reducido (28-57 MB de pesos).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU y WASM en navegador.
- Latencia y throughput: 101,6 imágenes/s en fp16 y 89,6 imágenes/s en fp32 sobre RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, el propio repositorio incluye el grafo fp32 como línea base frente al que se mide la fidelidad de fp16.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no es un modelo de lenguaje ni un detector de objetos; no debe evaluarse con benchmarks de texto.
- No se publican métricas de precisión de clasificación (top-1, top-5), solo fidelidad frente al grafo float32.
- Licencia AGPL-3.0: impone obligaciones de copyleft en red; su uso en servicios comerciales cerrados requiere revisión legal.
- La información sobre arquitectura interna, parámetros y datos de entrenamiento no está disponible en la model card.
- El modelo hereda los sesgos y limitaciones del checkpoint original `yolo26l-cls.pt` de Ultralytics, no documentados en este repositorio.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificaciones erróneas en clases no representadas en los datos de entrenamiento originales.
- Las mediciones de velocidad y memoria corresponden a un hardware y versión de ONNX Runtime concretos; pueden variar en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-cls-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-cls.pt
