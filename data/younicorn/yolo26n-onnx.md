# Younicorn/yolo26n-ONNX

## Resumen

yolo26n-ONNX es una conversión a formato ONNX del modelo de detección de objetos yolo26n, publicado por el usuario Younicorn en Hugging Face. Se trata de una variante reducida ("n", de nano) de la familia YOLO26 de Ultralytics, orientada a la detección de objetos en tiempo real sobre imágenes, exportada para su ejecución en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, WebGPU y WASM en navegador).

El repositorio empaqueta en un único lugar todas las precisiones útiles del modelo, con la nomenclatura `onnx/{component}_{precision}.onnx` y pesos externos adyacentes (`*.onnx_data`). El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, de modo que el repositorio se limita a las dos precisiones que superaron el filtro: fp32 y fp16.

Su relevancia radica en que facilita el despliegue de un detector ligero (10 MB en fp32, 5 MB en fp16) sin depender del framework original de entrenamiento, con métricas de calidad, velocidad y memoria medidas en hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El tamaño del repo aparece como 0.0 GB en los metadatos de Hugging Face y no se especifican parámetros ni longitud de contexto, al no tratarse de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de objetos de la familia YOLO26 (Ultralytics); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | fp32 y fp16 (solo estas dos precisiones se conservan; las demas fueron descartadas por perdida de calidad o falta de ganancia) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx` + `*.onnx_data`) |
| Tamano en disco | 10 MB (fp32), 5 MB (fp16) |
| Pipeline | object-detection |
| Libreria | onnx |
| Descargas / likes | 94 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo es una exportacion a ONNX de los pesos `yolo26n.pt` publicados en las releases de assets de Ultralytics. La model card no describe la arquitectura interna (backbone, neck, cabeza de deteccion), el numero de capas, los parametros totales ni el proceso de entrenamiento; toda esa informacion remite al repositorio y a los assets de Ultralytics. Tampoco se documenta el dataset de entrenamiento, el numero de tokens o imagenes, ni si hubo tecnicas de ajuste fino o alineacion.

La innovacion tecnica destacable de este repositorio es el empaquetado multi-precision en un unico lugar: cada componente se ofrece como grafo ONNX independiente con pesos externos adyacentes, de modo que cualquier programa de ONNX Runtime puede cargarlos directamente. El autor midio la fidelidad de cada precision como la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = identico), y reporta que fp16 alcanza una concordancia del 89,95 % en coco-val-agreement. Para navegador, se requiere onnxruntime-web 1.30 o posterior para WebGPU y WASM; con la importacion plana de `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos fp16 producen salidas incorrectas.

## Capacidades

- Deteccion de objetos sobre imagenes (pipeline object-detection), con salidas evaluadas sobre coco-val.
- Ejecucion en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Carga directa desde Python, C++, C#, transformers.js y onnxruntime-web.
- Precisiones fp32 y fp16 con pesos externos; el grafo fp32 es la referencia de la que se derivan las demas.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es un detector de objetos, no un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en navegador: cargando el grafo ONNX con onnxruntime-web (WebGPU o WASM, version 1.30 o superior) se puede ejecutar el detector en el cliente sin servidor, con pesos de 5 MB en fp16, adecuado para aplicaciones web que analizan imagenes del usuario localmente.
- Vigilancia y analitica de video en tiempo real: con 44,5 imagenes/s en GPU (fp32) y 38,8 imagenes/s (fp16) sobre una RTX 4070 Ti, el modelo puede procesar flujos de video a resolucion moderada para conteo de personas u objetos en camaras.
- Sistemas embebidos y edge computing: el grafo fp16 de 5 MB y la ejecucion por CPU lo hacen viable en dispositivos con recursos limitados, como Raspberry Pi o mini-PC, para tareas de deteccion en planta o en campo.
- Integracion en aplicaciones de escritorio en C++ o C#: al ser ONNX estandar, se puede enlazar con ONNX Runtime en aplicaciones nativas para inspeccion visual en lineas de produccion o herramientas de escritorio.
- Automatizacion de inventario y control de calidad: deteccion de productos, piezas o defectos en imagenes capturadas por camaras industriales, aprovechando la baja huella de memoria (283 MB en fp32, 313 MB en fp16 en carga ligera).
- Prototipado rapido en Python con transformers.js o scripts propios: el repositorio multi-precision permite comparar fp32 y fp16 en el mismo pipeline y elegir el equilibrio calidad/velocidad segun el hardware.
- Aplicaciones moviles o web de bajo consumo: la variante fp16 de 5 MB reduce el ancho de banda de descarga y el uso de memoria, util para demos y productos con restricciones de red.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a ella):

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 10 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 64,02 % | 44,5 imagenes/s (GPU) | 283 MB |
| fp16 | 5 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 64,76 % · coco-val-agreement: 89,95 % | 38,8 imagenes/s (GPU) | 313 MB |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = identico); la memoria es la que ocupa el proceso en carga ligera (un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones propias de esa precision. No se han publicado resultados de benchmarks adicionales (por ejemplo mAP detallado, latencias por imagen o comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM; el autor reporta memoria de proceso en carga ligera de 283 MB (fp32) y 313 MB (fp16), que incluye el runtime y no solo los pesos.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti de 12 GB; no se indican otras GPU concretas (A100, H100, etc.) en la informacion disponible.
- GPU de consumo: si, cabe en cualquier GPU de consumo moderna con soporte CUDA o WebGPU; el modelo pesa 5-10 MB y el proceso ronda los 300 MB.
- CPU: ejecutable en CPU (el autor uso un Intel i7-8700K), con la velocidad correspondiente no detallada para CPU.
- Navegador: WebGPU y WASM requieren onnxruntime-web 1.30 o posterior; con la importacion plana de `onnxruntime-web` algunos grafos fp16 dan salidas incorrectas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web), con proveedores CUDA, CPU, WebGPU y WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 44,5 imagenes/s (fp32) y 38,8 imagenes/s (fp16) en GPU RTX 4070 Ti; no se publica latencia por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio autor indica que el modelo deriva de `yolo26n.pt` de Ultralytics (familia YOLO26, variante nano), pero no se incluyen metricas de otras variantes (yolo26s, yolo26m, etc.) ni de detectores alternativos para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o servicios en red puede requerir liberar el codigo fuente. Es la misma licencia del modelo original `yolo26n.pt` de Ultralytics.
- Modelo de vision: no procesa texto, no tiene contexto conversacional ni capacidades multilingues; no debe evaluarse con criterios de LLM.
- Riesgo de deteccion erronea: como todo detector de objetos, puede fallar en objetos pequenos, oclusiones, condiciones de iluminacion adversas o clases no representadas en coco-val; no se documentan sesgos especificos.
- Fidelidad fp16: la concordancia con fp32 es del 89,95 % en coco-val-agreement, por lo que fp16 no es identico a fp32 y puede degradar detecciones en casos limite.
- WebGPU: con la importacion plana de `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos fp16 dan salidas incorrectas; es obligatorio onnxruntime-web 1.30 o posterior.
- Memoria: las cifras de 283 MB y 313 MB corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Metadatos incompletos: no se documentan parametros, arquitectura interna, datos de entrenamiento ni requisitos de VRAM; el tamano del repo figura como 0.0 GB en Hugging Face, lo que puede deberse a pesos externos no contabilizados.
- Repositorio de terceros: la publicacion la realiza el usuario Younicorn, no Ultralytics; la trazabilidad del modelo depende de los assets oficiales de Ultralytics enlazados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n.pt
