# nnopt-dev/caramel-2-LiteRT

## Resumen

Caramel-2-LiteRT es un port optimizado de Caramel-2 (modelo de texto a voz de 48 kHz desarrollado por Cloudy) a LiteRT/TFLite para ejecución on-device en la GPU Adreno 840 del Samsung Galaxy S26+. El repositorio lo publica nnopt-dev como resultado del job NN-2B9CB1 de la plataforma nnopt, que automatiza el portado y la optimización de modelos para hardware concreto. El modelo base, naklecha/caramel-2, genera voz en inglés con dos voces (caramel-2-female y caramel-2-male) a partir de texto.

El paquete contiene 5 grafos LiteRT (1,99 GB, pesos fp16) más una tabla de embeddings, tokenizador y voces (0,31 GB), junto con un runner en C++ para Android. La inferencia se reparte entre GPU (modelo de lenguaje, patch encoder, paso de flow y vocoder) y CPU (tokenizador, embedding lookup, bucle de generación y mastering). Es relevante porque demuestra que un TTS neuronal de calidad puede ejecutarse íntegramente en un móvil sin conexión, aunque con un factor de tiempo real de 3,67 (más lento que tiempo real).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal en 5 grafos LiteRT (modelo de lenguaje, patch encoder, flow step, vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta ~135 tokens de prompt (unas pocas frases) |
| Tipos de cuantizacion | fp16 (pesos); aritmetica fp32 en LM, patch encoder y flow; vocoder fp16 con acumulacion fp32 |
| Idiomas soportados | ingles (dos voces: caramel-2-female y caramel-2-male) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT/TFLite (5 grafos), 1,99 GB en `models/` |

## Arquitectura y entrenamiento

El modelo base Caramel-2 es un sistema de texto a voz que combina un modelo de lenguaje autorregresivo (que produce representaciones acústicas paso a paso), un patch encoder, un paso de flow (modelo generativo para la síntesis acústica) y un vocoder que convierte la representación acústica en audio a 48 kHz. El port a LiteRT mantiene los 5 grafos separados y ejecuta todos ellos en la GPU Adreno 840 mediante el acelerador OpenCL de LiteRT 2.3.1, con un runner en C++ propio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La verificación del port frente al código de referencia del modelo base muestra una alta fidelidad numérica: coseno 0,99994 (error relativo 1,08%) en los pasos del modelo acústico y coseno 0,999998 (error relativo 0,21%) en el vocoder.

## Capacidades

- Síntesis de voz en inglés a 48 kHz con dos voces predefinidas (femenina y masculina).
- Entrada de texto de hasta aproximadamente 135 tokens (unas pocas frases por generación).
- Ejecución completamente on-device en Android, sin dependencia de red.
- Aceleración por GPU (Adreno 840) para los 5 grafos del modelo.
- Semilla configurable (`--seed`) para reproducibilidad de la generación.
- Salida en WAV y métricas de ejecución en JSON (`--metrics`).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un pipeline de texto a voz.

## Casos de uso

- Asistentes de voz offline en Android: el modelo permite generar respuestas habladas en el propio dispositivo sin enviar texto a la nube, útil en escenarios de privacidad o conectividad intermitente.
- Lectura de notificaciones y mensajes: con entradas de hasta ~135 tokens, puede leer alertas, correos cortos o mensajes de chat en voz alta con una de las dos voces disponibles.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que necesiten una voz neuronal de mayor calidad que los motores TTS del sistema, siempre que la latencia (14,7 s hasta el primer audio) sea aceptable.
- Narración de contenido corto en aplicaciones móviles: audiolibros breves, resúmenes de noticias o descripciones de productos generadas localmente.
- Prototipado de interfaces conversacionales: validar experiencias de voz en un Galaxy S26+ antes de desplegar en producción o en servidor.
- Investigación en TTS on-device: referencia reproducible (con `REPRO.md` y `report.html`) para comparar estrategias de portado a LiteRT y medir fidelidad numérica frente al modelo original.
- Demostración de despliegue con nnopt: caso de estudio de cómo un agente automatiza el portado y la verificación de un modelo para un dispositivo concreto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo hasta el primer audio | 14,7 s (mediana de 4 ejecuciones) |
| Factor de tiempo real (RTF) | 3,67 (por encima de 1 es más lento que tiempo real) |
| Tiempo de carga | 13,4 s |
| Memoria pico | 6.477 MB |
| WER de reconocimiento (Whisper tiny) | 7,14% (idéntico al 7,14% de la referencia) |
| Coseno del modelo acústico | 0,99994 (error relativo 1,08%) |
| Coseno del vocoder | 0,999998 (error relativo 0,21%) |
| Checks de verificación | 11/11 superados en 14 casos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores son las del informe de verificación del port.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 6 GB de memoria libre en el dispositivo (pico medido de 6.477 MB) y 2,4 GB de almacenamiento libre.
- GPU: Adreno 840 (Snapdragon 8 Elite Gen 5, SM8850) en un Samsung Galaxy S26+ con Android 16. Es el único dispositivo verificado.
- No cabe en GPU de consumo de escritorio en este formato: los grafos LiteRT están orientados a Android/OpenCL y el runner es un binario Android.
- Host para despliegue: Linux x86-64 o macOS arm64 con bash, curl, unzip y adb.
- Runtime: LiteRT 2.3.1 con acelerador GPU (OpenCL) y runner C++ propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,7 s hasta el primer audio y RTF 3,67, es decir, genera audio más lento que tiempo real en este dispositivo.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos TTS on-device en la información proporcionada. Como referencia del mismo ecosistema, el modelo base naklecha/caramel-2 es la alternativa directa (ejecución en servidor o en otro runtime, sin las métricas de port a LiteRT). No hay datos de parámetros, contexto ni rendimiento de alternativas como Piper, Coqui TTS o Kokoro en la información disponible.

## Limitaciones y advertencias

- Solo inglés y solo dos voces; no hay soporte multilingüe ni clonación de voz.
- Entrada limitada a ~135 tokens (unas pocas frases); textos largos requieren fragmentación manual.
- RTF de 3,67: la generación es más lenta que tiempo real, lo que limita su uso en conversación interactiva.
- Verificado únicamente en Samsung Galaxy S26+ (Adreno 840); no hay garantía de funcionamiento en otros dispositivos Android.
- Riesgo de alucinación o artefactos acústicos inherente a los modelos generativos de audio; el WER de 7,14% con Whisper tiny indica errores de pronunciación o inteligibilidad en algunos casos.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base es de Cloudy y el port es trabajo de nnopt; revisar LICENSE y NOTICE para atribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- No se proporcionan datos sobre sesgos del modelo base ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/caramel-2-LiteRT
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Demo de audio: https://huggingface.co/nnopt-dev/caramel-2-LiteRT/blob/main/sm8850-gpu-fp16/demo/output.wav
- Carpeta del port: https://huggingface.co/nnopt-dev/caramel-2-LiteRT/tree/main/sm8850-gpu-fp16
- Sitio de nnopt: https://nnopt.dev
- Sitio de Cloudy (autor del modelo base): https://cloudy.so
