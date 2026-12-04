# talkxo/sangam-onnx

## Resumen

Sangam es un modelo de reconocimiento automático del habla (ASR) especializado en hindi y hinglish, es decir, en el cambio de código (code-switching) entre hindi e inglés que caracteriza el habla cotidiana en la India. Lo desarrolla TalkXO y su rasgo distintivo es que transcribe las palabras hindi en caracteres devanagari y mantiene las palabras inglesas en alfabeto latino, imitando la forma en que los hablantes bilingües escriben realmente. Esta página concreta aloja la compilación ONNX de 8 bits, pensada para ejecutarse íntegramente en el dispositivo en Windows, Android, Linux y Mac mediante ONNX Runtime.

El modelo es una variante cuantizada del build Core ML de Sangam, con los mismos pesos (identificados como `n3-slang1`) pero convertidos a enteros de 8 bits y empaquetados en el formato de transductor NeMo que consume sherpa-onnx. Ocupa aproximadamente 201 MB repartidos en tres ficheros (encoder, decoder y joiner) más el vocabulario de 641 tokens. Su relevancia actual reside en que ofrece ASR bilingüe de calidad razonable sin conexión, sin enviar audio a la nube, lo que lo hace atractivo para aplicaciones de dictado y accesibilidad en mercados con conectividad limitada.

La arquitectura subyacente es un transductor Conformer, derivado del modelo IndicConformer Hindi de AI4Bharat y afinado con datos de IndicVoices, Vaani y material específico de jerga. La licencia no está declarada en esta página, lo que supone una limitación importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Conformer (encoder + prediction network + joiner), formato NeMo transducer |
| Parametros totales | no disponible (pesos int8 de ~201 MB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; validado hasta 15 s según el autor) |
| Tipos de cuantizacion | int8 (8 bits) en los tres componentes |
| Idiomas soportados | hindi (hi) e inglés (en), con code-switching hinglish |
| Licencia | no disponible |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo es un transductor (RNN-T) con encoder de tipo Conformer, la misma familia que IndicConformer Hindi de AI4Bharat, del que deriva. Se compone de tres redes: el encoder procesa las características acústicas, la prediction network modela la secuencia de tokens previa y el joiner combina ambas para producir la distribución sobre el vocabulario de 641 piezas. La decodificación es greedy search sin modelo de lenguaje externo, y el front-end de audio (16 kHz mono) se configura automáticamente a partir de metadatos embebidos en los ficheros ONNX.

Los datos de entrenamiento proceden de IndicVoices (AI4Bharat), Vaani (ARTPARK e IISc), HiACC y Maya 2 Native para el habla con jerga. No se detalla en esta página el número de horas ni la composición exacta del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias; esa información se remite a la página principal del build Core ML. La innovación principal no es arquitectónica sino de producto: el vocabulario y el post-procesado están diseñados para preservar la mezcla hindi-inglés tal como se escribe, y la compilación a int8 mantiene el modelo por debajo de 200 MB para despliegue móvil.

## Capacidades

- Transcripción de voz a texto en hindi y en inglés, con manejo nativo de code-switching hinglish.
- Salida en escritura mixta: palabras hindi en devanagari y palabras inglesas en alfabeto latino.
- Ejecución totalmente local y offline mediante sherpa-onnx, sin dependencia de servicios en la nube.
- Decodificación greedy sin modelo de lenguaje, lo que reduce latencia y tamaño.
- Compatibilidad con el pipeline `nemo_transducer` de sherpa-onnx para despliegue multiplataforma.
- Post-procesado opcional (no incluido en estos ficheros) para convertir números hablados a dígitos y transliterar la línea completa a caracteres latinos.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz en aplicaciones móviles Android: el modelo cabe en ~200 MB y se ejecuta en el dispositivo, por lo que permite escribir mensajes en hinglish sin conexión y sin enviar audio a servidores.
- Accesibilidad para hablantes bilingües: subtitulado en tiempo casi real de conversaciones informales donde se alternan hindi e inglés, preservando la ortografía natural de cada idioma.
- Asistentes de voz para mercados indios con conectividad intermitente: la inferencia local evita fallos por red y cumple requisitos de privacidad al no salir el audio del terminal.
- Transcripción de notas de voz y reuniones cortas: adecuado para clips de hasta 15 segundos, útil para mensajería y notas rápidas.
- Aplicaciones de aprendizaje de idiomas: permite mostrar al estudiante cómo se escribe lo que ha dicho, diferenciando las palabras inglesas de las hindi.
- Digitalización de encuestas y formularios de campo: grabaciones breves en zonas rurales donde el habla mezcla hindi e inglés pueden transcribirse en un portátil Windows con sherpa-onnx.
- Integración en pipelines de subtitulado para creadores de contenido hinglish que necesitan texto editable sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos para esta compilación concreta en la información disponible. El autor indica que el 8,85 % de WER de la página principal corresponde al build Core ML, y que una compilación ONNX int8 anterior (Sangam 3, antes de la ronda de jerga) obtuvo 8,91 % sobre el mismo conjunto de 753 clips. Esta compilación no ha sido evaluada.

