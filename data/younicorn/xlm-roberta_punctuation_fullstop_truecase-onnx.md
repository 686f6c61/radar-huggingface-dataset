# Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX

## Resumen

`Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX` es una conversión a ONNX del modelo `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, un modelo basado en XLM-RoBERTa especializado en restaurar puntuación, puntos finales y mayúsculas (truecasing) en texto sin formato. Lo publica el usuario Younicorn y su valor diferencial es que reúne en un único repositorio múltiples precisiones (fp16, int16, mxfp4, q4f16, q8, q8f16) exportadas a ONNX con pesos externos, de modo que cualquier runtime de ONNX (Python, C++, C#, transformers.js) puede cargarlas directamente sin depender de PyTorch.

El modelo resuelve un problema clásico de preprocesado y postprocesado de texto: transcripciones ASR, texto de OCR, subtítulos o entradas de usuario sin puntuar ni capitalizar. Al ser un encoder XLM-RoBERTa multilingüe, la tarea es de etiquetado por token (predicción de signos de puntuación y capitalización), no de generación autoregresiva, lo que lo hace muy rápido en inferencia. El repositorio ocupa 3,3 GB e incluye variantes cuantizadas desde 279 MB (q8) hasta 857 MB (int16).

La relevancia actual radica en la disponibilidad de versiones cuantizadas listas para CPU, GPU, WebGPU, WASM y NPU con métricas de fidelidad y velocidad publicadas por el autor, lo que facilita el despliegue en entornos de producción con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, base) |
| Parametros totales | no disponible (modelo base XLM-RoBERTa; el repo pesa 3,3 GB con todas las precisiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q4f16, q8 (int8 dinámico), q8f16 |
| Idiomas soportados | no disponibles (el modelo base es XLM-RoBERTa, multilingüe; benchmarks publicados en inglés y francés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas y sus características según la model card:

| Precision | Tamano | Ejecuta en | Calidad (punct_f1 fleurs-en / fleurs-fr) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 556 MB | GPU, CPU, WebGPU, WASM | 83,26 % / 88,87 % | 1877,8 texts/s (GPU) | 837 MB |
| int16 | 857 MB | NPU, CPU, WebNN, WASM | 83,62 % / 88,83 % | no disponible | no disponible |
| mxfp4 | 431 MB | TensorRT, CPU | 82,83 % / 88,29 % | no disponible | no disponible |
| q4f16 | 434 MB | GPU, CPU, WebGPU, WASM | 84,01 % / 86,34 % | 1772,8 texts/s (GPU) | 649 MB |
| q8 | 279 MB | CPU, WASM | 82,82 % / 87,77 % | 44,2 texts/s | 341 MB |
| q8f16 | 476 MB | GPU, CPU, WASM | 83,33 % / 88,72 % | 1766,0 texts/s (GPU) | 731 MB |

## Arquitectura y entrenamiento

El modelo subyacente es `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, construido sobre la arquitectura XLM-RoBERTa (encoder transformer multilingüe). La tarea es de etiquetado por token: restaurar signos de puntuación, puntos finales y mayúsculas sobre texto plano. Al ser un encoder bidireccional y no un modelo generativo, la inferencia es de una sola pasada por secuencia, lo que explica las velocidades publicadas (más de 1700 textos por segundo en GPU en las variantes fp16/q4f16/q8f16).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo ajuste con RLHF/DPO (poco habitual en un modelo de etiquetado). La innovación técnica del repositorio es la exportación a ONNX con múltiples precisiones y pesos externos, verificando fidelidad mediante similitud coseno frente al grafo float32 de referencia (que no se publica). Las precisiones que perdían calidad o no aportaban nada fueron eliminadas según el autor.

## Capacidades

