# yui-mhcp/sv2tts_siwis_v3

## Resumen
sv2tts_siwis_v3 es un sintetizador de voz en frances basado en Tacotron-2 dentro del marco SV2TTS (Speaker Verification to Text-to-Speech). Genera mel-espectrogramas a partir de texto y una embedding de hablante, que despues se convierten en audio mediante el vocoder WaveGlow del mismo autor. Lo desarrolla yui-mhcp y se integra en su proyecto text_to_speech.

Procede de un modelo multi-hablante entrenado sobre CommonVoice, VoxForge y SIWIS, y posteriormente ajustado (fine-tuning) sobre la voz concreta SIWIS. Su relevancia es practica: permite sintesis de voz en frances con una voz determinada y clonado de voz usando un codificador de hablante independiente. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato Keras con licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tacotron-2 (seq2seq encoder-decoder con attention) dentro de SV2TTS; requiere vocoder WaveGlow |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en Keras, sin variantes cuantizadas publicadas) |
| Idiomas soportados | frances (fr) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Keras (formato nativo de Keras) |

## Arquitectura y entrenamiento
El modelo es un Tacotron-2 que convierte texto en mel-espectrogramas y esta integrado en SV2TTS, que acopla una embedding de hablante para condicionar la voz. Se entreno primero como modelo multi-hablante sobre CommonVoice, VoxForge y SIWIS, y despues se ajusto sobre SIWIS para fijar la voz objetivo. La sintesis de audio final no la hace este modelo por si solo: debe combinarse con el vocoder WaveGlow del mismo autor.

Las embeddings de la voz SIWIS vienen incluidas en el modelo. Para clonar otra voz, el author indica que se calcula con el codificador de hablante audio_encoder_256_mel_lstm, usando el proyecto encoders.

## Capacidades
- Sintesis de voz en frances a partir de texto (texto a mel-espectrograma).
- Condicionamiento por embedding de hablante (voz SIWIS incluida; otras voces mediante codificador externo).
- Clonado de voz de habla en frances con la embedding calculada por audio_encoder_256_mel_lstm.
- Integracion directa con el vocoder WaveGlow para obtener la forma de onda final.
- Uso programatico desde el proyecto text_to_speech (`tts('...', lang='fr', directory='outputs')`).
- No se documentan capacidades de razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso
- Asistentes de voz en frances: sintetizar respuestas del asistente combinando este Tacotron-2 con WaveGlow para obtener audio natural en frances.
- Lectura automatica de articulos o boletines: convertir texto en audio con la voz SIWIS para accesibilidad o consumo en movil.
- Clonado de voz con consentimiento: reproducir una voz concreta calculando su embedding con audio_encoder_256_mel_lstm y usandola como condicionamiento.
- Locuciones para prototipos de videojuegos o contenidos multimedia: generar frases en frances de forma programatica sin locutor.
- Doctesting/demo de pipelines de sintesis: integrarlo en el proyecto text_to_speech para experimentar con cadenas TTS y vocoders.
- Investigacion en sintesis de voz: usar el modelo como base para comparar Tacotron-2 frente a otros sistemas en un idioma concreto (frances).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con precision; el repo ocupa unos 0,1 GB en pesos, aunque la inferencia de Tacotron-2 + WaveGlow suele consumir mas por los tensores intermedios.
- GPU recomendadas: no se indican en la informacion; por tamano y tipo de arquitectura, una GPU con 4-8 GB de VRAM deberia ser suficiente, pero es una estimacion no confirmada por el autor.
- Cabe en GPU de consumo: probablemente si, pero no hay dato oficial.
- Opciones de despliegue: el flujo documentado es el proyecto text_to_speech (Keras); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos oficiales de comparativa en la informacion proporcionada. Por categoria (TTS en frances basado en Tacotron-2 sobre SV2TTS) y por licencia, las alternativas habituales (otras voces Tacotron-2/Glow-TTS, VITS o modelos TTS comerciales en frances) no estan documentadas aqui con numeros, por lo que no se ofrece tabla comparativa.

## Limitaciones y advertencias
- Idioma unico: solo frances; no garantiza otros idiomas.
- Voz ajustada a un unico hablante (SIWIS); la similitud con otras voces no esta garantizada.
- El clonado de voz exige consentimiento del propietario segun el autor.
- Requiere combinarse con un vocoder (WaveGlow) para generar audio final.
- Licencia AGPL-3.0: obliga a liberar el codigo derivado bajo la misma licencia, con implicaciones para uso comercial cerrado.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Riesgo de alucinacion o inestabilidad en sintesis no documentado; no se reportan metricas de calidad (MOS) en la informacion disponible.
- Datos de entrenamiento con licencias diversas (CommonVoice, VoxForge GPL, SIWIS CC BY 4.0, pesos originales de NVIDIA BSD 3-Clause): revisar compatibilidad de uso.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/yui-mhcp/sv2tts_siwis_v3
- Vocoder WaveGlow: https://huggingface.co/yui-mhcp/WaveGlow
- Codificador de hablante: https://huggingface.co/yui-mhcp/audio_encoder_256_mel_lstm
- Proyecto text_to_speech: https://github.com/yui-mhcp/text_to_speech
- Proyecto encoders: https://github.com/yui-mhcp/encoders
- Dataset SIWIS: https://datashare.ed.ac.uk/handle/10283/2353
- CommonVoice (frances): https://commonvoice.mozilla.org/fr/datasets
- VoxForge: http://www.voxforge.org/
- Pesos originales Tacotron-2 (NVIDIA): https://github.com/NVIDIA/DeepLearningExamples/tree/master/PyTorch/SpeechSynthesis/Tacotron2