| Metrica | Valor | Notas |
|---|---|---|
| WER (build Core ML) | 8,85 % | Medido sobre 753 clips; no aplica a este build |
| WER (ONNX int8 anterior) | 8,91 % | Sangam 3, antes de la ronda de jerga |
| WER (este build ONNX int8) | no disponible | No evaluado por el autor |
| Velocidad | ~260 ms para 21,6 s de audio | Mac M4 Max, sherpa-onnx 2.0.3, CPU, 4 hilos |

## Requisitos de hardware

- VRAM/RAM estimada: al ser un modelo int8 de ~201 MB, requiere del orden de 300-500 MB de memoria en ejecución, aunque el autor no publica cifras exactas.
- GPU recomendadas: no requiere GPU; está diseñado para CPU. Funciona en Apple Silicon (validado en M4 Max), x86 y ARM.
- Cabe en cualquier dispositivo de consumo: móviles Android, Raspberry Pi y portátiles modestos, siempre que haya CPU suficiente para inferencia en tiempo real.
- Opciones de despliegue: sherpa-onnx (CLI `sherpa-onnx-offline` y bindings para Android, iOS, Windows, Linux y Mac), ONNX Runtime directamente.
- Latencia y throughput: ~260 ms para 21,6 s de audio en CPU de M4 Max con 4 hilos (medido por el autor); no hay datos para Windows ni móviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sangam ONNX int8 (este) | ~201 MB int8 | clips cortos (~15 s validados) | hi, en, hinglish | no disponible | ONNX |
| IndicConformer Hindi (AI4Bharat) | no disponible | no disponible | hi | MIT | varios |
| Whisper (OpenAI, small/medium) | 244M / 769M | 30 s | multilingüe | MIT | safetensors, GGUF, ONNX |
| Maya 2 Native | no disponible | no disponible | multilingüe | Apache-2.0 | varios |

Frente a IndicConformer, Sangam añade el manejo explícito del code-switching y el empaquetado int8 para móvil. Frente a Whisper, sacrifica cobertura multilingüe y contexto de 30 s a cambio de menor tamaño, salida en escritura mixta y especialización en hinglish. No se dispone de comparativas de WER entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en esta página, lo que impide confirmar si el uso comercial está permitido; es un bloqueo potencial para producción.
- El WER de esta compilación int8 concreta no ha sido medido; solo se conoce el de builds anteriores y el del build Core ML.
- No se han validado el rendimiento ni el consumo de memoria en Windows ni en teléfonos.
- El autor solo ha probado audio de hasta 15 segundos, sin ruido y de un único hablante; no hay garantías para grabaciones largas, ruidosas o con varios locutores.
- La salida puede escribir palabras inglesas en devanagari (por ejemplo, मीटिंग); el post-procesado que las devuelve a latino no forma parte de estos ficheros.
- Decodificación greedy sin modelo de lenguaje: mayor tasa de error en nombres propios y términos poco frecuentes.
- Riesgo de alucinación inherente a los sistemas ASR en audio ambiguo o con acento marcado.
- Sesgos potenciales derivados de los corpus de entrenamiento (IndicVoices, Vaani), que pueden infrarepresentar determinados dialectos o registros.

## Enlaces

- Página del modelo: https://huggingface.co/talkxo/sangam-onnx
- Build Core ML (página principal con detalles de entrenamiento y créditos): https://huggingface.co/talkxo/sangam-coreml
- Demo en el navegador: https://huggingface.co/spaces/talkxo/sangam
- Organización TalkXO: https://huggingface.co/talkxo
- IndicConformer Hindi (AI4Bharat): https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Maya 2 Native: https://huggingface.co/maya-research/maya2-native
