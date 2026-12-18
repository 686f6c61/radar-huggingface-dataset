# Younicorn/yolo26m-sem-ONNX

## Resumen

Younicorn/yolo26m-sem-ONNX es un paquete de grafos ONNX derivados del modelo de segmentacion semantica YOLO26m-sem publicado por Ultralytics. El repositorio distribuye el modelo en dos precisiones (fp32 y fp16) junto con sus pesos externos (`*.onnx_data`), de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin necesidad de convertir el `.pt` original.

Se trata de un modelo de vision por computador para segmentacion semantica de imagenes, no de un modelo de lenguaje: no tiene parametros de lenguaje, contexto textual ni capacidades de generacion. Su interes practico radica en que ofrece una version ligera (27 MB en fp16, 53 MB en fp32) y ejecutable en GPU, CPU, WebGPU y WASM, con fidelidad medida frente al grafo fp32 de referencia del 99,92 % en fp16.

El repositorio ocupa 0,1 GB y fue creado en diciembre de 2026; a la fecha de la ficha acumula 86 descargas y 0 likes. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLO26m-sem (segmentacion semantica), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | fp32 y fp16 (solo estas dos precisiones; las variantes que perdian calidad o no aportaban nada fueron eliminadas) |
| Idiomas soportados | no disponible (no aplica: modelo de imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), organizados como `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es `yolo26m-sem.pt`, un modelo de segmentacion semantica de la familia YOLO26 en variante "m" (medium) publicado por Ultralytics. El repositorio no contiene el entrenamiento ni la arquitectura detallada: solo la exportacion a ONNX de los grafos en fp32 y fp16, con los pesos externos almacenados en ficheros `*.onnx_data` junto a cada grafo.

La model card no proporciona datos sobre el dataset de entrenamiento, numero de tokens o imagenes, ni sobre tecnicas de ajuste (RLHF, DPO u otras). La unica innovacion tecnica documentada es la propia exportacion multi-precision: el grafo fp32 actua como referencia y el fp16 se evalua por similitud coseno de las salidas frente a fp32 sobre entradas reales, obteniendo un 99,92 % de fidelidad en la tarea `vision coco-sem`.

## Capacidades

- Segmentacion semantica de imagenes: asigna una clase a cada pixel de la imagen de entrada.
- Inferencia en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador con WebGPU (requiere `onnxruntime-web` 1.30 o superior e importar `onnxruntime-web/webgpu`) y con WASM (funciona desde cualquiera de los dos imports).
- Ejecucion en GPU con CUDA y en CPU con ONNX Runtime.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Segmentacion de imagenes en el navegador: cargando el grafo fp16 (27 MB) con `onnxruntime-web/webgpu` se puede segmentar en cliente sin enviar imagenes a un servidor, util para aplicaciones web de edicion o analisis de imagen con requisitos de privacidad.
- Procesamiento por lotes en servidor con GPU: el grafo fp32 alcanza 49,3 imagenes/s y el fp16 52,9 imagenes/s en una RTX 4070 Ti, adecuado para pipelines de etiquetado masivo o preprocesado de datasets.
- Integracion en aplicaciones de escritorio en C# o C++: al ser ONNX estandar, se carga directamente en ONNX Runtime sin dependencias de Python ni de PyTorch.
- Analisis de imagenes en dispositivos con CPU: el grafo fp16 (457 MB de memoria en carga ligera) permite inferencia en CPU con ONNX Runtime para entornos sin GPU.
- Prototipado rapido de pipelines de vision: el par de grafos fp32/fp16 permite comparar calidad y velocidad sin reexportar el modelo original.
- Sistemas de vision embebidos o edge con WASM: la ejecucion via WASM facilita desplegar segmentacion en entornos donde WebGPU no esta disponible.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (fidelidad a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 53 MB | GPU, CPU, WebGPU, WASM | referencia | 49,3 imagenes/s (GPU) | 567 MB |
| fp16 | 27 MB | GPU, CPU, WebGPU, WASM | 99,92 % en vision coco-sem | 52,9 imagenes/s (GPU) | 457 MB |

La velocidad y la memoria se midieron en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo. El tamano indicado es el de un programa que carga un grafo (el decoder fusionado o su par dividido, no ambos). No se han publicado resultados de benchmarks de precision (mIoU, mAP u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida en carga ligera es de 567 MB (fp32) y 457 MB (fp16) en GPU.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA; por el tamano del modelo (27-53 MB) cabe en cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: si, el modelo es muy ligero (27 MB en fp16).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), ONNX Runtime WebGPU y WASM en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision ONNX).
- Latencia y throughput: 49,3 imagenes/s (fp32) y 52,9 imagenes/s (fp16) en RTX 4070 Ti con CUDA; no se proporcionan cifras para CPU, WebGPU ni WASM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el propio repositorio solo compara sus dos precisiones (fp32 y fp16) entre si; no se han publicado comparativas con otros modelos de segmentacion semantica.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos o servicios en red puede requerir liberar el codigo fuente, lo que condiciona el uso comercial.
- Modelo de vision: no procesa texto ni tiene capacidades de lenguaje, razonamiento o agentes; no debe evaluarse como un LLM.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la segmentacion puede producir mascaras incorrectas en clases no representadas o imagenes fuera de dominio; no se documenta el dataset de entrenamiento ni sus clases.
- WebGPU: en `onnxruntime-web` sin el import `onnxruntime-web/webgpu` (version anterior a 1.30) algunos grafos fp16 producen salidas incorrectas; es obligatorio usar la version 1.30 o superior con el import correcto.
- Memoria: las cifras de memoria corresponden a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Precision: solo se ofrecen fp32 y fp16; las variantes cuantizadas que perdian calidad fueron eliminadas, por lo que no hay opciones int8 documentadas.
- No se documentan sesgos, idiomas ni limitaciones de contexto (no aplican a un modelo de segmentacion).

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-sem-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-sem.pt
- ONNX Runtime Web: https://onnxruntime.ai/ (documentacion de `onnxruntime-web` 1.30 o superior y proveedor WebGPU)
