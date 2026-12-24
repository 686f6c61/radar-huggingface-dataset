# sivasub987/paradee-voice-pocket-7m

## Resumen

Paradee Voice Pocket 7m-LCV es un modelo compacto de síntesis de voz (text-to-speech) con capacidad de clonación de voz zero-shot en contexto. Lo desarrolla el usuario sivasub987 como un ajuste fino (fine-tuning) del modelo base Kyutai Pocket TTS 7m sobre el subconjunto CC0 LibriVox Character Voices (LCV). Su propuesta principal es ejecutar clonación de voz completamente en local, en CPU, sin subir audio a ningún servidor y sin necesidad de transcripción ni encoder de hablante independiente.

El modelo cuenta con 16,6 millones de parámetros totales (aproximadamente 6,9 millones corresponden al flow-LM más el decoder y el resto al códec Mimi y al encoder) y un tamaño de pesos de 64 MB en fp32. Está orientado a un caso de uso muy concreto: investigadores y desarrolladores que necesitan prototipar clonación de voz en dispositivos con recursos limitados y quieren mantener la privacidad del audio de referencia. Se publica como research preview, sin evaluación de seguridad ni de producción.

Su relevancia radica en que demuestra que un pipeline de clonación zero-shot funcional puede caber en un repositorio de 0,1 GB y ejecutarse en CPU, a costa de una fidelidad de identidad inferior a la de modelos de 100M o más. La licencia CC-BY-4.0 y la ausencia de datos de encoder con restricciones no comerciales lo hacen más sencillo de reutilizar que alternativas con licencias OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Pocket TTS con flow-LM, decoder y códec Mimi) |
| Parametros totales | 16.611.666 (16,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (referencia de audio recomendada de 8-30 s, ideal 10-20 s) |
| Tipos de cuantizacion | fp32 publicado; int8 y estados sin encoder señalados como trabajo futuro |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 64 MB) |

## Arquitectura y entrenamiento

El modelo parte del base `kyutai/pocket-tts` (Pocket TTS 7m, CC-BY-4.0). La model card desglosa el cómputo en dos componentes: un flow-LM más decoder de aproximadamente 6,9M de parámetros y el códec Mimi junto con el encoder, que suman el resto hasta los 16,6M totales. La síntesis se realiza a 24 kHz y el sistema funciona sin encoder de hablante explícito ni transcripción de la referencia: el audio de referencia se codifica a un estado KV en caché y sobre ese estado se sintetiza el texto objetivo.

El entrenamiento se hizo exclusivamente sobre el subconjunto CC0 LibriVox Character Voices (LCV): 628 voces de entrenamiento, 449 lectores y 2,32 horas de audio. La validación y el test son disjuntos por lector (132 y 60 voces respectivamente). Se aplicaron 1000 pasos con batch 8×8 y tasa de aprendizaje 5e-5, seleccionando el mejor paso de validación en el paso 250. No se usaron datos de Breeze ni referencias de dirección ni audio de usuario. Un experimento posterior con más datos (LCV 628 más LibriTTS-R con 86 hablantes, 7,1 horas, 2000 pasos, mejor paso 1500) no mejoró las métricas del harness, por lo que no se adoptó.

El control explícito de velocidad, energía y susurro se delega en un controlador seguro independiente de 8M parámetros, no en ediciones post-hoc con F0, WORLD o PSOLA. La model card también descarta que el modelo realice diseño de voz en lenguaje natural por sí mismo; el enfoque viable es diseño y luego clonación con una referencia limpia.

## Capacidades

- Clonación de voz zero-shot en contexto a partir de un audio de referencia.
- Síntesis de voz en inglés a 24 kHz.
- Ejecución local en CPU sin subida de audio a servidores.
- Almacenamiento de estados de voz de aproximadamente 1,0-1,6 MB por voz, sin conservar el audio de referencia.
- Control de dirección mediante una referencia estilizada; el control explícito de velocidad, energía y susurro se delega en un controlador externo de 8M.
- Pipeline de CLI en dispositivo con filtro de calidad de referencia (gate), auto-window, `speak`, `list` y `remove`.
- No soporta diseño de voz en lenguaje natural interno ni multilingüismo.

