# Younicorn/whisper-small-ONNX

## Resumen

whisper-small-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla openai/whisper-small, publicada por el usuario Younicorn. El repositorio empaqueta en un único artefacto varias precisiones del mismo grafo (fp16, fp8, int16, q8f16 y q4-gptq), de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los pesos directamente sin depender del stack de PyTorch. El modelo base es un transformer encoder-decoder de aproximadamente 244 millones de parámetros, entrenado por OpenAI para transcripción multilingüe, traducción al inglés y detección de idioma.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de un modelo nuevo. No hay entrenamiento adicional, fine-tuning ni cambios en la arquitectura; lo que aporta el autor es una matriz de cuantizaciones con métricas de fidelidad y velocidad medidas sobre una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. Para equipos que necesitan ejecutar Whisper small fuera de PyTorch —en el navegador vía WebGPU/WASM, en NPUs o en entornos C++ embebidos— el repositorio ofrece variantes listas para producción con cifras concretas de WER y consumo de VRAM.

El repositorio ocupa 2,8 GB, no tiene descargas ni likes en el momento de la consulta, y la licencia es Apache 2.0, heredada del modelo original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), exportado a grafos ONNX por componente |
| Parametros totales | Aproximadamente 244 M (heredados de openai/whisper-small; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Whisper small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8f16 (pesos 8 bits, computo fp16), q4-gptq |
| Idiomas soportados | No disponible en la informacion proporcionada; las metricas cubren fleurs-5, fleurs-en, fleurs-fr y waves-fr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small de OpenAI: un transformer encoder-decoder con atención completa, diseñado para recibir espectrogramas log-Mel de 30 segundos y generar tokens de texto de forma autorregresiva. El encoder procesa el audio y el decoder genera la transcripción condicionada por tokens de tarea e idioma. Esta publicación no modifica ni reentrena esa arquitectura: el autor exporta los grafos a ONNX por componente y genera variantes cuantizadas a partir de un grafo float32 de referencia que no se publica.

Las precisiones disponibles son fp16 (pesos y cómputo en float16), fp8 (E4M3 con pesos y activaciones de 8 bits, W8A8), int16 (activaciones int16 con pesos int8, A16W8), q8f16 (pesos de 8 bits con cómputo float16) y q4-gptq (cuantización de 4 bits con GPTQ). El autor indica que las variantes que perdían calidad fueron eliminadas y no se listan. No se detalla en la información disponible el dataset de calibración usado para las cuantizaciones, ni el proceso de exportación, ni la composición original del corpus de entrenamiento de Whisper small.

## Capacidades

- Transcripción de voz a texto en varios idiomas, con métricas reportadas sobre fleurs-en (WER 7,27 % en fp16 y q8f16) y fleurs-fr (WER 11,94 % en fp16, 11,83 % en q8f16).
- Transcripción de audio de larga duración: la variante long-fr reporta WER de 14,95 % en fp16 y 15,22 % en q8f16.
- Detección de idioma: la métrica language fleurs-5 alcanza un 100,00 % de acierto tanto en fp16 como en q8f16.
- Memoria y coherencia en audio con ruido o reverberación: la métrica memory waves-fr reporta valores de 3323,24 (fp16) y 3037,24 (q8f16).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, WebGPU y WASM.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio: la variante q8f16 ocupa 688 MB y corre a 21,8 veces tiempo real en una RTX 4070 Ti, lo que permite transcribir audio en segundo plano sin monopolizar la GPU.
- Subtitulado automático de vídeo en francés e inglés: los WER reportados (11,83 %–11,94 % en francés, 7,27 % en inglés) son suficientes para generar subtítulos revisables por un humano en pipelines de postproducción.
- Procesamiento de audio de larga duración: la métrica long-fr valida el comportamiento en ficheros extensos, útil para transcripción de podcasts, clases o entrevistas.
- Despliegue en el navegador con transformers.js: las variantes fp16 y q8f16 declaran compatibilidad con WebGPU y WASM, lo que permite transcripción local sin enviar audio a un servidor.
- Integración en aplicaciones C++ o C# nativas: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime sin necesidad de PyTorch ni de Python.
- Ejecución en NPU: la variante int16 (A16W8) está pensada para aceleradores neuronales, con fidelidad 1.000 respecto al grafo float32.
- Detección de idioma previa a un pipeline de traducción: el 100 % de acierto en fleurs-5 permite enrutar el audio al modelo de traducción adecuado.
- Prototipado con restricciones de VRAM: la variante q4-gptq ocupa 437 MB con fidelidad 0,972, adecuada para GPUs de gama baja o entornos con memoria muy limitada.

## Benchmarks y rendimiento

Métricas reportadas por el autor, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo que la precisión sea solo de CPU. La calidad se expresa como la métrica propia de cada tarea (menor es mejor en WER y MASE) o como fidelidad al float32 (similitud coseno, 1 = idéntico).

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 1.073 MB | fleurs-5: 100,00 % · waves-fr: 3323,24 · fleurs-en WER 7,27 % · fleurs-fr WER 11,94 % · long-fr WER 14,95 % | 18,8x tiempo real | 3.138 MB |
| fp8 | 403 MB | fidelidad a float32: 0,975 | No medida | No medida |
| int16 | 637 MB | fidelidad a float32: 1,000 | No medida | No medida |
| q8f16 | 688 MB | fleurs-5: 100,00 % · waves-fr: 3037,24 · fleurs-en WER 7,27 % · fleurs-fr WER 11,83 % · long-fr WER 15,22 % | 21,8x tiempo real | 2.845 MB |
| q4-gptq | 437 MB | fidelidad a float32: 0,972 | No medida | No medida |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM medida en RTX 4070 Ti: 3.138 MB en fp16 y 2.845 MB en q8f16, incluyendo el grafo y los pesos externos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 y q8f16; la variante fp8 requiere hardware con soporte FP8 (CUDA o TensorRT); la variante int16 está orientada a NPUs.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (RTX 3050, RTX 4060, RTX 4070 Ti, etc.).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, WebGPU (navegador) y WASM; la variante q8f16 declara compatibilidad con wasm.
- Rendimiento medido: 18,8x tiempo real en fp16 y 21,8x tiempo real en q8f16 sobre RTX 4070 Ti. No hay cifras de latencia ni throughput en otras GPU o en CPU.
- No se dispone de cifras de VRAM ni velocidad para fp8, int16 y q4-gptq, según indica el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-small-ONNX | ~244 M (heredado) | No disponible | ONNX (fp16, fp8, int16, q8f16, q4-gptq) | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-small | ~244 M | Ventanas de 30 s de audio | PyTorch (safetensors/bin) | Apache 2.0 | Hugging Face, ampliamente usado |
| Variantes comunitarias ONNX de Whisper small | ~244 M | Ventanas de 30 s de audio | ONNX | Apache 2.0 | Múltiples repositorios en Hugging Face |

La ventaja de esta publicación frente a openai/whisper-small es la disponibilidad de grafos ONNX con varias precisiones y métricas de fidelidad y velocidad declaradas; su desventaja es la ausencia de tracción (0 descargas, 0 likes) y de validación externa. No se dispone de datos de benchmarks comparativos con otras variantes ONNX en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de conversión, no un modelo nuevo: no hay entrenamiento, fine-tuning ni mejoras de calidad respecto a openai/whisper-small; los sesgos y errores del modelo original se heredan íntegramente.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las métricas de fidelidad ni auditar la cuantización.
- No se detalla el dataset de calibración de las cuantizaciones fp8, int16 y q4-gptq; la fidelidad coseno (0,972–1,000) no garantiza que el WER se mantenga en todos los dominios.
- Las métricas de WER solo cubren inglés y francés; no hay datos para el resto de idiomas que soporta Whisper small.
- Las cifras de velocidad y VRAM se midieron únicamente en una RTX 4070 Ti; no hay datos para CPU, NPU ni otras GPU.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios largos o habla no nativa; no se documenta ningún mecanismo de mitigación en esta publicación.
- El repositorio tiene 0 descargas y 0 likes, sin validación de la comunidad; conviene verificar los grafos antes de usarlos en producción.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- La fecha de creación del repositorio (2026-12-12) es posterior a la consulta, lo que sugiere un posible error de metadatos; conviene verificar la integridad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-small-ONNX
- Modelo base: https://huggingface.co/openai/whisper-small
