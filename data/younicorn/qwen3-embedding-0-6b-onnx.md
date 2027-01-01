# Younicorn/Qwen3-Embedding-0.6B-ONNX

## Resumen

Younicorn/Qwen3-Embedding-0.6B-ONNX es una conversión a formato ONNX del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, con el que se generan representaciones vectoriales de texto para búsqueda semántica, similitud entre frases y recuperación de información. El autor, Younicorn, publica en un único repositorio los grafos ONNX en cinco precisiones distintas (fp16, q8f16, int16, q4f16 y q4), junto con sus pesos externos (`*.onnx_data`), de modo que cualquier programa basado en ONNX Runtime puede cargarlos directamente.

La relevancia del repositorio radica en que ofrece variantes cuantizadas listas para usar en GPU, CPU, WebGPU, WASM y NPU, con métricas de fidelidad respecto al grafo float32 y de calidad de recuperación medidas por el propio autor, lo que facilita desplegar el modelo en entornos de inferencia con recursos limitados o en navegador sin tener que cuantizar manualmente.

El modelo base tiene 0,6 mil millones de parámetros y licencia Apache 2.0, y el repositorio suma 5,1 GB al incluir todas las precisiones publicadas. La ficha técnica del modelo base (longitud de contexto, idiomas y composición del entrenamiento) no se detalla en la información proporcionada para esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3-Embedding-0.6B, exportado a grafos ONNX |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (pesos de 8 bits, cómputo fp16), int16 (activaciones int16, pesos int8, A16W8), q4f16 (pesos de 4 bits, cómputo fp16), q4 (pesos de 4 bits, cómputo fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (pesos externos `*.onnx_data`) |

Detalle de tamaños y requisitos por precisión según las mediciones del autor:

| Precisión | Tamaño | Ejecuta en | Fidelidad a fp32 | Memoria del proceso |
|---|---|---|---|---|
| fp16 | 1.193 MB | GPU, CPU, WebGPU, WASM | 1,000 | 1.361 MB |
| q8f16 | 780 MB | GPU, CPU, WebGPU, WASM | 0,999 | 1.055 MB |
| int16 | 1.066 MB | NPU, CPU, WebNN, WASM | 0,992 | no disponible |
| q4f16 | 560 MB | GPU, CPU, WebGPU, WASM | 0,932 | 761 MB |
| q4 | 857 MB | CPU, WASM | 0,898 | 884 MB |

## Arquitectura y entrenamiento

El repositorio no contiene un entrenamiento propio: es una conversión a ONNX del modelo Qwen/Qwen3-Embedding-0.6B, un transformer de 0,6B parámetros orientado a extracción de características y similitud entre frases (pipeline `feature-extraction`). Cada componente se publica como `onnx/{component}_{precision}.onnx` con sus ficheros de pesos externos adyacentes.

Los grafos float32 se usan como referencia para construir el resto y no se publican; las variantes que perdían calidad o no aportaban ventaja fueron eliminadas y no figuran en el repositorio. El autor documenta métricas de fidelidad calculadas como similitud coseno frente a las salidas del grafo float32 sobre entradas reales (1 = idéntico). No hay información proporcionada sobre los datos de entrenamiento, el número de tokens, el uso de RLHF/DPO ni innovaciones técnicas del modelo base.

## Capacidades

- Generación de embeddings de texto para similitud semántica y extracción de características.
- Recuperación de información y búsqueda semántica (retrieval), evaluada en el repositorio sobre los conjuntos bitext-fr-en y squad-en.
- Ejecución en múltiples backends: GPU (CUDA y WebGPU), CPU, WASM, WebNN y NPU, según la precisión elegida.
- Uso en navegador mediante onnxruntime-web 1.30 o superior; la precisión q8f16 y algunos grafos fp16 requieren el proveedor WebGPU nuevo (`onnxruntime-web/webgpu`).
- Compatibilidad con text-embeddings-inference y endpoints según las etiquetas del repositorio.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda semántica en producción: usar el grafo fp16 o q8f16 en un servidor con ONNX Runtime para indexar y consultar documentos; las métricas del autor muestran ndcg10 de 85,61-85,87 % en squad-en, con latencias de 691-756 consultas por segundo en una RTX 4070 Ti.
- Búsqueda semántica en el navegador: desplegar q8f16 o q4f16 con onnxruntime-web 1.30 y WebGPU para similitud de frases sin servidor, con tamaños de 560-780 MB por programa.
- Deduplicación y agrupación de textos: generar embeddings por lotes en CPU con la precisión q4 para detectar documentos casi idénticos, aprovechando que q4 reduce el programa a 857 MB y 884 MB de memoria.
- Búsqueda multilingüe de pares de frases francés-inglés: el repositorio reporta ndcg10 de 99,46-99,75 % en bitext-fr-en en todas las precisiones, por lo que sirve para alinear y recuperar pares de traducción.
- Inferencia en dispositivos con NPU o aceleración de red neuronal en navegador: usar int16, la única precisión documentada para NPU y WebNN, con fidelidad de 0,992 a fp32.
- Sistemas RAG sobre corpus medianos: integrar el modelo en un pipeline de recuperación densa donde la ventana de contexto no sea crítica, generando embeddings de fragmentos y consultas con ONNX Runtime 1.29.
- Clasificación de consultas por similitud: comparar el vector de una consulta con prototipos de intenciones para enrutar una petición en un asistente, usando fp16 en GPU para obtener cientos de consultas por segundo.

## Benchmarks y rendimiento

Resultados publicados por el autor del repositorio (calidad de recuperación y fidelidad a float32):

| Precisión | bitext-fr-en ndcg10 | squad-en ndcg10 | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 99,71 % | 85,87 % | 1,000 | 756,4 consultas/s (GPU) | 1.361 MB |
| q8f16 | 99,71 % | 85,61 % | 0,999 | 691,3 consultas/s (GPU) | 1.055 MB |
| int16 | 99,69 % | 85,61 % | 0,992 | no disponible | no disponible |
| q4f16 | 99,75 % | 84,49 % | 0,932 | 679,8 consultas/s (GPU) | 761 MB |
| q4 | 99,46 % | 83,66 % | 0,898 | 6,0 consultas/s | 884 MB |

Las mediciones se realizaron con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para las precisiones de CPU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria del proceso medida por el autor: 1.361 MB (fp16), 1.055 MB (q8f16), 884 MB (q4) y 761 MB (q4f16); int16 no está medido. Un lote mayor o el pool de memoria por defecto de ONNX Runtime consume más.
- Tamaño del programa por precisión: 1.193 MB (fp16), 780 MB (q8f16), 1.066 MB (int16), 560 MB (q4f16), 857 MB (q4).
- Compatible con GPU de consumo: las pruebas se hicieron en una RTX 4070 Ti de 12 GB, pero todos los grafos ocupan menos de 2 GB de memoria y cabrían en tarjetas de 8 GB o menos con margen amplio; no se documentan pruebas en otras GPU concretas (A100, H100, RTX 4090).
- Ejecución en CPU: q4, q8f16 e int16 están documentados para CPU; q4 es la opción con menor consumo de memoria pero solo 6,0 consultas/s en el i7-8700K.
- Ejecución en navegador: WebGPU con onnxruntime-web 1.30 o superior; WASM funciona con ambas importaciones de onnxruntime-web.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM), WebNN, y compatibilidad declarada con text-embeddings-inference y endpoints.
- Rendimiento: 756,4 consultas/s (fp16), 691,3 (q8f16) y 679,8 (q4f16) en GPU; 6,0 consultas/s con q4 en CPU. Latencia por consulta no está reportada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/Qwen3-Embedding-0.6B-ONNX | 0,6B | no disponible | ONNX (5 precisiones) | apache-2.0 | Hugging Face, 110 descargas |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | no disponible | safetensors (no indicado en la información) | apache-2.0 | Hugging Face (base y referencia de esta conversión) |

