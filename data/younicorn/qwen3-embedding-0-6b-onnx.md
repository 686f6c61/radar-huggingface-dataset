# Younicorn/Qwen3-Embedding-0.6B-ONNX

## Resumen

Qwen3-Embedding-0.6B-ONNX es una conversión a formato ONNX del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado en este repositorio por el usuario Younicorn. El modelo base es un transformer de 0,6 mil millones de parámetros especializado en generación de embeddings de texto (representaciones vectoriales densas), pensado para tareas de recuperación de información, búsqueda semántica, clustering y reranking. Esta versión concreta no modifica los pesos del modelo original: se limita a exportarlos a grafos ONNX en múltiples precisiones para permitir su ejecución en ONNX Runtime desde Python, C++, C#, transformers.js y entornos WebGPU/NPU.

La relevancia de este repositorio reside en la portabilidad: al ofrecer variantes fp16, fp8, int16, q4, q4f16 y q8f16 en un único paquete, permite desplegar el mismo modelo de embeddings en GPU de consumo, CPU, WebGPU o NPUs sin depender del stack de PyTorch. El modelo base tiene una ventana de contexto de 32 768 tokens según la documentación de Qwen, aunque la model card de esta conversión no la detalla explícitamente.

Se trata, por tanto, de una pieza de infraestructura para pipelines RAG y sistemas de búsqueda vectorial que necesitan inferencia ligera y multiplataforma, más que de un modelo generativo. La licencia Apache 2.0 del modelo base se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings del linaje Qwen3), exportado a grafos ONNX |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-Embedding-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card de esta conversion (el modelo base Qwen3-Embedding-0.6B declara 32 768 tokens) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4 (pesos 4 bits, computo fp32), q4f16 (pesos 4 bits, computo fp16), q8f16 (pesos 8 bits, computo fp16) |
| Idiomas soportados | no disponible en la model card de esta conversion |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un grafo por componente y precision en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-0.6B es un transformer encoder del linaje Qwen3 adaptado a la producción de embeddings de texto. Esta conversión no aporta información sobre el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de contraste), por lo que esos datos deben consultarse en la model card de Qwen/Qwen3-Embedding-0.6B. La model card de esta conversión se centra exclusivamente en el proceso de exportación y cuantización.

La innovación técnica de este repositorio es el empaquetado multi-precisión: se publican seis variantes ONNX con pesos externos, cada una destinada a un hardware distinto (GPU/WebGPU para fp16 y q4f16, CUDA/TensorRT para fp8, NPU para int16, CPU para q4, GPU/wasm para q8f16). El autor indica que las variantes que perdían calidad fueron eliminadas y no se listan, y que los grafos float32 (referencia de construcción) no se publican. La calidad se mide como fidelidad al grafo float32 mediante similitud coseno de las salidas sobre entradas reales, además de métricas de la tarea de recuperación (ndcg10).

## Capacidades

- Generación de embeddings de texto densos para recuperación, búsqueda semántica y similitud entre frases.
- Recuperación de información bilingüe y monolingüe (evaluada en bitext-fr-en y squad-en).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y NPU.
- Despliegue en GPU de consumo, CPU y aceleradores sin stack PyTorch.
- Selección de precisión según hardware y tolerancia a pérdida de calidad (fp16 como referencia de calidad, q4 como opción CPU).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Búsqueda semántica en aplicaciones web: los grafos q4f16 o q8f16 permiten ejecutar el modelo en WebGPU o wasm dentro del navegador, generando embeddings de consultas y documentos sin backend dedicado.
- Pipelines RAG en producción: la variante fp16 en GPU (871,4 items/s en una RTX 4070 Ti) permite indexar y consultar grandes volúmenes de documentos con latencia baja.
- Deduplicación y clustering de textos: el modelo genera vectores comparables mediante similitud coseno, útil para agrupar tickets, noticias o registros duplicados.
- Reranking de resultados de búsqueda: los embeddings permiten reordenar candidatos recuperados por un motor léxico, mejorando la precisión de recuperación.
- Despliegue en entornos sin PyTorch: los grafos ONNX se cargan directamente en C++ o C# para integrarse en servicios .NET o aplicaciones nativas.
- Inferencia en NPU o CPU de bajo consumo: las variantes int16 y q4 permiten ejecutar el modelo en dispositivos sin GPU dedicada, como portátiles o edge devices.
- Búsqueda multilingüe fr-en: los resultados de ndcg10 en bitext-fr-en (99,46 %–99,75 % según precisión) respaldan su uso en recuperación entre francés e inglés.

## Benchmarks y rendimiento

Datos publicados en la model card de esta conversión, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo indicación CPU-only. La calidad se expresa como ndcg10 (mayor es mejor) en tareas de recuperación.

| Precision | Tamano | Ejecuta en | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 1 193 MB | GPU, WebGPU | 99,71 % | 85,87 % | 871,4 items/s | 2 637 MB |
| fp8 | 602 MB | CUDA, TensorRT | 99,69 % | 86,21 % | no disponible | no disponible |
| int16 | 1 066 MB | NPU | 99,69 % | 85,61 % | no disponible | no disponible |
| q4 | 857 MB | CPU | 99,46 % | 83,66 % | no disponible | no disponible |
| q4f16 | 560 MB | GPU, WebGPU | 99,75 % | 84,49 % | 982,5 items/s | 1 183 MB |
| q8f16 | 780 MB | GPU, wasm | 99,71 % | 85,61 % | 964,8 items/s | 1 475 MB |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de embeddings y no de un modelo generativo evaluado con esas suites.

## Requisitos de hardware

- VRAM estimada para inferencia: 2 637 MB en fp16, 1 475 MB en q8f16 y 1 183 MB en q4f16, según mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: RTX 4070 Ti (12 GB) como referencia de medición; cualquier GPU con al menos 3 GB de VRAM libre para fp16. Para fp8 se requiere hardware con soporte FP8 (CUDA/TensorRT).
- Cabe en GPU de consumo: sí, todas las variantes GPU caben en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT y NPU.
- Latencia y throughput: 871,4 items/s en fp16, 982,5 items/s en q4f16 y 964,8 items/s en q8f16, medidos en la RTX 4070 Ti. No hay cifras publicadas para fp8, int16 ni q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-ONNX (esta ficha) | 0,6 B | no disponible (base: 32 768) | ONNX multi-precisión | apache-2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 0,6 B | 32 768 | safetensors (PyTorch) | apache-2.0 | Hugging Face |
| Otras variantes ONNX del mismo modelo base | 0,6 B | no disponible | ONNX | apache-2.0 | no disponible |

La comparativa con modelos de embeddings de otros linajes (por ejemplo, familia BGE o E5) no está disponible en la información proporcionada, por lo que no se incluyen datos de rendimiento cruzado.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; solo embeddings.
- El autor no documenta los sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación no aplica directamente, pero la cuantización puede degradar la fidelidad de los embeddings; las variantes con pérdida de calidad fueron eliminadas, aunque no se detalla el umbral.
- La model card no especifica los idiomas soportados; los benchmarks solo cubren francés-inglés e inglés (squad-en).
- La longitud de contexto no se indica en esta conversión; debe verificarse en el modelo base antes de usarlo con textos largos.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; no hay evidencia de uso en producción.
- El tamaño del repositorio (5,1 GB) incluye todas las precisiones; descargar solo la variante necesaria requiere selección manual de archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-Embedding-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
