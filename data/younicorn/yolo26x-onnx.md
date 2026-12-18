# Younicorn/yolo26x-ONNX

## Resumen

yolo26x-ONNX es una exportación a formato ONNX del modelo de detección de objetos yolo26x, publicado por el usuario Younicorn. El repositorio agrupa los grafos ONNX en dos precisiones (fp32 y fp16), junto con los pesos externos asociados, para que cualquier programa compatible con ONNX Runtime pueda cargarlos directamente en Python, C++, C#, JavaScript o en el navegador mediante WebGPU y WASM.

El modelo resuelve la tarea de detección de objetos sobre imágenes, con un rendimiento medido de F1 del 76,62 % en COCO val para la variante fp32 y del 76,71 % para fp16, esta última con una concordancia del 99,91 % respecto al grafo de referencia. Su relevancia radica en la portabilidad: al ser un grafo ONNX con pesos externos, se puede desplegar tanto en GPU con CUDA como en CPU o en navegador sin conversiones adicionales.

El tamaño total del repositorio es de 0,4 GB y la licencia es AGPL-3.0, heredada del modelo original de Ultralytics. No se dispone de información sobre el número de parámetros, la arquitectura interna ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX derivado de yolo26x.pt de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (solo estas dos precisiones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se trata de una exportación a ONNX del checkpoint `yolo26x.pt` publicado en los assets de Ultralytics, por lo que la arquitectura subyacente corresponde a la familia YOLO de detección de objetos en una sola etapa. El repositorio incluye el grafo de referencia en float32 y una variante en float16, ambas con pesos externos almacenados junto al grafo.

No se han publicado datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia exportación a ONNX y la verificación de fidelidad mediante similitud coseno respecto al grafo float32.

## Capacidades

- Detección de objetos sobre imágenes, con evaluación en COCO val (F1 de 76,62 % en fp32 y 76,71 % en fp16).
- Ejecución en GPU con CUDA, en CPU y en navegador mediante WebGPU y WASM.
- Compatibilidad con ONNX Runtime en Python, C++, C# y transformers.js.
- Soporte de WebGPU en navegador con onnxruntime-web 1.30 o superior; la importación `onnxruntime-web/webgpu` es necesaria para evitar salidas incorrectas en algunos grafos fp16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No se documentan capacidades multilingües ni de audio.

## Casos de uso

- Detección de objetos en aplicaciones de escritorio: el grafo ONNX se carga directamente con ONNX Runtime en Python o C++ para procesar imágenes en local, con 35 imágenes por segundo en GPU según las mediciones del autor.
- Procesamiento en navegador sin backend: mediante onnxruntime-web con WebGPU o WASM, el modelo puede ejecutar detección en el cliente, lo que resulta adecuado para aplicaciones web que no pueden enviar imágenes a un servidor.
- Sistemas de videovigilancia o análisis de vídeo: la variante fp16 reduce el tamaño a 112 MB y el consumo de memoria a 529 MB, lo que facilita el despliegue en equipos con GPU de gama media como la RTX 4070 Ti empleada en las mediciones.
- Integración en pipelines de C# o .NET: al ser un grafo ONNX estándar, se puede cargar desde aplicaciones empresariales sin dependencias de frameworks de deep learning específicos.
- Prototipado rápido en CPU: la variante fp32 se ejecuta también en CPU, lo que permite validar el modelo en entornos sin GPU antes de pasar a producción.
- Despliegue en dispositivos con memoria limitada: la variante fp16 con 529 MB de memoria en carga ligera es adecuada para entornos donde el presupuesto de memoria es ajustado.

## Benchmarks y rendimiento

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 223 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 76,62 % | 35,0 images/s (GPU) | 839 MB |
| fp16 | 112 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 76,71 % · agreement 99,91 % | 35,3 images/s (GPU) | 529 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales. La memoria corresponde al proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Requisitos de hardware

- VRAM estimada: 839 MB en fp32 y 529 MB en fp16 en carga ligera según las mediciones del autor.
- GPU recomendadas: RTX 4070 Ti (12 GB) fue la empleada en las mediciones; por el tamaño reducido, el modelo cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: sí, con 529 MB en fp16 y 839 MB en fp32 en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web con WebGPU o WASM en navegador.
- Latencia y throughput: 35,0 imágenes por segundo en fp32 y 35,3 imágenes por segundo en fp16 sobre RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo original `yolo26x.pt` de Ultralytics es la referencia directa, pero no se incluyen datos de otros modelos de detección para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft y puede imponer obligaciones de liberación de código fuente en caso de uso en red o distribución, lo que debe evaluarse antes de un despliegue comercial.
- No se dispone de información sobre sesgos del modelo ni sobre el dataset de entrenamiento.
- El riesgo de alucinación en detección de objetos se traduce en falsos positivos y falsos negativos; no se documentan tasas específicas más allá del F1 en COCO val.
- En navegador con WebGPU, la importación `onnxruntime-web` estándar mantiene el proveedor WebGPU antiguo y algunos grafos fp16 producen salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` con versión 1.30 o superior.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- La información sobre arquitectura, parámetros y entrenamiento no está disponible, lo que dificulta evaluar su comportamiento fuera de COCO val.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26x.pt
