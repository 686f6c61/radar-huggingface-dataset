# voicing-ai/Vocals-2.1

## Resumen

Vocals 2.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Voicing AI, concebido como el componente de generación de audio de su pila de voz para aplicaciones conversacionales. El modelo está orientado a convertir las respuestas de un agente conversacional en audio hablado en escenarios de tiempo real, con foco declarado en calidad de respuesta, fiabilidad, latencia y consistencia de despliegue.

Es importante señalar que el repositorio de Hugging Face no contiene artefactos del modelo: se trata de una "documentación preview" en la que el propio autor indica que los pesos, la arquitectura, los datos de entrenamiento y la licencia se publicarán más adelante. Por tanto, no es posible evaluar el modelo de forma directa; esta ficha se basa exclusivamente en la documentación publicada.

La relevancia actual del anuncio es limitada desde el punto de vista técnico: no hay checkpoints descargables, no hay endpoint de inferencia y no se han publicado resultados propios del modelo. Los únicos datos numéricos de la model card son referencias externas de terceros (Artificial Analysis Provider Voice Arena) que el propio autor aclara que no miden Vocals 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no incluye checkpoints) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. La model card no especifica si se trata de un transformer autorregresivo, un modelo de difusión, un modelo híbrido o cualquier otra familia, ni detalla el número de parámetros, la longitud de contexto o el mecanismo de decodificación de audio.

Tampoco se documentan los datos de entrenamiento: no hay información sobre el volumen de horas de audio, la composición del dataset, los idiomas cubiertos ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor indica explícitamente que "architecture, training data, licensing, supported languages and availability details will be documented as approved for release", es decir, que estos datos se publicarán cuando se apruebe su divulgación.

## Capacidades

- Síntesis de voz (text-to-speech) orientada a respuestas de agentes conversacionales.
- Generación de audio hablado para asistentes conversacionales y agentes de voz empresariales.
- Respuestas habladas en flujos de atención al cliente.
- Síntesis de voz para aplicaciones interactivas.
- No se documentan capacidades de clonación de voz, control de emoción, multilingüismo, tool calling ni otras funciones avanzadas.
- No se especifican modos especiales (streaming, control de prosodia, SSML) más allá de la mención genérica a latencia y tiempo hasta el primer audio como métricas de evaluación previstas.

## Casos de uso

- Agentes de voz para atención al cliente: el modelo está pensado para convertir las respuestas textuales de un agente en audio hablado dentro de flujos de servicio al cliente, integrándose en la pila conversacional de Voicing AI.
- Asistentes conversacionales interactivos: síntesis de respuestas en aplicaciones de voz de tipo turno a turno, donde la latencia hasta el primer audio es un requisito crítico según la metodología de evaluación descrita.
- Respuestas habladas en workflows empresariales: lectura de confirmaciones, estados de pedidos o información de cuenta en sistemas de voz corporativos.
- Aplicaciones interactivas con locución sintética: integración en productos que necesiten generar voz a partir de texto generado por un LLM, siempre que se disponga del acceso al modelo (no disponible en la actualidad).
- Evaluación comparativa de proveedores TTS: la documentación publicada puede servir como referencia de metodología (Elo de preferencia ciega, tiempo hasta el primer audio, throughput en caracteres por segundo o factor de tiempo real) para equipos que estén seleccionando un proveedor de voz.
- Prototipado de experiencias de voz: únicamente si en el futuro se publican los artefactos; hoy el repositorio no permite desplegar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de Vocals 2.1 en la información disponible. La model card incluye una tabla de resultados externos de Artificial Analysis Provider Voice Arena (snapshot de 9-10 de diciembre de 2026) que el autor presenta como contexto de mercado y no como medición del modelo:

| Modelo (referencia externa) | Elo | IC 95% | Votos |
|---|---:|---:|---:|
| ElevenLabs Eleven v4 Turbo | 1343 | ±14 | 3.049 |
| ElevenLabs Eleven v4 | 1338 | ±14 | 3.336 |
| StepAudio 3 TTS (referencia citada) | 1307 | ±16 | 2.269 |
| Speechify Simba 3.5 | 1295 | ±15 | 2.377 |
| Cartesia Sonic 3.6 | 1294 | no disponible | no disponible |
| Gemini 3.8 Flash TTS | 1284 | no disponible | no disponible |
| Inworld Realtime TTS-2 | 1273 | no disponible | no disponible |
| OpenAI TTS-1 HD | 1108 | no disponible | no disponible |

Métricas propias de Vocals 2.1: preferencia de oyentes (Elo), tiempo hasta el primer audio, throughput de generación y fidelidad/inteligibilidad figuran como "not yet published".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni arquitectura).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.): no disponible; el repositorio no incluye checkpoints ni endpoint de inferencia.
- Latencia y throughput estimados: no disponible; el autor define las métricas (tiempo hasta el primer audio, caracteres por segundo o factor de tiempo real) pero no publica valores.

## Comparativa con modelos similares

La comparación solo puede establecerse frente a proveedores TTS comerciales citados en la propia model card, y únicamente en términos de preferencia subjetiva (Elo). No hay datos de parámetros, contexto ni licencia de Vocals 2.1 que permitan una comparación técnica.

| Modelo | Elo (referencia externa) | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Vocals 2.1 | no publicado | no disponible | no disponible | no disponible | Solo documentación |
| ElevenLabs Eleven v4 Turbo | 1343 | no disponible | no disponible | propietaria | Comercial vía API |
| StepAudio 3 TTS | 1307 | no disponible | no disponible | no disponible | Referencia citada |
| Speechify Simba 3.5 | 1295 | no disponible | no disponible | propietaria | Comercial vía API |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de inferencia: es imposible desplegar o evaluar el modelo con la información actual.
- No hay licencia publicada, por lo que no puede determinarse si el uso comercial está permitido.
- No se especifican idiomas soportados; la calidad puede variar según idioma, voz, normalización de texto, puntuación y configuración de despliegue, tal como advierte el propio autor.
- Riesgo de alucinación no aplicable en el sentido habitual de generación de texto, pero sí existe riesgo de errores de pronunciación en nombres, números y terminología de dominio, que el autor recomienda evaluar sobre tráfico representativo.
- No se han publicado métricas de latencia, throughput ni inteligibilidad, pese a que la documentación las define como criterios centrales.
- Advertencia de uso responsable: no debe emplearse para suplantar la identidad de personas sin autorización.
- Los resultados Elo incluidos corresponden a terceros y no deben interpretarse como rendimiento de Vocals 2.1.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voicing-ai/Vocals-2.1
- Perfil de la organización: https://huggingface.co/voicing-ai
- Artificial Analysis Provider Voice Arena: https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice?tab=Leaderboard
