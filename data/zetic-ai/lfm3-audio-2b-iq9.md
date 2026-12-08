# ZETIC-ai/LFM3-Audio-2B-IQ9

## Resumen

LFM3-Audio-2B-IQ9 es un paquete de despliegue del modelo de audio LFM3-Audio-2B de Liquid AI, empaquetado por ZETIC para ejecutarse en la NPU Hexagon del SoC Qualcomm Dragonwing IQ9 (QCS9075). No se trata de un modelo nuevo, sino de una conversión y cuantización del checkpoint original de Liquid AI orientada a inferencia en el dispositivo (on-device), con pesos del modelo de lenguaje cuantizados a 4 bits en bloques para la generación y 8 bits para la ruta de prefill.

El modelo subyacente es un modelo any-to-any de audio: acepta texto y audio como entrada y produce texto y voz (24 kHz mono) como salida, cubriendo reconocimiento de voz (ASR), preguntas habladas, síntesis de voz (TTS) y conversación por voz. Con 2B parámetros, está pensado para escenarios de borde donde no hay conectividad a la nube ni presupuesto para GPUs dedicadas.

La relevancia de este paquete es el rendimiento que ZETIC reporta frente a llama.cpp sobre el mismo hardware: 570 ms hasta el primer token con 30 s de audio (2,5 veces más rápido), 57 tok/s de generación (1,5 veces más) y TTS a 2,7 veces tiempo real (2,5 veces más). El paquete se distribuye como ficheros `.ztc` que requieren el SDK ixian Hexagon 0.4.0 o superior, disponible por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Liquid AI LFM3-Audio-2B; codificador de audio y decodificador de voz incluidos) |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 posiciones por defecto; hasta 131.072 con `LFM3-Audio-2B.ztc` (ambas NSP) y hasta 4.096 con `LFM3-Audio-2B-1nsp.ztc` (una NSP) |
| Tipos de cuantizacion | 4 bits en bloques (ruta de generación), 8 bits (ruta de prefill); codificador de audio y decodificador de voz exportados tal cual |
| Idiomas soportados | no disponible en la informacion proporcionada (la model card muestra ejemplos de ASR en ingles) |
| Licencia | lfm1.0 (LFM Open License, marcada como `other` en Hugging Face) |
| Formato de pesos | `.ztc` (paquete propietario de ZETIC con pesos, tokenizador, configuraciones y checksums) |

## Arquitectura y entrenamiento

El paquete es una conversión del checkpoint `LiquidAI/LFM3-Audio-2B` (revision `9d49701c372d6011d900f6abb40c6b296fb706dd`). ZETIC describe los pesos como una derivada convertida del checkpoint original, no los pesos originales: el modelo de lenguaje se cuantiza a 4 bits en bloques para generación y a 8 bits para la ruta de prefill, mientras que el codificador de audio y el decodificador de voz se exportan tal cual. El empaquetado integra pesos, tokenizador, configuraciones y checksums en un único fichero `.ztc` que el SDK lee in situ.

No se detalla en la información proporcionada la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, composición del dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO). Tampoco se especifican innovaciones de decodificación más allá de la propia optimización del runtime Hexagon. La innovación destacable de este paquete es el runtime ixian Hexagon de ZETIC, que ejecuta el modelo sobre las NPU Hexagon del QCS9075 y ofrece dos variantes de empaquetado: una que ocupa ambas NSP y otra que usa una sola NSP dejando la otra libre para otras cargas.

## Capacidades

- Reconocimiento de voz (ASR) a partir de audio WAV o PCM, con mezcla a mono y remuestreo a 16 kHz.
- Respuesta a preguntas habladas: entrada de audio y salida de texto.
- Síntesis de voz (TTS) a 24 kHz mono, con streaming por chunks de audio.
- Conversación por voz (voice chat) con salida simultánea de texto y audio.
- Conversación multi-turno mediante el modo interactivo del CLI.
- Entrada multimodal de texto y audio en el mismo turno.
- Procesamiento de audio de hasta 30 s por parte de audio; los audios más largos deben dividirse en varias partes.
- Contexto ampliable hasta 131.072 posiciones (ambas NSP) o 4.096 (una NSP), con coste de memoria adicional (unos 0,4 GB más a 32.768).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión ni matemáticas avanzadas.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el paquete corre íntegramente en la NPU Hexagon del Dragonwing IQ9, sin nube, lo que permite asistentes con conversación por voz en equipos industriales o embebidos con requisitos de privacidad.
- Transcripción de reuniones y notas de voz: ASR con hasta 30 s por parte de audio y contexto ampliable hasta 131.072 posiciones, adecuado para dividir grabaciones largas en segmentos y mantener el hilo de la conversación.
- Interfaces manos libres en entornos industriales: preguntas habladas y respuestas de voz a 2,7 veces tiempo real permiten operar equipos sin pantalla ni teclado.
- Accesibilidad: lectura en voz alta de texto mediante TTS a 24 kHz y dictado por voz para usuarios con dificultades motoras o visuales.
- Atención al cliente en kioscos o terminales locales: conversación multi-turno con salida de texto y voz, sin depender de conectividad ni de servicios externos.
- Traducción o dictado en campo: captura de audio y generación de texto en el propio dispositivo para entornos con red intermitente, siempre que se validen los idiomas soportados.
- Prototipado de producto de audio: el CLI del SDK permite probar ASR, TTS y voice chat con comandos concretos antes de integrar la API C++ `zetic_llm.h`.

