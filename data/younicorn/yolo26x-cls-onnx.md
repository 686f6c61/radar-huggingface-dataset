# Younicorn/yolo26x-cls-ONNX

## Resumen

Younicorn/yolo26x-cls-ONNX es un repositorio de grafos ONNX exportados a partir del modelo Ultralytics `yolo26x-cls.pt`, orientado a clasificación de imágenes. El autor, Younicorn, publica en un único repositorio las variantes de precisión `fp32` y `fp16`, cada una con sus pesos externos (`*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web) pueda cargarlas directamente sin necesidad de reexportar el modelo original.

El repositorio se centra en la portabilidad y en la comparación de precisión frente a velocidad: incluye métricas medidas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, con fidelidad coseno respecto al grafo `fp32` de referencia. Es relevante para desarrolladores que necesitan desplegar un clasificador de imágenes Ultralytics en entornos heterogéneos (servidor con CUDA, CPU o navegador con WebGPU/WASM) sin depender del framework PyTorch.

El tamaño total del repositorio es de 0,2 GB, la licencia es AGPL-3.0 (heredada del modelo original de Ultralytics) y el pipeline declarado es `image-classification`. No se proporcionan datos sobre arquitectura interna, número de parámetros, contexto ni idiomas, ya que se trata de un artefacto de exportación y no de una model card descriptiva del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX exportado de `yolo26x-cls.pt` de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes, sin contexto textual) |
| Tipos de cuantizacion | `fp32` y `fp16` (variantes que perdieron calidad o no aportaron mejora fueron eliminadas) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); rutas `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `yolo26x-cls.pt` en la documentación proporcionada. Se trata de un clasificador de imágenes de la familia YOLO de Ultralytics, exportado a formato ONNX. El repositorio no documenta el dataset de entrenamiento, el número de tokens o imágenes vistas, ni si hubo etapas de ajuste fino, RLHF o preferencias; todos esos datos figuran como no disponibles.

La innovación técnica destacable del repositorio es la organización de las exportaciones: todas las precisiones conviven en un mismo repositorio bajo la ruta `onnx/{component}_{precision}.onnx`, con los pesos externos (`*.onnx_data`) junto al grafo. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas en lugar de listarse, y que el grafo `fp32` (referencia a partir del cual se construyen las demás) también se publica. Las métricas de fidelidad se calculan como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales.

## Capacidades

- Clasificación de imágenes mediante grafos ONNX ejecutables en ONNX Runtime.
- Ejecución en GPU con CUDA, en CPU, y en navegador mediante WebGPU y WASM (con onnxruntime-web 1.30 o posterior para WebGPU).
- Carga directa desde múltiples lenguajes y entornos: Python, C++, C#, transformers.js.
- Variantes de precisión `fp32` y `fp16` con pesos externos adjuntos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en servidor con GPU: cargar `onnx/fp16.onnx` con ONNX Runtime y el proveedor CUDA para obtener aproximadamente 104,8 imágenes/s en una RTX 4070 Ti, con 385 MB de memoria de proceso en carga ligera.
- Clasificación en CPU sin GPU: usar la variante `fp32` con el proveedor CPU de ONNX Runtime, adecuada para entornos donde no hay acelerador dedicado y la latencia no es crítica.
- Inferencia en navegador con WebGPU: importar `onnxruntime-web/webgpu` (versión 1.30 o superior) y crear la sesión con `executionProviders: ["webgpu"]`; el autor advierte que el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo y puede producir salidas incorrectas con algunos grafos `fp16`.
- Inferencia en navegador con WASM: ejecutar el grafo desde cualquiera de los dos imports de onnxruntime-web cuando WebGPU no esté disponible.
- Integración en pipelines de C++, C# o transformers.js: al ser ONNX estándar con pesos externos, el modelo se carga sin conversión adicional en aplicaciones de escritorio o servicios backend.
- Validación de fidelidad en producción: comparar las salidas de `fp16` frente a `fp32` con similitud coseno para decidir si la variante reducida cumple el umbral de calidad exigido (el autor reporta fidelidad del 100,00 % en `vision coco-cls` para `fp16`).

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 119 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 97,2 imágenes/s (GPU) | 569 MB |
| `fp16` | 59 MB | GPU, CPU, WebGPU, WASM | vision coco-cls: fidelidad 100,00 % | 104,8 imágenes/s (GPU) | 385 MB |

Notas del autor: la memoria corresponde a lo que ocupa el proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos). Las celdas de velocidad o memoria vacías no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM; el autor reporta memoria de proceso de 569 MB para `fp32` y 385 MB para `fp16` en carga ligera, que es una cota inferior.
- GPU de referencia medida: NVIDIA RTX 4070 Ti (12 GB) con CUDA.
- Cabe en GPU de consumo: sí, con las cifras de memoria de proceso indicadas; no se especifican modelos concretos adicionales.
- CPU de referencia medida: Intel i7-8700K.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM, versión 1.30 o superior para WebGPU).
- Throughput medido en RTX 4070 Ti: 97,2 imágenes/s con `fp32` y 104,8 imágenes/s con `fp16`.
- Latencia: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El repositorio no incluye comparativas frente a otras exportaciones ONNX ni frente a otros clasificadores de imágenes.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de `yolo26x-cls.pt`: impone obligaciones de copyleft sobre el software que la distribuya o exponga por red; debe revisarse antes de uso comercial propietario.
- En navegador, el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo y puede producir salidas incorrectas con algunos grafos `fp16`; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Las métricas de memoria corresponden a carga ligera; batch mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan sesgos, tasas de alucinación, limitaciones de idioma ni comportamiento fuera de la tarea de clasificación de imágenes.
- No se especifican los datos de entrenamiento del modelo base, por lo que no es posible evaluar cobertura de dominios ni posibles sesgos del dataset.
- El repositorio contiene artefactos de exportación, no una descripción técnica del modelo base; para detalles de arquitectura y parámetros debe consultarse el proyecto Ultralytics.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26x-cls-ONNX
- Modelo original Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-cls.pt
