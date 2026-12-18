# Younicorn/yolo-nas-s-ONNX

## Resumen

Yolo-NAS-S ONNX es un repositorio de grafos ONNX exportados a partir de los pesos oficiales de YOLO-NAS-S (la variante small de la familia YOLO-NAS, desarrollada originalmente por Deci AI y distribuida en los assets de Ultralytics). El autor, Younicorn, publica en un unico repositorio todas las precisiones utiles del modelo: fp32 (referencia), fp16 e int16 con activaciones de 16 bits y pesos de 8 bits (A16W8), cada una con sus pesos externos en ficheros `*.onnx_data` adyacentes.

El objetivo del repositorio es facilitar el despliegue del detector en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM en navegador), sin necesidad de convertir el modelo desde PyTorch. El repositorio ocupa 0,1 GB y esta etiquetado como `object-detection`, `onnx`, `quantized` y `8-bit precision`.

Es relevante porque ofrece variantes ya validadas con metricas de fidelidad frente al grafo fp32 y con datos de rendimiento medidos en hardware concreto (RTX 4070 Ti e Intel i7-8700K), lo que permite elegir la precision adecuada segun el destino (GPU, CPU, NPU o navegador) sin realizar una evaluacion propia desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO-NAS (variante S); grafo exportado a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, deteccion de objetos) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8; A16W8) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un export a ONNX del checkpoint oficial `yolo_nas_s.pt` publicado en los assets de Ultralytics. YOLO-NAS es una arquitectura de deteccion de objetos de la familia YOLO con un diseno orientado a la deteccion en tiempo real; el repositorio no documenta detalles internos de la arquitectura (bloques, neck, cabezas) ni datos de entrenamiento (tokens, dataset, tecnicas de aumento o destilacion).

El trabajo tecnico del autor se centra en la exportacion y cuantizacion: se publican grafos fp32 (referencia), fp16 e int16 (A16W8). El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. La fidelidad de cada grafo se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = identicas). Para el uso en navegador, se especifica que WebGPU y WASM requieren onnxruntime-web 1.30 o posterior, y que el import `onnxruntime-web/webgpu` debe usarse para el proveedor WebGPU actual, ya que el import plano `onnxruntime-web` mantiene el proveedor antiguo y en el algunos grafos fp16 producen salidas incorrectas.

## Capacidades

- Deteccion de objetos en imagenes (pipeline `object-detection`), con salida de cajas y clases.
- Ejecucion en GPU (CUDA), CPU, NPU, WebGPU y WASM mediante ONNX Runtime.
- Variantes de precision seleccionables: fp32 para maxima fidelidad, fp16 para GPU/navegador, int16 (A16W8) para NPU, CPU, WebNN y WASM.
- Carga directa desde Python, C++, C#, transformers.js y onnxruntime-web.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Deteccion de objetos en aplicaciones de navegador: cargando el grafo fp16 o fp32 con onnxruntime-web 1.30+ y el proveedor WebGPU, se puede ejecutar deteccion en cliente sin backend, con 32,1 imagenes/s en fp16 y 38,4 imagenes/s en fp32 sobre RTX 4070 Ti como referencia de GPU.
- Procesamiento en dispositivos con NPU: la variante int16 (A16W8) esta pensada para NPU, CPU, WebNN y WASM, con un tamano de 14 MB, adecuada para dispositivos embebidos o moviles con aceleracion de red neuronal.
- Analisis de video en tiempo real en servidor con GPU: el grafo fp32 alcanza 38,4 imagenes/s en una RTX 4070 Ti, suficiente para flujos de video a 25-30 fps con margen para preprocesado.
- Integracion en pipelines C++ o C#: al ser ONNX con pesos externos, se carga directamente en aplicaciones de escritorio o servicios nativos sin dependencia de PyTorch.
- Validacion de calidad en produccion: el repositorio publica f1 en coco-val (69,15 % en fp32, 66,75 % en fp16, 69,47 % en int16) y acuerdos frente al grafo fp32 (99,64 % en fp16, 96,14 % en int16), lo que permite decidir la precision segun la tolerancia de calidad exigida.
- Despliegue ligero en contenedores: el grafo int16 de 14 MB y el fp16 de 26 MB reducen el tamano de imagen y el consumo de memoria (319 MB en fp16 frente a 401 MB en fp32 en carga ligera), utiles en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a ella):

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 52 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 69,15 % | 38,4 imagenes/s (GPU) | 401 MB |
| fp16 | 26 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 66,75 %; agreement con fp32: 99,64 % | 32,1 imagenes/s (GPU) | 319 MB |
| int16 (A16W8) | 14 MB | NPU, CPU, WebNN, WASM | detection coco-val: f1 69,47 %; agreement con fp32: 96,14 % | No medido | No medido |

Notas del autor: la memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano indicado es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos). Las celdas vacias de velocidad y memoria no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM especifica; la memoria de proceso en carga ligera es de 401 MB (fp32) y 319 MB (fp16). Con lotes mayores o el pool por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB); no se publican datos para A100, H100 u otras GPU.
- GPU de consumo: cabe holgadamente en cualquier GPU consumer moderna, dado el tamano de 52 MB (fp32), 26 MB (fp16) y 14 MB (int16) y el consumo de memoria inferior a 500 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ con WebGPU o WASM, WebNN y NPU para int16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: 38,4 imagenes/s en fp32 y 32,1 imagenes/s en fp16 sobre RTX 4070 Ti; no se publican mediciones de latencia ni de throughput en CPU, NPU o navegador.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores (por ejemplo, otras variantes de YOLO-NAS o familias YOLO). Los unicos datos comparativos internos son entre las propias precisiones del repositorio:

| Variante | Tamano | f1 coco-val | Agreement con fp32 | Velocidad GPU | Memoria |
|---|---|---|---|---|---|
| fp32 | 52 MB | 69,15 % | 100 % (referencia) | 38,4 img/s | 401 MB |
| fp16 | 26 MB | 66,75 % | 99,64 % | 32,1 img/s | 319 MB |
| int16 (A16W8) | 14 MB | 69,47 % | 96,14 % | No medido | No medido |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; para uso comercial propietario es necesario revisar el cumplimiento o negociar una licencia alternativa con el titular de los derechos (Ultralytics).
- Modelo exclusivamente de vision: no procesa texto, no tiene capacidades multilingues ni de razonamiento, y su salida se limita a detecciones.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos y falsos negativos; el f1 en coco-val es de 69,15 % en fp32, por lo que no es un detector de alta precision absoluta.
- La variante fp16 pierde calidad frente a fp32 (f1 66,75 % frente a 69,15 %), aunque el acuerdo de salidas es del 99,64 %.
- La variante int16 tiene un acuerdo con fp32 del 96,14 %, inferior al de fp16; conviene validarla en el dominio concreto antes de usarla en produccion.
- En navegador, el import plano `onnxruntime-web` mantiene un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior para WebGPU.
- No se documentan sesgos, limitaciones de idioma ni dominios de aplicacion recomendados; no hay informacion sobre el dataset de entrenamiento ni sobre el rendimiento fuera de COCO.
- Los datos de velocidad y memoria se midieron en un unico equipo (RTX 4070 Ti e i7-8700K); no hay mediciones en CPU, NPU ni navegador.
- No se publican parametros totales ni detalles de arquitectura interna del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo-nas-s-ONNX
- Checkpoint original YOLO-NAS-S (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_s.pt
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
