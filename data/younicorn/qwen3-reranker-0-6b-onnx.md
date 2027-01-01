# Younicorn/Qwen3-Reranker-0.6B-ONNX

## Resumen

Younicorn/Qwen3-Reranker-0.6B-ONNX es una exportación a formato ONNX del modelo Qwen/Qwen3-Reranker-0.6B, un reranker de 0,6 mil millones de parámetros desarrollado originalmente por el equipo Qwen (Alibaba) y redistribuido por el usuario Younicorn. Su propósito es la reordenación de documentos o pasajes recuperados en pipelines de búsqueda y generación aumentada por recuperación (RAG): dada una consulta y un conjunto de candidatos, el modelo asigna puntuaciones de relevancia para reorganizarlos.

La aportación de esta versión no es un nuevo entrenamiento, sino un empaquetado operativo: reúne en un único repositorio varios grafos ONNX en distintas precisiones (`fp16`, `q4f16`, `q4` y `mxfp4`) con pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime puede cargarlos directamente en Python, C++, C#, transformers.js, navegador (WebGPU/WASM) o TensorRT.

Es relevante porque permite desplegar un reranker competitivo con requisitos de memoria muy reducidos (entre 415 MB y 1.194 MB según precisión) y velocidades medidas en GPU de hasta 64,1 ejecuciones por segundo en una RTX 4070 Ti, manteniendo una fidelidad respecto al grafo float32 de referencia de 0,989 a 1,000. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de la familia Qwen3 (modelo base: Qwen/Qwen3-Reranker-0.6B); empaquetado en grafos ONNX |
| Parametros totales | 0,6B (aproximadamente 600 millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16 (pesos 4-bit con computo fp16), q4 (pesos 4-bit con computo fp32), mxfp4 (floats de 4 bits en bloques de 32, OCP Microscaling) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nomenclatura `onnx/{componente}_{precision}.onnx` |

Datos adicionales del repositorio: tamaño total de 5,4 GB (incluye todas las precisiones), librería `onnx`, pipeline `text-ranking`, 116 descargas y 0 likes en el momento de la consulta. Creado el 12 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Reranker-0.6B, un reranker de la familia Qwen3 con 0,6 mil millones de parámetros, orientado a la tarea de ranking de texto (`text-ranking`). Esta versión concreta no introduce cambios arquitectónicos ni reentrenamiento: el autor publica los mismos pesos convertidos a grafos ONNX en cuatro precisiones, junto con los ficheros de datos externos correspondientes. Los grafos float32 se usan como referencia para medir la fidelidad de las demás precisiones, pero no se publican.

Las precisiones `fp16` y `q4f16` emplean computo float16; `q4` emplea pesos de 4 bits con computo float32 y está pensada para CPU y WASM; `mxfp4` almacena los pesos como floats de 4 bits en bloques de 32 con una escala compartida (formato OCP Microscaling) y está orientada a GPUs capaces de computar FP4 y a TensorRT. El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas y no figuran en el repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reranking de texto: reordena pasajes o pares consulta-documento y devuelve puntuaciones de relevancia; el pipeline declarado es `text-ranking`.
- Uso en pipelines RAG: se aplica sobre los resultados iniciales de un recuperador (por ejemplo, búsqueda vectorial o BM25) para reordenar y seleccionar los pasajes más relevantes antes de pasar el contexto a un modelo generativo.
- Etiqueta también `text-generation` en los metadatos, aunque la tarea principal publicada es el ranking.
- Ejecución multiplataforma gracias al formato ONNX: ONNX Runtime en Python, C++, C# y transformers.js, además de WebGPU y WASM en navegador (requiere onnxruntime-web 1.30 o posterior para WebGPU).
- Cuantización seleccionable por precisión: `fp16` para máxima fidelidad, `q4f16` para reducción de memoria en GPU/CPU/WebGPU/WASM, `q4` para CPU/WASM y `mxfp4` para GPUs con soporte FP4 y TensorRT.
- Soporte de tool calling, function calling, modo thinking, agentes multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Reranking en pipelines RAG en producción: tras una búsqueda híbrida (vectorial + léxica) que devuelve 50-100 candidatos, el modelo reordena los pasajes y conserva los N mejores antes de alimentar al LLM generador. Las precisiones `q4f16` (415 MB) o `fp16` (1.194 MB) permiten desplegarlo en la misma GPU o incluso en CPU junto al resto del pipeline sin competir por memoria.
- Búsqueda documental interna (enterprise search): reordenar resultados de un buscador sobre documentación técnica, contratos o bases de conocimiento, con fidelidad de 0,994 respecto al float32 en `q4f16`, lo que permite sustituir un reranker en fp32 sin degradar apreciablemente la calidad.
- Sistemas de atención al cliente con base de conocimiento: dado un conjunto de artículos candidatos recuperados para la pregunta del usuario, priorizar los más pertinentes para construir la respuesta; la versión `mxfp4` o `q4` puede ejecutarse en servidores sin GPU.
- Reranking en el navegador: con `q4f16` o `fp16` cargados mediante onnxruntime-web 1.30 con proveedor WebGPU, se puede reordenar resultados de búsqueda local directamente en el cliente (por ejemplo, sobre documentación o notas del propio usuario), evitando enviar datos a un servidor.
- Servicio de ranking de alta concurrencia en GPU: con 52,8 ejecuciones por segundo en `q4f16` sobre una RTX 4070 Ti (medidas por el autor en su entorno), el modelo es adecuado para atender decenas de peticiones de reranking por segundo en un solo dispositivo de consumo o una GPU de datacenter.
- Búsqueda semántica sobre datos multilingües o mixtos: aunque no se documentan los idiomas soportados, la model card incluye evaluaciones en `bitext-fr-en` y `squad-en`, lo que sugiere capacidad de manejar pares parcialmente en francés e inglés; debe validarse para otros idiomas antes de usarlo en producción.
- Evaluación offline y benchmarking de pipelines de recuperación: al ejecutarse en CPU/WASM con `q4` (1,7 ejecuciones por segundo, 536 MB), permite calcular métricas como NDCG@10 de forma reproducible en entornos sin GPU.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de reordenación propias (NDCG@10) y de fidelidad respecto al grafo float32, no comparativas con otros modelos:

| Precision | Tamano | Plataformas | Calidad (NDCG@10) | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 1.194 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en: 98,52 % · squad-en: 96,55 % | 1,000 | 64,1 ejecuciones/s (GPU) | 1.393 MB |
| `q4f16` | 415 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en: 98,88 % · squad-en: 96,95 % | 0,994 | 52,8 ejecuciones/s (GPU) | 647 MB |
| `q4` | 452 MB | CPU, WASM | no reportada | 0,994 | 1,7 ejecuciones/s | 536 MB |
| `mxfp4` | 545 MB | TensorRT, CPU | bitext-fr-en: 98,39 % · squad-en: 96,51 % | 0,989 | no medida | no medida |

Condiciones de medición indicadas por el autor: una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K, con ONNX Runtime 1.29; la GPU mediante CUDA y la CPU para las precisiones orientadas a ella. La memoria corresponde al proceso en carga ligera (lotes más grandes o el pool de memoria por defecto de ONNX Runtime consumen más). La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). Una "ejecución" es una llamada a todos los componentes con entradas registradas. Para `mxfp4`, ONNX Runtime 1.29 no dispone de kernel que compute floats de 4 bits en la máquina de pruebas, por lo que su calidad se midió decodificando los mismos pesos a float16; no se reportan velocidad ni memoria.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas con otros rerankers.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 415 MB (`q4f16`, peso) y 1.194 MB (`fp16`, peso); el proceso completo requiere aproximadamente 647 MB (`q4f16`) o 1.393 MB (`fp16`) en carga ligera según las mediciones del autor, y entre 536 y 545 MB en `q4`/`mxfp4`.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB) vía CUDA; cualquier GPU compatible con CUDA puede ejecutar las variantes fp16 y q4f16. La variante `mxfp4` está orientada a GPUs con soporte de cómputo FP4 y a TensorRT.
- Cabe en GPU de consumo: sí, holgadamente; con menos de 1 GB de memoria incluso una tarjeta de gama media o integrada con soporte adecuado de CUDA/WebGPU debería cargar la versión `q4f16`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, con proveedor CUDA o CPU), onnxruntime-web (WebGPU y WASM, requiere 1.30 o posterior para el proveedor WebGPU actual; el import `onnxruntime-web` sin `/webgpu` conserva el proveedor antiguo, que puede dar salidas incorrectas con algunos grafos `fp16`), transformers.js y TensorRT (para `mxfp4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput estimados: 64,1 ejecuciones por segundo en `fp16` y 52,8 en `q4f16` sobre GPU (RTX 4070 Ti, CUDA, ONNX Runtime 1.29); 1,7 ejecuciones por segundo en `q4` sobre CPU (Intel i7-8700K). No se aportan datos de latencia por petición, ni de throughput en `mxfp4`.

## Comparativa con modelos similares

No se ha publicado en la información disponible una comparativa con otros modelos. Los datos objetivos del repositorio son los siguientes:

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/Qwen3-Reranker-0.6B-ONNX (este modelo) | 0,6B | no disponible | NDCG@10 98,52 % en bitext-fr-en (`fp16`, datos del autor) | Apache 2.0 | ONNX en Hugging Face, 116 descargas |
| Qwen/Qwen3-Reranker-0.6B (modelo base) | 0,6B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo original) |

No se dispone de información sobre alternativas comparables en la misma categoría (rerankers open source) en la información proporcionada.

## Limitaciones y advertencias

- Fidelidad: las precisiones cuantizadas no son idénticas al grafo float32; la fidelidad medida es de 0,994 en `q4f16` y `q4`, y 0,989 en `mxfp4`. Para aplicaciones con requisitos estrictos de reproducibilidad conviene validar la calidad en el dominio propio.
- `mxfp4` sin kernels disponibles en ONNX Runtime 1.29: no hay velocidad ni memoria medidas, y su calidad se midió decodificando a float16. Solo es útil en GPUs con cómputo FP4 o con TensorRT; no emplearla como opción de CPU generalista.
- WebGPU: el import plano `onnxruntime-web` mantiene un proveedor WebGPU antiguo que puede producir salidas erróneas en algunos grafos `fp16`; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior con `executionProviders: ["webgpu"]`.
- Idiomas no documentados: la model card no declara un listado de idiomas soportados; las evaluaciones solo cubren `bitext-fr-en` y `squad-en`. Debe verificarse el rendimiento en castellano antes de desplegarlo.
- Longitud de contexto no especificada: no se indica la ventana máxima de tokens, lo que limita la evaluación de documentos largos y de la estrategia de fragmentación.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de ranking, su papel es puntuar relevancia, pero puede favorecer sistemáticamente ciertos estilos o contenidos según los datos de entrenamiento del modelo base.
- Tamaño del repositorio: 5,4 GB, muy superior al tamaño de una sola precisión, porque contiene todas las variantes y sus pesos externos; conviene descargar solo los ficheros de la precisión elegida.
- Licencia: Apache 2.0 (heredada de Qwen/Qwen3-Reranker-0.6B), lo que permite uso comercial; aun así, conviene revisar los términos del modelo base y las condiciones de los datasets de evaluación.
- Repositorio de terceros: el autor es Younicorn, no el equipo Qwen; la integridad y el mantenimiento del empaquetado dependen de un tercero, con 0 likes y 116 descargas en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face de esta versión: https://huggingface.co/Younicorn/Qwen3-Reranker-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
- Transformers.js: https://github.com/huggingface/transformers.js
- OCP Microscaling Formats (MX) para `mxfp4`: no disponible en la información proporcionada
- Demos, papers o blogs adicionales: no disponible en la información proporcionada
