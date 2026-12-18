# Younicorn/yolo26s-cls-ONNX

## Resumen

Younicorn/yolo26s-cls-ONNX es un repositorio de grafos ONNX exportados a partir del modelo Ultralytics `yolo26s-cls`, un clasificador de imagenes de la familia YOLO (variante "s" de clasificacion). El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles en formato `onnx/{componente}_{precision}.onnx`, con los pesos externos adyacentes en ficheros `*.onnx_data`. El modelo resuelve la tarea de clasificacion de imagenes (pipeline `image-classification`) y su relevancia radica en que puede cargarse directamente en cualquier runtime de ONNX Runtime: Python, C++, C#, o en navegador mediante `onnxruntime-web` con WebGPU o WASM.

El repositorio no contiene pesos de un modelo de lenguaje ni un transformer generativo: es un clasificador de vision de tamano reducido (27 MB en fp32, 14 MB en fp16). El autor ha medido velocidad, memoria y fidelidad sobre una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29, y ha eliminado las variantes que perdian calidad o no aportaban mejora. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificacion de la familia YOLO (variante `s` de clasificacion), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (solo estas dos precisiones publicadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un clasificador de imagenes de la familia YOLO de Ultralytics, en su variante de clasificacion (`yolo26s-cls`), exportado a grafos ONNX. El repositorio publica dos precisiones: `fp32` (pesos y computo en float32, 27 MB, usado como referencia de fidelidad) y `fp16` (pesos y computo en float16, 14 MB, con una fidelidad del 99,50 % respecto al grafo float32 en `vision coco-cls`). Los pesos externos se distribuyen junto a cada grafo en ficheros `*.onnx_data`.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, ni sobre si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a un clasificador de vision). El autor indica que las variantes que perdian calidad o no aportaban mejora fueron eliminadas en lugar de listarse. La innovacion practica del repositorio es la disponibilidad de todas las precisiones en un solo lugar, con pesos externos y compatibilidad directa con ONNX Runtime en Python, C++, C# y navegador.

## Capacidades

- Clasificacion de imagenes (pipeline `image-classification`).
- Inferencia en GPU y CPU mediante ONNX Runtime con CUDA.
- Inferencia en navegador mediante `onnxruntime-web` con WebGPU o WASM (requiere `onnxruntime-web` 1.30 o posterior para el proveedor WebGPU correcto).
- Ejecucion en Python, C++, C# y `transformers.js`.
- Precision configurable: fp32 para maxima fidelidad y fp16 para menor huella de memoria.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues (no aplica).

## Casos de uso

- Clasificacion de imagenes en produccion con ONNX Runtime: el modelo se carga directamente en un servicio Python o C++ y clasifica imagenes por lotes, con un rendimiento medido de 162,0 imagenes/s en fp32 y 167,4 imagenes/s en fp16 sobre RTX 4070 Ti.
- Despliegue en navegador: mediante `onnxruntime-web` con WebGPU se puede ejecutar la clasificacion en el cliente sin servidor, usando el grafo fp16 de 14 MB para reducir la descarga.
- Aplicaciones de borde en CPU: con el grafo fp32 o fp16 y ONNX Runtime en CPU (medido sobre Intel i7-8700K), el modelo cabe en entornos con poca memoria (267-303 MB de proceso en carga ligera).
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en un pipeline de subida para etiquetarlas automaticamente antes de su almacenamiento.
- Clasificacion en aplicaciones de escritorio C#: integracion directa del grafo ONNX en aplicaciones .NET sin dependencias de frameworks de deep learning completos.
- Prototipado rapido de clasificadores en `transformers.js`: usar el repo como punto de partida para demos web de clasificacion de imagenes.
- Integracion en pipelines de datos: etiquetado automatico de conjuntos de imagenes para preprocesado o analisis previo.

## Benchmarks y rendimiento

Datos medidos por el autor sobre NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 27 MB | GPU, CPU, WebGPU, WASM | referencia (fidelidad a float32) | 162,0 imagenes/s (GPU) | 303 MB |
| fp16 | 14 MB | GPU, CPU, WebGPU, WASM | `vision coco-cls`: fidelidad 99,50 % | 167,4 imagenes/s (GPU) | 267 MB |

La fidelidad se define como la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = identico). La memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida es de 303 MB (fp32) y 267 MB (fp16) en carga ligera, lo que sugiere requisitos muy bajos.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime; el autor midio sobre NVIDIA RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano de 14-27 MB y la memoria de proceso inferior a 310 MB.
- CPU: funciona en CPU (medido sobre Intel i7-8700K).
- Navegador: WebGPU y WASM mediante `onnxruntime-web` 1.30 o posterior.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (navegador), `transformers.js`.
- Latencia y throughput: 162,0 imagenes/s (fp32, GPU) y 167,4 imagenes/s (fp16, GPU) en las condiciones medidas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia de categoria, el modelo original `yolo26s-cls.pt` de Ultralytics es la fuente de estos grafos ONNX; no se han proporcionado metricas de otros clasificadores YOLO ni de alternativas como ResNet o EfficientNet para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; es un caveat importante para uso comercial en productos propietarios.
- No se dispone de informacion sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificacion erronea en imagenes fuera de la distribucion de entrenamiento.
- El grafo fp16 puede dar salidas incorrectas en el proveedor WebGPU antiguo del import `onnxruntime-web`; se requiere `onnxruntime-web/webgpu` 1.30 o posterior para WebGPU.
- La memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio figura con tamano 0.0 GB en los metadatos, lo que puede indicar que los pesos externos `*.onnx_data` no estan incluidos o no se reflejan en el calculo; conviene verificar la descarga antes de usar en produccion.
- No hay informacion sobre idiomas ni sobre capacidades de texto, al ser un modelo exclusivamente de vision.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-cls-ONNX
- Modelo original (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26s-cls.pt
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
