# Younicorn/yolo-nas-m-ONNX

## Resumen
yolo-nas-m-ONNX es un repositorio de grafos ONNX derivados del punto de control YOLO-NAS-M publicado por Ultralytics en sus assets de GitHub. Lo mantiene el usuario Younicorn y su propósito es ofrecer el mismo detector de objetos en un formato portable que cualquier runtime de ONNX (Python, C++, C#, transformers.js) pueda cargar directamente, sin depender de la librería original de entrenamiento.

El repositorio contiene dos precisiones verificadas, `fp32` (136 MB) y `fp16` (68 MB), con los pesos externos almacenados junto a cada grafo (`*.onnx_data`). Según la model card, el grafo `fp32` obtiene un F1 de 69,57 % en la validación de COCO y el `fp16` alcanza 69,62 %, con una similitud coseno de 1,000 respecto a `fp32` y un 99,89 % de acuerdo en detecciones. El repositorio ocupa 0,3 GB y acumula 91 descargas.

Es relevante para proyectos que necesitan inferencia de detección en entornos heterogéneos: servidores con CUDA, CPU o navegador con WebGPU/WASM, usando ONNX Runtime 1.29 y, en el caso del navegador, onnxruntime-web 1.30 o posterior. La licencia AGPL-3.0 heredada del modelo original condiciona su uso en productos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO-NAS-M (detector de objetos de una etapa; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para detección de objetos) |
| Tipos de cuantización | fp32 y fp16 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo es un detector de objetos de una etapa de la familia YOLO-NAS en su variante media (`yolo_nas_m`). Los grafos publicados son exportaciones ONNX del punto de control `yolo_nas_m.pt` distribuido por Ultralytics; la información disponible no detalla la arquitectura interna (bloques, necks, cabezas), el número de parámetros ni el esquema de entrenamiento del modelo original.

La model card indica que se descartaron variantes de precisión que perdían calidad o no aportaban nada, y que el grafo `fp32` actúa como referencia para construir el `fp16`. Las mediciones se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K. Para el navegador se especifica que WebGPU y WASM requieren onnxruntime-web 1.30 o posterior, y que la importación `onnxruntime-web/webgpu` es la que usa el proveedor WebGPU actual, ya que la importación estándar `onnxruntime-web` mantiene el proveedor antiguo y puede producir salidas incorrectas con algunos grafos `fp16`.

## Capacidades
- Detección de objetos en imágenes (pipeline `object-detection`) sobre clases del conjunto COCO, evaluado en `coco-val`.
- Inferencia en GPU con CUDA, en CPU y en navegador mediante WebGPU y WASM.
- Dos precisiones publicadas: `fp32` (referencia de calidad) y `fp16` (mitad de tamaño, misma fidelidad medida).
- Carga directa desde cualquier programa con ONNX Runtime: Python, C++, C#, transformers.js y onnxruntime-web.
- No se documentan capacidades de clasificación, segmentación, seguimiento, tool calling, agentes ni procesamiento de lenguaje.

## Casos de uso
- Detección de objetos en servicios backend con Python y ONNX Runtime: cargar el grafo `fp16` (68 MB) y ejecutar inferencia en un servicio HTTP para etiquetar imágenes subidas por usuarios, sin instalar el framework de entrenamiento.
- Inferencia en el navegador: usar onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]` para procesar imágenes localmente en el cliente, aprovechando la precisión `fp16` para reducir la descarga.
- Despliegue en dispositivos sin GPU: el grafo `fp32` o `fp16` puede ejecutarse en CPU a través del proveedor CPU de ONNX Runtime, útil en entornos edge o contenedores sin acceso a CUDA.
- Integración en aplicaciones de escritorio en C# o C++: añadir ONNX Runtime como dependencia y usar los grafos como módulo de detección embebido en herramientas de análisis de imagen.
- Procesamiento por lotes con GPU: usar el grafo `fp32` con CUDA y ajustar el tamaño de lote, teniendo en cuenta que un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo por encima de los 541 MB medidos.
- Validación de pipelines de visión: comparar las salidas de `fp16` y `fp32` sobre las mismas imágenes para comprobar la fidelidad (99,89 % de acuerdo en detecciones en `coco-val-agreement`) antes de sustituir la referencia.

## Benchmarks y rendimiento

| Precisión | Tamaño | Calidad (`coco-val`) | Fidelidad a `fp32` | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 136 MB | F1 69,57 % | referencia | 36,4 imágenes/s (GPU) | 541 MB |
| `fp16` | 68 MB | F1 69,62 % · acuerdo en `coco-val-agreement` 99,89 % | 1,000 (similitud coseno) | 30,3 imágenes/s (GPU) | 367 MB |

Las mediciones se tomaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consume más.

## Requisitos de hardware
- VRAM estimada: el consumo medido del proceso es de 541 MB con `fp32` y 367 MB con `fp16` en carga ligera; el lote y el pool de memoria de ONNX Runtime pueden aumentarlo.
- GPU recomendadas: la model card solo documenta mediciones en NVIDIA RTX 4070 Ti (12 GB); no se ofrecen datos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, con 367-541 MB de memoria de proceso, cualquier GPU con al menos 1 GB de VRAM libre debería poder ejecutarlo; la tarjeta de referencia es una RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, con proveedores CUDA, CPU, WebGPU y WASM), transformers.js y onnxruntime-web 1.30 o posterior para navegador.
- Latencia y throughput: 36,4 imágenes/s con `fp32` en GPU y 30,3 imágenes/s con `fp16` en GPU; no se publican datos de velocidad en CPU.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la información disponible. El propio repositorio solo compara sus precisiones internas (`fp32` frente a `fp16`) y no incluye referencias a otros detectores.

## Limitaciones y advertencias
- Licencia AGPL-3.0 heredada de `yolo_nas_m.pt`: el uso en productos o servicios propietarios puede obligar a liberar el código fuente o a obtener una licencia comercial de Ultralytics; conviene revisarlo antes de producción.
- 30,3 imágenes/s con `fp16` frente a 36,4 con `fp32`: la precisión `fp16` es más lenta que la `fp32` en la GPU medida, pese a ocupar la mitad de memoria y tamaño de disco.
- En navegador, la importación `onnxruntime-web` estándar mantiene el proveedor WebGPU antiguo y puede producir salidas incorrectas con algunos grafos `fp16`; es necesario importar `onnxruntime-web/webgpu` y usar onnxruntime-web 1.30 o posterior.
- La evaluación se limita a detección sobre `coco-val` (F1 69,57-69,62 %); no se aportan métricas por clase ni otros umbrales de confianza, por lo que el comportamiento en aplicaciones concretas puede diferir.
- No se detalla la composición del conjunto de entrenamiento ni los sesgos del detector original; los riesgos de falsos positivos o negativos dependen de la aplicación.
- Los pesos están separados de los grafos (`*.onnx_data`): al desplegar es necesario copiar ambos ficheros, no solo el `.onnx`.
- No se documentan sesgos conocidos ni datos de idiomas; el modelo es de visión y no procesa texto.

## Enlaces
- [Hugging Face: Younicorn/yolo-nas-m-ONNX](https://huggingface.co/Younicorn/yolo-nas-m-ONNX)
- [Punto de control original yolo_nas_m.pt (Ultralytics assets)](https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_m.pt)
