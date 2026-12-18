# voicing-ai/Vocals-2.1

## Resumen

Vocals 2.1 es el componente de síntesis de voz (text-to-speech) de la pila de voz de Voicing AI, diseñado para convertir las respuestas de un agente conversacional en audio hablado en aplicaciones de voz interactivas. El modelo se presenta como parte de un stack propietario orientado a asistentes conversacionales, agentes de voz empresariales y flujos de atención al cliente.

El repositorio de Hugging Face se publica en estado de "vista previa de documentación": no contiene checkpoints descargables ni endpoint de inferencia, y la propia model card indica que la arquitectura, los datos de entrenamiento, la licencia, los idiomas soportados y la disponibilidad se documentarán cuando se apruebe su publicación. Por tanto, la ficha refleja únicamente la información pública disponible a día de hoy.

Su relevancia radica en que incluye una evaluación independiente de preferencia de oyentes (Elo 1307) comparada con proveedores comerciales de TTS como ElevenLabs, Speechify, Cartesia, Gemini y OpenAI, lo que sitúa al modelo en la parte alta de la tabla de la Provider Voice Arena de Artificial Analysis (instantánea de diciembre de 2026), aunque sin datos publicados de latencia, throughput ni fidelidad del habla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se distribuyen artefactos en el repositorio) |
| Tarea principal | text-to-speech |
| Desarrollador | Voicing AI |
| Estado de publicacion | vista previa de documentacion |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo (no se indica si es un transformer autorregresivo, un modelo de difusion, un codec neuronal o un sistema híbrido), ni el número de parámetros, ni la composición del dataset de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa, streaming de audio o atención lineal.

La única información metodológica disponible se refiere a la evaluación, no al entrenamiento: se define la preferencia de oyente mediante comparación ciega por pares con Elo e intervalos de confianza, el tiempo hasta el primer audio como retardo extremo a extremo desde la petición hasta el primer audio reproducible, el throughput como caracteres por segundo o factor de tiempo real de audio, y la fidelidad del habla en términos de pronunciación, inteligibilidad, artefactos y tasa de finalización. No se han publicado resultados para estas tres últimas métricas.

## Capacidades

- Síntesis de voz (text-to-speech) para convertir respuestas de agente en audio hablado.
- Integración prevista en la pila conversacional de Voicing AI para aplicaciones de voz en tiempo real.
- Orientación a agentes de voz empresariales y flujos de atención al cliente.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, clonación de voz, control de emociones, streaming incremental ni capacidades multimodales.
- No se documenta el conjunto de idiomas soportados ni la disponibilidad de voces concretas.

## Casos de uso

- Asistentes conversacionales de voz: el modelo convierte las respuestas textuales de un agente en audio para interacciones habladas; la model card lo posiciona explícitamente como el componente TTS de un stack de voz conversacional.
- Agentes de voz empresariales: pensado para flujos internos y externos donde el agente debe responder verbalmente al usuario, con la ventaja de integrarse en la misma pila que el resto de componentes de Voicing AI.
- Atención al cliente automatizada: síntesis de respuestas en flujos de soporte; la evaluación de preferencia de oyente (Elo 1307) sugiere calidad perceptual competitiva frente a proveedores comerciales, aunque no hay datos de latencia publicados que permitan validar requisitos de tiempo real.
- Aplicaciones interactivas con salida de audio: cualquier interfaz donde el sistema deba leer respuestas generadas por un LLM, siempre que se integre a través de la API de Voicing AI una vez publicada.
- Evaluación comparativa de proveedores TTS: el resultado Elo permite usar el modelo como referencia en estudios de preferencia de oyentes frente a ElevenLabs, Speechify, Cartesia, Gemini u OpenAI.
- Prototipado de experiencias de voz: al estar en vista previa de documentación, su uso práctico queda limitado a la planificación de integración hasta que se publiquen checkpoints o endpoint.

## Benchmarks y rendimiento

La model card incluye una comparativa de preferencia de oyentes (Elo) de la Provider Voice Arena de Artificial Analysis (instantánea de diciembre de 2026). El resultado de Vocals 2.1 procede de una evaluación independiente suministrada por Voicing AI, sin intervalo de confianza ni número de votos; el resto de puntuaciones son de Artificial Analysis.