- Restauración de puntuación en texto sin formato (signos de puntuación y puntos finales).
- Truecasing: restauración de mayúsculas y minúsculas correctas.
- Etiquetado por token multilingüe (heredado de XLM-RoBERTa; benchmarks publicados en inglés y francés).
- Ejecución en ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU según la precisión.
- No es un modelo generativo: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de visión, audio ni etiquetas think.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento de voz que devuelve texto sin puntuar ni capitalizar, el modelo restaura puntos, comas y mayúsculas en una sola pasada; su velocidad (más de 1700 textos/s en GPU con fp16) permite procesar lotes grandes en tiempo real.
- Limpieza de texto extraído por OCR: documentos escaneados suelen perder puntuación y mayúsculas; aplicar el modelo en CPU con q8 (279 MB, 44,2 textos/s) restaura legibilidad sin necesidad de GPU.
- Normalización de entradas de usuario en chats y formularios: texto escrito sin mayúsculas ni puntuación se normaliza antes de almacenarlo o mostrarlo, mejorando la calidad de los datos downstream.
- Generación de subtítulos: los subtítulos automáticos carecen de puntuación; el modelo la restaura para cumplir estándares de accesibilidad.
- Preprocesado para pipelines de NLP: antes de pasar texto a un modelo de clasificación o extracción, restaurar puntuación y mayúsculas mejora las señales de frontera de frase y entidades.
- Despliegue en navegador o edge: las variantes WASM/WebGPU (fp16, q4f16, q8f16) permiten ejecutar la restauración de puntuación en el cliente sin servidor, por ejemplo en editores web o extensiones.
- Procesamiento por lotes en servidores sin GPU: la variante q8 en CPU ofrece 44,2 textos/s con 341 MB de memoria, adecuada para tareas nocturnas de normalización de corpus.

## Benchmarks y rendimiento

Datos de calidad publicados por el autor (punct_f1 sobre fleurs-en y fleurs-fr) y velocidad medida en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | punct_f1 fleurs-en | punct_f1 fleurs-fr | Velocidad GPU | Memoria |
|---|---|---|---|---|
| fp16 | 83,26 % | 88,87 % | 1877,8 texts/s | 837 MB |
| int16 | 83,62 % | 88,83 % | no disponible | no disponible |
| mxfp4 | 82,83 % | 88,29 % | no disponible | no disponible |
| q4f16 | 84,01 % | 86,34 % | 1772,8 texts/s | 649 MB |
| q8 | 82,82 % | 87,77 % | 44,2 texts/s (CPU) | 341 MB |
| q8f16 | 83,33 % | 88,72 % | 1766,0 texts/s | 731 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: 837 MB en fp16, 731 MB en q8f16, 649 MB en q4f16 (medidos como memoria del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más).
- GPU recomendadas: cualquier GPU con CUDA para las variantes fp16/q4f16/q8f16; el autor midió en una RTX 4070 Ti (12 GB). mxfp4 requiere TensorRT. int16 está orientado a NPU/CPU/WebNN.
- Cabe en GPU de consumo: sí, todas las variantes GPU caben en GPUs consumer con menos de 1 GB de VRAM adicional; q8 funciona en CPU con 341 MB de memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN y NPU según la precisión.
- Latencia y throughput: 1877,8 texts/s (fp16, GPU), 1772,8 texts/s (q4f16, GPU), 1766,0 texts/s (q8f16, GPU), 44,2 texts/s (q8, CPU) según mediciones del autor en RTX 4070 Ti e i7-8700K.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` sería el equivalente en formato PyTorch/safetensors, pero no se han facilitado sus parámetros, contexto ni licencia más allá de la apache-2.0 heredada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX | no disponible (base XLM-RoBERTa) | no disponible | apache-2.0 | ONNX (6 precisiones) |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | no disponible | no disponible | apache-2.0 | no disponible |
| Alternativas de restauración de puntuación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un etiquetador de puntuación y truecasing; no genera texto ni mantiene conversaciones. No debe usarse para tareas generativas.
- No se dispone de información sobre sesgos del modelo base ni sobre el dataset de entrenamiento.
- Riesgo de alucinación de puntuación en textos con estructuras atípicas (listas, código, tablas) no representadas en el corpus de entrenamiento.
- La longitud de contexto no está documentada; textos muy largos pueden requerir fragmentación previa.
- Idiomas soportados no documentados explícitamente; los benchmarks solo cubren inglés y francés, aunque XLM-RoBERTa es multilingüe.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Las métricas de memoria son de carga ligera; en producción con lotes grandes o pools de memoria por defecto de ONNX Runtime el consumo será mayor.
- El grafo float32 de referencia no se publica; la fidelidad de las precisiones cuantizadas se mide por similitud coseno frente a él, no por comparación directa accesible.
- mxfp4 solo se ejecuta en TensorRT o CPU; no es portable a WebGPU/WASM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
