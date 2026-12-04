# sakasegawa/Haru-122B-A10B-Preview-GGUF

## Resumen

Haru-122B-A10B-Preview es un modelo de conversación de voz full-duplex desarrollado por higurashi-ai, distribuido aquí en formato GGUF por el usuario sakasegawa para su uso exclusivo con speech.cpp 0.12.0 o superior. Se trata de un modelo de audio-a-audio que escucha y habla simultáneamente: cada 133 ms procesa una trama de audio y emite una trama propia junto con el texto que comienza a pronunciar en ella. Está construido sobre un modelo de lenguaje Qwen3.5 de arquitectura mixture-of-experts (MoE) con 122B parámetros totales y 10B activos, e integra en un único fichero la cabeza MeanFlow, las proyecciones de audio y el códec VibeVoice.

El modelo está pensado para mantener conversaciones habladas naturales, no para actuar como un asistente que sigue instrucciones. La model card lo describe explícitamente como una preview de investigación: mantiene una conversación fluida, pero no es una fuente fiable de hechos, no obedece instrucciones como un asistente al uso y puede quedarse en silencio. Incorpora una tarjeta de personaje configurable (nombre, persona, género, backchannel, relación y situación) en nueve idiomas, y permite clonar la voz a partir de una grabación de al menos 3 segundos.

Su relevancia radica en ser una implementación abierta de conversación de voz full-duplex con licencia Apache 2.0, algo poco habitual en modelos de este tamaño. Los pesos se distribuyen en dos builds cuantizados (NVFP4 de 80,08 GB e IQ2_S + IQ4_XS de 54,56 GB) con los expertos ya entrenados en sus tipos cuantizados, lo que reduce el coste de despliegue frente a una cuantización a posteriori.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre Qwen3.5, con atención y Gated DeltaNet, cabeza MeanFlow y códec VibeVoice |
| Parametros totales | 123.340.819.713 (122B) |
| Parametros activos | 10B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4; IQ2_S + IQ4_XS (expertos gate/up en IQ2_S, down y proyecciones de atención y Gated DeltaNet en IQ4_XS); bfloat16, Q8_0 y float32 en el resto |
| Idiomas soportados | de, en, es, fr, ja, ko, pt, ru, zh |
| Licencia | Apache 2.0 (códec VibeVoice bajo MIT) |
| Formato de pesos | GGUF (layout propio de speech.cpp, no compatible con llama.cpp, LM Studio ni Ollama) |

## Arquitectura y entrenamiento

El modelo combina un transformer MoE de 122B parámetros totales con 10B activos por token, basado en Qwen3.5, con componentes específicos para audio: una cabeza MeanFlow que genera las tramas de audio, proyecciones de audio y el códec acústico VibeVoice (cuyos parámetros se distribuyen bajo licencia MIT). La arquitectura incluye capas de atención estándar y Gated DeltaNet, y el modo full-duplex se materializa en un ciclo de 133 ms en el que el modelo recibe una trama de audio y emite otra junto con el texto asociado.

Los expertos fueron entrenados directamente en sus tipos cuantizados por higurashi-ai (NVFP4 con su escala en el build NVFP4; IQ2_S e IQ4_XS en el build reducido), y los ficheros los conservan tal cual. El resto de componentes mantiene los tipos oficiales (bfloat16, Q8_0, float32), y cada build incluye su propia cabeza MeanFlow y proyecciones de audio entrenadas con él. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Conversación de voz full-duplex: escucha y habla a la vez, procesando y emitiendo tramas de audio cada 133 ms.
- Generación de audio condicionada por texto: emite la trama de audio junto con el texto que empieza a pronunciar.
- Clonación de voz a partir de una grabación de al menos 3 segundos (se conservan los últimos 3 minutos).
- Tarjeta de personaje configurable mediante opciones de petición: `name`, `persona`, `gender`, `backchannel`, `other_name`, `relationship` y `situation`.
- Soporte multilingüe hablado en nueve idiomas: alemán, inglés, español, francés, japonés, coreano, portugués, ruso y chino.
- Conversación multi-turno con gestión de silencios y turnos de palabra (el modelo puede tomar la iniciativa y hablar primero).
- Integración programática mediante API C (`speech_dialogue_start()`), worker de speech.cpp y WebSocket `/v1/dialogue` del servidor.
- Control de reparto de cómputo entre GPU y CPU mediante la opción `experts_on_cpu`.

## Casos de uso