| Modelo | Elo | IC 95% | Votos |
|---|---:|---:|---:|
| ElevenLabs Eleven v4 Turbo | 1343 | ±14 | 3.049 |
| ElevenLabs Eleven v4 | 1338 | ±14 | 3.336 |
| Vocals 2.1 | 1307 | no disponible | no disponible |
| Speechify Simba 3.5 | 1295 | ±15 | 2.377 |
| Cartesia Sonic 3.6 | 1294 | no disponible | no disponible |
| Gemini 3.8 Flash TTS | 1284 | no disponible | no disponible |
| Inworld Realtime TTS-2 | 1273 | no disponible | no disponible |
| OpenAI TTS-1 HD | 1108 | no disponible | no disponible |

Métricas de producto de Vocals 2.1:

| Metrica | Resultado |
|---|---|
| Preferencia de oyente (Elo) | 1307 (evaluacion independiente suministrada por Voicing AI) |
| Tiempo hasta el primer audio | no publicado |
| Throughput de generacion | no publicado |
| Fidelidad / inteligibilidad del habla | no publicado |

No se han publicado resultados de benchmarks adicionales (por ejemplo, WER, MOS, CER o pruebas de inteligibilidad estandarizadas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay parámetros ni arquitectura publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el repositorio no incluye checkpoints, por lo que no se puede ejecutar con vLLM, llama.cpp, Ollama, TGI ni ningún otro runtime. La integración prevista es a través de la API de Voicing AI cuando se publique.
- Latencia y throughput estimados: no disponibles; la model card indica explícitamente que el tiempo hasta el primer audio y el throughput "aún no se han publicado".

## Comparativa con modelos similares

| Modelo | Desarrollador | Tarea | Elo (Voice Arena) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Vocals 2.1 | Voicing AI | TTS conversacional | 1307 | no disponible | solo documentacion; sin checkpoints |
| ElevenLabs Eleven v4 Turbo | ElevenLabs | TTS comercial | 1343 | propietaria | API comercial |
| ElevenLabs Eleven v4 | ElevenLabs | TTS comercial | 1338 | propietaria | API comercial |
| Speechify Simba 3.5 | Speechify | TTS comercial | 1295 | propietaria | API comercial |
| Cartesia Sonic 3.6 | Cartesia | TTS comercial | 1294 | propietaria | API comercial |
| Gemini 3.8 Flash TTS | Google | TTS comercial | 1284 | propietaria | API comercial |
| OpenAI TTS-1 HD | OpenAI | TTS comercial | 1108 | propietaria | API comercial |

La comparativa se limita a la puntuación Elo de preferencia de oyentes; no hay datos públicos de parámetros, contexto, latencia ni licencia para Vocals 2.1 que permitan una comparación técnica completa.

## Limitaciones y advertencias

- La calidad del habla puede variar según el idioma, la voz, la normalización del texto, la puntuación y la configuración de despliegue; la model card recomienda evaluar nombres, números, terminología de dominio y estabilidad en textos largos con tráfico representativo.
- El resultado Elo de 1307 es una estimación puntual sin intervalo de confianza ni número de votos, y procede de una evaluación suministrada por el propio desarrollador; no es directamente comparable en rigor estadístico con las puntuaciones de Artificial Analysis, que sí reportan IC y votos.
- No hay datos publicados de latencia (tiempo hasta el primer audio), throughput ni fidelidad/inteligibilidad, métricas críticas para aplicaciones de voz en tiempo real.
- No se distribuyen checkpoints ni endpoint de inferencia: el repositorio es únicamente documentación, por lo que no es posible evaluar el modelo de forma independiente ni desplegarlo localmente.
- La licencia no está disponible, por lo que no se puede determinar si el uso comercial está permitido.
- No se documentan los idiomas soportados ni las voces disponibles.
- Riesgo de uso indebido: la model card advierte explícitamente de no utilizar voces sintetizadas para suplantar a personas sin autorización adecuada.
- Al no conocerse la arquitectura ni los datos de entrenamiento, no es posible evaluar sesgos conocidos, riesgo de alucinación acústica ni comportamiento fuera de dominio.

## Enlaces

- [Modelo en Hugging Face: voicing-ai/Vocals-2.1](https://huggingface.co/voicing-ai/Vocals-2.1)
- [Perfil de la organizacion Voicing AI en Hugging Face](https://huggingface.co/voicing-ai)
- [Artificial Analysis — Provider Voice Arena](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice?tab=Leaderboard)
