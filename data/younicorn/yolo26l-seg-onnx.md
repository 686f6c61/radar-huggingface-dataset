# Younicorn/yolo26l-seg-ONNX

## Resumen

Younicorn/yolo26l-seg-ONNX es una conversión a ONNX del modelo YOLO26L-Seg de segmentación de instancias de Ultralytics. El repositorio publica los grafos en dos precisiones (fp32 y fp16) con pesos externos (`*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente, tanto en servidor con CUDA como en navegador mediante WebGPU o WASM. El problema que resuelve es la portabilidad: segmentación de imágenes sin depender del stack Python de Ultralytics en producción.

El modelo pertenece a la familia YOLO (variante "l" de segmentación) de Ultralytics, convertida por un tercero (Younicorn). Se distribuye bajo AGPL-3.0, la licencia del peso original, y el repo ocupa 0,2 GB. Es relevante para equipos que despliegan segmentación en aplicaciones web o en runtime ONNX y necesitan elegir precisión frente a calidad con datos medidos: fp16 ocupa la mitad (57 MB frente a 113 MB) y mantiene una fidelidad de 99,84 % respecto a fp32.

No se proporcionan datos de parámetros, contexto, idiomas ni benchmarks oficiales más allá de las mediciones de precisión del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26L-Seg (detector-segmentador de instancias, familia Ultralytics YOLO); grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (kernel de ONNX Runtime); no se publican variantes int8 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx`, con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

YOLO26L-Seg es una red de segmentación de instancias de la familia YOLO de Ultralytics, que predice máscaras y cajas a partir de una imagen. El repositorio no publica detalles de la arquitectura interna, número de parámetros, datos de entrenamiento (tokens/epochs/composición del dataset) ni si hubo técnicas de alineación o RLHF; esos datos corresponden al modelo original en Ultralytics, no se documentan aquí. La tarea de conversión se limita a exportar el grafo `yolo26l-seg.pt` a ONNX en dos precisiones.

La innovación relevante del repo es la ingeniería de despliegue: se ofrece el grafo fp32 como referencia y el fp16 con fidelidad medida de 1,000 (coseno) y 99,84 % en coco-seg frente a fp32, con un tamaño de 57 MB. El autor indica que eliminó variantes que perdían calidad o no aportaban nada. Para navegador, WebGPU requiere `onnxruntime-web/webgpu` 1.30 o superior: el import antiguo `onnxruntime-web` aún contiene el proveedor WebGPU previo y, según el autor, algunos grafos fp16 dan salidas incorrectas.

## Capacidades

- Segmentación de instancias en imágenes (cajas y máscaras por objeto) mediante ONNX Runtime.
- Ejecución multiplataforma con cualquier API de ONNX Runtime: Python, C++, C#, transformers.js.
- Inferencia en GPU con proveedor CUDA (26,2–26,5 imágenes/s en RTX 4070 Ti) y en CPU.
- Ejecución en navegador con WebGPU o WASM (onnxruntime-web ≥ 1.30).
- Sin soporte documentado de texto, tool calling, agentes, razonamiento multilingüe, vision-language ni audio.

## Casos de uso

- Segmentación en producción en servidor C++/C#: integrar el `.onnx` con pesos externos en un servicio ONNX Runtime con CUDA para detectar y segmentar objetos por lotes a ~26 imágenes/s en una RTX 4070 Ti, sin dependencias Python.
- Aplicación web sin backend: servir el grafo fp16 (57 MB, 445 MB de memoria) al cliente y ejecutarlo con WebGPU en onnxruntime-web 1.30+, permitiendo segmentación local en el navegador sin enviar imágenes.
- Automatización de control de calidad industrial: segmentar piezas o defectos en imágenes de cámara y obtener máscaras para medir área o forma; la precisión fp16 con 99,84 % de fidelidad es adecuada si se valida en el dominio.
- Análisis de imagen médica o científica no crítica: usar máscaras para conteo y localización de objetos, con la cautela de que es un modelo general de COCO-seg, no entrenado en el dominio.
- Preprocesado en pipelines de visión: segmentar regiones de interés antes de modelos posteriores (OCR, clasificación) en un entorno ya basado en ONNX Runtime.
- Prototipado en C#/.NET o Unity: cargar el grafo con ONNX Runtime sin stack Python, útil para herramientas de escritorio que necesitan segmentación rápida y de bajo footprint (445–623 MB de memoria).
- Despliegue edge con WASM: ejecutar en dispositivos sin GPU mediante el proveedor WASM de onnxruntime-web o ONNX Runtime nativo con el grafo fp32 de 113 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica mediciones de eficiencia y fidelidad, no de precisión de tarea (mAP/IoU):

| Precisión | Tamaño | Plataformas | Fidelidad a fp32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp32 | 113 MB | GPU, CPU, WebGPU, WASM | referencia | 26,2 imágenes/s | 623 MB |
| fp16 | 57 MB | GPU, CPU, WebGPU, WASM | coseno 1,000; coco-seg 99,84 % | 26,5 imágenes/s | 445 MB |

Medidas con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K; la velocidad GPU se midió con CUDA y la CPU en las precisiones destinadas a CPU. El autor indica que la memoria es la del proceso en carga ligera y que un lote mayor o el pool de memoria por defecto de ONNX Runtime consume más.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM; se indica memoria del proceso de 445 MB (fp16) y 623 MB (fp32) en carga ligera, que es una cota inferior.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia); cualquier GPU con soporte CUDA para ONNX Runtime; WebGPU para navegador y WASM para CPU.
- Cabe en GPU de consumo: sí; el autor midió en una RTX 4070 Ti de 12 GB y las memorias de 445/623 MB hacen viable incluso GPUs mucho menores, aunque no se dan cifras para otras GPUs.
- Opciones de despliegue: ONNX Runtime (CUDA, CPU, WebGPU, WASM) desde Python, C++, C# o transformers.js; onnxruntime-web 1.30+ para navegador. No se menciona soporte para vLLM, Ollama o TGI (no aplican a un modelo de visión).
- Latencia y throughput: 26,2 imágenes/s (fp32) y 26,5 imágenes/s (fp16) en GPU medida; no se publican cifras de latencia por imagen ni de CPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información proporcionada. Alternativas caben conceptualmente (otros YOLO-Seg en ONNX o modelos de segmentación con salida ONNX), pero no hay datos en esta ficha para comparar parámetros, contexto, rendimiento o licencia de esos modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26l-seg-ONNX | no disponible | no disponible | 26,5 img/s fp16 (RTX 4070 Ti); fidelidad coco-seg 99,84 % | AGPL-3.0 | ONNX, 2 precisiones |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de YOLO26L-Seg de Ultralytics, los sesgos de dominio y de cobertura de clases del modelo original aplican, pero no se documentan aquí.
- Riesgo de alucinación o falsos positivos: no se reportan métricas de precisión de tarea (mAP/IoU) en este repo; el fp16 tiene un 0,16 % de desviación en coco-seg respecto a fp32, que puede amplificarse fuera de dominio.
- Limitaciones de contexto o idioma: es un modelo de visión, sin textual; los tags de idioma no están disponibles.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de copyleft en red para servicios expuestos; es la licencia del peso original de Ultralytics, por lo que un uso comercial sin liberar código puede requerir licencia comercial de Ultralytics (no afirmado aquí, pero a verificar por el usuario).
- Navegador: usar `onnxruntime-web/webgpu` 1.30+ para WebGPU; el import antiguo produce salidas incorrectas con algunos grafos fp16.
- Pesos externos: hay que distribuir los `*.onnx_data` junto al `.onnx` o la carga fallará.
- Memoria: las cifras de 445/623 MB son de carga ligera; el pool por defecto de ONNX Runtime o lotes grandes aumentan el consumo.
- Despliegue: no hay pruebas de compatibilidad con runtimes distintos de ONNX Runtime ni de cuantización int8.
- Adopción y mantenimiento: 95 descargas y 0 likes, creado en diciembre de 2026 y actualizado el 31 de diciembre de 2026; es un repo de terceros sin señales de soporte continuo más allá de esa actualización.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-seg-ONNX
- Modelo original (peso): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-seg.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
