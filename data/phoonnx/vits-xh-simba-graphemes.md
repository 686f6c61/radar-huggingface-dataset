# Phoonnx/vits-xh-simba-graphemes

## Resumen

vits-xh-simba-graphemes es una voz de síntesis de voz (text-to-speech) para el idioma xhosa (código ISO `xh`), publicada por Phoonnx a partir del modelo UBC-NLP/Simba-TTS-xho desarrollado por UBC-NLP. El modelo original se ha convertido a formato ONNX para su uso con la librería phoonnx, un motor de TTS ligero orientado a asistentes de voz y despliegues en dispositivos de recursos limitados.

La arquitectura es VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) en su variante implementada en transformers, con una única hablante y una frecuencia de muestreo de 16 kHz. El modelo consume directamente los caracteres del texto (grafemas) sin fonemizador intermedio, lo que simplifica el pipeline pero limita el control fonético.

El repositorio incluye pesos en fp32 (114,3 MB de grafo) y copias int8 (38,5 MB) generadas con cuantización dinámica de onnxruntime. Es relevante para proyectos que necesitan TTS en xhosa dentro del ecosistema OVOS/Mycroft, aunque su licencia efectiva restringe el uso comercial por herencia del modelo base MMS-TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (transformers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | fp32, int8 (cuantizacion dinamica con onnxruntime 1.32.0, pesos QInt8) |
| Idiomas soportados | xhosa (`xh`) |
| Licencia | CC BY 4.0 (con restriccion de uso comercial por herencia de MMS-TTS, CC BY-NC 4.0) |
| Formato de pesos | ONNX (`.onnx` fp32 e `_int8.onnx`) |
| Frecuencia de muestreo | 16000 Hz |
| Hablantes | 1 |
| Entrada de texto | Caracteres (grafemas), sin fonemizador |
| Puntuacion | No registrada en la config; phoonnx elimina la puntuacion antes de sintetizar |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema end-to-end de TTS que combina un encoder de texto, un prior variacional, un decoder basado en flujo normalizador y un discriminador adversarial multiperiodo durante el entrenamiento. La implementación concreta es la disponible en la librería transformers, adaptada por UBC-NLP para xhosa. La entrada es directamente la secuencia de caracteres del texto, sin fonemizador, lo que constituye una decisión de diseño deliberada para simplificar el despliegue en idiomas con recursos limitados.

El entrenamiento se realizó sobre el dataset UBC-NLP/SimbaBench. El modelo original UBC-NLP/Simba-TTS-xho fue afinado por UBC-NLP a partir de MMS-TTS (facebook/mms-tts), un sistema multilingüe de Meta. No se dispone de información sobre el número de tokens, horas de audio, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a ONNX realizada por TigreGotico no altera los pesos; las copias int8 sí los cuantizan dinámicamente.

## Capacidades

- Síntesis de voz en xhosa a partir de texto escrito en grafemas.
- Generación de audio a 16 kHz en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Ejecución en CPU sin GPU, con grafos ONNX de 114,3 MB (fp32) o 38,5 MB (int8).
- Integración con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Soporte de cuantización int8 para despliegues con restricciones de memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente TTS).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al xhosa.

## Casos de uso

- Asistentes de voz para xhosa en OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar esta voz en `mycroft.conf` y sintetizar respuestas del asistente en tiempo real con un RTF de 0,110 en fp32 sobre CPU de escritorio.
- Lectura de contenido en aplicaciones de accesibilidad: el modelo convierte texto en audio para usuarios con discapacidad visual que consumen contenido en xhosa, con un rendimiento de 10,2 a 12,1 caracteres por segundo.
- Sistemas de anuncios públicos o kioscos en regiones de Sudáfrica: despliegue en hardware de bajo coste gracias al grafo int8 de 38,5 MB y un pico de RSS de 249,2 MB.
- Prototipado de interfaces conversacionales en xhosa: permite validar flujos de voz sin depender de servicios en la nube, ejecutando el modelo localmente en una CPU AMD Ryzen 5 7600 con 4 hilos.
- Generación de audiolibros o contenido educativo en xhosa: síntesis por frases con limpieza de puntuación previa por parte de phoonnx, adecuada para narración de textos largos divididos en oraciones.
- Investigación en TTS de bajos recursos: sirve como referencia cuantizada de un modelo VITS para un idioma africano, permitiendo comparar fp32 frente a int8 en términos de RTF y calidad de longitud de audio.
- Integración en pipelines de CI para pruebas de regresión de audio: el método de QA del autor (comprobación de longitud y silencio, sin ASR) puede replicarse para validar conversiones ONNX de otras voces.

