# Younicorn/yolo26x-seg-ONNX

## Resumen

yolo26x-seg-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias yolo26x-seg de Ultralytics, publicado por el usuario Younicorn. No se trata de un modelo de lenguaje, sino de un modelo de vision por computador para deteccion y segmentacion de objetos, exportado a formato ONNX para su uso en cualquier runtime compatible (Python, C++, C#, transformers.js, WebGPU, WASM). El repositorio agrupa varias precisiones en un mismo espacio, con los pesos externos almacenados junto a cada grafo (`*.onnx_data`).

El modelo resuelve el problema de desplegar un segmentador de instancias de alta capacidad en entornos heterogeneos sin depender de PyTorch. Incluye dos precisiones: fp16 (127 MB por programa) y fp32 (252 MB), ademas del grafo float32 de referencia. Segun la model card, las variantes que perdian calidad o no aportaban nada fueron eliminadas. El repositorio ocupa 0,4 GB y registra 45 descargas en el momento de la consulta.

La relevancia actual radica en la portabilidad: al estar en ONNX, el modelo puede ejecutarse en GPU (CUDA), CPU, WebGPU y WASM con ONNX Runtime, lo que facilita su integracion en aplicaciones de escritorio, web y servidores sin un stack de aprendizaje profundo completo. La licencia AGPL-3.0 heredada de Ultralytics condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentacion de instancias Ultralytics YOLO (variante x, tarea seg); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 y fp32 (grafos ONNX con pesos externos `*.onnx_data`) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (grafo + pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo original. Se indica unicamente que los grafos ONNX se derivan de `yolo26x-seg.pt`, publicado en los assets de Ultralytics, y que el grafo float32 actua como referencia a partir de la cual se construyen las demas precisiones. No se dispone de informacion sobre numero de tokens, composicion del dataset, tecnicas de aumento de datos ni si hubo etapas de ajuste fino.

La innovacion tecnica destacable del repositorio es la organizacion de todas las precisiones en un mismo espacio con nomenclatura `onnx/{component}_{precision}.onnx` y pesos externos adyacentes. La model card reporta fidelidad medida como similitud coseno de las salidas frente al grafo float32 sobre entradas reales: fp16 alcanza un 99,86 % en la tarea vision coco-seg, mientras que fp32 es la referencia. Las variantes que perdian calidad o no aportaban mejora fueron descartadas.

## Capacidades

- Segmentacion de instancias: genera mascaras por objeto ademas de cajas delimitadoras, segun la tarea `seg` del modelo original.
- Deteccion de objetos: capacidad implicita en la arquitectura YOLO de segmentacion.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Inferencia en GPU con CUDA y en CPU con las precisiones adecuadas para cada dispositivo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modo de pensamiento.
- No dispone de vision-lenguaje ni audio.

## Casos de uso

- Segmentacion de instancias en servidores de produccion: el grafo fp16 (127 MB) se carga con ONNX Runtime y CUDA para procesar lotes de imagenes a 27,3 imagenes/s en una RTX 4070 Ti, adecuado para pipelines de analisis de imagenes en tiempo casi real.
- Aplicaciones web en el navegador: al soportar WebGPU y WASM, el modelo puede ejecutarse en el cliente con transformers.js, evitando enviar imagenes a un servidor y reduciendo latencia y coste de infraestructura.
- Integracion en aplicaciones de escritorio en C# o C++: la disponibilidad de grafos ONNX permite incrustar la segmentacion en herramientas nativas sin dependencias de PyTorch.
- Analisis de imagenes medicas o industriales en entornos con CPU: la precision fp32 puede ejecutarse en CPU cuando no hay GPU disponible, a costa de menor throughput.
- Control de calidad visual en lineas de produccion: la segmentacion por instancia permite medir areas y contar objetos en imagenes de camara, con despliegue en hardware modesto.
- Prototipado rapido de pipelines de vision: al incluir el grafo float32 de referencia y el fp16, los equipos pueden comparar fidelidad y velocidad antes de fijar la precision de despliegue.
- Investigacion en vision por computador: el repositorio facilita la reproduccion de resultados al exponer el grafo de referencia junto a las variantes optimizadas.

## Benchmarks y rendimiento

La model card reporta mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo float32 sobre entradas reales; la memoria es la del proceso en carga ligera; el tamano es el que carga un programa (decodificador fusionado o su par dividido, no ambos).

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 127 MB | GPU, CPU, WebGPU, WASM | vision coco-seg: fidelidad 99,86 % | 27,3 imagenes/s (GPU) | 617 MB |
| fp32 | 252 MB | GPU, CPU, WebGPU, WASM | fidelidad al float32: referencia | 24,5 imagenes/s (GPU) | 935 MB |

No se han publicado resultados de benchmarks de precision (mAP, mascaras, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 617 MB de memoria de proceso para fp16 y 935 MB para fp32 en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: la model card valida el rendimiento en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, con 617 MB (fp16) o 935 MB (fp32) de memoria de proceso, cualquier GPU consumer moderna con CUDA es suficiente.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: 27,3 imagenes/s en GPU con fp16 y 24,5 imagenes/s en GPU con fp32, medidos en RTX 4070 Ti con ONNX Runtime 1.29; no se reportan mediciones en CPU ni en WebGPU/WASM.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el propio modelo original `yolo26x-seg.pt` de Ultralytics es la alternativa directa en formato PyTorch, pero no se han publicado en la model card metricas de precision que permitan comparar rendimiento frente a otras variantes YOLO u otros segmentadores.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-seg-ONNX (este) | no disponible | no aplica | 27,3 img/s fp16 en RTX 4070 Ti | AGPL-3.0 | Hugging Face, ONNX |
| yolo26x-seg.pt (original) | no disponible | no aplica | no disponible | AGPL-3.0 | Assets de Ultralytics |
| Otras variantes YOLO | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos propietarios o servicios en red requiere evaluacion legal y, en su caso, liberar el codigo derivado.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, tool calling ni capacidades multilingues; cualquier expectativa en ese sentido es erronea.
- La model card no documenta sesgos del modelo original ni del dataset de entrenamiento.
- Riesgo de alucinacion en el sentido de falsos positivos o mascaras imprecisas en objetos ocluidos, de baja resolucion o fuera de la distribucion de entrenamiento; no se aportan tasas de error.
- Las mediciones de rendimiento corresponden a un unico entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); el throughput en CPU, WebGPU o WASM no esta cuantificado.
- El consumo de memoria puede crecer con el tamano de lote y con el pool de memoria por defecto de ONNX Runtime.
- No se especifican los parametros totales ni la arquitectura interna, lo que dificulta estimar requisitos de hardware en otros escenarios.
- El repositorio tiene un historial muy corto (creado el 2026-12-12, actualizado el 2026-12-14) y 45 descargas, sin likes; la madurez y el mantenimiento no estan contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-seg-ONNX
- Modelo original: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-seg.pt
- Repositorio Ultralytics: https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
