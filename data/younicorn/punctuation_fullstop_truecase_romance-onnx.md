# Younicorn/punctuation_fullstop_truecase_romance-ONNX

## Resumen

`punctuation_fullstop_truecase_romance-ONNX` es la conversión a ONNX del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_romance`, una herramienta de restauración de puntuación, puntos finales y mayúsculas (truecasing) para texto sin formato en seis lenguas romances: español, catalán, francés, portugués, italiano y rumano. El modelo original se distribuye bajo licencia Apache 2.0 y esta versión ONNX la mantiene, añadiendo grafos optimizados en múltiples precisiones para su despliegue en entornos muy diversos.

El problema que resuelve es habitual en pipelines de ASR (reconocimiento automático del habla), OCR y transcripción: el texto bruto llega sin puntuación ni mayúsculas, lo que degrada su legibilidad y su uso posterior en tareas de NLP. Este modelo reconstruye esos elementos en una sola pasada de generación texto-a-texto, con un coste computacional muy bajo (144 MB en fp32, 36 MB en q8 o fp8) y velocidades de miles de textos por segundo en GPU.

Su relevancia actual radica en que ofrece una solución multilingüe ligera y cuantizada, apta tanto para servidores con GPU como para navegador (WebGPU/WASM) o CPU, con seis precisiones publicadas en un mismo repositorio y métricas de fidelidad frente al grafo de referencia en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo texto-a-texto; detalles del transformer base no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | es, ca, fr, pt, it, ro |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_romance` (tipo de transformer, número de capas, dimensión, datos de entrenamiento o si hubo ajuste con RLHF/DPO). Lo que sí se documenta es la tarea: generación texto-a-texto para insertar puntuación, puntos finales y mayúsculas en texto sin formato, con etiqueta de pipeline `text2text-generation`.

La contribución específica de esta versión es la conversión a ONNX con seis precisiones optimizadas, generadas a partir de un grafo de referencia en float32. Cada precisión está pensada para un tipo de hardware: `fp32` y `fp16` para GPU, CPU, WebGPU y WASM; `fp8` para TensorRT y CUDA; `int16` para NPU, CPU, WebNN y WASM; `q8` para CPU y WASM; y `mxfp4` para GPUs con soporte de cómputo FP4 (OCP Microscaling, bloques de 32 con una escala compartida). El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Restauración de puntuación en texto sin formato (comas, puntos, signos de interrogación y exclamación).
- Inserción de puntos finales (fullstop) al final de oraciones.
- Truecasing: recuperación de mayúsculas y minúsculas correctas.
- Procesamiento multilingüe en seis lenguas romances: español, catalán, francés, portugués, italiano y rumano.
- Ejecución en múltiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatibilidad con navegador mediante `onnxruntime-web` 1.30 o superior (WebGPU) y WASM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento de voz que entrega texto sin puntuar ni capitalizar, el modelo restaura ambos elementos en una pasada, mejorando la legibilidad y la calidad de los subtítulos o actas generadas.
- Limpieza de texto extraído por OCR: documentos escaneados suelen perder puntuación y mayúsculas; el modelo las reconstruye antes de indexar o almacenar el contenido.
- Normalización previa a pipelines de NLP: tareas de análisis sintáctico, traducción automática o resumen se benefician de un texto correctamente puntuado y capitalizado como entrada.
- Procesamiento en navegador sin servidor: con las variantes `fp16` o `q8` y `onnxruntime-web`, la puntuación puede aplicarse en el cliente (por ejemplo, en un editor web o una herramienta de accesibilidad) sin enviar datos a un backend.
- Despliegue en dispositivos de borde o NPU: la variante `int16` (A16W8) está orientada a NPU, CPU, WebNN y WASM, útil en entornos con recursos limitados o sin GPU.
- Servicio de alto rendimiento en GPU: las variantes `fp16` y `fp8` alcanzan miles de textos por segundo en una RTX 4070 Ti, adecuadas para procesar lotes masivos de documentos o transcripciones en producción.
- Enriquecimiento de corpus multilingües: al cubrir seis lenguas romances, permite aplicar un único modelo a corpus mixtos en español, catalán, francés, portugués, italiano y rumano sin cambiar de pipeline.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad (punct_f1 en fleurs-fr, en %) y de rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (punct_f1, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 144 MB | 81.18 | 2396.8 textos/s (GPU) | 371 MB |
| fp16 | 72 MB | 81.18 | 3112.7 textos/s (GPU) | 291 MB |
| fp8 | 36 MB | 81.49 | 3350.4 textos/s | 232 MB |
| int16 | 87 MB | 81.20 | no disponible | no disponible |
| q8 | 36 MB | 81.65 | 128.9 textos/s (CPU) | 89 MB |
| mxfp4 | 44 MB | 83.34 | no disponible | no disponible |

Notas del autor: la fidelidad se mide como similitud coseno frente al grafo float32; la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; la calidad de `mxfp4` se midió decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel FP4 en la máquina de pruebas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 89 MB (q8 en CPU) y 371 MB (fp32 en GPU) según precisión y carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `mxfp4` está pensado para GPUs con cómputo FP4.
- Cabe en GPU de consumo: sí, con amplio margen; cualquier GPU con al menos 12 GB (y en la práctica muchas inferiores) puede ejecutar las variantes fp16 o fp8.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ para WebGPU y WASM, TensorRT para fp8 y mxfp4; también WebNN para int16.
- Latencia y throughput estimados: 2396.8 textos/s en fp32, 3112.7 en fp16 y 3350.4 en fp8 sobre RTX 4070 Ti; 128.9 textos/s en q8 sobre CPU (i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (punct_f1 fleurs-fr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| punctuation_fullstop_truecase_romance-ONNX (este) | no disponible | no disponible | 81.18 (fp32) / 83.34 (mxfp4) | Apache 2.0 | ONNX en 6 precisiones, HF |
| 1-800-BAD-CODE/punctuation_fullstop_truecase_romance | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base en HF |
| Otras alternativas de puntuación multilingüe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (restauración de puntuación y truecasing en lenguas romances).

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de esta conversión.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; al tratarse de una tarea de generación texto-a-texto, existe riesgo de insertar o alterar contenido, aunque la métrica punct_f1 sugiere un comportamiento controlado en francés.
- Cobertura lingüística limitada a seis lenguas romances (es, ca, fr, pt, it, ro); no se garantiza su comportamiento en otros idiomas.
- La calidad se ha medido únicamente en fleurs-fr; no hay métricas publicadas para el resto de idiomas.
- En navegador, la variante `fp16` con el import `onnxruntime-web` antiguo puede dar salidas incorrectas por su proveedor WebGPU anterior; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- `mxfp4` no tiene velocidad ni memoria medidas en las condiciones de prueba, y su calidad se obtuvo decodificando pesos a float16; requiere GPUs con soporte FP4 para aprovecharse realmente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base en caso de redistribución.
- El repositorio ocupa 0.6 GB por incluir todas las precisiones; en producción conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_romance-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_romance
