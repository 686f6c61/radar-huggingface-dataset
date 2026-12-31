# sbdhkfl/tts-speecht5-tiny

## Resumen
sbdhkfl/tts-speecht5-tiny es un ajuste fino (fine-tune) de Text-to-Speech (síntesis voz a partir de texto) derivado de microsoft/speecht5_tts, publicado por el usuario sbdhkfl el 31 de diciembre de 2026. Forma parte del proyecto Laptop AI Suite, una colección de diez modelos ligeros entrenados en un Intel i7-1260P con 16 GB de RAM y sin GPU CUDA, orientados a ejecutarse en CPU. El modelo resuelve el problema de la síntesis de voz en entornos sin GPU, con un empaquetado estándar de `transformers` (safetensors) y vocoder HiFi-GAN.

El repositorio tiene un tamaño aproximado de 0,6 GB y los metadatos del Hub indican 144.433.890 parámetros de pesos. La arquitectura subyacente es SpeechT5, un transformer de codificador-decodificador multitarea que combina embeddings de texto y espectrogramas acústicos para generar característi­cas mel antes de convertirlas en audio mediante un vocoder neuronal (HiFi-GAN). La licencia es MIT y el pipeline declarado es `text-to-speech`.

Es relevante ahora, más que por su calidad final, porque ejemplifica un flujo de entrenamiento reproducible en hardware portátil (CPU) con documentación completa de métricas y código de entrenamiento en GitHub. Sin embargo, el alcance del ajuste es de demostración: 32 filas de entrenamiento y 24 pasos de CPU, lo que limita considerablemente la fidelidad de la voz generada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SpeechT5 (transformer codificador-decodificador, text-to-speech) con vocoder HiFi-GAN |
| Parámetros totales | 144.433.890 (según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos safetensors en float32 probables; no se documenta cuantización) |
| Idiomas soportados | No disponible (el dataset de ajuste es inglés, LibriSpeech; no se declaran idiomas en el Hub) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Modelo base | microsoft/speecht5_tts |
| Vocoder | microsoft/speecht5_hifigan |
| Frecuencia de muestreo | 16.000 Hz (según el ejemplo de uso) |
| Speaker embedding | CMU ARCTIC x-vectors (jmk, vía Matthijs/cmu-arctic-xvectors) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `microsoft/speecht5_tts`: un transformer codificador-decodificador de SpeechT5 que convierte texto en características acústicas (spectrograma mel) y delega la síntesis final de forma de onda en el vocoder `microsoft/speecht5_hifigan`. La condición de hablante se inyecta mediante un vector de embedding x-vector, en este caso tomado del hablante `jmk` del corpus CMU ARCTIC (`spkrec-xvect/cmu_us_jmk_arctic-wav-arctic_a0219.npy`).

El ajuste fino se realizó sobre el dataset `hf-internal-testing/librispeech_asr_dummy` y los x-vectors de `Matthijs/cmu-arctic-xvectors`. Los datos de entrenamiento son mínimos y están documentados: 32 filas (`train_rows=32`), 24 pasos (`steps=24`), con una pérdida final (`final_loss`) de 0,9008. El tiempo total de entrenamiento fue de 230,4 segundos en CPU, generando una muestra de evaluación de 7,26 segundos. No se documenta temperatura de aprendizaje, tamaño de batch, ni uso de RLHF/DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades
- Síntesis de voz (text-to-speech) a partir de texto en inglés, generando audio a 16 kHz mediante SpeechT5 más vocoder HiFi-GAN.
- Condicionado de hablante mediante embedding x-vector (en el ejemplo de uso, la voz `jmk` de CMU ARCTIC).
- Ejecución en CPU sin GPU, compatible con librerías estándar de `transformers` y `safetensors`.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe, visión ni audio de entrada. No disponible.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso
- Pruebas de integración de pipelines TTS en CPU: usar el modelo como objeto de prueba en un entorno sin GPU para validar el flujo `SpeechT5Processor` + `SpeechT5ForTextToSpeech` + `SpeechT5HifiGan`, con la ventaja de que el repositorio ocupa unos 0,6 GB y no requiere CUDA.
- Prototipado y demostraciones de bajo coste: generar mensajes de audio cortos en aplicaciones educativas o de accesibilidad (avisos, lecturas breves) donde la prioridad es ejecutar en un portátil.
- Generación de audio de marcador de posición en pruebas de software: producir ficheros WAV temporales para validar reproductores, formatos de mezcla o pipelines de transcripción sin depender de servicios de pago.
- Investigación sobre ajuste fino con recursos mínimos: como referencia reproducible (24 pasos, 32 filas, 230,4 s en CPU) para estudiar cómo degrada la calidad con presupuestos de entrenamiento tan bajos.
- Evaluación comparativa de vocoders: mantener el backbone SpeechT5 fijo y sustituir o estudiar el efecto del vocoder HiFi-GAN en la fidelidad final del audio.
- Integración en sistemas embebidos o intérpretes de línea de comandos: por su tamaño reducido y dependencias estándar de `transformers`, puede incrustarse en herramientas de escritorio con presupuestos de memoria moderados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de entrenamiento (pérdida final de 0,9008, 24 pasos, 230,4 segundos de entrenamiento en CPU) y una muestra de evaluación de 7,264 segundos de duración; no hay datos de MMLU, HumanEval, GSM8K ni de inteligibilidad objetivo como MOS o WER.

