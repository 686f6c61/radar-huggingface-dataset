# sivasub987/paradee-voice-pocket-7m

## Resumen

Paradee Voice Pocket 7m-LCV es un modelo de síntesis de voz (text-to-speech) compacto desarrollado por el usuario sivasub987, consistente en un ajuste fino (fine-tuning) del modelo base Kyutai Pocket TTS de 7 millones de parámetros sobre el subconjunto CC0 LibriVox Character Voices (LCV). Su propósito es la clonación de voz zero-shot en contexto: a partir de un audio de referencia de entre 8 y 30 segundos, el modelo genera voz sintetizada a 24 kHz en inglés sin necesidad de transcripción ni de un codificador de hablante independiente, y sin subir audio a ningún servicio externo.

El modelo tiene 16,6 millones de parámetros totales (de los cuales 12,37 M corresponden al códec Mimi y 4,25 M al flow-LM), ocupa 64 MB en fp32 y está diseñado para ejecutarse en CPU, lo que lo hace adecuado para despliegue en dispositivos locales. Se distribuye bajo licencia CC-BY-4.0 y se presenta como una vista previa de investigación (research preview), sin evaluación de seguridad ni de producción.

Su relevancia radica en que ofrece una alternativa de código abierto y ejecutable localmente para clonación de voz, un espacio tradicionalmente dominado por modelos propietarios o de mayor tamaño. No obstante, el propio autor reconoce que el modelo base de 100M de Kyutai obtiene mejores métricas de identidad y naturalidad, y que este ajuste de 7M está orientado a explorar el límite de compacidad más que a superar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-LM + decodificador Mimi (códec neural); modelo base Pocket TTS |
| Parametros totales | 16.611.666 (12,37M Mimi + 4,25M flow-LM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (referencia de audio de 8-30 s, ideal 10-20 s) |
| Tipos de cuantizacion | fp32 (64 MB); int8 y estados sin codificador (12 MB) indicados como trabajo futuro |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 (mantener atribución y licencia upstream) |
| Formato de pesos | safetensors (model.safetensors, 64 MB fp32) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Pocket TTS de Kyutai, que combina un flow-LM (modelo de lenguaje de flujo) de 4,25 millones de parámetros con el códec neural Mimi de 12,37 millones de parámetros. La clonación se realiza en contexto: el audio de referencia se codifica en un estado KV cacheado que condiciona la síntesis local, sin necesidad de un codificador de hablante separado ni de transcripción del audio de referencia. La salida se genera a 24 kHz en inglés.

El entrenamiento se realizó exclusivamente sobre el subconjunto CC0 LibriVox Character Voices (LCV): 628 voces de entrenamiento, 449 lectores y 2,32 horas de audio, con particiones de validación y test disjuntas por lector (132 y 60 voces respectivamente). Se excluyeron referencias de Breeze/direction y audio de usuarios. El ajuste fino consistió en 1000 pasos con batch de 8×8 y tasa de aprendizaje de 5e-5, seleccionándose el mejor paso de validación en el paso 250. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con clonación zero-shot en contexto a partir de audio de referencia.
- Clonación de voz sin transcripción ni codificador de hablante: el audio de referencia se convierte en un estado KV cacheado.
- Ejecución completamente local en CPU, sin subida de audio a servicios externos.
- Control de dirección (estilo) mediante una referencia estilizada; el control explícito de velocidad, energía y susurro se delega en un controlador seguro de 8M del autor, no en ediciones post-hoc de F0/WORLD/PSOLA.
- Generación de estados de voz compactos (~1,0-1,6 MB) que no contienen el audio de referencia, solo el estado, hash y métricas.
- No soporta diseño de voz en lenguaje natural dentro del modelo (aunque un flujo design-then-clone con un profesor/referencia limpio sí funciona).
- No soporta multilingüismo.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un LLM).

## Casos de uso

- Clonación de voz personal en local: un usuario graba 10-20 segundos de su propia voz y genera locuciones con su timbre en su propio equipo, sin enviar audio a la nube, gracias a la ejecución en CPU y a que los estados no almacenan el audio de referencia.
- Audiolibros y narración con voces de personaje: el ajuste sobre LCV (voces de personajes de LibriVox) permite narrar ficción con distintos timbres y estilos usando referencias estilizadas para marcar dirección.
- Asistentes de voz embebidos en dispositivos: al ocupar 64 MB en fp32 y ejecutarse en CPU, puede integrarse en aplicaciones de escritorio o dispositivos con recursos limitados para respuestas habladas sin dependencia de red.
- Prototipado de investigación en clonación de voz: el modelo sirve como banco de pruebas reproducible (harness con LCV y conjunto real) para comparar métricas de identidad (ECAPA/WavLM) y naturalidad (UTMOS22/v2) frente a modelos mayores.
- Generación de avisos y locuciones accesibles: síntesis de mensajes de texto a voz para aplicaciones de accesibilidad con una voz concreta y consistente, usando una referencia validada por la puerta de calidad (habla ≥ 0,40, clipping ≤ 0,5%, flatness espectral ≤ 0,30, eco ≤ 0,85).
- Evaluación de compromisos compacidad-calidad: investigadores pueden medir el coste de reducir de 100M a 7M parámetros en identidad y naturalidad, y probar variantes como el decodificador causal fastdec-7m (aunque este degrada identidad y UTMOS).

## Benchmarks y rendimiento

