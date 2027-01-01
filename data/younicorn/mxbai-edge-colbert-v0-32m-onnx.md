# Younicorn/mxbai-edge-colbert-v0-32m-ONNX

## Resumen

m​xbai-edge-colbert-v0-32m-ONNX es una conversión a formato ONNX del modelo de recuperación de información mixedbread-ai/mxbai-edge-colbert-v0-32m, realizada por el usuario Younicorn. Se trata de un codificador ColBERT multivector de 32 millones de parámetros basado en la arquitectura ModernBERT, orientado a tareas de similitud de frases y búsqueda semántica fine-grained mediante scoring por tokens en lugar de un único vector de documento.

El modelo se publica con múltiples precisiones en un mismo repositorio (fp32, fp16, fp8, int16, q8, yd-q4sf16, q4 y mxfp4), lo que permite ejecutarlo en entornos muy diversos: desde GPU con CUDA o TensorRT hasta CPU, WASM y WebGPU en navegador. Su tamaño reducido (entre 30 MB y 131 MB según la precisión) lo hace especialmente adecuado para despliegues en el borde, clientes web y entornos con memoria muy limitada, manteniendo una fidelidad al grafo original de entre 0.986 y 1.000 según la variante.

Es relevante ahora porque consolida en un único artefacto ONNX todas las cuantizaciones útiles para inferencia en producción y en navegador, resuelve la falta de grafos ONNX oficiales para este modelo y ofrece métricas verificadas de calidad, fidelidad, velocidad y memoria por cada precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (ColBERT multivector) |
| Parametros totales | 32 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4sf16 (4,5 bits aprox., compute fp16), q4 (pesos 4-bit, compute fp32), mxfp4 (bloques de 32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo `*.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es mixedbread-ai/mxbai-edge-colbert-v0-32m, un codificador ModernBERT de 32 millones de parámetros que utiliza la estrategia ColBERT de representaciones multivector: cada token produce una representación y la similitud se calcula mediante MaxSim entre tokens de consulta y documento, en lugar de comprimirse en un único embedding. Este diseño se asocia habitualmente a recuperación de información de granularidad fina, reranking y búsqueda semántica.

Esta ficha corresponde únicamente a la conversión ONNX realizada por Younicorn. La model card describe el proceso de exportación, las precisiones publicadas y su rendimiento medido sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se aportan en la información disponible datos sobre el dataset de entrenamiento, número de tokens, técnicas de ajuste (RLHF, DPO) ni innovaciones de entrenamiento específicas del modelo base.

## Capacidades

- Codificación de texto a representaciones multivector (ColBERT) para similitud de frases y búsqueda semántica.
- Extracción de features apta para pipelines de recuperación y reranking.
- Compatible con la librería PyLate (según los tags del repositorio).
- Ejecución mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador con WebGPU (onnxruntime-web 1.30 o superior, importando `onnxruntime-web/webgpu`) y WASM.
- Aceleración en GPU NVIDIA (CUDA), TensorRT, NPU y WebNN según la precisión elegida.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio (no disponibles en la información).
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Reranking de resultados de búsqueda en producción: usar las variantes fp16 o fp8 en GPU para elevar la calidad del top-k devuelto por un retriever BM25 o vectorial; la variante fp16 obtiene 95,66 en ndcg10 sobre squad-en.
- Búsqueda semántica en el navegador: cargar `yd-q4sf16` (30 MB) o `q8` (33 MB) vía onnxruntime-web con WebGPU/WASM para ofrecer búsqueda local sin servidor, manteniendo fidelidad ≥0,986 frente a fp32.
- Recuperación documental de bajo coste en CPU: emplear `q8` o `q4` en servidores sin GPU, aceptando un throughput de ~0,54-0,58 queries/s por hilo y un consumo de 46-94 MB de memoria.
- Servicios de embeddings en el borde (edge): desplegar la variante `int16` en NPU o `q8` en WASM para dispositivos con presupuesto de memoria reducido, con una pérdida de calidad mínima (fidelidad 1,000 y 0,986 respectivamente).
- Despliegue con TensorRT en centros de datos: usar `fp8` para alcanzar ~43,7 queries/s en GPU con 234 MB de memoria, adecuado para cargas de reranking de alto QPS.
- Integración en aplicaciones C++/C#: consumir directamente los grafos ONNX desde ONNX Runtime en clientes de escritorio, sin dependencia de PyTorch.
- Búsqueda híbrida o filtrado de candidatos: aplicar MaxSim multivector sobre los top-K de un retriever para mejorar la precisión antes de pasar a un LLM de respuesta.

## Benchmarks y rendimiento

Métricas publicadas por el autor de la conversión ONNX, medidas sobre una RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K con ONNX Runtime 1.29. La columna de calidad corresponde a ndcg10 en reranking squad-en (%), la fidelidad es la similitud coseno frente al grafo fp32 y el tamaño es lo que carga un programa (decoder fusionado o su par dividido, no ambos).

| Precision | Tamano | Ejecucion | Calidad (ndcg10, %) | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 131 MB | GPU, CPU, WebGPU, WASM | 95,17 | referencia | 17,5 q/s (GPU) | 335 MB |
| fp16 | 66 MB | GPU, CPU, WebGPU, WASM | 95,66 | 1,000 | 28,3 q/s (GPU) | 267 MB |
| fp8 | 33 MB | TensorRT, CUDA | 95,33 | 0,998 | 43,7 q/s | 234 MB |
| int16 | 91 MB | NPU, CPU, WebNN, WASM | 95,47 | 1,000 | no disponible | no disponible |
| q8 | 33 MB | CPU, WASM | 94,32 | 0,986 | 0,58 q/s | 46 MB |
| yd-q4sf16 | 30 MB | GPU, CPU, WebGPU, WASM | 95,59 | 0,997 | 25,9 q/s (GPU) | 235 MB |
| q4 | 85 MB | CPU, WASM | 94,44 | 0,992 | 0,54 q/s | 94 MB |
| mxfp4 | 46 MB | TensorRT, CPU | 95,15 | 0,987 | no disponible | no disponible |

Notas del autor: la velocidad y memoria de `fp8` corresponden a la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. `mxfp4` se midió con los pesos decodificados a float16 (ONNX Runtime 1.29 no dispone de kernel FP4 en la máquina de pruebas). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo fp32 declara 335 MB de memoria de proceso con carga ligera; fp16, 267 MB; yd-q4sf16, 235 MB; fp8, 234 MB; q4, 94 MB; q8, 46 MB. Un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan estas cifras.
- GPU recomendadas: RTX 4070 Ti (12 GB) para todas las variantes GPU; cualquier GPU NVIDIA con CUDA para fp16, fp32 y yd-q4sf16; TensorRT para fp8 y mxfp4; NPU/WebNN para int16.
- Cabe en GPU consumer: sí, con cualquier GPU de gama media o superior (el grafo más grande es fp32 con 335 MB de proceso).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), TensorRT para fp8/mxfp4, transformers.js para navegador y text-embeddings-inference (endpoints compatibles).
- Navegador: requiere onnxruntime-web 1.30 o superior con importación `onnxruntime-web/webgpu` para usar el proveedor WebGPU; las capas de 8 bits (yd-q4sf16) no cargan con el proveedor antiguo. WASM funciona desde cualquier importación.
- Latencia y throughput: 17,5 q/s (fp32, GPU), 28,3 q/s (fp16, GPU), 43,7 q/s (fp8, TensorRT), 25,9 q/s (yd-q4sf16, GPU), 0,58 q/s (q8, CPU) y 0,54 q/s (q4, CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de embedding | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| mxbai-edge-colbert-v0-32m-ONNX (Younicorn) | 32 M | ColBERT multivector | no disponible | Apache-2.0 | ONNX (fp32/fp16/fp8/int16/q8/q4/yd-q4sf16/mxfp4) | ndcg10 squad-en 94,3-95,7 |
| mixedbread-ai/mxbai-edge-colbert-v0-32m | 32 M | ColBERT multivector | no disponible | Apache-2.0 | safetensors (modelo base) | no disponible |
| mixedbread-ai/mxbai-embed-large-v1 | 335 M | single-vector | 512 | Apache-2.0 | safetensors, ONNX | no disponible |
| ColBERTv2 (orig.) | ~110 M | ColBERT multivector | 512 | MIT | PyTorch | no disponible |

Comparativa limitada a lo disponible en la información: no se detallan benchmarks de los modelos alternativos más allá del propio modelo base, y el rendimiento de mxbai-embed-large-v1 y ColBERTv2 no está en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card restringe el modelo a `language: ["en"]`; no se garantiza calidad en español ni en otros idiomas.
- Riesgo de alucinación no aplicable a este tipo de modelo (no genera texto), pero el ranking puede verse sesgado por el corpus de entrenamiento del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada; dependen del modelo base mixedbread-ai/mxbai-edge-colbert-v0-32m.
- La calidad reportada se ha medido sobre `squad-en` con ndcg10; no hay resultados fuera de ese dominio.
- `mxfp4` no tiene kernel FP4 en ONNX Runtime 1.29: en GPUs que no computen FP4 habrá que decodificar los pesos a float16 antes de ejecutar.
- En navegador con WebGPU conviene usar `onnxruntime-web >= 1.30` con el import `onnxruntime-web/webgpu`; con el import antiguo, `yd-q4sf16` no carga y algunas ejecuciones `fp16` producen salidas erróneas.
- El tamaño del repositorio es 0,7 GB por contener todas las precisiones y sus pesos externos; descargarlo completo es innecesario si solo necesitas una variante.
- Licencia Apache-2.0 permite uso comercial con atribución y mantenimiento de la licencia; no hay restricciones adicionales declaradas en la model card.
- Repositorio con 0 likes y 107 descargas en la fecha de la ficha: la comunidad de usuarios es pequeña, por lo que la validación externa es limitada.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-32m-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-32m
- Librería PyLate: https://github.com/lightonai/pylate
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
