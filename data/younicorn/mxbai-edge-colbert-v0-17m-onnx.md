# Younicorn/mxbai-edge-colbert-v0-17m-ONNX

## Resumen

Younicorn/mxbai-edge-colbert-v0-17m-ONNX es una conversión a formato ONNX del modelo mixedbread-ai/mxbai-edge-colbert-v0-17m, un modelo de reranking basado en arquitectura ModernBERT con 17 millones de parámetros, desarrollado originalmente por Mixedbread AI. Este repositorio, publicado por el usuario Younicorn, empaqueta en un único espacio todas las precisiones numéricas del modelo original (fp16, fp8, int8, int16, mxfp4, q4, q4f16, q8f16 y una variante propia denominada yd-q4sf16) como grafos ONNX con pesos externos, de forma que cualquier runtime de ONNX Runtime puede cargarlos directamente.

El problema que resuelve es la portabilidad y el despliegue eficiente de un reranker ColBERT de muy bajo coste computacional en entornos heterogéneos: GPU, WebGPU, CPU, NPU, TensorRT y wasm. Al tratarse de un modelo de solo 17 millones de parámetros, las precisiones cuantizadas ocupan entre 11 MB y 56 MB, lo que permite ejecutarlo en dispositivos con recursos muy limitados. La relevancia actual radica en la demanda de componentes de recuperación y reranking ligeros que puedan integrarse en pipelines RAG y sistemas de búsqueda sin depender de infraestructura GPU pesada.

