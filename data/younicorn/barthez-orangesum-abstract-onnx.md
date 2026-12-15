# Younicorn/barthez-orangesum-abstract-ONNX

## Resumen

`Younicorn/barthez-orangesum-abstract-ONNX` es una exportación a ONNX del modelo `moussaKam/barthez-orangesum-abstract`, un modelo de resumen abstractivo en francés basado en la arquitectura BART (denominada BarThez en su versión francesa). El autor, Younicorn, distribuye en un único repositorio los grafos ONNX en varias precisiones (fp16, int16, int8, q8 y una variante dinámica propia `yd-q8mf16`) junto con sus pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargarlos directamente.

El modelo resuelve la tarea de generar resúmenes abstractivos de textos en francés, evaluado sobre el corpus OrangeSum con métricas ROUGE-L. Su relevancia práctica radica en la disponibilidad de versiones cuantizadas de muy bajo peso (desde 218 MB en `q8`) que permiten ejecutar el modelo en CPU, GPU de gama media o incluso en navegador, con una fidelidad medida frente al grafo float32 de referencia.

El repositorio ocupa 4,7 GB e incluye todas las precisiones publicadas. La licencia es Apache 2.0, heredada del modelo base. No se dispone de información sobre el pipeline declarado ni sobre los idiomas formalmente listados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (BarThez), transformer encoder-decoder |
| Parametros totales | no disponible (no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinámico), yd-q8mf16 (Youni Dynamic, 8,4 bits de media con cómputo fp16) |
| Idiomas soportados | no disponibles en la ficha; el modelo base está orientado al francés |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, `moussaKam/barthez-orangesum-abstract`, es un modelo BART adaptado al francés (BarThez) y ajustado para resumen abstractivo sobre el corpus OrangeSum. La exportación de Younicorn no modifica la arquitectura: genera grafos ONNX por componente (`onnx/{component}_{precision}.onnx`) con pesos externos adyacentes, y publica además un decodificador fusionado o su par dividido.

Las precisiones publicadas se construyen a partir de un grafo float32 de referencia que no se publica. La fidelidad de cada variante se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales: `int16` alcanza 1,000, `int8` obtiene 0,836, y las variantes `fp16`, `q8` y `yd-q8mf16` se evalúan directamente por ROUGE-L en OrangeSum. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de resúmenes abstractivos en francés (tarea principal, evaluada en OrangeSum).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, NPU, TensorRT y WebNN según la precisión.
- Carga directa de grafos ONNX con pesos externos, sin necesidad de conversión adicional.
- Variantes optimizadas para distintos entornos: `fp16` para GPU/CPU/WebGPU/WASM, `int16` para NPU/CPU/WebNN/WASM, `int8` para NPU/TensorRT/CPU/WebNN/WASM, `q8` para CPU/WASM y `yd-q8mf16` para GPU/CPU/WASM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Resumen de artículos de prensa en francés: el modelo está ajustado sobre OrangeSum, un corpus de resúmenes de noticias, por lo que es adecuado para generar resúmenes abstractivos de titulares y cuerpos de noticia en ese dominio.
- Procesamiento en navegador: la variante `q8` (218 MB) y las variantes WASM/WebGPU permiten ejecutar el resumen en el cliente sin servidor, útil para aplicaciones web que procesan texto sensible localmente.
- Despliegue en CPU sin GPU: `q8` rinde 21,3 runs/s en un Intel i7-8700K con 248 MB de memoria, lo que permite integrar el resumen en servicios backend de bajo coste.
- Inferencia en GPU de gama media: `fp16` alcanza 38,2 runs/s en una RTX 4070 Ti (12 GB) con 783 MB de memoria, adecuado para pipelines de resumen de alto volumen.
- Edge computing y dispositivos con NPU: las variantes `int16` e `int8` están orientadas a NPU, WebNN y TensorRT, lo que facilita el despliegue en hardware especializado.
- Integración en aplicaciones .NET o C++: al distribuirse como grafos ONNX, puede cargarse desde ONNX Runtime en C# o C++ sin dependencias de Python, útil en entornos empresariales.
- Resumen por lotes en pipelines de datos: la velocidad medida (decenas de runs/s) permite procesar colecciones de documentos en tareas de preprocesado o indexación.

## Benchmarks y rendimiento

Datos de rendimiento y calidad publicados por el autor (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 433 MB | ROUGE-L 22,83 % en OrangeSum | 38,2 runs/s (GPU) | 783 MB |
| int16 | 699 MB | fidelidad a float32: 1,000 | no medido | no medido |
| int8 | 699 MB | fidelidad a float32: 0,836 | 15,6 runs/s | 745 MB |
| q8 | 218 MB | ROUGE-L 24,59 % en OrangeSum | 21,3 runs/s | 248 MB |
| yd-q8mf16 | 261 MB | ROUGE-L 23,06 % en OrangeSum | 35,5 runs/s (GPU) | 703 MB |

Notas del autor: la fidelidad es la similitud coseno frente al grafo float32 sobre entradas reales (1 = idéntico); la memoria es la del proceso con carga ligera; un run es una llamada de todos los componentes sobre entradas grabadas. No se publican benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada según la precisión: `q8` 248 MB, `fp16` 783 MB, `yd-q8mf16` 703 MB, `int8` 745 MB, `int16` 699 MB (memoria de proceso con carga ligera).
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos ~1 GB libre debería bastar para las variantes GPU.
- Cabe en GPU de consumo: sí, todas las variantes caben holgadamente en GPUs de consumo; `q8` funciona incluso solo en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, NPU, TensorRT.
- Latencia y throughput: `fp16` 38,2 runs/s en GPU; `yd-q8mf16` 35,5 runs/s en GPU; `q8` 21,3 runs/s en CPU (i7-8700K); `int8` 15,6 runs/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barthez-orangesum-abstract-ONNX (este) | no disponible | no disponible | ROUGE-L 22,83–24,59 % en OrangeSum según precisión | apache-2.0 | ONNX en HF |
| moussaKam/barthez-orangesum-abstract (base) | no disponible | no disponible | referencia float32 | apache-2.0 | PyTorch en HF |
| Otros modelos de resumen en francés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está orientado al francés; no se documentan capacidades multilingües.
- La fidelidad de `int8` frente a float32 es de 0,836, lo que implica degradación medible en la calidad de salida.
- La variante `q8` obtiene mejor ROUGE-L (24,59 %) que `fp16` (22,83 %) en la medición del autor, lo que sugiere variabilidad en la evaluación; conviene validar en el caso de uso concreto.
- No se publica el grafo float32 de referencia, por lo que no es posible reproducir la comparación de fidelidad.
- Riesgo de alucinación inherente a modelos generativos de resumen abstractivo: pueden introducir información no presente en el texto fuente.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar su comportamiento en dominios distintos de OrangeSum.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos del modelo original.
- El repositorio ocupa 4,7 GB por incluir todas las precisiones; en producción conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-ONNX
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