## Requisitos de hardware
- VRAM estimada: el modelo no requiere GPU; con 144,4 M de parámetros en float32 los pesos ocupan aproximadamente 0,58 GB, más el vocoder HiFi-GAN. En CPU, el requisito es RAM suficiente (la suite se entrenó en un i7-1260P con 16 GB).
- GPU recomendadas: no aplica; puede ejecutarse en cualquier CPU x86 o ARM moderna. En GPU funcionaría en cualquier tarjeta con al menos ~1 GB de memoria (GTX 1050, RTX 3050, RTX 4090, A100, H100), aunque no es el objetivo del modelo.
- Cabe en GPU consumer: sí, con holgura (manteniendo en consideración que el vocoder reduce el requisito de memoria frente a modelos de mayor tamaño).
- Opciones de despliegue: `transformers` en Python (flujo documentado), exportación a ONNX no documentada, vLLM/llama.cpp/Ollama no aplicables por tratarse de un modelo de audio y no de texto. Compatible con `endpoints_compatible` del Hub.
- Latencia y throughput: no disponibles. Como referencia, una muestra de 7,264 s se generó en un entorno de CPU de 24 pasos de entrenamiento, pero no se publica la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| sbdhkfl/tts-speecht5-tiny | 144,4 M | No disponible | MIT | Fine-tune TTS en CPU (32 filas, 24 pasos) | Hub, 0 descargas |
| microsoft/speecht5_tts | No disponible (modelo base) | No disponible | MIT (según el modelo base) | TTS corpus amplio, vocoder HiFi-GAN | Hub, ampliamente usado |
| microsoft/speecht5_hifigan | No disponible | No aplica | MIT | Vocoder neuronal | Hub |
| Voces neuronales comerciales (p. ej. servicios TTS) | No disponible | No disponible | Propietaria | TTS calidad producción | API/cloud |

La comparativa cuantitativa de rendimiento no está disponible, al no haberse publicado métricas de benchmark ni evaluaciones de inteligibilidad (MOS/WER) para este modelo.

## Limitaciones y advertencias
- Calidad de voz limitada por construcción: modelo de demostración entrenado con 32 filas de LibriSpeech dummy y 24 pasos, con pérdida final de 0,9008. La model card recomienda evaluar la calidad con textos propios.
- Dataset de entrenamiento de tipo dummy (`hf-internal-testing/librispeech_asr_dummy`), no representativo de un corpus de producción.
- Idioma: no se declaran idiomas en el Hub; el ajuste es en inglés y el condicionamiento de hablante usa un único x-vector (`jmk`), por lo que la generalización a otros hablantes y a otros idiomas no está verificada.
- Riesgo de alucinación y artefactos acústicos: en TTS de bajo entrenamiento, el decodificador puede producir desviaciones de pronunciación o silencios incorrectos; no se documenta evaluación objetiva.
- Restricciones de licencia: licencia MIT; no se documentan restricciones de uso comercial añadidas, pero deben revisarse las condiciones del modelo base `microsoft/speecht5_tts` y del prompt x-vector de CMU ARCTIC antes de su uso en producción.
- Sesgos del hablante: el embedding x-vector de CMU ARCTIC (`jmk`) introduce sesgo de voz y acento específicos; no se documenta cobertura de hablantes.
- Estado de uso: 0 descargas y 0 likes en el Hub (creado y actualizado el 31 de diciembre de 2026), lo que advierte de la ausencia de validación comunitaria.
- Compatibilidad de inferencia: requiere el vocoder `microsoft/speecht5_hifigan` y la descarga externa del fichero `spkrec-xvect.zip` del dataset `Matthijs/cmu-arctic-xvectors`; no es un paquete autocontenido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sbdhkfl/tts-speecht5-tiny
- Repositorio del proyecto: https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
- X-vectors de hablante: https://huggingface.co/datasets/Matthijs/cmu-arctic-xvectors
