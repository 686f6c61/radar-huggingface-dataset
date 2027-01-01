# Younicorn/yolo26s-cls-ONNX

## Resumen

Yolo26s-cls-ONNX es un repositorio de grafos ONNX derivados del modelo de clasificación de imágenes `yolo26s-cls.pt`, publicado por Younicorn bajo licencia AGPL-3.0. El modelo original pertenece a la familia YOLO26 de Ultralytics y está orientado a clasificación de imágenes, no a detección de objetos.

El repositorio incluye dos precisiones (`fp32` y `fp16`) con pesos externos (`*.onnx_data`), pensadas para cargarse directamente en cualquier runtime compatible con ONNX Runtime: Python, C++, C#, transformers.js y navegador (WebGPU/WASM). Es relevante porque evita la conversión previa desde PyTorch y permite desplegar el clasificador en entornos de producción ligeros, incluyendo navegador, con una fidelidad respecto a float32 de hasta 1.000 en `fp16`.

El tamaño del repositorio es de 0.0 GB, con 94 descargas y 0 likes en el momento de la consulta. No se dispone de información sobre idiomas soportados, número de parámetros ni longitud de contexto, ya que no son aplicables o no están publicados para este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLO26 de clasificación de imágenes (familia Ultralytics); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de visión) |
| Tipos de cuantizacion | fp32 y fp16 (NOINT8 ni otras precisiones; las variantes que perdían calidad fueron eliminadas) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx`) con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes de la familia YOLO26 de Ultralytics, exportado a ONNX. No se ha publicado información en la model card sobre la arquitectura interna (número de capas, canales, bloque de atención o CNN concreta), el número de parámetros, el dataset de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros).

La innovación relevante del repositorio es la publicación de grafos ONNX en dos precisiones (`fp32` y `fp16`) con pesos externos, junto con métricas de fidelidad respecto al grafo float32 y de memoria/velocidad medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. El grafo `fp32` se publica como referencia y el `fp16` mantiene una fidelidad de 1.000 (similitud coseno de salidas) y una calidad de 99.50 % en coco-cls.

## Capacidades

- Clasificación de imágenes (pipeline `image-classification`).
- Inferencia en GPU, CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecución en navegador con `onnxruntime-web` 1.30 o superior (WebGPU) y con WASM desde cualquier import.
- Integración directa en programas Python, C++, C# y transformers.js sin conversión previa.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüe ni visión generativa.

## Casos de uso

- Clasificación de imágenes en el navegador: cargar el grafo `fp16` con `onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]` para clasificar imágenes del usuario sin enviarlas a un servidor.
- Servicio de clasificación en CPU: usar la precisión `fp32` o `fp16` con ONNX Runtime en un servidor con i7-8700K o similar para tareas de moderación o etiquetado de imágenes.
- Integración en aplicaciones de escritorio en C# o C++: el formato ONNX con pesos externos permite cargar el modelo en aplicaciones nativas sin dependencias de PyTorch.
- Pipeline de visión en aplicaciones web con transformers.js: clasificación de imágenes en cliente para filtrado previo antes de enviar a un backend.
- Prototipado rápido de clasificadores: al estar ya exportado a ONNX, se elimina el paso de conversión desde `.pt` y se puede evaluar directamente en distintos runtimes.
- Inferencia en dispositivos con GPU de gama media (RTX 4070 Ti o similar): el grafo `fp16` alcanza 167.4 imágenes/s con 267 MB de memoria, adecuado para procesos por lotes de clasificación.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de precisión y eficiencia del propio repositorio:

| Precision | Tamano | Ejecuta en | Calidad | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp32` | 27 MB | GPU, CPU, WebGPU, WASM | referencia | referencia | 162.0 images/s (GPU) | 303 MB |
| `fp16` | 14 MB | GPU, CPU, WebGPU, WASM | coco-cls: 99.50 % | 1.000 | 167.4 images/s (GPU) | 267 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria indicada es la del proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: 303 MB de memoria de proceso para `fp32` y 267 MB para `fp16` en carga ligera (según la model card).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; no se especifican otros modelos.
- Cabe en GPU de consumo: sí, con 267-303 MB de memoria de proceso, cabe en cualquier GPU consumer con al menos ese margen.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU y WASM en navegador con `onnxruntime-web` 1.30 o superior.
- Latencia y throughput: 162.0 images/s en GPU con `fp32` y 167.4 images/s con `fp16`; no se publican latencias en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. No se han publicado datos de otros clasificadores YOLO26 en el mismo repositorio ni referencias a alternativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; revisar compatibilidad antes de uso comercial o en productos propietarios.
- No se publican sesgos conocidos, pero al ser un clasificador entrenado sobre datos no especificados, pueden existir sesgos de dominio no documentados.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de clasificaciones erróneas fuera de la distribución de entrenamiento.
- No se especifican idiomas ni dominios de imagen soportados.
- En navegador, el import `onnxruntime-web` antiguo puede producir salidas incorrectas con algunos grafos `fp16`; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior.
- Las mediciones de velocidad y memoria se hicieron en un hardware concreto (RTX 4070 Ti, i7-8700K) y pueden variar en otros entornos.
- No se dispone de información sobre parámetros, arquitectura interna ni datos de entrenamiento, lo que limita la evaluación técnica en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-cls-ONNX
- Pesos originales: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-cls.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
