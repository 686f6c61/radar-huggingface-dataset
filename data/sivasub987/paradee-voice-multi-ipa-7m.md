# sivasub987/paradee-voice-multi-ipa-7m

## Resumen

Paradee Voice multilingual IPA 7M es un checkpoint de síntesis de voz (text-to-speech) de 16,6 millones de parámetros, derivado del modelo docente `sivasub987/paradee-voice-multi-ipa-teacher-24l` (24 capas) mediante poda y ajuste fino sobre datos con transcripción fonética IPA y tonos. El autor lo publica bajo licencia CC-BY-4.0 en formato safetensors para la librería `pocket-tts`, con soporte declarado para tamil, malayo, chino mandarín, cantonés e inglés, y orientado a investigación sobre clonación de voz zero-shot.

El propio autor lo marca de forma explícita como **artefacto de investigación negativo y no utilizable**: la experimentación se cerró el 17 de diciembre de 2026 después de comprobar que tanto el docente de 24 capas como el estudiante podado de 7M producen voz rota en todos los idiomas evaluados. En la evaluación sobre 100 hablantes reservados de FLEURS, el modelo alcanza CER/WER de 1,00 en todos los idiomas (es decir, no reproduce el texto objetivo) y puntuaciones de similitud de hablante ECAPA cercanas a cero, lo que invalida su uso como clonador multilingüe.

Es relevante sobre todo como registro documentado de un resultado negativo: ilustra el efecto de podar agresivamente un modelo docente débil y de aplicar solo 2000 pasos de ajuste fino ordinario donde la destilación de respuestas del docente requeriría del orden de 296 horas y más de 100 000 pasos. No debe emplearse en producción ni como base para clonación de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo de TTS tipo Pocket TTS: flow_lm de 8 capas × d_model 224, 2 cabezas KV, tabla de texto IPA de rango 64 y cabeza de paso único ("drifting one-step head"), acoplada a un decodificador Mimi de 2,6M |
| Parametros totales | 16.611.666 (flow_lm 4.245.409 + Mimi 12.366.257); 66 MB en fp32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en safetensors fp32) |
| Idiomas soportados | Tamil (ta), malayo (ms), chino mandarín (zh), cantonés (yue), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería `pocket-tts`, ~0,1 GB de tamaño de repositorio) |

## Arquitectura y entrenamiento

El modelo es un estudiante podado a partir de un docente de 24 capas. La poda selecciona canales mediante PCA sobre la covarianza de los residuos (32 lotes, 79 688 tokens por capa) y aplica `shrink_checkpoint`: conserva las capas del docente [0, 1, 2, 3, 20, 21, 22, 23], reduce d_model de 1024 a 224, pasa de 16 a 2 cabezas KV, estrecha la FFN e impone una tabla IPA de rango 64. El `flow_net`, el token EOS, `z_proj` y el decodificador Mimi provienen del modelo previo del autor, `7m-LCV`. El tokenizador IPA tiene un vocabulario de 4000 entradas (gabrione) con respaldo a nivel de byte.

El entrenamiento consistió en 2000 pasos con tasa de aprendizaje 2e-4, tamaño de lote 8×8 y flujo "drifting", sobre 8909 filas de texto IPA más tonos construidas con FLEURS, las nuevas lenguas de LCV y datos de repetición (replay). La pérdida de flujo en validación se situó entre 1,10 y 1,13. El autor concluye que este ajuste fino ordinario es insuficiente: según su análisis, se necesitaría destilación de respuestas del docente sobre 296 horas de audio y más de 100 000 pasos, y además el propio docente es débil en chino y cantonés.

## Capacidades

- Síntesis de voz a partir de texto con transcripción fonética IPA y tonos (pipeline `text-to-speech`).
- Clonación de voz zero-shot: capacidad **declarada en el diseño, pero no funcional en este checkpoint** (ECAPA ≈ 0).
- Soporte multilingüe nominal en cinco lenguas: tamil, malayo, mandarín, cantonés e inglés.
- Decodificación de audio mediante decodificador Mimi de 2,6M de parámetros.
- Tokenización IPA con vocabulario de 4000 entradas y respaldo a nivel de byte.
- No hay capacidades de razonamiento, código, visión, tool calling ni agentes propias de un modelo de lenguaje; el artefacto es exclusivamente un modelo de voz.

## Casos de uso

- Registro de resultados negativos en investigación reproducible: el checkpoint permite reproducir y auditar la degradación de un estudiante podado frente a su docente de 24 capas, comparando CER/WER, ECAPA y UTMOS con los datos publicados.
- Estudio de técnicas de poda de modelos de voz: la metodología (selección de canales por PCA sobre covarianza residual, `shrink_checkpoint`, reducción de 16 a 2 cabezas KV) sirve como referencia para experimentos de compresión en TTS.
- Análisis de colapso de decodificación en flujos de TTS: las salidas colapsan a expresiones genéricas en inglés ("Thank you"), lo que lo convierte en un caso de estudio sobre fallos de convergencia en heads de paso único.
- Evaluación de pipelines de métricas de voz: su inclusión de WER/CER con Whisper large-v3, ECAPA y WavLM permite validar una batería de evaluación completa sobre un caso conocido como defectuoso.
- Reproducción de configuraciones `pocket-tts`: sirve para verificar la carga de un `model_config.yaml` y el flujo de inferencia de la librería en un entorno controlado.
- Docencia y formación en evaluación de modelos: ejemplo claro de por qué métricas de similitud de hablante y CER deben mirarse antes de publicar un clonador.
- **No es adecuado** para atención al cliente, generación de audiolibros, doblaje, asistentes de voz, accesibilidad, ni ningún uso en producción.