El repositorio no incluye la model card original de Mixedbread AI ni detalles sobre el entrenamiento; únicamente documenta las precisiones disponibles, sus métricas de calidad medidas sobre el conjunto reranking squad-en y sus requisitos de VRAM. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (modelo base mxbai-edge-colbert-v0-17m), reranker ColBERT |
| Parametros totales | 17 millones (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8), mxfp4, q4, q4f16, q8f16, yd-q4sf16 |
| Idiomas soportados | no disponible (el benchmark de calidad es reranking squad-en, en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,3 GB |
| Libreria | onnx |
| Modelo base | mixedbread-ai/mxbai-edge-colbert-v0-17m |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es mxbai-edge-colbert-v0-17m de Mixedbread AI, un reranker ColBERT construido sobre ModernBERT con 17 millones de parámetros. ColBERT emplea representaciones tardías (late interaction) por token, lo que permite calcular la relevancia entre consulta y documento mediante similitud MaxSim en lugar de una única puntuación de embedding. ModernBERT aporta una arquitectura transformer moderna con atención eficiente, aunque la información proporcionada no detalla la longitud de contexto ni la composición del corpus de entrenamiento.

Este repositorio concreto no documenta el proceso de entrenamiento del modelo base (número de tokens, dataset, RLHF/DPO), ya que su aportación es exclusivamente la conversión a ONNX. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demás precisiones y que no se publican; las variantes que perdían calidad fueron eliminadas y no se listan. La variante propia `yd-q4sf16` (Youni Dynamic) emplea 4,5 bits de media con cómputo en float16.

## Capacidades

- Reranking de pares consulta-documento mediante representaciones ColBERT con interacción tardía.
- Producción de puntuaciones de relevancia por token y agregación MaxSim.
- Ejecución en múltiples backends: GPU CUDA, WebGPU, CPU, NPU, TensorRT y wasm.
- Selección de precisión según el hardware: fp16 y q4f16 para GPU/WebGPU, int8 e int16 para NPU, mxfp4 para GPUs con soporte FP4, q4 para CPU/CUDA.
- Integración directa en programas ONNX Runtime en Python, C++, C# y transformers.js.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de reranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un modelo de embeddings, el reranker reordena los candidatos según relevancia usando similitud ColBERT; el tamaño de 17 M de parámetros permite ejecutarlo en cada consulta sin latencia apreciable.
- Búsqueda semántica en el navegador: las variantes fp16, q4f16 y q8f16 se ejecutan sobre WebGPU, lo que permite reranking del lado del cliente sin enviar consultas al servidor.
- Despliegue en CPU de bajo coste: las variantes q4 e int8 corren en CPU con ONNX Runtime, adecuadas para servicios con presupuesto de GPU nulo.
- Aceleración en NPU: las variantes int8 e int16 están orientadas a NPU, útiles en dispositivos edge con aceleradores neuronales dedicados.
- Inferencia en TensorRT: las variantes fp8, int8 y mxfp4 se ejecutan en TensorRT, apropiadas para entornos de producción con GPUs NVIDIA y requisitos de throughput.
- Aplicaciones wasm: la variante q8f16 se ejecuta en wasm y yd-q4sf16 en wasm cuando no hay MatMul a 8 bits, lo que habilita reranking en entornos JavaScript sin GPU.
- Evaluación y experimentación: al reunir todas las precisiones en un repositorio, facilita comparar calidad frente a coste entre cuantizaciones sobre el mismo modelo.

## Benchmarks y rendimiento

Los datos de la model card miden la calidad sobre el conjunto reranking squad-en con la métrica ndcg10 (mayor es mejor) y el rendimiento en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.

| Precision | Tamano | Ejecuta en | Calidad (ndcg10 squad-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 34 MB | GPU, WebGPU | 94,04 % | 43,2 items/s | 681 MB |
| fp8 | 17 MB | CUDA, TensorRT | 93,84 % | 37,1 items/s | 665 MB |
| int16 | 56 MB | NPU | 93,05 % | 0,8 items/s | 1.207 MB |
| int8 | 56 MB | NPU, TensorRT, CPU | 92,69 % | 21,5 items/s | 1.207 MB |
| mxfp4 | 28 MB | TensorRT (GPUs FP4) | 94,00 % | 41,0 items/s | 681 MB |
| q4 | 54 MB | CPU, CUDA | 93,95 % | 33,6 items/s | 1.205 MB |
| q4f16 | 28 MB | GPU, WebGPU | 93,89 % | 42,2 items/s | 675 MB |
| q8f16 | 30 MB | GPU, wasm | 94,05 % | 42,4 items/s | 677 MB |
| yd-q4sf16 | 11 MB | GPU, CPU, wasm | 94,64 % | 41,1 items/s | 659 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 659 MB y 681 MB para las variantes en GPU (fp16, fp8, mxfp4, q4f16, q8f16, yd-q4sf16); alrededor de 1.205-1.207 MB para q4, int8 e int16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las mediciones se realizaron en una RTX 4070 Ti de 12 GB. Las variantes fp8 e int8 requieren TensorRT; mxfp4 requiere GPUs con soporte FP4.
- Cabe holgadamente en GPU consumer: el modelo completo en fp16 ocupa 34 MB de pesos y 681 MB de VRAM, por lo que cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU para navegador; TensorRT; wasm; NPU mediante las variantes int8 e int16.
- Latencia y throughput: medidos en RTX 4070 Ti, entre 0,8 items/s (int16 en NPU) y 43,2 items/s (fp16 en GPU). La variante int16 destaca por su baja velocidad (0,8 items/s) pese a su tamaño.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa numérica fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Younicorn/mxbai-edge-colbert-v0-17m-ONNX | 17 M | no disponible | Apache 2.0 | ONNX |
| mixedbread-ai/mxbai-edge-colbert-v0-17m | 17 M | no disponible | Apache 2.0 | safetensors (no confirmado) |
| Alternativas de reranking | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye la model card original ni documentación sobre sesgos, datos de entrenamiento o evaluación multilingüe; los sesgos del modelo base no están caracterizados en la información disponible.
- Riesgo de alucinación no aplica directamente al ser un modelo de reranking, pero las puntuaciones de relevancia pueden ser imprecisas en dominios alejados de los datos de entrenamiento del modelo base.
- La calidad solo se ha medido sobre reranking squad-en (inglés); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La variante int16 presenta un throughput muy bajo (0,8 items/s) en las mediciones, lo que la hace inadecuada para cargas de producción de alto volumen pese a su orientación a NPU.
- Las variantes fp8, int8 y mxfp4 dependen de TensorRT y de hardware específico (GPUs con soporte FP4 para mxfp4), lo que limita su portabilidad.
- La variante yd-q4sf16 es una cuantización propia del autor (Youni Dynamic) sin documentación técnica detallada sobre su método más allá de "4,5 bits de media".
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la conversión ni verificar la fidelidad de las cuantizaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-17m-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-17m