Datos del autor en el mismo harness (LCV actuado con 30 lectores; sonda real con 4 hablantes; 5 frases retenidas; referencia de los primeros 6 s; identidad = coseno ECAPA/WavLM con la referencia; UTMOS22/v2 sobre 20 clips reales):

| Modelo | Params / licencia | LCV ECAPA / norm | Real ECAPA / norm | Real UTMOS22 / v2 |
|---|---|---:|---:|---:|
| Paradee 7m-LCV (este modelo) | 16,6M / CC-BY-4.0 | .457 / .523 | .547 / .769 | 4,30 / 3,01 |
| Pocket 100M (solo benchmark) | 100M / CC-BY-4.0 gated | .552 / .656 | .660 / 1.027 | 4,37 / 3,35 |
| open-Supertonic 2 (solo benchmark) | 114,5M / OpenRAIL-M | .201 / .163 | .288 / .207 | 4,47 / 3,55 |

El autor indica que el modelo de 100M supera a este 7M (ECAPA +0,095 en LCV y +0,113 en real, con brechas menores en WavLM/UTMOS). open-Supertonic 2 es el más natural en el conjunto real, pero clona peor las voces de test (ECAPA .288; WavLM .915) y tiene licencia OpenRAIL-M con datos de codificador NC. El decodificador fastdec-7m (2,05M, CC-BY-4.0) es un ~10-14% más rápido en CPU pero degrada identidad y UTMOS (p. ej., SG ECAPA .523→.388, UTMOS22 3,83→3,11), por lo que no se recomienda como opción por defecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está pensado para CPU. En fp32 ocupa 64 MB de pesos.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecución en CPU ("CPU is fine", PyTorch 2.5+).
- Cabe en cualquier equipo con CPU moderna; no se indica requisito mínimo de memoria más allá del tamaño de los pesos y el estado KV (~1,0-1,6 MB por voz).
- Opciones de despliegue: librería `pocket-tts` (3.2.x), CLI local `ondevice_voice.py` (Apache-2.0) y uso directo con `TTSModel.load_model` de Pocket TTS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato indirecto es que el decodificador fastdec-7m ofrece ~10-14% más velocidad en CPU, lo que sugiere que el modelo base ya es ejecutable en CPU con latencias prácticas.

## Comparativa con modelos similares

| Modelo | Params | Licencia | Contexto / referencia | Rendimiento (ECAPA real) | Disponibilidad |
|---|---|---|---|---|---|
| Paradee 7m-LCV (este) | 16,6M | CC-BY-4.0 | 8-30 s de audio de referencia | .547 / norm .769 | Público en HF |
| Kyutai Pocket TTS 100M | 100M | CC-BY-4.0 (gated) | No detallado | .660 / norm 1.027 | Gated en HF |
| open-Supertonic 2 | 114,5M | OpenRAIL-M | No detallado | .288 / norm .207 | Público |
| fastdec-7m (decodificador) | 2,05M (decodificador) | CC-BY-4.0 | Acoplable al modelo base | Degrada identidad (.523→.388 en SG) | Público |

El modelo de 100M de Kyutai obtiene mejores métricas de identidad y naturalidad que este 7M, pero es más grande y está gated. open-Supertonic 2 es más natural (UTMOS 4,47) pero clona peor y su licencia OpenRAIL-M con datos de codificador NC no es un reemplazo directo por licencia y compacidad. El autor también cita alternativas de códec (MOSS Audio Tokenizer Nano 22M Apache, WideCodec 3,7 GB Apache, Spark BiCodec NC-SA, Supertonic 115M OpenRAIL, MOSS-TTS-Nano 0,1B Apache) como opciones de licencia limpia de clase 100M.

## Limitaciones y advertencias

- El modelo base de 100M supera a este 7M en identidad y naturalidad; este ajuste explora el límite de compacidad, no el estado del arte.
- Solo inglés; no hay soporte multilingüe.
- No hace diseño de voz en lenguaje natural dentro del modelo.
- No garantiza coincidencia exacta con cada voz de referencia.
- El empaquetado es de 64 MB en fp32; el objetivo de 12 MB (int8/sin codificador) es trabajo futuro.
- Riesgo de alucinación y artefactos: el autor advierte que las referencias cortas o con eco (Breeze) fueron la fuente de eco; se recomienda no clonar audio con eco y aplicar la puerta de calidad (8-30 s, habla ≥ 0,40, clipping ≤ 0,5%, flatness espectral ≤ 0,30, eco ≤ 0,85, UTMOS22 ≥ 3,8 opcional).
- Restricciones de licencia: CC-BY-4.0 exige mantener la atribución y la licencia upstream de Kyutai; el uso comercial está permitido con atribución, pero el modelo es una vista previa de investigación sin evaluación de seguridad ni de producción.
- Riesgos de uso indebido: clonación de voz solo para hablantes que consientan; prohibido su uso para suplantación, fraude, engaño o desinformación; no publicar estados de voz de terceros. El repositorio no incluye grabaciones de personas reales.
- No hay evaluación de sesgos ni de robustez en producción; el autor lo declara explícitamente como research preview.

## Enlaces

- Hugging Face: https://huggingface.co/sivasub987/paradee-voice-pocket-7m
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio GitHub del autor: https://github.com/siva-sub/paradee-voice
- Informe de benchmark 100M: https://github.com/siva-sub/paradee-voice/blob/main/docs/BENCHMARK_100M.md
- Opciones de códec: https://github.com/siva-sub/paradee-voice/blob/main/docs/CODEC_OPTIONS.md
