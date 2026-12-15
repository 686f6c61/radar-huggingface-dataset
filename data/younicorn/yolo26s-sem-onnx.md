# Younicorn/yolo26s-sem-ONNX

## Resumen

Younicorn/yolo26s-sem-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentación semántica YOLO26s (`yolo26s-sem.pt`) publicado por Ultralytics. Lo desarrolla el usuario Younicorn y su propósito es ofrecer el modelo en un formato portable y ejecutable en cualquier runtime de ONNX (Python, C++, C#, transformers.js, WebGPU, WASM) sin necesidad de dependencias del ecosistema Ultralytics.

El repositorio incluye dos precisiones, `fp16` y `fp32`, cada una organizada como `onnx/{component}_{precision}.onnx` con pesos externos en ficheros `*.onnx_data`. El modelo resuelve tareas de segmentación semántica sobre imágenes, no es un modelo de lenguaje ni un modelo generativo de texto.

Su relevancia es práctica: permite desplegar un segmentador YOLO26s en entornos donde no se puede instalar PyTorch, con un tamaño reducido (13 MB en fp16, 25 MB en fp32) y métricas de fidelidad respecto al grafo fp32 de referencia superiores al 99,9 % en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (familia YOLO de Ultralytics, segmentación semántica) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (no se publican variantes int8 ni int4) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `yolo26s-sem.pt`, un detector-segmentador de la familia YOLO26 en su variante "s" (small) y de segmentación semántica ("sem"), distribuido por Ultralytics en su repositorio de assets. El repositorio Younicorn no entrena ni ajusta el modelo: únicamente lo exporta a ONNX en dos precisiones y publica los grafos resultantes junto con sus pesos externos.

La model card no detalla la arquitectura interna (número de capas, canales, bloques concretos), la composición del dataset de entrenamiento ni si hubo fases de ajuste fino. Tampoco documenta innovaciones técnicas propias del autor: el trabajo se limita a la exportación y a la medición de fidelidad y rendimiento de los grafos resultantes frente al grafo fp32 de referencia.

## Capacidades

- Segmentación semántica de imágenes: genera máscaras por clase sobre la imagen de entrada.
- Ejecución en múltiples runtimes ONNX: Python (onnxruntime), C++, C#, transformers.js, WebGPU y WASM.
- Ejecución en GPU (CUDA) y CPU según la precisión.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de visión más allá de la segmentación semántica (no hay detección de objetos separada ni clasificación documentada en la model card).

## Casos de uso

- Segmentación semántica en producción sin PyTorch: el grafo ONNX se carga directamente en onnxruntime desde Python o C++ y se integra en pipelines de inferencia existentes sin arrastrar el stack de Ultralytics.
- Despliegue en navegador con WebGPU o WASM: la variante fp16 (13 MB) se ejecuta en entornos web mediante transformers.js u ONNX Runtime Web, útil para demos interactivas o procesado en cliente.
- Aplicaciones de escritorio en C#/.NET: al ser ONNX, se puede invocar desde aplicaciones .NET con ONNX Runtime sin dependencias nativas de Python.
- Procesado en CPU en servidores sin GPU: la model card indica que ambas precisiones corren en CPU, lo que permite desplegar el segmentador en máquinas modestas.
- Integración en sistemas embebidos o edge con presupuesto de memoria ajustado: el grafo fp16 ocupa 13 MB y el proceso completo ronda 417 MB en carga ligera, lo que encaja en dispositivos con poca RAM.
- Prototipado rápido de pipelines de visión: al publicarse tanto fp32 (referencia) como fp16, se puede validar la fidelidad de la versión ligera frente a la de referencia antes de fijar una precisión en producción.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad y rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 13 MB | GPU, CPU, WebGPU, WASM | vision coco-sem: fidelidad 99,91 % | 54,2 imagenes/s (GPU) | 417 MB |
| fp32 | 25 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 51,0 imagenes/s (GPU) | 435 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = idéntico). No se publican métricas de precisión de segmentación (mIoU, Dice, etc.) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: la model card reporta unos 417 MB de memoria de proceso en carga ligera para fp16 y 435 MB para fp32; con batches mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: los datos publicados se midieron en una RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con un margen amplio dado el bajo consumo de memoria reportado.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime Web (WebGPU/WASM), transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: 54,2 imágenes/s en GPU para fp16 y 51,0 imágenes/s para fp32, medidos en RTX 4070 Ti con ONNX Runtime 1.29. No se reportan cifras de CPU.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia estructural, el propio repositorio deriva de `yolo26s-sem.pt` de Ultralytics; no se documentan otros repositorios ONNX equivalentes ni modelos comparables con datos de rendimiento en la model card.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que use el modelo, lo que puede ser restrictivo para uso comercial propietario; conviene revisar las implicaciones antes de integrarlo en productos cerrados.
- El modelo es de segmentación semántica, no de lenguaje: no debe usarse para tareas de texto, razonamiento ni generación.
- No se documentan sesgos, dominios de entrenamiento ni clases soportadas; el rendimiento fuera de la distribución de entrenamiento de YOLO26s no está caracterizado.
- La métrica de calidad publicada es fidelidad frente al grafo fp32, no precisión de segmentación real; no sustituye a una evaluación con mIoU o Dice sobre el dataset objetivo.
- Las cifras de memoria corresponden a carga ligera; con batches grandes o configuraciones por defecto de ONNX Runtime el consumo puede ser notablemente mayor.
- No se publican variantes cuantizadas a int8/int4; si se necesita menor huella, habrá que cuantizar por cuenta propia.
- El repositorio tiene un tamaño reportado de 0.0 GB y muy pocas descargas (54) y likes (0), lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-sem-ONNX
- Modelo base (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26s-sem.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
