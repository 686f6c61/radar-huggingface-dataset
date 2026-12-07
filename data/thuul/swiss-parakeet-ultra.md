# Thuul/swiss-parakeet-ultra

## Resumen

Swiss Parakeet Ultra es un modelo de reconocimiento automático del habla (ASR) especializado en suizo alemán, desarrollado por Thuul y publicado en Hugging Face. Se trata de un fine-tuning del checkpoint Moondream Parakeet Ultra, que a su vez deriva de NVIDIA Parakeet TDT 0.6B v3. El modelo transcribe audio en suizo alemán, alemán estándar, francés, italiano e inglés, con la particularidad de que el habla en suizo alemán se transcribe como texto en alemán estándar, no como transcripción dialectal.

La relevancia del modelo radica en su enfoque específico para el mercado suizo: un único modelo que cubre las cuatro lenguas nacionales más el inglés, con un rendimiento notablemente superior en suizo alemán parlamentario (7,2 errores por cada 100 palabras frente a 21,9 del Parakeet v3 original). El modelo usa la arquitectura Parakeet TDT (Token-and-Duration Transducer) con aproximadamente 627 millones de parámetros y se distribuye en múltiples formatos: safetensors para Transformers, ONNX para navegador con WebGPU, Core ML para Apple Silicon y sherpa-onnx.

La versión publicada incluye exportaciones optimizadas para ejecución en el dispositivo: en navegador con WebGPU (25-50× tiempo real en un MacBook Pro M4 Max) y en Apple Silicon con Core ML (más de 25× tiempo real, hasta 100×). Esto permite transcripción local sin enviar audio a servidores externos, un aspecto relevante para aplicaciones con requisitos de privacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), basada en NVIDIA Parakeet TDT 0.6B v3 |
| Parámetros totales | 627.057.286 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 15 segundos en Core ML) |
| Tipos de cuantización | fp32 (safetensors), fp16 (ONNX), int8 (ONNX), Core ML compilado, int8 (sherpa-onnx) |
| Idiomas soportados | gsw (suizo alemán), de, en, fr, it |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX, Core ML, sherpa-onnx |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Parakeet TDT (Token-and-Duration Transducer) de NVIDIA, un modelo transducer que predice conjuntamente tokens y duraciones, lo que permite decodificación no autorregresiva y un rendimiento eficiente. El checkpoint base es NVIDIA Parakeet TDT 0.6B v3, sobre el que Moondream produjo Parakeet Ultra, y Thuul realizó un fine-tuning adicional para suizo alemán dando lugar a Swiss Parakeet v5.

El fine-tuning y la evaluación se realizaron con grabaciones SPC_R del Grosser Rat (parlamento cantonal de Berna). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición exacta del dataset más allá de esta referencia. El modelo transcribe suizo alemán como alemán estándar, lo que implica que el entrenamiento se orientó a la traducción implícita durante la transcripción.

Una innovación destacable es la disponibilidad de exportaciones optimizadas para múltiples runtimes: ONNX con precisión completa, media y 8 bits para WebGPU y CPU; Core ML compilado con ventana de 15 segundos para Apple Neural Engine; y sherpa-onnx con exportación transducer de 8 bits. Las pruebas de fidelidad indican que el encoder ONNX en media precisión produce la transcripción idéntica en 198 de 200 clips respecto a PyTorch, el encoder Core ML en 194 y el encoder ONNX de 8 bits en 158 (aproximadamente 0,3 errores más por cada 100 palabras).

## Capacidades

- Transcripción de voz a texto en suizo alemán, alemán estándar, francés, italiano e inglés.
- Transcripción de habla en suizo alemán como texto en alemán estándar (no transcripción dialectal).
- Ejecución en navegador con WebGPU mediante exportación ONNX, manteniendo el audio en el dispositivo del usuario.
- Ejecución en Apple Silicon con Core ML, usando el Neural Engine para el encoder y liberando la GPU para otras tareas.
- Ejecución con sherpa-onnx mediante exportación transducer de 8 bits.
- Integración con Transformers mediante `AutoModelForTDT` y `AutoProcessor`.
- Compatibilidad con runtimes como parakeet.js, onnx-asr y FluidAudio.
- Diseñado para decodificación con límite de tokens por frame de audio (valor habitual 10) para evitar repeticiones en clips raros.

## Casos de uso

- Transcripción de reuniones en entornos suizos multilingües: el modelo cubre las cuatro lenguas nacionales más el inglés en un único checkpoint, lo que simplifica pipelines de actas para empresas con equipos mixtos.
- Subtitulado y documentación de sesiones parlamentarias: el fine-tuning específico sobre SPC_R del Grosser Rat lo hace adecuado para transcribir debates cantonales en suizo alemán con una tasa de error baja (7,2 por 100 palabras).
- Notas de voz y entrevistas en movilidad: la exportación Core ML permite transcripción local en Apple Silicon a más de 25× tiempo real, adecuada para apps de grabación que procesan audio en el dispositivo.
- Aplicaciones web con privacidad reforzada: la exportación ONNX con WebGPU permite transcribir en el navegador sin enviar el audio a servidores, útil en sectores regulados (salud, legal, administración).
- Investigación lingüística y dialectología: permite comparar la salida en alemán estándar con el habla dialectal original, aunque el modelo no produce transcripción fonética del dialecto.
- Generación de actas y resúmenes posteriores: la salida en alemán estándar facilita el encadenamiento con modelos de lenguaje para resumen y extracción de acciones.
- Accesibilidad y documentación de contenido audiovisual: transcripción de entrevistas y material formativo en francés, italiano y alemán con calidad medida en FLEURS y VoxPopuli.

