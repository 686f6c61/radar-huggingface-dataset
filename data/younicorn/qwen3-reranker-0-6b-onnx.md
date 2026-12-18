# Younicorn/Qwen3-Reranker-0.6B-ONNX

## Resumen

Qwen3-Reranker-0.6B-ONNX es una conversión a formato ONNX del modelo de reordenamiento (reranking) Qwen/Qwen3-Reranker-0.6B, publicada por el usuario Younicorn. Se trata de un modelo de 0,6 mil millones de parámetros derivado de la familia Qwen3, orientado a la tarea de text-ranking: dado un conjunto de documentos candidatos y una consulta, asigna puntuaciones de relevancia para reordenarlos. La conversión no modifica los pesos del modelo base, sino que los empaqueta en grafos ONNX con pesos externos para su ejecución en distintos runtimes.

El repositorio agrupa varias precisiones en un mismo lugar (`onnx/{component}_{precision}.onnx`), incluyendo fp16, q4f16, q4 y mxfp4, lo que permite ejecutar el modelo tanto en GPU como en CPU, WebGPU y WASM mediante ONNX Runtime. Es relevante porque facilita el despliegue de un reranker de calidad en entornos sin PyTorch, incluido el navegador, y porque el autor publica métricas de fidelidad y rendimiento medidas en hardware concreto.

La información disponible sobre el modelo base (idiomas, longitud de contexto, arquitectura detallada y datos de entrenamiento) no está recogida en la model card de esta conversión; solo se documentan las precisiones, sus tamaños, su fidelidad respecto al grafo float32 y su velocidad y memoria medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), convertido a grafos ONNX con pesos externos |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16, q4, mxfp4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`*.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen3-Reranker-0.6B original a grafos ONNX. No se ha reentrenado ni modificado la arquitectura: el autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demás precisiones, y que estos grafos float32 no se publican. Las precisiones disponibles son fp16 (pesos y cómputo en float16), q4f16 (pesos de 4 bits con cómputo en float16), q4 (pesos de 4 bits con cómputo en float32) y mxfp4 (pesos en formato MXFP4, floats de 4 bits en bloques de 32 con una escala compartida, según OCP Microscaling).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas más allá del propio proceso de cuantización y empaquetado ONNX. El autor señala que las variantes que perdían calidad o no aportaban nada fueron eliminadas y no se listan.

## Capacidades

- Reordenamiento de documentos (text-ranking): asigna puntuaciones de relevancia a pares consulta-documento para reordenar resultados de búsqueda.
- Generación de texto: el tag `text-generation` aparece en los metadatos, aunque la tarea principal declarada es text-ranking.
- Ejecución multiplataforma: los grafos ONNX funcionan en Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte en navegador: mediante onnxruntime-web 1.30 o superior para WebGPU y WASM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Reordenamiento en pipelines de búsqueda (RAG): tras una recuperación inicial con un modelo de embeddings, el reranker puntúa los candidatos y reordena los resultados antes de pasarlos al generador, mejorando la precisión de la respuesta final.
- Búsqueda en navegador: gracias a los grafos ONNX con soporte WebGPU y WASM, el modelo puede ejecutarse íntegramente en el cliente para reordenar resultados locales sin enviar datos a un servidor.
- Reordenamiento en servicios C++ o C#: al estar en ONNX, se integra en aplicaciones nativas sin dependencia de PyTorch, usando ONNX Runtime como único runtime.
- Filtrado de resultados en motores de búsqueda empresarial: el modelo puntúa documentos internos frente a consultas de usuario para priorizar los más relevantes antes de mostrarlos.
- Evaluación de calidad de recuperación: el reranker puede usarse para medir la relevancia de un conjunto de documentos frente a consultas de referencia en procesos de evaluación offline.
- Despliegue en CPU con q4: la precisión q4 (858 MB, cómputo float32) está pensada para CPU y WASM, permitiendo reordenamiento en servidores sin GPU aunque con throughput muy bajo (0,052 queries/s medido).

## Benchmarks y rendimiento

El autor publica métricas de fidelidad (similitud coseno respecto al grafo float32) y de calidad de reordenamiento en dos conjuntos (bitext-fr-en y squad-en), medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

| Precision | Tamano | Ejecucion | Calidad (ndcg10 bitext-fr-en) | Calidad (ndcg10 squad-en) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.194 MB | GPU, CPU, WebGPU, WASM | 98,52 % | 96,55 % | 6,5 queries/s (GPU) | 1.389 MB |
| q4f16 | 561 MB | GPU, CPU, WebGPU, WASM | 98,88 % | 96,95 % | 6,4 queries/s (GPU) | 777 MB |
| q4 | 858 MB | CPU, WASM | 99,53 % | 96,44 % | 0,052 queries/s | 850 MB |
| mxfp4 | 545 MB | TensorRT, CPU | 98,39 % | 96,51 % | no disponible | no disponible |

Notas del autor: los valores de memoria corresponden a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño indicado es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Para mxfp4, ONNX Runtime 1.29 no dispone de kernel que compute floats de 4 bits en la máquina de pruebas, por lo que la calidad se midió decodificando los mismos pesos a float16; no se reportan velocidad ni memoria.

## Requisitos de hardware

- VRAM estimada: entre 545 MB (mxfp4) y 1.194 MB (fp16) de pesos; el proceso en carga ligera ocupa entre 777 MB (q4f16) y 1.389 MB (fp16) según las mediciones del autor.
- GPU recomendadas: el autor midió en una RTX 4070 Ti (12 GB) con CUDA; mxfp4 está pensado para GPUs que computen FP4 (por ejemplo, vía TensorRT).
- Cabe en GPU consumer: sí, todas las precisiones caben holgadamente en cualquier GPU consumer moderna; incluso en CPU se puede ejecutar.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior (WebGPU y WASM), transformers.js y TensorRT para mxfp4.
- Latencia y throughput: 6,5 queries/s en GPU con fp16 y 6,4 queries/s con q4f16; 0,052 queries/s en CPU con q4. No se reportan latencias por consulta ni throughput para mxfp4.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros rerankers en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3-Reranker-0.6B es el punto de comparación natural, pero no se incluyen métricas de este en el repositorio. Otras alternativas de la misma categoría (rerankers de tamaño similar) no están documentadas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-ONNX | 0,6B | no disponible | apache-2.0 | ONNX (fp16, q4f16, q4, mxfp4) | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | no disponible | apache-2.0 | no disponible | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo en la información proporcionada.
- Riesgo de alucinación: no aplica directamente a la tarea de ranking, pero el tag `text-generation` sugiere que el modelo base puede generar texto; no se documenta su comportamiento en esa modalidad.
- Limitaciones de contexto e idioma: no se especifican ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: apache-2.0, la misma del modelo base; permite uso comercial con las obligaciones habituales de la licencia.
- Caveats para producción: los grafos float32 de referencia no se publican; mxfp4 no tiene velocidad ni memoria medidas porque ONNX Runtime 1.29 no computa FP4 en la máquina de pruebas; en WebGPU es necesario importar `onnxruntime-web/webgpu` (1.30 o superior), ya que el import `onnxruntime-web` estándar usa un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16; el rendimiento en CPU con q4 es muy bajo (0,052 queries/s).
- El repositorio ocupa 4,5 GB en total, ya que agrupa todas las precisiones; en despliegue solo se carga la precisión elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-Reranker-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