- Prototipos de asistentes conversacionales por voz: el modelo mantiene diálogos hablados naturales con latencia de trama de 133 ms, adecuado para experimentar con interfaces de voz full-duplex en investigación.
- Investigación en interacción humano-máquina: permite estudiar turnos de palabra, backchannels y solapamiento en conversaciones habladas gracias a su capacidad de escuchar y hablar simultáneamente.
- Clonación de voz para doblaje o locución controlada: a partir de una grabación de referencia de 3 segundos se puede generar voz sintética en los nueve idiomas soportados, siempre con derechos sobre la voz original.
- Simulación de personajes conversacionales: la tarjeta de personaje permite definir nombre, personalidad, género y situación para entrenamiento o evaluación de agentes con voz.
- Pruebas de infraestructura de inferencia de audio: sirve para validar despliegues de speech.cpp con reparto de expertos entre GPU y CPU en distintos hardware.
- Generación de audio de diálogo para datasets sintéticos: la API permite producir respuestas de audio (`-o reply.wav`) a partir de ficheros de pregunta, útil para aumentar corpus de voz.
- Demostraciones interactivas vía servidor web: `speech serve --open` expone una pestaña Talk y el endpoint `/v1/dialogue` para probar el modelo desde navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye métricas de fidelidad numérica frente al código oficial:

| Build | CPU (AMD EPYC 9535) | Vulkan (NVIDIA RTX PRO 6000) | Metal (Apple M5) |
|---|---|---|---|
| NVFP4 | 36,0 dB | 36,5 dB | no soportado |
| IQ2_S + IQ4_XS | 15,8 dB | 49,3 dB | 52,9 dB |

Los logits y la cabeza MeanFlow se sitúan a 60,4 dB y 56,7 dB o más de los oficiales en ambos builds y dispositivos, y el logit máximo de cada trama y la decisión de hablar coinciden con los oficiales.

## Requisitos de hardware

- Cada build requiere el fichero completo en memoria: la del GPU y, para los expertos que el GPU no puede alojar, la del CPU.
- NVFP4: 80,08 GB (80.075.010.272 bytes). IQ2_S + IQ4_XS: 54,56 GB (54.560.690.368 bytes).
- Con 24 GiB libres en GPU, esta aloja los expertos de 5 de las 48 capas en NVFP4 y 13 en IQ2_S + IQ4_XS; con 32 GiB, 11 y 22 respectivamente.
- El resto de expertos se computa en CPU con los hilos indicados en `--threads`.
- Compatible con GPU Vulkan y CPU. Metal computa el fichero IQ2_S + IQ4_XS pero no los expertos NVFP4, y rechaza el fichero NVFP4 con error `device`.
- Opciones de despliegue: exclusivamente speech.cpp 0.12.0 o superior (comandos `speech talk`, `speech serve`); no es ejecutable en llama.cpp, LM Studio ni Ollama.
- La opción `experts_on_cpu` a false rechaza conversaciones que dejarían expertos a la CPU.
- Latencia y throughput estimados: no disponible (solo se conoce el ciclo de trama de 133 ms del modelo).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de conversación de voz full-duplex de tamaño similar.

## Limitaciones y advertencias

- Modelo preview de investigación: no es una fuente fiable de hechos, no sigue instrucciones como un asistente y puede quedarse en silencio.
- Riesgo de alucinación elevado, dado que el modelo está orientado a conversación y no a precisión factual.
- Compatibilidad restringida: los ficheros solo funcionan en speech.cpp 0.12.0 o superior; otros lectores GGUF no pueden ejecutarlos.
- El build NVFP4 no funciona en Metal (Apple); solo en Vulkan y CPU.
- El build IQ2_S + IQ4_XS en CPU pierde precisión notablemente (15,8 dB frente a 49,3 dB en Vulkan) por el redondeo de entradas a 8 bits en las matrices IQ4_XS.
- La clonación de voz solo debe usarse con voces sobre las que se tenga derecho; la model card lo advierte explícitamente.
- Licencia Apache 2.0 permite uso comercial, pero el códec VibeVoice está bajo MIT y conviene revisar sus términos por separado.
- No se dispone de información sobre sesgos conocidos ni sobre la longitud de contexto soportada.
- El uso en modo `--live` requiere auriculares para evitar realimentación acústica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakasegawa/Haru-122B-A10B-Preview-GGUF
- Modelo base: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-GGUF
- Repositorio speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación del modelo en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/haru.md
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
