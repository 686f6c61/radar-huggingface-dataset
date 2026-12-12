# Younicorn/distilbart-xsum-12-6-ONNX

## Resumen

Distilbart-xsum-12-6-ONNX es una conversión a formato ONNX del modelo sshleifer/distilbart-xsum-12-6, un modelo de resumen abstractivo de tipo BART destilado y afinado sobre el corpus XSum. Lo desarrolla el usuario Younicorn, que publica en un único repositorio los grafos ONNX en varias precisiones (fp16, fp8, int16, q4f16, q8 y una cuantización propia denominada yd-q4sf16). El modelo resuelve la tarea de generar resúmenes de una sola frase a partir de artículos de noticias, con un enfoque muy extractivo y de alta compresión propio de XSum.

La relevancia de esta ficha no está en el modelo base, que es un destilado de BART de tamaño moderado y ya conocido, sino en el empaquetado: ofrece variantes cuantizadas listas para ejecutarse con ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, NPU o CPU, con pesos externos adjuntos. El repositorio ocupa 4,9 GB e incluye las métricas de calidad y velocidad medidas por el autor sobre una RTX 4070 Ti.

No se dispone de información sobre el pipeline declarado, los idiomas soportados ni el número exacto de parámetros en la información proporcionada; el modelo base es un DistilBART de 12 capas en encoder y 6 en decoder, del que se puede inferir la arquitectura, pero no se confirman aquí los recuentos de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo BART destilado (DistilBART, 12 capas encoder / 6 capas decoder segun el nombre del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8 E4M3), int16 (A16W8), q4f16, q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es sshleifer/distilbart-xsum-12-6, un BART destilado con 12 capas en el encoder y 6 en el decoder, afinado sobre el corpus XSum para resumen abstractivo de una sola frase. La destilación reduce el coste computacional respecto al BART-large original manteniendo el esquema encoder-decoder con atención completa. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La aportación de este repositorio es la exportación a ONNX en múltiples precisiones, con los grafos organizados como `onnx/{componente}_{precision}.onnx` y pesos externos al lado. El autor indica que las variantes que perdían calidad fueron eliminadas y que los grafos float32 de referencia no se publican. La variante yd-q4sf16 es una cuantización propietaria del autor que promedia 4,5 bits y usa cómputo en float16.

## Capacidades

- Generación de resúmenes abstractivos de una sola frase, orientados al estilo XSum (muy compresivos y frecuentemente extractivos).
- Ejecución en ONNX Runtime desde Python, C++, C# y transformers.js.
- Despliegue en GPU, WebGPU, NPU (variante int16) y CPU (variante q8).
- Cuantizaciones con pesos externos que permiten cargar el grafo sin embeber los tensores en el archivo ONNX.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Resumen de noticias en pipelines de medios: el modelo está afinado sobre XSum, por lo que genera titulares y sumarios de una frase a partir de artículos largos, adecuado para alimentar portadas o boletines automáticos.
- Generación de resúmenes en el navegador con transformers.js y WebGPU: la variante fp16 o q4f16 permite ejecutar el modelo en cliente sin enviar el texto a un servidor.
- Procesamiento por lotes en CPU con la variante q8: útil para resumir grandes volúmenes de documentos en servidores sin GPU, sacrificando velocidad pero manteniendo una calidad de rougeL en torno al 22,35 % en cnn-dailymail según el autor.
- Integración en aplicaciones .NET o C++ mediante ONNX Runtime: el formato ONNX con pesos externos simplifica el despliegue en entornos empresariales donde no se quiere depender de PyTorch.
- Resumen de actas, correos o hilos de soporte en sistemas con restricciones de memoria: la variante yd-q4sf16 ocupa 678 MB y requiere unos 1.043 MB de VRAM, por lo que cabe en GPUs de gama media y en entornos embebidos.
- Prototipado rápido de funcionalidades de resumen en productos internos: al estar disponible en varias precisiones en un mismo repositorio, se puede comparar calidad y coste sin cambiar de modelo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo en las precisiones solo CPU. La calidad se mide con rougeL sobre cnn-dailymail (mayor es mejor) o con fidelidad al grafo float32 (coseno, 1 = idéntico).

| Precision | Tamano | Entorno | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 1.304 MB | GPU, WebGPU | rougeL 22,32 % | 5,3 items/s | 1.553 MB |
| fp8 | 513 MB | CUDA, TensorRT | fidelidad 0,995 | no disponible | no disponible |
| int16 | 975 MB | NPU | fidelidad 0,998 | no disponible | no disponible |
| q4f16 | 729 MB | GPU, WebGPU | rougeL 23,77 % | 4,8 items/s | 1.139 MB |
| q8 | 707 MB | CPU | rougeL 22,35 % | no disponible | no disponible |
| yd-q4sf16 | 678 MB | GPU, CPU, wasm | rougeL 23,69 % | 5,7 items/s | 1.043 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo está orientado exclusivamente a resumen.

## Requisitos de hardware

- VRAM estimada: entre 1.043 MB (yd-q4sf16) y 1.553 MB (fp16) según las mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las variantes cuantizadas; RTX 4070 Ti o superior para las mediciones publicadas. La variante fp8 requiere hardware compatible con FP8 (por ejemplo, GPUs Hopper o Ada con soporte TensorRT).
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de gama media y baja; la variante q8 está pensada para CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU para navegador, TensorRT para fp8 y NPU para int16.
- Latencia y throughput: 5,3 items/s en fp16, 4,8 items/s en q4f16 y 5,7 items/s en yd-q4sf16 sobre RTX 4070 Ti; no hay datos de latencia para el resto de precisiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad resumen | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/distilbart-xsum-12-6-ONNX | no disponible (DistilBART 12/6) | no disponible | rougeL 22,32-23,77 % en cnn-dailymail | apache-2.0 | ONNX multi-precision |
| sshleifer/distilbart-xsum-12-6 | no disponible (DistilBART 12/6) | no disponible | no disponible en esta ficha | apache-2.0 | PyTorch safetensors |
| sshleifer/distilbart-cnn-12-6 | no disponible (DistilBART 12/6) | no disponible | no disponible en esta ficha | apache-2.0 | PyTorch safetensors |
| facebook/bart-large-xsum | no disponible (BART-large) | no disponible | no disponible en esta ficha | apache-2.0 | PyTorch safetensors |

La comparativa se limita a la familia BART/DistilBART porque no se dispone de datos de benchmarks de alternativas en la información proporcionada. La diferencia principal de esta ficha frente a los originales es el empaquetado ONNX multi-precision y la cuantización propia del autor.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en resumen; no es adecuado para generación abierta, código, matemáticas ni diálogo.
- El estilo XSum produce resúmenes muy compresivos y a menudo extractivos, con riesgo de omitir matices o introducir frases no presentes en el original.
- No se documentan los idiomas soportados; el modelo base está entrenado principalmente en inglés, por lo que el rendimiento en castellano es incierto.
- No se dispone de información sobre sesgos del modelo base ni sobre evaluaciones de robustez.
- La variante fp8 requiere hardware compatible con FP8; la int16 está pensada para NPU y puede no ejecutarse en GPU convencional.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distilbart-xsum-12-6-ONNX
- Modelo base: https://huggingface.co/sshleifer/distilbart-xsum-12-6
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