No se dispone en la información proporcionada de otros modelos comparables en formato ONNX cuantizado equivalentes a Qwen3-Embedding-0.6B.

## Limitaciones y advertencias

- El autor advierte de que las variantes que perdían calidad o no aportaban ventaja se eliminaron; la lista de precisiones publicada no es exhaustiva de todas las combinaciones posibles.
- La precisión q4 reduce la fidelidad a 0,898 respecto a float32 y baja el ndcg10 en squad-en a 83,66 %, frente a 85,87 % en fp16; no es recomendable para tareas sensibles a la calidad.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad sin el modelo base original.
- En navegador, la importación estándar de onnxruntime-web no carga las capas de 8 bits (q8f16) y algunos grafos fp16 dan salidas incorrectas; hay que usar onnxruntime-web 1.30 o superior con el proveedor WebGPU nuevo.
- Las mediciones de velocidad y memoria se hicieron sobre un único par de hardware (RTX 4070 Ti e i7-8700K) y con carga ligera; en otros entornos los valores pueden variar sustancialmente.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados, longitud de contexto ni restricciones adicionales más allá de la licencia Apache 2.0, que permite uso comercial con atribución.
- El repositorio tiene 110 descargas y 0 «likes», por lo que el soporte y la comunidad son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/Qwen3-Embedding-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Documentación de onnxruntime-web: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
