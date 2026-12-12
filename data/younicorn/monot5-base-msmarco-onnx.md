# Younicorn/monot5-base-msmarco-ONNX

## Resumen

monot5-base-msmarco-ONNX es una conversión a formato ONNX del modelo castorini/monot5-base-msmarco, un reranker de pasajes basado en la arquitectura T5. El modelo original, desarrollado por el grupo Castorini (Universidad de Waterloo), se entrena para puntuar la relevancia de un pasaje respecto a una consulta, devolviendo la probabilidad de que el pasaje sea relevante. Esta versión ONNX la publica el usuario Younicorn y su valor principal es que empaqueta el mismo modelo en siete precisiones distintas dentro de un único repositorio, desde fp16 hasta cuantizaciones de 4 bits, lo que permite desplegarlo tanto en GPU como en CPU, NPU o WebGPU.

El modelo resuelve la segunda fase de un pipeline de recuperación de información (reranking), donde se reciben los candidatos de un retriever y se reordenan por relevancia. Al ser un T5-base, cuenta con unos 220 millones de parámetros y un contexto de entrada típico de 512 tokens, suficiente para concatenar consulta y pasaje. El repositorio tiene un tamaño de 2,4 GB porque incluye todos los grafos y sus pesos externos.

La relevancia actual de esta ficha radica en la portabilidad: al ofrecer grafos ONNX con pesos externos, cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin depender de PyTorch, lo que facilita el despliegue en entornos de producción heterogéneos y en el navegador mediante WebGPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (monoT5 para reranking) |
| Parámetros totales | no disponible (el modelo base T5-base tiene ~220 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base T5 usa 512 tokens) |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4bf16, q8 (int8 dinámico), yd-q4sbf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponibles |
| Licencia | other (base-model-licence, la del modelo base castorini/monot5-base-msmarco) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un T5-base adaptado a la tarea de reranking mediante la formulación monoT5: se construye una secuencia de entrada con la consulta y el pasaje y el modelo genera un token de salida cuya probabilidad se interpreta como la puntuación de relevancia. La arquitectura es un transformer encoder-decoder estándar, no un modelo generativo de propósito general. El modelo base castorini/monot5-base-msmarco se entrenó sobre datos de MS MARCO para la tarea de ranking de pasajes.

Esta versión ONNX no aporta entrenamiento nuevo: es una conversión de los pesos del modelo base a grafos ONNX en distintas precisiones. Según la model card, los grafos float32 son la referencia a partir de la cual se construyen los demás y no se publican. Las variantes que perdían calidad fueron eliminadas y no se listan. La cuantización `yd-q4sbf16` (Youni Dynamic) promedia 4,5 bits con cómputo en bfloat16.

## Capacidades

- Reranking de pasajes: puntúa la relevancia de un pasaje respecto a una consulta, devolviendo una probabilidad.
- Evaluación de calidad reportada sobre el conjunto reranking squad-en con métrica nDCG@10.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de GPU (CUDA, TensorRT), WebGPU, NPU y CPU según la precisión elegida.
- No es un modelo generativo de texto libre ni un chatbot: su salida es una puntuación de relevancia.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Reranking en pipelines de búsqueda: tras un retriever (BM25 o denso) que devuelve decenas de candidatos, el modelo reordena los pasajes por relevancia usando la precisión fp16 en GPU o q8 en CPU según el presupuesto de latencia.
- Búsqueda en el navegador: la variante fp16 con WebGPU permite ejecutar el reranker del lado del cliente en transformers.js, sin enviar consultas a un servidor.
- Sistemas de preguntas y respuestas sobre documentación: el reranker filtra los fragmentos recuperados antes de pasarlos a un modelo generativo, mejorando la precisión de las respuestas.
- Despliegue en CPU de bajo coste: la variante q8 (273 MB) permite montar un servicio de reranking en servidores sin GPU.
- Despliegue en NPU: la variante int16 (A16W8, 423 MB) está pensada para aceleradores con soporte de enteros de 16 bits.
- Evaluación comparativa de precisiones: el repositorio permite medir el compromiso entre calidad (nDCG@10 entre 95,22 % y 95,99 %) y tamaño (de 183 MB a 772 MB) para elegir la variante adecuada en producción.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la métrica nDCG@10 sobre el conjunto reranking squad-en, medida en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.

| Precisión | Tamaño | Calidad (nDCG@10) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 772 MB | 95,74 % | 9,4 items/s | 1.183 MB |
| fp8 | 206 MB | fidelidad a float32: 1,000 | no disponible | no disponible |
| int16 | 423 MB | 95,92 % | no disponible | no disponible |
| mxfp4 | 317 MB | 95,71 % | no disponible | no disponible |
| q4bf16 | 225 MB | 95,59 % | 9,5 items/s | 943 MB |
| q8 | 273 MB | 95,99 % | no disponible (CPU) | no disponible |
| yd-q4sbf16 | 183 MB | 95,22 % | 9,8 items/s | 901 MB |

La velocidad y la VRAM solo se miden en las condiciones propias de cada precisión; para mxfp4, fp8 e int16 no se reportan por requerir hardware FP4/FP8 o NPU. La fidelidad de fp8 se expresa como similitud coseno con la salida del grafo float32.

## Requisitos de hardware

- VRAM estimada: entre 901 MB (yd-q4sbf16) y 1.183 MB (fp16) en las variantes medidas en GPU.
- GPU recomendadas: RTX 4070 Ti (medida de referencia); cualquier GPU con soporte CUDA es apta para fp16, q4bf16 y yd-q4sbf16. fp8 requiere GPU con soporte FP8 y TensorRT; mxfp4 requiere GPU con soporte FP4.
- Cabe en GPU de consumo: sí, con menos de 1,2 GB de VRAM en las variantes medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para fp8 y mxfp4, CPU para q8, NPU para int16.
- Latencia y throughput: 9,4 items/s (fp16), 9,5 items/s (q4bf16) y 9,8 items/s (yd-q4sbf16) en la RTX 4070 Ti; sin datos para el resto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (nDCG@10 squad-en) | Licencia | Formato |
|---|---|---|---|---|---|
| monot5-base-msmarco-ONNX (esta ficha) | ~220 M (base) | no disponible | 95,22–95,99 % según precisión | other (base-model-licence) | ONNX |
| castorini/monot5-base-msmarco | ~220 M | no disponible | no disponible en esta información | other (base-model-licence) | PyTorch |
| Otros rerankers comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros rerankers comparables (por ejemplo, variantes de cross-encoders BERT) para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Es un modelo de reranking, no un generador: no debe usarse para generar texto, responder preguntas ni mantener conversaciones.
- La licencia es "other" y remite a la del modelo base castorini/monot5-base-msmarco; es necesario revisar esa licencia antes de cualquier uso comercial.
- No se documentan los idiomas soportados; el entrenamiento original en MS MARCO es predominantemente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las conversiones.
- Las cifras de velocidad y VRAM solo cubren tres precisiones; para fp8, int16 y mxfp4 no hay mediciones de rendimiento publicadas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de puntuaciones poco fiables fuera del dominio de entrenamiento (MS MARCO / SQuAD).
- No se especifican sesgos conocidos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/monot5-base-msmarco-ONNX
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco
- Licencia del modelo base: https://huggingface.co/castorini/monot5-base-msmarco
