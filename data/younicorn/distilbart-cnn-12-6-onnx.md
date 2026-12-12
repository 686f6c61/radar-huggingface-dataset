# Younicorn/distilbart-cnn-12-6-ONNX

## Resumen

DistilBART CNN 12-6 ONNX es una exportación a formato ONNX del modelo de resumen `sshleifer/distilbart-cnn-12-6`, un BART destilado de 12 capas en el encoder y 6 en el decoder, afinado para resumen abstractivo de noticias. Lo publica el usuario Younicorn como un repositorio único que agrupa varias precisiones de los grafos ONNX (fp16, fp8, int16, q4f16 y q8f16), con los pesos externos en ficheros `.onnx_data` junto a cada grafo. El objetivo es facilitar el despliegue del modelo en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js), sin depender de PyTorch.

La relevancia práctica del artefacto es la portabilidad y la variedad de precisiones: permite elegir entre opciones orientadas a GPU y WebGPU (fp16, q4f16), a CUDA/TensorRT (fp8), a NPU (int16) o a wasm/GPU (q8f16), con métricas de velocidad y VRAM medidas por el autor en una RTX 4070 Ti de 12 GB con ONNX Runtime 1.29. Es un modelo pequeño y especializado: no es un LLM de propósito general, sino un resumidor de documentos con contexto limitado, por lo que su uso realista se restringe a tareas de summarization y pipelines de NLP clásicos.

