# Younicorn/yolo26n-seg-ONNX

## Resumen

Younicorn/yolo26n-seg-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias yolo26n-seg de Ultralytics, publicado por el usuario Younicorn. El repositorio empaqueta el modelo en dos precisiones (fp32 y fp16) con pesos externos (`*.onnx_data`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin depender de PyTorch ni de la libreria Ultralytics.

Se trata de un modelo especializado en segmentacion de imagenes (pipeline `image-segmentation`), pensado para despliegue en produccion y en navegador: soporta GPU, CPU, WebGPU y WASM. Su relevancia actual radica en que el tamaño del grafo es muy reducido (11 MB en fp32, 6 MB en fp16), lo que permite ejecutar segmentacion de instancias en el cliente, sin servidor, con 38 imagenes/s en una RTX 4070 Ti.

No es un modelo de lenguaje: no dispone de parametros MoE, ni de ventana de contexto, ni de capacidades de generacion de texto, tool calling o razonamiento multi-paso. La informacion disponible no detalla el numero de parametros ni el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de imagenes Ultralytics yolo26n-seg, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | fp32, fp16 (solo estas dos precisiones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | agpl-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ruta `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original. Indica unicamente que los grafos ONNX se generan a partir de `yolo26n-seg.pt` (distribuido por Ultralytics) y que el repositorio contiene dos variantes por componente: `fp32` (pesos y computo en float32) y `fp16` (pesos y computo en float16). El grafo fp32 es la referencia sobre la que se construyen las demas precisiones, y las variantes que perdian calidad o no aportaban nada fueron eliminadas.

No se proporciona informacion sobre el numero de tokens, la composicion del dataset, ni sobre fases de RLHF o DPO. Tampoco se detalla si el modelo incorpora decodificacion especulativa u otras innovaciones de inferencia; la model card menciona unicamente que el soporte WebGPU requiere onnxruntime-web 1.30 o posterior cuando se usa el proveedor WebGPU de ONNX Runtime.

## Capacidades

- Segmentacion de imagenes e instancias: el pipeline declarado es `image-segmentation`.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte GPU, CPU, WebGPU y WASM.
- Soporte de cuantizacion a fp16 con fidelidad 1.000 respecto a fp32 en las pruebas del autor.
- Etiqueta `onnx` y libreria `onnx`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, funcion calling, agentes, ni capacidades especiales de thinking mode, vision o audio mas alla de la segmentacion de imagenes.

## Casos de uso

- Segmentacion en el navegador: el grafo fp16 (6 MB) puede cargarse con onnxruntime-web 1.30 o posterior usando `executionProviders: ["webgpu"]`, permitiendo segmentar imagenes directamente en el cliente sin enviar datos a un servidor.
- Aplicaciones de edicion de imagen y recorte automatico: el modelo produce mascaras de instancias que pueden usarse para recortes inteligentes o fondos eliminados en herramientas de edicion locales.
- Procesamiento en C++ o C# en aplicaciones de escritorio: los pesos externos `*.onnx_data` permiten integrar el grafo en aplicaciones nativas que ya usan ONNX Runtime, sin dependencias de Python.
- Pipelines automatizados de analisis de imagenes en servidor: con 38.0 imagenes/s en una RTX 4070 Ti (12 GB) y 307 MB de memoria, el modelo es adecuado para procesar lotes moderados en entornos con GPU consumer.
- Monitorizacion de camaras o flujos de video: la combinacion de baja memoria (307-329 MB por proceso) y ejecucion en GPU permite desplegar la segmentacion en equipos con RTX 4070 Ti o similares.
- Aplicaciones con requisitos de privacidad: al ejecutarse enteramente en local (CPU, GPU o navegador), evita el envio de imagenes a terceros.
- Prototipado con transformers.js: la compatibilidad declarada con transformers.js facilita la integracion en prototipos web basados en JavaScript.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.); el modelo no es un modelo de lenguaje. La model card proporciona mediciones de rendimiento propias en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K, con ONNX Runtime 1.29:

| precision | tamano | ejecucion | calidad | fidelidad (a fp32) | velocidad | memoria |
|---|---|---|---|---|---|---|
| fp32 | 11 MB | GPU, CPU, WebGPU, WASM | referencia (fidelidad a fp32) | referencia | 38.0 imagenes/s (GPU) | 307 MB |
| fp16 | 6 MB | GPU, CPU, WebGPU, WASM | coco-seg de vision: fidelidad 91.73 % | 1.000 | 33.6 imagenes/s (GPU) | 329 MB |

Notas del autor sobre la tabla: la fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = identico); la memoria es la que consume el proceso en carga ligera, y un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo; los valores vacios no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: la memoria del proceso es de 307 MB en fp32 y 329 MB en fp16, lo que sugiere un requisito bajo de VRAM, aunque la model card no desglosa la VRAM especifica.
- GPU recomendadas: la medicion de referencia se realizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA.
- Compatibilidad con GPU consumer: por el tamaño del grafo (6-11 MB) y el consumo de memoria (307-329 MB), el modelo cabe en GPU consumer modestas; la model card solo confirma ejecucion en RTX 4070 Ti y CPU (Intel i7-8700K).
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador, onnxruntime-web 1.30 o posterior para WebGPU y WASM.
- Latencia y throughput: 38.0 imagenes/s en GPU (fp32) y 33.6 imagenes/s en GPU (fp16), medidos en RTX 4070 Ti con ONNX Runtime 1.29. No se proporcionan cifras de latencia ni de CPU.
- Nota importante de la model card: la importacion `onnxruntime-web` normal mantiene el proveedor WebGPU antiguo y algunos grafos fp16 dan salidas incorrectas; debe importarse `onnxruntime-web/webgpu` (1.30 o posterior) para usar el proveedor WebGPU actual. WASM funciona desde cualquiera de las dos importaciones.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia estructural, el propio repositorio compara sus dos variantes internas:

| Variante | Tamano | Fidelidad a fp32 | Velocidad (GPU) | Memoria | Licencia |
|---|---|---|---|---|---|
| fp32 | 11 MB | referencia | 38.0 imagenes/s | 307 MB | agpl-3.0 |
| fp16 | 6 MB | 1.000 | 33.6 imagenes/s | 329 MB | agpl-3.0 |

No hay datos para comparar con otros modelos de segmentacion de terceros (por ejemplo, de la misma familia no incluidos en el repositorio), por lo que se indica "no disponible" para dicha comparacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo yolo26n-seg de Ultralytics, heredaria las limitaciones del modelo original, no detalladas.
- Riesgo de alucinacion: no aplica como modelo de lenguaje; el riesgo en segmentacion se traduce en mascaras imprecisas, sin cifras publicadas.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen).
- Restricciones de licencia: la licencia es AGPL-3.0, la misma del modelo original; el uso comercial debe revisarse con detalle por las obligaciones de copyleft de AGPL-3.0.
- Caveat importante en produccion: en navegador, usar la importacion `onnxruntime-web/webgpu` (1.30 o posterior) y no la importacion `onnxruntime-web` estandar, porque esta ultima produce salidas incorrectas con algunos grafos fp16.
- Caveat de memoria: la memoria reportada (307-329 MB) se midio en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Caveat de calidad: la fidelidad 1.000 de fp16 es respecto a fp32, no una garantia de precision absoluta frente al modelo original; la model card indica una calidad "vision coco-seg: fidelidad 91.73 %" para fp16, sin detallar la metrica subyacente.
- Precisiones no disponibles: solo se publican fp32 y fp16; variantes que perdian calidad o no aportaban nada fueron eliminadas.
- Tamanado del repo: la informacion indica 0.0 GB, inconsistente con un grafo de 6-11 MB y pesos externos; conviene verificar los archivos al descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26n-seg-ONNX
- Modelo base Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-seg.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
- Libreria ONNX Runtime: https://onnxruntime.ai/
- Paquete onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
