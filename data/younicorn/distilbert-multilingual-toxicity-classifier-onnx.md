# Younicorn/distilbert-multilingual-toxicity-classifier-ONNX

## Resumen

`Younicorn/distilbert-multilingual-toxicity-classifier-ONNX` es un paquete de grafos ONNX cuantizados del clasificador de toxicidad multilingüe `onnx-community/distilbert-multilingual-toxicity-classifier-ONNX`, publicado por el usuario Younicorn. Su propósito es ofrecer el mismo modelo de clasificación de texto en múltiples precisiones (fp16, fp8, int16, q8, mxfp4 y dos variantes dinámicas propias) dentro de un único repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) pueda cargar directamente la variante adecuada.

El modelo subyacente es un DistilBERT multilingüe ajustado para clasificación de toxicidad, con pipeline `text-classification` y salida de puntuación por texto. La aportación principal de este repositorio no es el modelo base sino el empaquetado de precisiones: reduce el tamaño desde 271 MB en fp16 hasta 86 MB en `yd-q4sf16`, manteniendo una fidelidad alta respecto al grafo float32 de referencia (cosine similarity superior al 93 % en las métricas de calidad reportadas para toxicidad en inglés y francés).

Es relevante ahora porque facilita el despliegue de filtros de moderación en entornos con recursos limitados, incluidos navegadores (WebGPU/WASM) y pasarelas de IA como gravitee-io ai-gateway, sin necesidad de infraestructura GPU dedicada. El repositorio ocupa 1,5 GB en total y acumula 81 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado), exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q4mf16 (4,85 bits de media), yd-q4sf16 (4,5 bits de media), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | en, ru, uk, de, es, am, zh, ar, hi, it, fr, he, ja, tt (14 idiomas) |
| Licencia | openrail++ |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 1,5 GB |
| Libreria | onnx |
| Pipeline | text-classification |
| Modelo base | onnx-community/distilbert-multilingual-toxicity-classifier-ONNX |
| Etiquetas adicionales | quantized, 4-bit precision, 8-bit precision, dynamic, toxicity, gravitee-io, ai-gateway, text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder destilado de BERT que reduce el número de capas respecto al modelo original manteniendo la representación contextual. El modelo está ajustado para clasificación de toxicidad multilingüe, con etiquetas de salida orientadas a detectar contenido tóxico en texto. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de este repositorio es el empaquetado multi-precisión con nombres de fichero `onnx/{component}_{precision}.onnx` y pesos externos adyacentes. Las variantes "Youni Dynamic" (`yd-q4mf16` y `yd-q4sf16`) son cuantizaciones dinámicas propias con 4,85 y 4,5 bits de media respectivamente y cómputo en float16. La variante `mxfp4` usa el formato OCP Microscaling (4-bit float en bloques de 32 con una escala compartida). El grafo float32 de referencia no se publica; las demás precisiones se construyen a partir de él y se midió su fidelidad como similitud coseno de las salidas frente a ese grafo de referencia.

## Capacidades

- Clasificación de texto para detección de toxicidad, con puntuación por texto de entrada.
- Soporte multilingüe en 14 idiomas: inglés, ruso, ucraniano, alemán, español, amárico, chino, árabe, hindi, italiano, francés, hebreo, japonés y tártaro.
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatibilidad con TensorRT y CUDA en las variantes fp8 y mxfp4.
- Compatibilidad con NPU, CPU, WebNN y WASM en la variante int16.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; el modelo es exclusivamente de clasificación.

## Casos de uso

- Moderación de comentarios en plataformas web: el modelo clasifica cada mensaje entrante y devuelve una puntuación de toxicidad; la variante `q8` (136 MB, 116,3 textos/s en CPU) permite filtrar en servidor sin GPU.
- Filtrado en el navegador: la variante `yd-q4sf16` (86 MB) o `fp16` (271 MB) se ejecuta con onnxruntime-web 1.30 o superior mediante WebGPU o WASM, de modo que la moderación ocurre en cliente antes de enviar el contenido.
- Pasarela de IA (ai-gateway): integración en gravitee-io ai-gateway para inspeccionar prompts y respuestas de otros modelos y bloquear contenido tóxico antes de que llegue al modelo generativo.
- Moderación multilingüe en comunidades internacionales: al cubrir 14 idiomas, un único modelo sirve para foros con usuarios en ruso, ucraniano, árabe, hindi, chino o japonés sin desplegar clasificadores por idioma.
- Clasificación por lotes en pipelines de datos: la variante `fp16` alcanza 3147,7 textos/s en GPU (RTX 4070 Ti), adecuada para etiquetar grandes volúmenes de texto en procesos offline.
- Despliegue en dispositivos sin GPU: la variante `int16` (413 MB) está pensada para NPU, CPU, WebNN y WASM, útil en portátiles o entornos edge.
- Inferencia acelerada con TensorRT: la variante `fp8` (136 MB, 2926,3 textos/s) reduce el consumo de memoria a 416 MB frente a los 513 MB de `fp16`, adecuada para servicios de baja latencia en GPU.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La métrica de calidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico), expresada como porcentaje de acierto en toxicidad en inglés y francés.