El repositorio tiene 5,1 GB de tamaño total y no registra descargas ni likes en el momento de la consulta. La licencia es Apache 2.0, heredada del modelo base. No se dispone de información sobre idiomas soportados más allá de lo que se deduce del modelo base (entrenado principalmente en inglés para CNN/DailyMail).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART destilado, 12 capas encoder / 6 capas decoder) |
| Parametros totales | no disponible (el modelo base distilbart-cnn-12-6 ronda los 400M, no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BART estandar usa 1024 tokens de entrada, no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16 (4-bit pesos, compute fp16), q8f16 (8-bit pesos, compute fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un BART destilado para resumen: el encoder conserva 12 capas y el decoder se reduce a 6, lo que rebaja el coste computacional frente al BART completo manteniendo la arquitectura transformer encoder-decoder original. El entrenamiento del modelo base se realizó sobre el corpus CNN/DailyMail para la tarea de resumen abstractivo, con el objetivo de generar resúmenes a partir de noticias. No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset más allá de CNN/DailyMail, ni sobre si hubo RLHF o DPO.

La contribución técnica de este repositorio no está en el entrenamiento, sino en la exportación y cuantización: se publican grafos ONNX en varias precisiones construidos a partir de un grafo float32 de referencia (no publicado). El autor indica que las variantes que perdían calidad fueron descartadas y no listadas. Las precisiones cubren desde fp16 (1.612 MB) hasta q4f16 (757 MB), pasando por fp8 (615 MB), int16 (1.077 MB) y q8f16 (1.054 MB). No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de resumen abstractivo de textos, especialmente noticias y documentos largos.
- Generación de texto condicionada a una entrada (seq2seq), no generación libre conversacional.
- Ejecución en múltiples runtimes ONNX (Python, C++, C#, transformers.js) y en distintos backends de hardware (GPU, WebGPU, CUDA, TensorRT, NPU, wasm).
- Selección de precisión según el compromiso calidad/velocidad/VRAM: fp16 y q4f16 para GPU/WebGPU, fp8 para CUDA/TensorRT, int16 para NPU, q8f16 para GPU/wasm.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning ni modo thinking.
- No se documentan capacidades multilingües, de visión ni de audio.

## Casos de uso

- Resumen automático de noticias en un pipeline de medios: el modelo está afinado sobre CNN/DailyMail y genera resúmenes abstractivos de artículos; la variante fp16 ofrece rougeL de 33,05 % a 2,3 items/s en una RTX 4070 Ti, adecuada para procesar lotes de artículos en segundo plano.
- Resumen de documentación interna en aplicaciones de escritorio: la variante q4f16 (757 MB) cabe en GPUs de consumo y permite integrar el resumen en herramientas locales sin depender de la nube.
- Despliegue en el navegador con transformers.js: las variantes fp16 y q4f16 están pensadas para WebGPU, lo que permite resumir texto en el cliente sin enviar datos a un servidor.
- Procesamiento en dispositivos con NPU: la variante int16 (A16W8) está orientada a NPUs, útil en entornos de borde donde no hay GPU dedicada.
- Servicio de resumen de baja latencia en CUDA/TensorRT: la variante fp8 (W8A8, E4M3) está pensada para CUDA y TensorRT, con fidelidad a float32 de 0,994, apropiada para servir resúmenes con throughput alto.
- Generación de resúmenes en pipelines de NLP clásicos (extracción, clasificación, indexación): al ser un modelo seq2seq pequeño y portable, encaja como etapa de preprocesado en sistemas de búsqueda o análisis documental.
- Integración en aplicaciones C++ o C# mediante ONNX Runtime: el formato ONNX con pesos externos permite cargar el grafo directamente en entornos nativos sin dependencias de Python.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo que la precisión sea solo CPU. La calidad es la métrica propia de la tarea por dataset (menor es mejor para WER/MASE, mayor para el resto) o la fidelidad a float32 (similitud coseno de las salidas respecto al grafo float32 en entradas reales; 1 = idéntico).

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 1.612 MB | GPU, WebGPU | summary cnn-dailymail: rougeL 33,05 % | 2,3 items/s | 1.553 MB |
| fp8 | 615 MB | CUDA, TensorRT | fidelidad a float32 0,994 | no disponible | no disponible |
| int16 | 1.077 MB | NPU | fidelidad a float32 0,998 | no disponible | no disponible |
| q4f16 | 757 MB | GPU, WebGPU | summary cnn-dailymail: rougeL 33,58 % | 1,8 items/s | 939 MB |
| q8f16 | 1.054 MB | GPU, wasm | summary cnn-dailymail: rougeL 32,43 % | 2,4 items/s | 1.281 MB |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo; los datos anteriores son los únicos aportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia según las medidas del autor: 1.553 MB en fp16, 939 MB en q4f16 y 1.281 MB en q8f16; para fp8 e int16 no se publican cifras de VRAM.
- GPU recomendadas: el autor midió en una RTX 4070 Ti (12 GB); las variantes fp16 y q4f16 están orientadas a GPU y WebGPU, fp8 a CUDA y TensorRT, int16 a NPU y q8f16 a GPU y wasm.
- Cabe en GPU de consumo: sí, todas las precisiones medidas caben holgadamente en una RTX 4070 Ti y en GPUs con 4-8 GB de VRAM; q4f16 (939 MB de VRAM) es la opción más ligera medida.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; backends CUDA, TensorRT, WebGPU, NPU y wasm según la precisión.
- Latencia y throughput medidos por el autor: fp16 2,3 items/s, q4f16 1,8 items/s y q8f16 2,4 items/s; para fp8 e int16 no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad resumen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbart-cnn-12-6-ONNX | no disponible (base distilbart-cnn-12-6) | no disponible | rougeL 33,05 % (fp16) en cnn-dailymail | Apache 2.0 | ONNX, varias precisiones |
| sshleifer/distilbart-cnn-12-6 | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | PyTorch (modelo base) |
| facebook/bart-large-cnn | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | PyTorch |

No se dispone en la información proporcionada de datos de rendimiento de los modelos alternativos para establecer una comparación cuantitativa; la comparativa se limita a la disponibilidad de formatos y licencia.

## Limitaciones y advertencias

- Es un modelo especializado en resumen de noticias en inglés (CNN/DailyMail); no es un LLM de propósito general y su rendimiento fuera de esa tarea no está garantizado.
- No se documentan los idiomas soportados; el modelo base está orientado principalmente al inglés, por lo que el resumen en castellano puede degradarse.
- Riesgo de alucinación y de introducir información no presente en el texto original, inherente a los modelos de resumen abstractivo.
- Longitud de contexto no documentada; el modelo base BART está limitado a entradas relativamente cortas, lo que restringe el resumen de documentos muy largos sin truncado o segmentación.
- El repositorio no registra descargas ni likes y tiene fecha de creación futura en los metadatos (2026-12-12), lo que conviene verificar antes de usarlo en producción.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir exactamente las comparaciones de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Las cifras de velocidad y VRAM solo cubren las precisiones medidas (fp16, q4f16, q8f16); para fp8 e int16 no hay datos de rendimiento publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distilbart-cnn-12-6-ONNX
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