## Benchmarks y rendimiento

Rendimiento medido por ZETIC en la misma placa Dragonwing IQ9 frente a la configuración más rápida de llama.cpp probada sobre sus NPU Hexagon:

| Carga de trabajo | llama.cpp | ZETIC | Mejora |
|---|---:|---:|---:|
| 30 s de audio hasta el primer token | 1.430 ms | 570 ms | 2,5x |
| Generación | 38 tok/s | 57 tok/s | 1,5x |
| Text-to-speech | 1,0x tiempo real | 2,7x tiempo real | 2,5x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, WER de ASR, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: Qualcomm Dragonwing IQ9 (QCS9075) con NPU Hexagon, sobre Qualcomm Linux (linux-arm64). No se ejecuta en GPU convencionales ni en CPU de propósito general.
- Paquete `LFM3-Audio-2B.ztc` (ambas NSP): 3,20 GB.
- Paquete `LFM3-Audio-2B-1nsp.ztc` (una NSP): 2,46 GB, deja la otra NSP libre para otras cargas.
- Contexto por defecto de 2.048 posiciones; ampliarlo a 32.768 añade aproximadamente 0,4 GB de memoria.
- Requiere el SDK ixian Hexagon 0.4.0 o superior; versiones anteriores no pueden leer los ficheros `.ztc`. El SDK se distribuye por separado en GitHub.
- Opciones de despliegue: CLI `zetic_lfm3_cli` (comandos `info`, `chat`, `--tts`, `-i` para multi-turno) y API C++ `LLM` (`zetic_llm.h`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: 570 ms hasta el primer token con 30 s de audio, 57 tok/s de generación y TTS a 2,7 veces tiempo real, según las mediciones de ZETIC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| ZETIC-ai/LFM3-Audio-2B-IQ9 | 2B | 2.048 por defecto; hasta 131.072 | NPU Hexagon Dragonwing IQ9 (SDK propietario) | lfm1.0 | Paquete cuantizado del modelo de Liquid AI, optimizado para borde |
| LiquidAI/LFM3-Audio-2B | 2B | no disponible en la informacion proporcionada | GPU/CPU convencionales (formato original) | lfm1.0 | Checkpoint original sin cuantizar; referencia de calidad |
| llama.cpp sobre Dragonwing IQ9 | 2B (mismo modelo) | no disponible | NPU Hexagon | lfm1.0 | 1.430 ms al primer token, 38 tok/s, TTS a 1,0x tiempo real |

No se dispone de datos de otros modelos de audio de tamaño similar comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en el Qualcomm Dragonwing IQ9 (QCS9075); no es portable a GPU de escritorio ni a servidores convencionales.
- Dependencia de software: requiere el SDK ixian Hexagon 0.4.0 o superior, distribuido aparte; los ficheros `.ztc` no se pueden leer con versiones anteriores.
- Límite de audio: máximo 30 s por parte de audio; los audios más largos deben dividirse, lo que puede romper la coherencia en transcripciones largas.
- Idiomas: no se documentan los idiomas soportados; los ejemplos de la model card usan inglés, por lo que el rendimiento en castellano no está verificado.
- Licencia: el modelo se distribuye bajo LFM Open License (lfm1.0), con posibles restricciones para uso comercial; es necesario revisar el fichero LICENSE antes de producción.
- Riesgo de alucinación: no se documentan métricas de calidad (WER, fidelidad de TTS) en la información disponible, por lo que conviene validar en el dominio de uso.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Madurez: el paquete se publicó en noviembre de 2026 y cuenta con 42 descargas y 0 likes; la validación reportada se limita a la comprobación de checksums y a la transcripción de `jfk.wav` palabra por palabra.
- Contexto ampliado: aumentar el contexto consume memoria adicional (aproximadamente 0,4 GB a 32.768 posiciones) y puede afectar al rendimiento en el dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZETIC-ai/LFM3-Audio-2B-IQ9
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Revisión del modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B/tree/9d49701c372d6011d900f6abb40c6b296fb706dd
- SDK ixian Hexagon: https://github.com/zetic-ai/IxianHexagon
- Web de ZETIC: https://zetic.ai