| Precision | Tamano | Ejecuta en | Calidad (toxicity-en / toxicity-fr) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 271 MB | GPU, CPU, WebGPU, WASM | 94,00 % / 94,00 % | 3147,7 textos/s (GPU) | 513 MB |
| fp8 | 136 MB | TensorRT, CUDA | 94,00 % / 94,00 % | 2926,3 textos/s | 416 MB |
| int16 | 413 MB | NPU, CPU, WebNN, WASM | 94,00 % / 94,00 % | no disponible | no disponible |
| q8 | 136 MB | CPU, WASM | 94,67 % / 93,33 % | 116,3 textos/s | 181 MB |
| yd-q4mf16 | 92 MB | GPU, CPU, WebGPU, WASM | 94,33 % / 94,67 % | 2825,3 textos/s (GPU) | 331 MB |
| yd-q4sf16 | 86 MB | GPU, CPU, WebGPU, WASM | 93,33 % / 94,67 % | 2890,6 textos/s (GPU) | 317 MB |
| mxfp4 | 208 MB | TensorRT, CPU | 93,33 % / 93,67 % | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; los valores vacíos no se midieron en las condiciones propias de esa precisión. La calidad de `mxfp4` se midió decodificando los mismos pesos a float16, porque ONNX Runtime 1.29 no tiene kernel para cómputo de 4-bit float en la máquina de pruebas. No se publican resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 317 MB y 513 MB en las variantes GPU (fp16, yd-q4sf16, yd-q4mf16); 416 MB en fp8; 181 MB en q8 en CPU.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia de las mediciones; variantes fp8 y mxfp4 orientadas a TensorRT y CUDA; mxfp4 pensada para GPU con cómputo FP4.
- Cabe en GPU consumer: sí, todas las variantes GPU caben en cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), ONNX Runtime Web 1.30 o superior con WebGPU o WASM, TensorRT, text-embeddings-inference.
- Latencia y throughput: 3147,7 textos/s en fp16 (GPU), 2926,3 textos/s en fp8, 2825,3 textos/s en yd-q4mf16, 2890,6 textos/s en yd-q4sf16, 116,3 textos/s en q8 (CPU).
- Requisito de versión: onnxruntime-web 1.30 o superior para WebGPU; la importación simple de onnxruntime-web mantiene el proveedor WebGPU antiguo, en el que las capas de 8 bits (yd-q4mf16, yd-q4sf16) no cargan y algunos grafos fp16 dan salidas incorrectas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (clasificadores de toxicidad multilingües) con parámetros, contexto, rendimiento, licencia y disponibilidad que permitan una comparativa rigurosa. La comparativa natural sería con el modelo base `onnx-community/distilbert-multilingual-toxicity-classifier-ONNX`, del que este repositorio es un repackaging multi-precisión, pero no se aportan sus cifras de rendimiento en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un clasificador de toxicidad entrenado sobre datos multilingües, es esperable que herede sesgos del dataset de entrenamiento, pero no se detallan.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero pueden existir falsos positivos y falsos negativos en la puntuación de toxicidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el modelo cubre 14 idiomas y no se garantiza el comportamiento en idiomas fuera de esa lista.
- Restricciones de licencia: OpenRAIL++ impone restricciones de uso (uso responsable y prohibiciones de usos dañinos), por lo que no es una licencia permisiva sin condiciones para uso comercial.
- Caveat de producción: la variante `mxfp4` no tiene kernel de cómputo 4-bit float en ONNX Runtime 1.29, por lo que su velocidad y memoria no están medidas; su calidad se midió con pesos decodificados a float16.
- Caveat de WebGPU: con la importación simple de onnxruntime-web (proveedor antiguo), las capas de 8 bits no cargan y algunos grafos fp16 producen salidas incorrectas; es necesario onnxruntime-web 1.30 o superior.
- Caveat de memoria: los valores de memoria son los del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir la métrica de fidelidad directamente desde el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distilbert-multilingual-toxicity-classifier-ONNX
- Modelo base: https://huggingface.co/onnx-community/distilbert-multilingual-toxicity-classifier-ONNX
