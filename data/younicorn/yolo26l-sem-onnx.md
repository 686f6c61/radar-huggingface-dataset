# Younicorn/yolo26l-sem-ONNX

## Resumen

yolo26l-sem-ONNX es un repositorio de grafos ONNX exportados del modelo YOLO26L-SEM de Ultralytics, una variante de la familia YOLO orientada a tareas de segmentación semántica. Lo publica el usuario Younicorn y su propósito es ofrecer los pesos en formato ONNX listos para consumir desde cualquier runtime compatible (Python, C++, C#, transformers.js), evitando la dependencia del framework original de entrenamiento. El repositorio incluye dos precisiones, fp16 y fp32, con los pesos externos almacenados junto a los grafos.

El modelo resuelve la necesidad de desplegar un detector/segmentador de visión por computador en entornos heterogéneos, desde GPUs NVIDIA con CUDA hasta CPU, WebGPU y WASM. Al estar en ONNX, es portable a navegadores y a aplicaciones de escritorio sin reentrenamiento. Es relevante ahora porque facilita la integración de modelos de visión de Ultralytics en pipelines de producción que no usan PyTorch, y porque la versión fp16 reduce el tamaño a la mitad con una fidelidad declarada del 99,92 % respecto al grafo float32.

El repositorio es pequeño (0,1 GB) y tiene un uso muy limitado (38 descargas, 0 likes). La información técnica disponible procede únicamente de la model card del autor y del propio repositorio, por lo que varios campos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de la familia YOLO (variante yolo26l-sem, segmentación semántica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 y fp32 (ONNX) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `yolo26l-sem.pt`, distribuido por Ultralytics en su repositorio de assets. Se trata de una variante de la familia YOLO26 en su tamaño "l" (large) con la cabecera semántica ("sem"), pensada para segmentación semántica de imágenes. La model card no detalla la arquitectura interna, el número de capas ni los datos de entrenamiento empleados por Ultralytics.

El repositorio no contiene un entrenamiento propio: es una exportación a ONNX del checkpoint oficial. Cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes (`*.onnx_data`). El autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas, y que se publica también el grafo float32 como referencia a partir del cual se construyen las demás precisiones.

## Capacidades

- Segmentación semántica de imágenes mediante inferencia ONNX.
- Ejecución en múltiples backends: Python, C++, C#, transformers.js, WebGPU y WASM.
- Dos precisiones disponibles: fp16 (34 MB) y fp32 (67 MB).
- Inferencia en GPU con CUDA y en CPU con ONNX Runtime.
- Soporte de pesos externos para grafos de gran tamaño.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento ni multilingüismo, al tratarse de un modelo de visión.

## Casos de uso

- Segmentación semántica en aplicaciones de escritorio: integrar el grafo ONNX en una aplicación C++ o C# que use ONNX Runtime, sin necesidad de instalar PyTorch ni el stack de Ultralytics.
- Procesamiento de imágenes en el navegador: desplegar la versión fp16 con transformers.js o WebGPU para segmentar imágenes en cliente, con 34 MB de pesos y sin backend de servidor.
- Pipelines de visión en producción con CUDA: usar la versión fp16 en GPU NVIDIA con ONNX Runtime para procesar lotes de imágenes a 48 imágenes/s (medido en RTX 4070 Ti), por ejemplo en control de calidad industrial.
- Inferencia en CPU para entornos sin GPU: la versión fp32 o fp16 puede ejecutarse en CPU con ONNX Runtime, adecuada para servidores modestos o dispositivos edge.
- Prototipado rápido de modelos de segmentación: el grafo fp32 sirve como referencia para comparar fidelidad de cuantizaciones o validar exportaciones propias.
- Integración en sistemas heterogéneos: al ser ONNX, el mismo artefacto se puede cargar en distintos lenguajes y plataformas sin reexportar, lo que simplifica el mantenimiento de un único modelo en varios servicios.
- Evaluación de fidelidad de cuantización: el autor reporta una fidelidad del 99,92 % de fp16 frente a fp32 en coco-sem, lo que permite usar fp16 en producción con pérdida mínima.

## Benchmarks y rendimiento

La model card incluye métricas medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). El tamaño es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos). La memoria es la del proceso en carga ligera.

| precision | tamano | ejecucion | calidad | velocidad | memoria |
|---|---|---|---|---|---|
| fp16 | 34 MB | GPU, CPU, WebGPU, WASM | vision coco-sem: fidelidad 99,92 % | 48,0 imagenes/s (GPU) | 463 MB |
| fp32 | 67 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 39,8 imagenes/s (GPU) | 579 MB |

No se han publicado resultados de benchmarks adicionales (mAP, IoU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria de proceso medida es de 463 MB (fp16) y 579 MB (fp32) en carga ligera, según el autor.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, según las mediciones en RTX 4070 Ti; no se detallan modelos inferiores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU y WASM.
- Latencia y throughput: 48,0 imágenes/s en GPU con fp16 y 39,8 imágenes/s en GPU con fp32 (RTX 4070 Ti, ONNX Runtime 1.29). No se reportan latencias en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es `yolo26l-sem.pt` de Ultralytics, pero no se incluyen datos de otros modelos de la misma categoría (por ejemplo, otras variantes YOLO o modelos de segmentación semántica) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios puede requerir revisión legal o una licencia comercial alternativa de Ultralytics.
- El repositorio no documenta sesgos, dominio de entrenamiento ni clases soportadas; la evaluación se limita a "coco-sem".
- Riesgo de alucinación no aplicable (modelo de visión), pero sí riesgo de errores de segmentación fuera de la distribución de entrenamiento.
- No se especifican los idiomas ni el contexto porque no son aplicables a un modelo de visión.
- Las métricas de velocidad y memoria se midieron en un único hardware (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; el rendimiento en otras configuraciones puede variar.
- El autor advierte que un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más memoria que la reportada.
- El repositorio tiene un uso muy bajo (38 descargas, 0 likes) y no hay evidencia de mantenimiento continuado.
- La model card no detalla el número de parámetros ni la arquitectura interna, lo que dificulta estimar requisitos de cómputo con precisión.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-sem-ONNX
- Checkpoint base (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-sem.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
