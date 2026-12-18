# Younicorn/ettin-reranker-17m-v1-ONNX

## Resumen

Ettin-reranker-17m-v1-ONNX es la conversión a formato ONNX del modelo cross-encoder/ettin-reranker-17m-v1, un reranker (cross-encoder) de 17 millones de parámetros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn y su propósito es ofrecer los grafos ONNX en múltiples precisiones (fp32, fp16, fp8, int16, int8, q4 y mxfp4) en un único repositorio, de modo que cualquier programa compatible con ONNX Runtime pueda cargarlos directamente en Python, C++, C#, transformers.js o en el navegador mediante WebGPU y WASM.

El modelo resuelve la tarea de text-ranking: dado un par consulta-documento, devuelve una puntuación de relevancia. Es relevante porque empaqueta todas las precisiones en un solo repositorio con métricas de fidelidad y rendimiento medidas, facilitando el despliegue en entornos muy diversos (desde GPU de consumo hasta CPU, NPU y navegador) con un modelo de tan solo 17 millones de parámetros.

La información disponible no detalla la longitud de contexto ni los idiomas más allá de la etiqueta `en` de la model card. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 17 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q4 (pesos 4-bit, computo fp32), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT de 17 millones de parámetros, especializado en reranking de pasajes. La model card indica una pérdida de entrenamiento de tipo MSELoss y un tamaño de dataset de 143.393.475 (el valor se presenta tal cual en las etiquetas, sin unidad explícita). No se dispone de más detalles sobre la composición del dataset ni sobre si hubo fases de ajuste adicionales.

La conversión a ONNX publica todos los grafos en el patrón `onnx/{component}_{precision}.onnx` con sus pesos externos al lado. Se midieron fidelidad (similitud coseno frente al grafo fp32 sobre entradas reales), calidad de reranking (nDCG@10 en squad-en), velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. La variante `mxfp4` almacena pesos como flotantes de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling) y está pensada para GPU que computan FP4; su calidad se midió decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para 4-bit floats en la máquina de pruebas.

## Capacidades

- Reranking de pasajes mediante cross-encoder: puntúa pares consulta-documento para ordenar resultados de búsqueda.
- Ejecución en múltiples backends: GPU (CUDA), CPU, NPU, WebNN, WASM y WebGPU.
- Compatibilidad con ONNX Runtime en Python, C++, C# y transformers.js.
- Soporte en navegador con onnxruntime-web 1.30 o posterior (WebGPU y WASM); la importación `onnxruntime-web/webgpu` es necesaria para el proveedor WebGPU actual.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No se describen capacidades de generación, tool calling, agentes ni visión.

## Casos de uso

- Reranking en motores de búsqueda: el modelo puntúa los candidatos recuperados por un retriever (BM25 o búsqueda vectorial) para reordenarlos por relevancia; su tamaño de 17 millones de parámetros permite ejecutarlo en CPU o GPU de consumo con baja latencia.
- Búsqueda en el navegador: con onnxruntime-web 1.30 y WebGPU o WASM, el reranker puede ejecutarse íntegramente en el cliente sin enviar consultas ni documentos a un servidor.
- Sistemas de preguntas y respuestas sobre documentación: ordenar pasajes candidatos antes de pasarlos a un lector o a un LLM, mejorando la precisión del contexto seleccionado.
- Despliegue en dispositivos con NPU: las variantes int16 e int8 están orientadas a NPU, WebNN y WASM, útiles en portátiles y dispositivos de borde.
- Servicios de alto rendimiento con TensorRT: la variante fp8 (W8A8) alcanza 70,7 queries/s en la RTX 4070 Ti, adecuada para servicios de búsqueda con muchas consultas por segundo.
- Pipelines de CI/CD o entornos sin GPU: las variantes q4 e int8 ocupan 63-67 MB de memoria y funcionan en CPU y WASM, lo que permite incluir el reranker en herramientas de línea de comandos o scripts de validación documental.
- Evaluación de relevancia en datasets: la métrica nDCG@10 sobre squad-en (95,14 % en fp32) permite usar el modelo como referencia de calidad para comparar configuraciones de recuperación.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad es nDCG@10 en reranking squad-en (en %) y la fidelidad es la similitud coseno frente al grafo fp32.

| Precision | Tamano | Calidad (nDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 68 MB | 95,14 | 49,1 queries/s (GPU) | 267 MB |
| fp16 | 34 MB | 94,61 | 47,0 queries/s (GPU) | 237 MB |
| fp8 | 17 MB | 94,54 | 70,7 queries/s | 183 MB |
| int16 | 56 MB | 94,08 | no disponible | no disponible |
| int8 | 56 MB | 94,24 | 1,9 queries/s (CPU) | 67 MB |
| q4 | 54 MB | 95,21 | 2,2 queries/s | 63 MB |
| mxfp4 | 28 MB | 94,59 | no disponible | no disponible |

La velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. Las celdas vacías no se midieron en las condiciones propias de esa precisión. La calidad de `mxfp4` se midió con los pesos decodificados a float16.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 63 MB (q4 en CPU) y 267 MB (fp32 en GPU) de memoria del proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `mxfp4` está pensado para GPU que computan FP4.
- Cabe en cualquier GPU de consumo: el modelo completo en fp32 ocupa 68 MB y en fp16 34 MB, por lo que funciona en tarjetas de gama baja y en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), transformers.js, text-embeddings-inference, TensorRT (para fp8 e int8), WebNN y NPU.
- Latencia y throughput: 49,1 queries/s en GPU (fp32), 70,7 queries/s con fp8 en TensorRT, y entre 1,9 y 2,2 queries/s en CPU (int8 y q4 respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10 squad-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-17m-v1-ONNX | 17 M | no disponible | 95,14 (fp32) | Apache 2.0 | ONNX en 7 precisiones |
| cross-encoder/ettin-reranker-17m-v1 | 17 M | no disponible | no disponible | Apache 2.0 | pesos originales (modelo base) |
| Otros rerankers de la familia cross-encoder | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparativa se limita al modelo base y a la propia conversión ONNX.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés (`en`); no hay datos de rendimiento en otros idiomas.
- No se dispone de la longitud máxima de contexto del modelo base.
- Riesgo de alucinación no aplica de forma directa (es un reranker, no un generador), pero la puntuación de relevancia puede ser incorrecta en dominios fuera de la distribución de entrenamiento.
- La variante `mxfp4` no tiene kernel de cómputo en ONNX Runtime 1.29; su velocidad y memoria no se han medido y requiere GPU con soporte FP4.
- En el navegador, la importación `onnxruntime-web` estándar usa el proveedor WebGPU antiguo, con el que algunos grafos `fp16` producen salidas incorrectas; es necesario onnxruntime-web 1.30 o posterior y la importación `onnxruntime-web/webgpu`.
- Las celdas vacías de la tabla de precisiones no se midieron en las condiciones propias de esa precisión; no deben interpretarse como valores nulos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base cross-encoder/ettin-reranker-17m-v1.
- El repositorio tiene 96 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria extensa.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/ettin-reranker-17m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-17m-v1
