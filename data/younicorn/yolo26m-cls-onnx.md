# Younicorn/yolo26m-cls-ONNX

## Resumen

Younicorn/yolo26m-cls-ONNX es un repositorio de grafos ONNX derivados del modelo de clasificacion de imagenes `yolo26m-cls.pt` de Ultralytics, publicado por el usuario Younicorn. No es un modelo entrenado desde cero, sino una conversion a formato ONNX del checkpoint oficial de Ultralytics, empaquetada con todas las precisiones utiles en un unico repositorio y con pesos externos (`*.onnx_data`) junto a cada grafo.

El repositorio resuelve un problema de despliegue: permite cargar el modelo de clasificacion directamente en cualquier runtime compatible con ONNX (Python, C++, C#, onnxruntime-web en navegador) sin depender de la libreria de Ultralytics. Incluye dos precisiones, `fp32` (47 MB) y `fp16` (23 MB), con fidelidad verificada frente al grafo float32 de referencia.

Es relevante por su enfoque practico de portabilidad: el mismo artefacto sirve para servidor con CUDA, CPU y navegador con WebGPU o WASM, con metricas de tamano, velocidad y memoria medidas en hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El repo ocupa 0,1 GB y la licencia es AGPL-3.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificacion de imagenes (familia YOLO, variante `m` de clasificacion de Ultralytics); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible (tamano en disco: 47 MB en fp32, 23 MB en fp16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (las variantes que perdian calidad o no aportaban se eliminaron) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), ruta `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo es la variante `m` (medium) de clasificacion de la familia YOLO de Ultralytics, exportada a ONNX. La model card no detalla la arquitectura interna, el numero de parametros ni la composicion del dataset de entrenamiento; unicamente indica que los grafos provienen de `yolo26m-cls.pt` y que la licencia AGPL-3.0 es la del checkpoint original.

La innovacion tecnica del repositorio no esta en el modelo sino en el empaquetado: se publican todas las precisiones utiles en un solo repositorio, con pesos externos al lado de cada `.onnx`, y se documenta la fidelidad de cada variante como similitud coseno de las salidas frente al grafo float32 sobre entradas reales. La model card reporta fidelidad del 100,00 % para `fp16` en `vision coco-cls`, y advierte de que las variantes que perdian calidad o no ganaban nada se eliminaron. Tambien incluye una nota especifica sobre WebGPU en navegador: hay que importar `onnxruntime-web/webgpu` (1.30 o posterior) y crear la sesion con `executionProviders: ["webgpu"]`, porque el import plano de `onnxruntime-web` mantiene el proveedor WebGPU antiguo y con el algunos grafos `fp16` dan salidas incorrectas.

## Capacidades

- Clasificacion de imagenes: el pipeline declarado es `image-classification`.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador con WebGPU (onnxruntime-web 1.30+) y con WASM.
- Ejecucion en GPU con proveedor CUDA y en CPU.
- Dos precisiones intercambiables: `fp32` (referencia) y `fp16` (mitad de tamano, fidelidad reportada del 100,00 %).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de imagenes en servidor con GPU: cargar `onnx/fp16.onnx` en ONNX Runtime con proveedor CUDA; la model card reporta 120,2 imagenes/s en una RTX 4070 Ti, adecuado para pipelines de etiquetado o filtrado de imagenes en produccion.
- Clasificacion en CPU sin GPU: usar `fp32` o `fp16` con el proveedor CPU de ONNX Runtime; el repo documenta mediciones en un Intel i7-8700K, util para entornos sin acelerador.
- Inferencia en navegador: importar `onnxruntime-web/webgpu` (1.30+) y crear la sesion con `executionProviders: ["webgpu"]` para clasificar imagenes en cliente sin enviar datos al servidor; alternativa WASM cuando no hay WebGPU.
- Integracion en aplicaciones .NET o C++: al ser ONNX con pesos externos, cualquier programa ONNX Runtime en C# o C++ carga el grafo directamente, sin dependencia de la libreria de Ultralytics.
- Modulo de preprocesado o etiquetado en pipelines de datos: clasificar lotes de imagenes para enriquecer datasets o alimentar sistemas de busqueda por contenido.
- Prototipado rapido en transformers.js: usar el grafo ONNX como clasificador de imagenes dentro de aplicaciones web basadas en JavaScript.
- Despliegue con restricciones de memoria: la variante `fp16` ocupa 23 MB en disco y la model card reporta 303 MB de memoria de proceso en carga ligera, frente a 423 MB de `fp32`, lo que facilita entornos con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

La model card no publica benchmarks de precision (top-1, top-5, MMLU, etc.). Los unicos datos de rendimiento proporcionados son mediciones de despliegue en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad frente a fp32 | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| `fp32` | 47 MB | GPU, CPU, WebGPU, WASM | referencia | 112,2 imagenes/s (GPU) | 423 MB |
| `fp16` | 23 MB | GPU, CPU, WebGPU, WASM | 100,00 % en vision coco-cls | 120,2 imagenes/s (GPU) | 303 MB |

La model card aclara que la memoria corresponde al proceso en carga ligera y que un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas vacias de velocidad o memoria indican que no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM: no se reporta VRAM especifica; la memoria de proceso medida es de 423 MB en `fp32` y 303 MB en `fp16` en carga ligera.
- GPU recomendadas: los datos se midieron en una NVIDIA RTX 4070 Ti (12 GB); no se documentan otras GPU.
- Cabe en GPU de consumo: si, segun las mediciones en RTX 4070 Ti; no hay datos para GPU de gama inferior.
- CPU: medido en un Intel i7-8700K con ONNX Runtime 1.29.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador, onnxruntime-web 1.30+ con WebGPU o WASM.
- Throughput: 112,2 imagenes/s en `fp32` y 120,2 imagenes/s en `fp16` en GPU; no se documenta latencia ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio checkpoint original `yolo26m-cls.pt` de Ultralytics es el punto de partida del que derivan estos grafos ONNX, pero la model card no ofrece una comparativa con otras variantes de la familia (n, s, l, x) ni con otros clasificadores.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26m-cls-ONNX | no disponible | no disponible | 112,2-120,2 imagenes/s en RTX 4070 Ti | AGPL-3.0 | Hugging Face, ONNX |
| yolo26m-cls.pt (Ultralytics) | no disponible | no disponible | no disponible | AGPL-3.0 | release de Ultralytics |
| Alternativas de clasificacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o en servicios de red requiere revisar el cumplimiento de la AGPL.
- No es un modelo de texto ni multimodal generativo: solo clasifica imagenes; no soporta idiomas, contexto, tool calling ni agentes.
- La model card no detalla la arquitectura interna, el numero de parametros ni el dataset de entrenamiento, lo que limita la evaluacion tecnica independiente.
- La fidelidad del 100,00 % de `fp16` se reporta unicamente en `vision coco-cls`; no hay garantia de comportamiento identico en dominios fuera de esa distribucion.
- En navegador, el import plano de `onnxruntime-web` mantiene el proveedor WebGPU antiguo y con el algunos grafos `fp16` producen salidas incorrectas; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior.
- Las mediciones de velocidad y memoria corresponden a un hardware concreto (RTX 4070 Ti, i7-8700K) y a ONNX Runtime 1.29; no son extrapolables sin medir.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un clasificador, el riesgo se traduce en errores de etiqueta, no en texto inventado.
- Repositorio con 92 descargas y 0 likes: adopcion muy baja, sin senales de mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-cls-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-cls.pt
