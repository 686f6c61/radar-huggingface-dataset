# Younicorn/yolo26x-cls-ONNX

## Resumen

yolo26x-cls-ONNX es un repositorio de grafos ONNX exportados a partir del modelo de clasificación de imágenes `yolo26x-cls` de Ultralytics, que el autor del repositorio distribuye en dos precisiones (fp32 y fp16) junto con sus pesos externos (`*.onnx_data`). Lo mantiene el usuario de Hugging Face Younicorn y su propósito es ofrecer los grafos listos para consumir desde cualquier runtime ONNX (Python, C++, C#, transformers.js), sin necesidad de convertirlos uno mismo.

La relevancia de esta ficha radica en que unifica todas las precisiones útiles en un solo repositorio (0,2 GB) y documenta métricas verificadas sobre el propio modelo: fidelidad respecto al grafo float32, huella de memoria y velocidad de inferencia en una RTX 4070 Ti. Al ser grafos ONNX, la arquitectura subyacente es la del modelo YOLO de clasificación de Ultralytics; el repositorio no publica el número de parámetros ni la longitud de contexto, y la tarea declarada en el pipeline es `image-classification`.

El repositorio se actualizó el 31 de diciembre de 2026 y acumula 86 descargas. La licencia es AGPL-3.0, heredada del peso original publicado por Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | red neuronal convolucional de clasificación YOLO (yolo26x-cls, Ultralytics); el repositorio solo contiene los grafos ONNX exportados |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantización | fp32 y fp16 (variantes que perdieron calidad o no aportaron mejora fueron eliminadas) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx`) con pesos externos `*.onnx_data` |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo más allá de indicar que los grafos provienen de `yolo26x-cls.pt`, publicado en las releases de assets de Ultralytics. Se trata, por tanto, de una red de clasificación de imágenes de la familia YOLO, exportada a ONNX en dos precisiones: `fp32` (pesos y cómputo en float32, 119 MB) y `fp16` (pesos y cómputo en float16, 59 MB). No hay información en la model card sobre datasets de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) o innovaciones específicas en el entrenamiento.

La innovación técnica documentada del repositorio es la de empaquetado y validación: cada componente se distribuye con su par de precisión y se midió la fidelidad respecto al grafo float32 con similitud coseno sobre entradas reales. Para `fp16`, la fidelidad reportada es 1,000 (100,00 % frente al grafo de referencia) y la métrica de calidad `vision coco-cls` figura como «fidelity 100.00 %». Las variantes que perdieron calidad o no aportaron ganancia se descartaron en lugar de listarse.

## Capacidades

- Clasificación de imágenes (tarea declarada del pipeline: `image-classification`).
- Inferencia ejecutable desde cualquier programa basado en ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador mediante WebGPU y WASM con `onnxruntime-web` 1.30 o superior.
- Aceleración por CUDA en GPU mediante ONNX Runtime.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, coherente con un clasificador de imágenes.
- No dispone de modo de pensamiento (*thinking*) ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en servidor con Python y ONNX Runtime: cargar `onnx/{component}_{precision}.onnx` y ejecutar inferencia sobre lotes; adecuado por su tamaño reducido y la fidelidad reportada de fp16 respecto a fp32.
- Servicio de clasificación en navegador con WebGPU: importar `onnxruntime-web/webgpu` (versión 1.30 o superior) y crear la sesión con `executionProviders: ["webgpu"]`, para clasificar imágenes en cliente sin enviar datos al servidor.
- Integración en aplicaciones de escritorio en C# o C++: la distribución como ONNX permite enlazar directamente con ONNX Runtime sin infraestructura Python.
- Alternativa WASM en entornos sin GPU: emplear el grafo `fp32` o `fp16` con el proveedor WASM, disponible tanto desde `onnxruntime-web` estándar como desde la variante WebGPU.
- Validación comparativa entre precisiones: el repositorio publica el grafo float32 de referencia, lo que permite medir fidelidad con similitud coseno frente a fp16 sobre entradas reales antes de elegir una variante en producción.
- Despliegue con hogar reducido en memoria: elegir `fp16` (59 MB en disco, 385 MB de proceso en carga ligera medidos por el autor) para nodos donde `fp32` (119 MB, 569 MB de proceso) no encaje en el presupuesto.
- Inferencia de bajo coste energético en CPU: el autor midió el rendimiento con ONNX Runtime 1.29 sobre un Intel i7-8700K para las precisiones destinadas a CPU, con la salvedad de que los valores de velocidad solo se reportan para GPU en la tabla disponible.

## Benchmarks y rendimiento

Datos proporcionados por el autor del repositorio, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, con ONNX Runtime 1.29:

| Precisión | Tamaño | Compatibilidad | Calidad | Fidelidad a float32 | Velocidad (GPU) | Memoria de proceso |
|---|---|---|---|---|---|---|
| fp32 | 119 MB | GPU, CPU, WebGPU, WASM | referencia (fidelidad a float32) | referencia | 97,2 imágenes/s | 569 MB |
| fp16 | 59 MB | GPU, CPU, WebGPU, WASM | vision coco-cls: fidelidad 100,00 % | 1,000 | 104,8 imágenes/s | 385 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que los valores de memoria son los que ocupa el proceso en carga ligera (569 MB en fp32 y 385 MB en fp16).
- GPU recomendada: NVIDIA RTX 4070 Ti (12 GB) con CUDA, plataforma con la que se midió el rendimiento.
- Cabe en GPU de consumo: sí; el tamaño en disco (59 MB en fp16, 119 MB en fp32) y la huella de proceso (menos de 600 MB) lo permiten en GPUs de consumo amplias.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y CUA; `onnxruntime-web` con WebGPU y WASM (WebGPU requiere versión 1.30 o superior); no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 97,2 imágenes/s en GPU con fp32 y 104,8 imágenes/s en GPU con fp16; el autor advierte que un lote mayor o el pool de memoria por defecto de ONNX Runtime consumirán más memoria.

## Comparativa con modelos similares

| Modelo | Origen | Precisión / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| yolo26x-cls-ONNX (este) | Younicorn (Hugging Face) | fp32 y fp16 en ONNX | AGPL-3.0 | Hugging Face, 86 descargas |
| yolo26x-cls.pt | Ultralytics assets | peso PyTorch original, sirve de base para la exportación | AGPL-3.0 | GitHub releases de Ultralytics |
| Otras exportaciones ONNX de modelos de clasificación | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de parámetros, contexto o rendimiento frente a otros modelos de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en servicios en red exige analizar con cuidado la distribución del código derivado.
- No se han publicado datos de sesgo, composición del entrenamiento ni evaluación fuera de `coco-cls`, por lo que la precisión general fuera de ese dominio queda sin verificar.
- Es un clasificador de imágenes: no admite prompts, texto, contexto ni instrucciones de razonamiento.
- Riesgo de alucinación no aplicable al no generar texto, pero sí de clasificaciones erróneas en clases no cubiertas por el entrenamiento; no hay métricas de errores ni matriz de confusión publicadas.
- Requisito de versión en navegador: usar `onnxruntime-web/webgpu` 1.30 o superior; la importación estándar de `onnxruntime-web` incluye un proveedor WebGPU antiguo en el que algunos grafos `fp16` producen salidas incorrectas. WASM funciona desde ambas importaciones.
- Los valores de memoria y velocidad dependen del lote y de la configuración del pool de memoria de ONNX Runtime; con cargas mayores aumentan.
- Las precisiones que perdieron calidad o no aportaron mejora se eliminaron: no existen variantes intermedias documentadas.
- Los lenguajes, parámetros totales y arquitectura interna del modelo base no están documentados en la model card y debe consultarse la fuente de Ultralytics.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26x-cls-ONNX
- Peso original (referencia de la exportación): https://github.com/ultralytics/assets/releases/latest/download/yolo26x-cls.pt
- Nota de licencia: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-cls.pt (misma fuente, AGPL-3.0)