## Benchmarks y rendimiento

Los datos de QA publicados por el autor miden rendimiento en CPU (AMD Ryzen 5 7600, 6 núcleos, 4 hilos, mediana de 3 ejecuciones):

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado del id check | falla | falla (por el resultado fp32) |
| Caracteres por segundo | 10,2 a 12,1 | no disponible |
| Longitud int8 / fp32 | no aplica | 0,89 a 1,03 |
| Tamano del grafo | 114,3 MB | 38,5 MB |
| Pico de RSS | 305,9 MB | 249,2 MB |
| RTF (mediana de 3, 4 hilos) | 0,110 | 0,367 |

El id check compara los ids de token que phoonnx alimenta al modelo con los del tokenizer de transformers del repositorio upstream sobre 9 textos FLORES-200. Falla en 2 de 9 textos porque un `;` o `:` dentro de una frase divide la oración en dos llamadas al modelo (scriptconv PR 293), y en 4 textos adicionales un guion dentro de una palabra llega al modelo como espacio (scriptconv PR 292). No se han publicado resultados de benchmarks estándar (MOS, WER, MCD) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo se ejecuta en CPU con ONNX Runtime; el pico de RSS medido es de 305,9 MB en fp32 y 249,2 MB en int8.
- GPU recomendadas: no se requiere GPU; el autor solo documenta ejecución en CPU (AMD Ryzen 5 7600). No hay datos de rendimiento en GPU.
- Cabe en cualquier GPU consumer y en dispositivos de bajos recursos: el grafo int8 de 38,5 MB permite despliegue en Raspberry Pi o sistemas embebidos con suficiente RAM.
- Opciones de despliegue: phoonnx (librería nativa), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: RTF de 0,110 en fp32 y 0,367 en int8 (menor es mejor; RTF < 1 implica síntesis más rápida que tiempo real). El int8 es paradójicamente más lento en este hardware pese a ocupar menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Phoonnx/vits-xh-simba-graphemes | no disponible | no aplica | xh | CC BY 4.0 (uso comercial restringido) | ONNX fp32/int8 | Conversion cuantizada de Simba-TTS-xho |
| UBC-NLP/Simba-TTS-xho | no disponible | no aplica | xh | CC BY 4.0 (base MMS-TTS CC BY-NC 4.0) | safetensors/transformers | Modelo upstream original |
| facebook/mms-tts | no disponible | no aplica | multilingue (incluye xh) | CC BY-NC 4.0 | varios | Modelo base del que deriva Simba-TTS-xho |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Restricción de uso comercial: aunque la licencia declarada es CC BY 4.0, el modelo deriva de MMS-TTS (CC BY-NC 4.0), por lo que el uso comercial no está permitido según la model card.
- El id check falla en 2 de 9 textos de prueba por el tratamiento de `;` y `:` (división de frase) y en 4 textos por guiones convertidos en espacios; esto puede producir síntesis incorrecta en textos con esa puntuación.
- Sin fonemizador: la entrada es puramente grafémica, lo que puede degradar la pronunciación en palabras con ortografía ambigua del xhosa.
- La puntuación no está registrada en la config y phoonnx la elimina antes de sintetizar, por lo que no se modela prosodia basada en puntuación.
- Riesgo de alucinación acústica y artefactos en frases largas o fuera de dominio; el QA del autor no usa ASR, solo comprueba longitud y silencio, por lo que no se valida la inteligibilidad.
- Calidad int8: el RTF empeora de 0,110 a 0,367 y la longitud de audio varía entre 0,89 y 1,03 respecto a fp32, lo que puede afectar a la naturalidad.
- Una sola hablante y una sola frecuencia de muestreo (16 kHz), sin control de prosodia, emoción ni velocidad.
- Cobertura lingüística exclusiva de xhosa; no soporta code-switching ni otros idiomas.
- Sesgos: no documentados, pero al entrenarse sobre SimbaBench puede reflejar la distribución demográfica y dialectal de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-xh-simba-graphemes
- Modelo upstream: https://huggingface.co/UBC-NLP/Simba-TTS-xho
- Dataset de entrenamiento: https://huggingface.co/datasets/UBC-NLP/SimbaBench
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
- PR 293 de scriptconv (division por `;` y `:`): https://github.com/TigreGotico/scriptconv/pull/293
- PR 292 de scriptconv (guiones): https://github.com/TigreGotico/scriptconv/pull/292
- Modelo base MMS-TTS: https://huggingface.co/facebook/mms-tts