## Casos de uso

- Prototipado de clonación de voz en local: un investigador puede clonar una voz de referencia desde un portátil con CPU usando Pocket TTS 3.2.x y PyTorch 2.5+, sin dependencias de servicios cloud y sin exponer el audio de la persona.
- Experimentos académicos con voces CC0: al estar entrenado solo sobre LibriVox Character Voices, encaja en estudios que necesitan una línea base reproducible con datos de licencia libre y sin riesgo de uso de grabaciones de personas reales.
- Pruebas de accesibilidad y lectura de texto en dispositivos de bajo consumo: la inferencia en CPU con pesos fp32 de 64 MB permite integrar la síntesis en entornos sin GPU, como kits educativos o aplicaciones de escritorio.
- Evaluación comparativa de modelos TTS pequeños: el repositorio incluye un harness con métricas ECAPA y WavLM (similitud de identidad) y UTMOS22/v2 (naturalidad) frente a Pocket TTS 100M y open-Supertonic 2, útil para quien quiera medir alternativas en las mismas condiciones.
- Control de estilo mediante referencias: en lugar de editar prosodia de forma post-hoc, se puede preparar una referencia con el estilo deseado y adaptar velocidad o energía con el controlador externo de 8M en flujos donde la voz deba sonar consistente.
- Investigación sobre destilación y eficiencia: el modelo sirve como caso de estudio de un checkpoint de 16,6M que compite con modelos de 100M en volumen y velocidad, aunque no en identidad, y como base para experimentar con cuantización int8 o estados sin encoder.
- Evaluaciones de privacidad en pipelines de audio: al guardar solo hash, métricas y estado (1,0-1,6 MB), resulta adecuado para demostrar arquitecturas de clonación que no retienen grabaciones originales.

## Benchmarks y rendimiento

Los datos publicados en la model card proceden de un harness propio (30 lectores actuados de LCV, 4 hablantes reales de prueba, 5 frases reservadas, referencia de los primeros 6 s) y miden similitud de identidad ECAPA/WavLM (coseno frente a la referencia, más puntuación normalizada) y naturalidad UTMOS22/v2.

| Modelo | Parametros / licencia | LCV ECAPA / norm | Real ECAPA / norm | Real UTMOS22 / v2 |
|---|---|---:|---:|---:|
| Paradee Voice Pocket 7m-LCV (este modelo) | 16,6M / CC-BY-4.0 | 0,457 / 0,523 | 0,547 / 0,769 | 4,30 / 3,01 |
| Pocket 100M (solo benchmark) | 100M / CC-BY-4.0 gated | 0,552 / 0,656 | 0,660 / 1,027 | 4,37 / 3,35 |
| open-Supertonic 2 (solo benchmark) | 114,5M / OpenRAIL-M | 0,201 / 0,163 | 0,288 / 0,207 | 4,47 / 3,55 |