## Benchmarks y rendimiento

Evaluación sobre 100 hablantes reservados de FLEURS (20 por idioma, referencia = utt0, objetivo = utt1, transcripción con Whisper large-v3):

| Idioma | CER / WER | ECAPA | WavLM |
|---|---|---|---|
| Mandarín | CER 1,00 | -0,004 | 0,458 |
| Cantonés | CER 1,00 | 0,021 | 0,425 |
| Tamil | CER 1,00 | 0,032 | 0,363 |
| Malayo | WER 1,00 | 0,026 | 0,350 |
| Inglés | WER 1,01 | 0,011 | 0,615 |

Calidad percibida (UTMOS22 / UTMOSv2): mandarín 1,62/2,51; cantonés 1,76/2,69; tamil 1,73/2,40; malayo 1,63/2,59; inglés 2,06/2,16. Todas las puntuaciones UTMOS quedan por debajo del modelo base 7m del autor. El autor indica que las salidas colapsan a frases genéricas en inglés y que la identidad del hablante es prácticamente nula. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: viable; el checkpoint pesa 66 MB en fp32 (repositorio de 0,1 GB), por lo que cualquier equipo moderno puede ejecutarlo.
- VRAM estimada: por debajo de 1 GB en fp32 según el tamaño de los pesos; no disponible un dato medido de pico de memoria.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) sobra para el tamaño del modelo; en GPU de datacenter el modelo queda totalmente desaprovechado (A100/H100 innecesarias).
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en placas integradas con suficiente memoria de sistema.
- Opciones de despliegue: la vía documentada es la librería `pocket-tts` con `TTSModel.load_model(config="model_config.yaml")`; no se documentan exportaciones a GGUF, llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER/CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paradee-voice-multi-ipa-7m | 16,6M | No disponible | CER/WER 1,00 en ta, ms, zh, yue, en | CC-BY-4.0 | Hugging Face, `pocket-tts` |
| paradee-voice-multi-ipa-teacher-24l | 24 capas (parámetros totales no disponibles) | No disponible | Autor indica tamil y otras lenguas rotas; sin métricas publicadas en esta ficha | CC-BY-4.0 (según model card) | Hugging Face |
| 7m-LCV (base del autor) | ~7M (no disponible detalle) | No disponible | UTMOS superior al estudiante según el autor; sin tabla publicada | CC-BY-4.0 | Hugging Face |
| KYUTAI Pocket TTS (arquitectura de referencia) | No disponible | No disponible | No disponible | Código MIT, pesos CC-BY-4.0 | Repositorio/librería `pocket-tts` |

No se dispone de comparativas con modelos TTS multilingües de terceros en la información proporcionada.

## Limitaciones y advertencias

- **Modelo roto y no utilizable**: el autor lo declara explícitamente inutilizable para clonación multilingüe; CER/WER de 1,00 y ECAPA ≈ 0 en todos los idiomas evaluados.
- Las salidas colapsan a frases genéricas en inglés ("Thank you"), con pérdida total de la identidad del hablante.
- El docente del que deriva ya presenta debilidades en chino y cantonés, lo que propaga el fallo al estudiante.
- La poda agresiva (d_model 1024→224, 16→2 cabezas KV) y los 2000 pasos de ajuste fino son insuficientes según el propio análisis del autor, que estima necesaria destilación sobre 296 h y más de 100 000 pasos.
- Riesgo alto de alucinación de contenido hablado: no reproduce el texto de entrada.
- Restricciones de licencia: CC-BY-4.0 exige mantener los avisos de atribución de los componentes derivados (modelo docente, 7m-LCV, código MIT de Kyutai Pocket TTS, tokenizador gabrione, FLEURS CC-BY-4.0 y LCV CC0).
- Clonación de voz: requiere consentimiento expreso; prohibido el uso para suplantación de identidad.
- El autor aclara que no existe línea base "18m", ni "Breeze", ni reclamo de modelo compacto de clase 100M.
- No debe desplegarse en producción bajo ningún supuesto; el artefacto se conserva solo como registro negativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sivasub987/paradee-voice-multi-ipa-7m
- Modelo docente (24 capas): https://huggingface.co/sivasub987/paradee-voice-multi-ipa-teacher-24l
- Demo de escucha (ref vs docente 24L vs estudiante 7M): https://sivasub987-paradee-voice-demo.static.hf.space/samples/multi_ipa_final/index.html
- Informe técnico: https://github.com/siva-sub/paradee-voice/blob/main/docs/MULTILINGUAL_TEACHER_PRUNE.md
- Repositorio: https://github.com/siva-sub/paradee-voice
