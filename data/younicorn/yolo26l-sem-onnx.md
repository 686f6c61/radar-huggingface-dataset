# Younicorn/yolo26l-sem-ONNX

## Resumen

`Younicorn/yolo26l-sem-ONNX` es la conversion a ONNX del modelo `yolo26l-sem.pt` de Ultralytics, orientado a segmentacion semantica de imagenes (`pipeline_tag: image-segmentation`). El repositorio publica los grafos ONNX en dos precisiones (`fp32` y `fp16`) con los pesos externos adjuntos en ficheros `*.onnx_data`, de forma que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo esta pensado para despliegue en produccion con requisitos de inferencia ligeros: el grafo `fp16` pesa 34 MB, alcanza 48,0 imagenes/s en una RTX 4070 Ti y mantiene una fidelidad del 99,92 % frente al grafo `fp32` de referencia. El modelo base pertenece a la familia YOLO26 de Ultralytics en su variante `l` (large) para segmentacion semantica.

Es relevante porque permite ejecutar segmentacion semantica tanto en servidor (CUDA) como en navegador (WebGPU/WASM con onnxruntime-web 1.30+) sin depender del ecosistema Python de Ultralytics, aunque con la restriccion fuerte de la licencia AGPL-3.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red YOLO26 (variante large) para segmentacion semantica, exportada a grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | fp32 y fp16 (solo se publican las precisiones que no pierden calidad) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), organizados como `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

Se trata de una red de segmentacion semantica de la familia YOLO26 de Ultralytics, en variante `l` (large), exportada a ONNX. El repositorio distribuye un grafo de decodificador que puede usarse fusionado o dividido en dos componentes, y solo incluye las precisiones (`fp32` y `fp16`) que no degradan la calidad respecto al grafo de referencia; las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Los ficheros ONNX viven en `onnx/{component}_{precision}.onnx` con sus pesos externos al lado.

No se proporcionan en la informacion disponible datos sobre el conjunto de entrenamiento, numero de tokens o imagenes, composicion del dataset ni si hubo etapas de ajuste fino o alineacion. El autor tampoco publica detalles del canal de segmentacion semantica, funcion de perdida ni innovaciones tecnicas adicionales del modelo base.

## Capacidades

- Segmentacion semantica de imagenes: genera una mascara de clases por pixel para la imagen de entrada.
- Inferencia multiplataforma: los grafos ONNX se cargan directamente desde Python, C++, C# o transformers.js.
- Ejecucion en navegador: soportada via WebGPU y WASM con onnxruntime-web 1.30 o superior.
- Dos niveles de precision: `fp32` (referencia) y `fp16` (mayor velocidad y menor huella, con fidelidad 0.999 y 99,92 % en coco-sem).
- Soporte de segmentacion semantica COCO (la metrica de calidad mencionada se refiere a `vision coco-sem`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente de vision.

## Casos de uso

- Segmentacion semantica en servidor con CUDA: cargar `onnx/yolo26l-sem_fp16.onnx` en ONNX Runtime con el proveedor CUDA permite procesar 48 imagenes/s en una RTX 4070 Ti con 463 MB de memoria, adecuado para pipelines de analisis de imagen a escala.
- Segmentacion en el navegador sin backend: usando `onnxruntime-web/webgpu` (1.30+) o WASM se puede segmentar imagenes en cliente, util para herramientas de edicion, anotacion o previsualizacion que no pueden enviar imagenes a un servidor.
- Integracion en aplicaciones C# o C++ nativas: al estar en ONNX con pesos externos, se integra en aplicaciones de escritorio o embebidas sin introducir el stack de Python de Ultralytics.
- Preprocesado de datasets de vision: generar mascaras semanticas automaticas para entrenar o validar modelos posteriores, aprovechando la fidelidad del 99,92 % del grafo `fp16` respecto a `fp32`.
- Monitorizacion y analisis de escenas en movil o edge: el grafo `fp16` de 34 MB y el grafo `fp32` de 67 MB caben en dispositivos con poca memoria, utiles para clasificacion por pixel de entornos controlados (carreteras, retail, industria).
- Prototipado rapido con transformers.js: el autor menciona explicitamente compatibilidad con transformers.js, lo que permite montar demos web de segmentacion semantica con el grafo ONNX directamente en JavaScript/TypeScript.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 (GPU con CUDA) y en un Intel i7-8700K para las precisiones de CPU:

| Precision | Tamano | Ejecuta en | Calidad | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 67 MB | GPU, CPU, WebGPU, WASM | referencia | referencia | 39,8 imagenes/s (GPU) | 579 MB |
| fp16 | 34 MB | GPU, CPU, WebGPU, WASM | coco-sem: fidelidad 99,92 % | 0,999 | 48,0 imagenes/s (GPU) | 463 MB |

No se han publicado resultados de benchmarks en la informacion disponible sobre metricas absolutas (mIoU, Dice, etc.) del modelo base `yolo26l-sem.pt`.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card reporta 579 MB de memoria de proceso para `fp32` y 463 MB para `fp16` en carga ligera; con lotes grandes o con el pool de memoria por defecto de ONNX Runtime el consumo sera mayor.
- GPU medidas por el autor: NVIDIA RTX 4070 Ti (12 GB), con 39,8 imagenes/s en `fp32` y 48,0 imagenes/s en `fp16` usando CUDA.
- Otras GPU: no disponible (no se han publicado medidas en A100, H100, RTX 4090 u otras).
- CPU: el autor indica que las precisiones marcadas como CPU se midieron en un Intel i7-8700K, aunque no se publican cifras de velocidad en CPU.
- Navegador: WebGPU y WASM requieren onnxruntime-web 1.30 o superior; la importacion `onnxruntime-web/webgpu` es obligatoria para evitar salidas incorrectas en algunos grafos `fp16` con el proveedor antiguo.
- Cabe en GPU de consumo: si, con margen amplio, dado que la memoria de proceso es inferior a 600 MB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js y onnxruntime-web (WebGPU/WASM). No se mencionan despliegues especificos con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: 39,8 imagenes/s (`fp32`) y 48,0 imagenes/s (`fp16`) en GPU RTX 4070 Ti segun el autor.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia, el propio autor indica que la licencia AGPL-3.0 deriva del modelo base `yolo26l-sem.pt` de Ultralytics.

| Aspecto | yolo26l-sem-ONNX | Alternativas ONNX de segmentacion de Ultralytics | Otras familias de segmentacion semantica |
|---|---|---|---|
| Formato | ONNX con pesos externos | no disponible | no disponible |
| Precisiones | fp32, fp16 | no disponible | no disponible |
| Licencia | AGPL-3.0 | AGPL-3.0 en modelos Ultralytics | no disponible |
| Throughput GPU | 48,0 imagenes/s en RTX 4070 Ti (fp16) | no disponible | no disponible |
| Ejecucion en navegador | WebGPU/WASM con onnxruntime-web 1.30+ | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso del modelo, incluido el servicio a traves de red, obliga a liberar el codigo fuente derivado bajo la misma licencia; es una restriccion importante para uso comercial cerrado.
- Modelo de segmentacion semantica: no genera texto ni mantiene conversaciones; los usuarios que busquen un modelo de lenguaje no encontraran esas capacidades.
- Alucinacion: no se menciona riesgo de alucinacion linguistica, pero si existe riesgo de predicciones erroneas de mascara en dominios distintos al entrenamiento, especialmente fuera de las clases COCO.
- Cobertura de idiomas: no aplica ni esta documentada; el modelo no procesa texto.
- Dependencia de versiones de ONNX Runtime: la model card advierte explicitamente que el import plano `onnxruntime-web` mantiene un proveedor WebGPU antiguo que produce salidas incorrectas con algunos grafos `fp16`; hay que usar `onnxruntime-web/webgpu` 1.30+.
- Memoria: las cifras publicadas corresponden a carga ligera; con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo puede crecer de forma notable.
- Sin datos de entrenamiento ni evaluacion propios: no se documentan dataset, metrica mIoU ni sesgos conocidos del modelo base.
- Se publican solo `fp32` y `fp16`; no existen variantes cuantizadas a int8 u otras precisiones porque, segun el autor, perdian calidad o no aportaban ganancia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26l-sem-ONNX
- Modelo base `yolo26l-sem.pt`: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-sem.pt
