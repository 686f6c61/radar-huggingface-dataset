# Younicorn/moonshine-base-ja-ONNX

## Resumen

Moonshine-base-ja-ONNX es una redistribución en formato ONNX del modelo de reconocimiento automático de voz (ASR) UsefulSensors/moonshine-base-ja, una variante en japonés de la familia Moonshine desarrollada originalmente por Useful Sensors. El repositorio, publicado por el usuario Younicorn, no entrena ningún modelo nuevo: su aportación es empaquetar los grafos ONNX del modelo base en once precisiones distintas (fp16, int16, q4, q8 y variantes propietarias "Youni Dynamic") dentro de un único repositorio de 2,2 GB, de modo que cualquier runtime compatible con ONNX Runtime pueda cargarlos directamente.

La relevancia de esta ficha es práctica: el modelo base Moonshine está diseñado para transcripción de voz eficiente en dispositivos con recursos limitados, y esta versión ONNX amplía esa portabilidad a entornos Python, C++, C#, WebGPU o wasm sin depender de PyTorch. Cada precisión incluye una métrica de fidelidad respecto al grafo float32 de referencia (similitud coseno de las salidas), lo que permite elegir el compromiso entre tamaño, calidad y hardware de destino.

No se dispone de información sobre el número de parámetros, la longitud de contexto de audio ni los datos de entrenamiento del modelo base en la documentación proporcionada; esta ficha se limita a lo que el repositorio y la model card declaran explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia Moonshine; grafos ONNX por componente) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | japonés (por el modelo base moonshine-base-ja; no confirmado explícitamente en la model card) |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-base-ja) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), organizados como `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El repositorio no entrena ni afina ningún modelo: es una conversión de los pesos de UsefulSensors/moonshine-base-ja a grafos ONNX, con pesos externos almacenados junto a cada grafo. Los grafos se organizan por componente y precisión (`onnx/{component}_{precision}.onnx`), lo que sugiere una separación en módulos (probablemente codificador y decodificador, habitual en ASR encoder-decoder), aunque la model card no detalla la topología interna.

La aportación técnica principal son las precisiones "Youni Dynamic", una cuantización de precisión mixta por grafo con medias de 4,5 a 9,0 bits, pensada para mantener la compatibilidad con WebGPU cuando ningún MatMul queda a 8 bits. La model card indica que las variantes que perdían calidad fueron eliminadas y que los grafos float32 de referencia no se publican. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, ya que todo ello corresponde al modelo base y no se documenta aquí.

## Capacidades

- Reconocimiento automático de voz (ASR) en japonés, heredado del modelo base moonshine-base-ja.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y wasm.
- Selección de precisión según hardware: fp16 para GPU y WebGPU, int16 para NPU, q4 y q8 para CPU, y las variantes yd-* para GPU, CPU y wasm.
- Control explícito de la fidelidad respecto a float32 mediante la similitud coseno publicada por precisión (de 0,856 en q4 a 0,999 en fp16, int16, q8f16, yd-q8mf16 y yd-q8xf16).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Transcripción de voz en japonés en aplicaciones de escritorio: cargando el grafo fp16 en ONNX Runtime con CUDA o WebGPU se obtiene una fidelidad de 0,999 respecto a float32, adecuada para dictado y notas de voz.
- Subtitulado en tiempo real en el navegador: las variantes yd-* con soporte wasm y WebGPU permiten ejecutar la transcripción en el cliente sin servidor, reduciendo latencia y coste de infraestructura.
- Procesamiento por lotes en servidores sin GPU: la precisión q8 (171 MB, fidelidad 0,895) o q4 (258 MB, 0,856) permite transcribir archivos de audio en CPU con un consumo de memoria reducido.
- Integración en aplicaciones .NET o C++: al ser ONNX puro, el modelo se carga desde C# o C++ con ONNX Runtime sin dependencias de PyTorch, lo que facilita su inclusión en software de escritorio corporativo.
- Despliegue en dispositivos con NPU: la precisión int16 (115 MB, fidelidad 0,999) está pensada para aceleradores neuronales, útil en equipos embebidos o portátiles con NPU dedicada.
- Prototipado rápido de pipelines ASR: al reunir todas las precisiones en un solo repositorio, un equipo puede comparar calidad y tamaño cambiando únicamente la ruta del grafo, sin reconvertir el modelo.
- Investigación en cuantización: las métricas de fidelidad por precisión permiten estudiar el impacto de la cuantización mixta (Youni Dynamic) frente a cuantizaciones estándar en una tarea ASR real.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks ASR (WER, MASE u otras métricas de la tarea) en la información disponible; solo incluye métricas de fidelidad respecto al grafo float32, medidas con similitud coseno sobre entradas reales.

| Precisión | Tamaño | Fidelidad a float32 | Hardware declarado |
|---|---|---|---|
| fp16 | 284 MB | 0,999 | GPU, WebGPU |
| int16 | 115 MB | 0,999 | NPU |
| q4 | 258 MB | 0,856 | CPU |
| q4f16 | 160 MB | 0,876 | GPU, WebGPU |
| q8 | 171 MB | 0,895 | CPU |
| q8f16 | 222 MB | 0,999 | GPU, wasm |
| yd-q4mf16 | 179 MB | 0,971 | GPU, CPU, wasm |
| yd-q4sf16 | 172 MB | 0,897 | GPU, CPU, wasm |
| yd-q4xf16 | 186 MB | 0,984 | GPU, CPU, wasm |
| yd-q8mf16 | 236 MB | 0,999 | GPU, CPU, wasm |
| yd-q8xf16 | 246 MB | 0,999 | GPU, CPU, wasm |

Las columnas de velocidad y VRAM aparecen vacías en la tabla original: la model card indica que solo se midieron en las condiciones propias de cada precisión y que no hay cifras para mxfp4, fp8 ni int16. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra medida; el mayor grafo publicado ocupa 284 MB (fp16), por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de memoria libre, aunque el consumo real de ONNX Runtime no se documenta.
- GPU recomendadas: la model card cita como referencia una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA para las mediciones; también se soportan WebGPU y wasm.
- Cabe en GPU de consumo: sí, cualquier GPU consumer moderna puede alojar cualquiera de las precisiones publicadas por tamaño de pesos.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y wasm; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; la model card deja vacías las columnas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-base-ja-ONNX | no disponible | no disponible | ONNX (11 precisiones) | other (base-model-licence) | Hugging Face |
| UsefulSensors/moonshine-base-ja (modelo base) | no disponible | no disponible | pesos originales (no especificado) | base-model-licence | Hugging Face |
| Otras variantes Moonshine de la familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación se limita a la relación con el modelo base del que deriva.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: cualquier limitación del modelo base (sesgos, errores de transcripción, cobertura lingüística) se hereda sin cambios.
- La licencia es "other" con nombre "base-model-licence" y enlace al modelo base; no se detallan aquí las condiciones de uso comercial, por lo que debe consultarse el repositorio de UsefulSensors/moonshine-base-ja antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay evidencia de uso comunitario ni de validación externa.
- Las precisiones q4 y q4f16 presentan fidelidades de 0,856 y 0,876, las más bajas de la tabla, lo que puede degradar la calidad de transcripción; conviene validarlas con datos propios antes de adoptarlas.
- No se publican métricas de la tarea (WER u otras) para ninguna precisión, solo fidelidad coseno, que no equivale directamente a calidad de transcripción.
- No hay información sobre el rendimiento en velocidad ni sobre el consumo real de VRAM en producción.
- El soporte de WebGPU en las variantes yd-* queda condicionado a que ningún MatMul esté a 8 bits, según la propia model card.
- El idioma declarado por el modelo base es el japonés; no se confirma soporte multilingüe.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Younicorn/moonshine-base-ja-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ja