## Benchmarks y rendimiento

Errores reales por cada 100 palabras en conjuntos de test no vistos en entrenamiento (300 clips por conjunto). Las diferencias con la transcripción humana fueron evaluadas por un modelo de lenguaje; variantes de ortografía y formato no cuentan, y en suizo alemán una redacción distinta con el mismo significado tampoco cuenta.

| Conjunto de test | Parakeet v3 (original) | Parakeet Ultra | Swiss Parakeet v5 |
|---|---|---|---|
| Suizo alemán, parlamento cantonal de Berna (SPC_R) | 21,9 | 21,1 | 7,2 |
| Alemán, parlamento (VoxPopuli) | 8,2 | 7,5 | 7,7 |
| Alemán, habla leída (FLEURS) | 3,8 | 3,0 | 3,4 |
| Inglés, parlamento (VoxPopuli) | 5,8 | 5,4 | 5,5 |
| Inglés, habla leída (FLEURS) | 3,9 | 3,5 | 3,8 |
| Francés, parlamento (VoxPopuli) | 9,5 | 9,3 | 9,4 |
| Francés, habla leída (FLEURS) | 4,7 | 4,2 | 4,2 |
| Italiano, parlamento (VoxPopuli) | 15,6 | 14,6 | 17,2 |
| Italiano, habla leída (FLEURS) | 2,3 | 1,6 | 1,8 |

Frente a NVIDIA Parakeet v3, Swiss Parakeet v5 comete menos errores en ocho de los nueve conjuntos, con mejoras en cada idioma evaluado. La excepción es el italiano parlamentario (17,2 frente a 15,6). Frente a Moondream Parakeet Ultra, Swiss Parakeet v5 reduce los errores en suizo alemán de 21,1 a 7,2 por 100 palabras; Ultra lidera por hasta 0,4 errores en siete conjuntos y por 2,6 en italiano parlamentario.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 627 millones de parámetros, la inferencia en fp32 requiere aproximadamente 2,5 GB de pesos, y en fp16 alrededor de 1,3 GB, a lo que se suma el estado del decoder y del joint network.
- GPU recomendadas: no disponible una lista oficial; el modelo está pensado para ejecución en dispositivo (WebGPU, Core ML, sherpa-onnx) más que para GPUs de datacenter.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; la model card no detalla GPUs concretas.
- Opciones de despliegue: Transformers (`AutoModelForTDT`), ONNX Runtime con WebGPU o CPU, Core ML en Apple Silicon, sherpa-onnx, parakeet.js, onnx-asr, FluidAudio.
- Latencia y throughput: en MacBook Pro con M4 Max, 25-50× tiempo real en navegador con WebGPU; en Apple Silicon con Core ML, más de 25× tiempo real y hasta 100×. Cifras reportadas por Thuul y variables según grabación y configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Suizo alemán (SPC_R) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swiss Parakeet Ultra (v5) | 627 M | gsw, de, en, fr, it | 7,2 errores/100 palabras | cc-by-4.0 | Hugging Face, ONNX, Core ML, sherpa-onnx |
| Moondream Parakeet Ultra (base) | no disponible | no disponible | 21,1 errores/100 palabras | no disponible | Hugging Face |
| NVIDIA Parakeet TDT 0.6B v3 | 600 M | no disponible en la información | 21,9 errores/100 palabras | no disponible | Hugging Face |

## Limitaciones y advertencias

- El fine-tuning y la evaluación en suizo alemán usan exclusivamente grabaciones SPC_R del Grosser Rat de Berna; el rendimiento por dialecto, en conversación casual y en grabaciones con ruido no está medido.
- La salida en suizo alemán es alemán estándar, no una transcripción dialectal.
- El italiano recibió poco peso de entrenamiento y es más débil que en los modelos base en habla parlamentaria (17,2 frente a 15,6 errores por 100 palabras).
- Es necesario un decoder que limite el número de tokens por frame de audio (valor habitual 10; NeMo, parakeet.js, onnx-asr y FluidAudio lo hacen). Sin este límite, el modelo puede repetir una palabra muchas veces en clips raros. El `generate()` de Transformers en la versión 5.23 no tenía dicho límite para modelos TDT.
- Los modelos Core ML se verificaron solo en Mac, no dentro del paquete Swift de FluidAudio ni en un iPhone.
- El romanche (Rumantsch) quedó fuera del alcance de la evaluación.
- Licencia cc-by-4.0: permite uso comercial con atribución; conviene revisar los términos exactos para el caso de uso concreto.
- No se dispone de información sobre sesgos específicos del modelo más allá de las limitaciones de cobertura dialectal y de dominio mencionadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thuul/swiss-parakeet-ultra
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Dataset SPC_R (FHNW): https://huggingface.co/datasets/i4ds/spc_r
- FluidAudio (GitHub): https://github.com/FluidInference/FluidAudio
- Modelo Core ML de referencia FluidInference: https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml
