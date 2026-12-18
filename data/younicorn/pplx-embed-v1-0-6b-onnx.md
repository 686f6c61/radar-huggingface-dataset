# Younicorn/pplx-embed-v1-0.6b-ONNX

## Resumen

`Younicorn/pplx-embed-v1-0.6b-ONNX` es una colección de grafos ONNX cuantizados del modelo de embeddings `perplexity-ai/pplx-embed-v1-0.6b`, desarrollado originalmente por Perplexity AI y convertido a ONNX por el usuario Younicorn. El modelo base es un encoder bidireccional de la familia Qwen3 (etiquetado como `bidirectional_pplx_qwen3`) con unos 0,6 mil millones de parámetros, orientado a tareas de similitud de frases y recuperación de información (retrieval), evaluado en MTEB.

Su relevancia radica en que reúne en un único repositorio todas las precisiones de despliegue (fp16, int16, int8, q8, q4f16 y una cuantización dinámica propia llamada `yd-q4sf16`), permitiendo ejecutar el modelo en GPU, CPU, NPU, WebGPU y WASM sin reentrenamiento ni conversiones adicionales. La licencia MIT y el formato ONNX lo hacen especialmente atractivo para pipelines de búsqueda semántica en producción y para aplicaciones en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo transformer (familia Qwen3, `bidirectional_pplx_qwen3`) |
| Parametros totales | Aproximadamente 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico, q4f16 (4 bits + cómputo fp16), yd-q4sf16 (Youni Dynamic, 4,5 bits de media + cómputo fp16) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional derivado de la arquitectura Qwen3, adaptado por Perplexity AI para generar representaciones vectoriales de texto (feature-extraction). Al ser bidireccional, atiende a ambos lados de la secuencia en cada capa, lo que es habitual en modelos de embeddings y mejora la calidad de las representaciones frente a decoders causales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a ONNX de Younicorn no modifica la arquitectura, sino que exporta el grafo en múltiples precisiones y añade una cuantización dinámica propia (`yd-q4sf16`) que promedia 4,5 bits con cómputo en fp16. Las variantes que perdían calidad o no aportaban ventaja fueron descartadas, y los grafos fp32 de referencia no se publican. En el navegador, la ejecución con WebGPU requiere `onnxruntime-web` 1.30 o superior y la importación de `onnxruntime-web/webgpu`; la versión anterior del proveedor WebGPU no carga las capas de 8 bits de `yd-q4sf16` y produce salidas incorrectas en algunos grafos fp16.

## Capacidades

- Generación de embeddings de texto para similitud de frases y recuperación de información (pipeline `feature-extraction`).
- Evaluado en tareas de retrieval de MTEB (por ejemplo, `bitext-fr-en` y `squad-en`).
- Soporte multilingüe según la etiqueta `multilingual` del modelo base.
- Ejecución multiplataforma: GPU (CUDA), CPU, NPU, TensorRT, WebGPU, WebNN y WASM.
- Compatible con ONNX Runtime en Python, C++, C# y transformers.js.
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y `endpoints_compatible`.
- No dispone de generación de texto, tool calling, agentes, visión ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en producción: usar la variante `int8` o `q8` para indexar y consultar grandes corpus documentales con bajo consumo de memoria (505 MB y 496 MB respectivamente) y calidad de retrieval casi idéntica a fp32 (ndcg10 de 99,67 % y 99,83 % en `bitext-fr-en`).
- RAG (retrieval-augmented generation): integrar el modelo como retriever en pipelines de generación aumentada, aprovechando su compatibilidad con Text Embeddings Inference y endpoints compatibles.
- Similitud de frases multilingüe: calcular embeddings para deduplicación, clustering o recomendación de contenidos en varios idiomas gracias a su etiqueta multilingüe.
- Búsqueda en el navegador: desplegar la variante `q4f16` o `yd-q4sf16` con WebGPU/WASM para búsqueda semántica local sin servidor, con velocidades de más de 900 consultas por segundo en GPU (RTX 4070 Ti).
- Clasificación y filtrado de contenidos: usar los embeddings como características para modelos downstream de moderación o categorización.
- Despliegue en dispositivos con NPU o edge: emplear `int16` o `int8` en NPU/WebNN para inferencia en hardware de bajo consumo.
- Evaluación y benchmarking de sistemas de recuperación: comparar precisiones (fp16 frente a cuantizadas) para elegir el equilibrio calidad/memoria adecuado en cada entorno.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29; la fidelidad es la similitud coseno frente al grafo fp32):

| Precision | Tamano | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.201 MB | 99,88 % | 89,40 % | 903,1 queries/s (GPU) | 1.363 MB |
| int16 | 1.082 MB | 100,00 % | 89,26 % | No disponible | No disponible |
| int8 | 1.082 MB | 99,67 % | 89,06 % | 13,4 queries/s (CPU) | 505 MB |
| q8 | 614 MB | 99,83 % | 88,99 % | 15,5 queries/s (CPU) | 496 MB |
| yd-q4sf16 | 382 MB | 100,00 % | 89,27 % | 908,4 queries/s (GPU) | 611 MB |
| q4f16 | 568 MB | 100,00 % | 89,73 % | 925,2 queries/s (GPU) | 773 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 382 MB y 1.201 MB según la precisión (de `yd-q4sf16` a `fp16`), más el overhead del pool de memoria de ONNX Runtime.
- GPU recomendadas: cualquier GPU con CUDA para las variantes fp16 y q4f16; la model card reporta mediciones en una RTX 4070 Ti de 12 GB.
- Cabe holgadamente en GPU de consumo: sí, incluso en GPUs de gama media y en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU/WASM, versión 1.30 o superior), transformers.js, Text Embeddings Inference y TensorRT para int8.
- Latencia y throughput estimados: en GPU, entre 903 y 925 queries/s para fp16, q4f16 y yd-q4sf16; en CPU, entre 13,4 y 15,5 queries/s para int8 y q8. El resto de combinaciones no fue medido en sus condiciones propias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad retrieval (bitext-fr-en ndcg10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pplx-embed-v1-0.6b (base, fp32) | ~0,6 B | No disponible | Referencia (100 % por definición) | MIT | Hugging Face |
| pplx-embed-v1-0.6b-ONNX (este) | ~0,6 B | No disponible | 99,67 %–100,00 % según precisión | MIT | Hugging Face |
| Alternativas de embeddings de ~0,6 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de terceros para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; solo embeddings.
- La longitud máxima de contexto no está documentada en la información disponible; conviene verificarla en la model card del modelo base antes de usarlo con documentos largos.
- La lista concreta de idiomas soportados no está disponible; la etiqueta `multilingual` no garantiza cobertura homogénea en todos los idiomas.
- Las variantes cuantizadas introducen pequeñas pérdidas de calidad (por ejemplo, `int8` baja a 99,67 % en `bitext-fr-en` frente al 99,88 % de fp16); para aplicaciones sensibles conviene validar la precisión elegida.
- En navegador, usar `onnxruntime-web` anterior a 1.30 con WebGPU puede producir salidas incorrectas en grafos fp16 y no carga `yd-q4sf16`.
- El consumo de memoria real puede superar el indicado si se aumenta el batch o se usa el pool de memoria por defecto de ONNX Runtime.
- La licencia MIT permite uso comercial sin restricciones, pero el autor de la conversión no ofrece garantías sobre el modelo base; conviene revisar también la licencia de `perplexity-ai/pplx-embed-v1-0.6b`.
- Repositorio con pocas descargas (100) y sin likes: la conversión no cuenta aún con validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/pplx-embed-v1-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- MTEB: https://huggingface.co/spaces/mteb/leaderboard
