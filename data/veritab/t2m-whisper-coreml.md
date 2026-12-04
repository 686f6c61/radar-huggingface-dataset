# veritab/t2m-whisper-coreml

## Resumen

t2m-whisper-coreml es una conversión a CoreML del modelo de reconocimiento automático del habla KBLab/kb-whisper-small, desarrollado originalmente por KBLab (Kungliga biblioteket, la Biblioteca Nacional de Suecia). La conversión la firma el usuario veritab y está pensada para su uso con WhisperKit, el framework de inferencia en dispositivo de Argmax para plataformas Apple. El modelo resultante se emplea en la aplicación T2M para reconocimiento de voz en sueco ejecutado localmente en iPhone.

Se trata de una variante de Whisper small (arquitectura transformer encoder-decoder de OpenAI) afinada específicamente para sueco y posteriormente convertida a formato CoreML en precisión fp16. Los pesos no se han modificado respecto al modelo base; el único cambio es el formato de despliegue. El repositorio ocupa 0,5 GB, lo que es coherente con un modelo de aproximadamente 244 millones de parámetros en fp16.

Su relevancia es acotada pero práctica: permite ejecutar ASR en sueco sin conexión ni envío de audio a servidores, algo crítico en aplicaciones de accesibilidad o privacidad. No obstante, es un artefacto de despliegue con cero descargas y sin benchmarks publicados, orientado a un caso de uso muy concreto (iOS/macOS con WhisperKit).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | ~244 millones (heredados de Whisper small; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | fp16 (unica variante publicada) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (paquete `.mlmodelc`/`.mlpackage` para WhisperKit) |

## Arquitectura y entrenamiento

El modelo base KBLab/kb-whisper-small es un Whisper small de OpenAI (transformer encoder-decoder con atención multi-cabeza estándar) afinado por KBLab sobre datos de habla en sueco. La model card de esta conversión no detalla el volumen de tokens de audio ni la composición exacta del dataset de afinado; esa información correspondería a la ficha del modelo base, no reproducida aquí.

La contribución de este repositorio es exclusivamente de despliegue: conversión a CoreML en fp16 mediante las herramientas de Argmax (whisperkittools, commit `84f77a83c8f530022ae55fbb1a64b3351ef63c7a`). No hay reentrenamiento, RLHF, DPO ni modificación de pesos. La innovación, por tanto, es la portabilidad a Apple Neural Engine/GPU mediante CoreML y la integración con WhisperKit, no cambios en el modelado.

## Capacidades

- Transcripción de voz a texto en sueco (ASR) sobre audio de hasta 30 segundos por ventana.
- Ejecución en dispositivo (on-device) en plataformas Apple mediante CoreML y WhisperKit, sin necesidad de red.
- Integración con la API de WhisperKit: `WhisperKit.download(variant: "KBLab_kb-whisper-small", from: "veritab/t2m-whisper-coreml")`.
- Reconocimiento de habla con idioma bloqueado a sueco (el autor advierte que rinde mal en otros idiomas incluso forzando el idioma).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo puramente ASR.

## Casos de uso

- Transcripción de voz en sueco en apps iOS: la app T2M lo usa para dictado y accesibilidad, aprovechando la inferencia local en el Neural Engine del iPhone sin enviar audio a la nube.
- Notas de voz y reuniones offline: transcripción de grabaciones en sueco en dispositivos Apple sin conectividad, útil en entornos con requisitos de privacidad.
- Subtitulado local de contenido en sueco: generación de subtítulos en tiempo casi real en macOS o iOS para vídeo o pódcast en sueco.
- Asistentes de voz embebidos: integración como capa ASR en un pipeline de comandos de voz en sueco dentro de una app nativa Swift.
- Investigación en ASR de bajo recurso: punto de partida para experimentos con WhisperKit y modelos afinados en sueco, comparando rendimiento en dispositivo frente a servidor.
- Prototipado rápido en Apple Silicon: validación de flujos de transcripción con CoreML antes de invertir en infraestructura GPU en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, latencia ni comparativas numéricas; solo advierte del bajo rendimiento fuera del sueco.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 0,5 GB; en fp16 el modelo requiere aproximadamente ese orden de memoria unificada en dispositivos Apple.
- GPU recomendadas: no aplica GPU de servidor; está diseñado para Apple Neural Engine y GPU integradas de iPhone, iPad y Mac con chip Apple Silicon.
- Cabe en hardware de consumo: sí, en cualquier dispositivo Apple compatible con CoreML y WhisperKit (iPhone/iPad/Mac recientes).
- Opciones de despliegue: WhisperKit (framework nativo de Argmax); no está pensado para vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato CoreML específico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| veritab/t2m-whisper-coreml | ~244 M | ventanas de 30 s | sueco | Apache-2.0 | CoreML (WhisperKit) |
| KBLab/kb-whisper-small | ~244 M | ventanas de 30 s | sueco | Apache-2.0 | safetensors (transformers) |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingue | Apache-2.0 | safetensors, GGUF, etc. |

La diferencia clave frente a los dos anteriores es el formato: este repositorio solo es útil con WhisperKit en Apple, mientras que los otros se despliegan con transformers, faster-whisper o llama.cpp. Para rendimiento comparado no hay datos publicados en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente para sueco; el autor indica que funciona mal en otros idiomas incluso con el idioma bloqueado.
- Es un artefacto de conversión sin reentrenamiento: hereda los sesgos y errores del modelo base KBLab/kb-whisper-small.
- Riesgo de alucinación típico de Whisper en audio ruidoso, silencios largos o habla no sueca.
- Ventana de audio limitada a 30 segundos por segmento, como cualquier Whisper.
- Formato CoreML ligado a WhisperKit y a plataformas Apple; no es portable a infraestructura GPU estándar sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por posibles atribuciones adicionales.
- Repositorio con cero descargas y sin validación comunitaria: no hay evidencia pública de calidad en producción más allá del uso declarado en la app T2M.

## Enlaces

- Hugging Face: https://huggingface.co/veritab/t2m-whisper-coreml
- Modelo base: https://huggingface.co/KBLab/kb-whisper-small
- WhisperKit (Argmax): https://github.com/argmaxinc/argmax-oss-swift
- KBLab (Kungliga biblioteket): https://huggingface.co/KBLab