La model card reconoce que el Pocket 100M supera a este 7m (ECAPA +0,095 en LCV y +0,113 en reales, con menor diferencia en WavLM y UTMOS) y que open-Supertonic 2 es más natural en el conjunto real pero clona peor las voces de prueba (ECAPA 0,288, WavLM 0,915) y usa licencia OpenRAIL-M con datos de encoder no comerciales. El decoder causal fastdec-7m (2,05M, CC-BY-4.0) puede acoplarse (de 16,61M a 16,04M, 10-14% más rápido en CPU), pero degrada la identidad y UTMOS (ECAPA 0,523→0,388 y UTMOS22 3,83→3,11 en el conjunto señalado), por lo que no se recomienda como opción por defecto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos fp32 ocupan 64 MB en disco y el repositorio completo pesa 0,1 GB.
- GPU recomendadas: no se indica ninguna GPU concreta; la model card indica que la CPU es suficiente.
- Cabe en GPU de consumo: sí, dado el tamaño de 16,6M de parámetros y 64 MB en fp32; no se especifican modelos concretos de GPU.
- Despliegue: librería `pocket-tts` (3.2.x) con PyTorch 2.5 o superior; scripts propios `ondevice_voice.py` (Apache-2.0) y `TTSModel.load_model` con `config.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se cita una mejora del 10-14% en CPU con el decoder fastdec-7m, medida sin valores absolutos.
- Almacenamiento por voz: los estados ocupan aproximadamente 1,0-1,6 MB y no contienen audio de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Idiomas | Clonación identidad (real ECAPA) | Naturalidad (real UTMOS22) | Disponibilidad |
|---|---|---|---|---|---|---|
| Paradee Voice Pocket 7m-LCV | 16,6M | CC-BY-4.0 | en | 0,547 | 4,30 | Público en Hugging Face |
| Kyutai Pocket TTS 100M | 100M | CC-BY-4.0 con acceso restringido (gated) | en (100M por defecto) | 0,660 | 4,37 | Gated |
| open-Supertonic 2 | 114,5M | OpenRAIL-M | no disponible | 0,288 | 4,47 | Solo usado en benchmark |
| fastdec-7m (decoder acoplable) | 2,05M de decoder | CC-BY-4.0 | heredado | degrada (0,523→0,388) | degrada (3,83→3,11) | Componente, no modelo completo |

Otros códecs citados en la model card como referencia de tamaño y licencia: MOSS Audio Tokenizer Nano (22M, Apache, 48 kHz estéreo), WideCodec (3,7 GB, Apache, 50 Hz y 44,1 kHz), Spark BiCodec (NC-SA dentro de un modelo de 0,5B), Supertonic 115M (OpenRAIL) y MOSS-TTS-Nano (0,1B, Apache como alternativa de clase 100M con licencia permisiva).

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe.
- No implementa diseño de voz en lenguaje natural interno; requiere una referencia limpia y, si se quiere estilo, una referencia estilizada.
- La clonación no es una coincidencia exacta en todas las voces: en el harness obtiene ECAPA 0,457/0,523 en LCV y 0,547/0,769 en reales, por debajo del Pocket 100M.
- La calidad depende del audio de referencia: se recomienda 8-30 s (10-20 s ideal), habla ≥0,40, clipping ≤0,5%, planicidad espectral ≤0,30 y eco ≤0,85; las referencias cortas o con eco fueron la fuente de artefactos de eco y no deben usarse.
- Es un research preview sin evaluación de seguridad ni de producción.
- Licencia CC-BY-4.0: exige atribución a Kyutai Pocket TTS y a este modelo; la licencia del modelo base debe mantenerse.
- Riesgo de uso indebido: clonar voces sin consentimiento explícito, suplantación, fraude, engaño o desinformación; no publicar estados de voz de terceros.
- Los estados de voz (1,0-1,6 MB) no guardan el audio de referencia, pero siguen siendo datos biométricos derivados y deben tratarse con cautela.
- El decodificador fastdec-7m acelera la CPU un 10-14% pero degrada identidad y naturalidad; no se recomienda por defecto.
- No se ha publicado cuantización int8 ni estados sin encoder; el empaquetado actual es de 64 MB en fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sivasub987/paradee-voice-pocket-7m
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio del proyecto: https://github.com/siva-sub/paradee-voice
- Informe de benchmark frente a 100M: https://github.com/siva-sub/paradee-voice/blob/main/docs/BENCHMARK_100M.md
- Documento sobre opciones de códec: https://github.com/siva-sub/paradee-voice/blob/main/docs/CODEC_OPTIONS.md
