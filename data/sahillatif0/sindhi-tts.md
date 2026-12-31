# sahillatif0/sindhi-tts

## Resumen

`sahillatif0/sindhi-tts` es un modelo de síntesis de voz (text-to-speech) para sindhi en escritura perso-árabe (سنڌي), desarrollado por el usuario de Hugging Face `sahillatif0`. Está basado en StyleTTS2 con decodificador HiFi-GAN a 24 kHz y se distribuye exportado a ONNX en cuantización INT8, lo que permite inferencia local tanto en CPU como en GPU sin dependencia de PyTorch en tiempo de ejecución.

El modelo resuelve un hueco concreto: la síntesis de voz de calidad para sindhi, un idioma de bajos recursos con cobertura limitada en los sistemas TTS comerciales. Incluye cobertura completa de las 52 letras del alfabeto perso-árabe sindhi, con implosivas (ٻ ڄ ڏ ڳ), retroflejas (ٽ ٺ ڊ ڍ ڻ ڙ) y aspiradas, además de un léxico de 8.158 entradas perso-árabe a IPA y dos vectores de estilo de hablante (femenino y masculino).

El repositorio ocupa 0,5 GB y el artefacto principal de inferencia es un único fichero ONNX de aproximadamente 144,5 MB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con decodificador HiFi-GAN a 24 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | sindhi (sd), escritura perso-árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`sindhi_styletts2_int8.onnx`), vectores de estilo `.npy`, léxico `.json`, configuración `.json` |
| Frecuencia de muestreo | 24.000 Hz, mono PCM |
| Vocabulario IPA | 178 tokens (tabla bloqueada) |
| Voces incluidas | 2 (`sindhi_female`, `sindhi_male`), vectores de estilo de 256 dimensiones |
| Lexico | 8.158 entradas perso-árabe a IPA (`lexicon.json`) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, inicializada (warm-start) a partir de `yl4579/StyleTTS2-LibriTTS` con decodificador HiFi-GAN de 24 kHz. El pipeline incluye un alineador de texto propio para sindhi, un módulo `AuxiliaryASR` entrenado específicamente para este idioma, con métricas reportadas de `eval/ctc: 0.0155` y `eval/acc: 90,58%`, y un léxico de pronunciación de 8.158 entradas perso-árabe a IPA.

El entrenamiento se realizó sobre 12.000 clips de estudio (aproximadamente 18 horas) del corpus AI4Bharat Rasa, con 6.000 clips femeninos y 6.000 masculinos a 24 kHz mono. El checkpoint seleccionado es el de la época 2, con `Val Mel: 0,261`, `Val Dur: 0,633` y `Val F0: 1,546`, elegido mediante prueba de escucha humana por su pronunciación sindhi más natural y precisa. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación por preferencias.

La innovación práctica principal es la exportación a ONNX en INT8, que elimina la dependencia de PyTorch en inferencia y permite ejecución en CPU, CUDA, DirectML o CoreML a través de `onnxruntime`.

## Capacidades

- Síntesis de voz (text-to-speech) en sindhi con escritura perso-árabe.
- Cobertura completa del alfabeto sindhi de 52 letras, incluidas implosivas, retroflejas y consonantes aspiradas.
- Dos voces predefinidas mediante vectores de estilo de 256 dimensiones: femenina y masculina.
- Conversión grafema-fonema (G2P) basada en léxico de 8.158 entradas con respaldo a reglas contextuales para palabras fuera del léxico.
- Soporte opcional de diacríticos (اِعراب) para mejorar la desambiguación de palabras sin vocalizar.
- Inferencia en CPU sin PyTorch y en GPU mediante `onnxruntime` (CUDA, DirectML, CoreML).
- Interfaz de línea de comandos (`sindhi-tts speak`) y API de Python (`SindhiTTSOnnx`).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es exclusivamente un modelo TTS.

## Casos de uso

- Narración de contenidos en sindhi: el modelo sintetiza voz natural a 24 kHz a partir de texto perso-árabe, adecuado para audiolibros, artículos periodísticos o material divulgativo en sindhi, un idioma con escasa oferta de TTS de calidad.
- Asistentes de voz locales en sindhi: al ejecutarse en ONNX sobre CPU sin PyTorch, puede integrarse en asistentes de escritorio o dispositivos embebidos que atiendan consultas en sindhi sin depender de servicios en la nube.
- Locución de noticias y boletines: las dos voces (femenina y masculina) permiten alternar locutores en boletines informativos o programas de radio generados automáticamente.
- Material educativo accesible: conversión de textos escolares en sindhi a audio para estudiantes con dificultades de lectura o para aprendizaje de idiomas, aprovechando la cobertura completa del alfabeto con implosivas y retroflejas.
- Integración en pipelines de voz a voz: combinado con los modelos STT del mismo autor (`whisper-small-sindhi`, `whisper-tiny-sindhi`), permite construir un pipeline completo de reconocimiento y síntesis de voz en sindhi para aplicaciones de atención al público.
- Sistemas de megafonía o avisos automatizados: generación de mensajes pregrabados en sindhi para transporte, comercio o administración pública, con la ventaja de un artefacto de 144,5 MB desplegable en hardware modesto.
- Prototipado e investigación en TTS de bajos recursos: el léxico IPA, el alineador y los vectores de estilo publicados sirven como base para experimentos de adaptación a otras variedades o de mejora de la prosodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos de evaluación que aparecen en la model card son métricas internas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Alineador AuxiliaryASR, CTC eval | 0,0155 |
| Alineador AuxiliaryASR, accuracy eval | 90,58% |
| Val Mel (epoca 2) | 0,261 |
| Val Dur (epoca 2) | 0,633 |
| Val F0 (epoca 2) | 1,546 |

No se proporcionan métricas objetivas de calidad de audio sintetizado (MOS, MCD ni similares) ni comparaciones con otros sistemas TTS en sindhi.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto INT8 ocupa aproximadamente 144,5 MB, por lo que el consumo de memoria es reducido y compatible con CPU.
- GPU recomendadas: no se especifican modelos concretos; el autor indica soporte de CUDA, DirectML y CoreML mediante `onnxruntime`, además de ejecución en CPU.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (144,5 MB en INT8) es viable en cualquier GPU de consumo con soporte de `onnxruntime`, aunque no se detallan modelos concretos.
- Opciones de despliegue: `onnxruntime` (CPU, CUDA, DirectML, CoreML) a través del paquete `sindhi-tts`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos TTS comparables para sindhi con los que establecer una comparativa de parámetros, contexto, rendimiento y licencia. Como referencia del propio ecosistema del autor, existen modelos STT (no TTS) para sindhi:

| Modelo | Tarea | Tamano | Licencia |
|---|---|---|---|
| `sahillatif0/sindhi-tts` | TTS (sindhi) | ONNX INT8 ~144,5 MB | Apache 2.0 |
| `sahillatif0/whisper-small-sindhi` | STT (sindhi) | Whisper Small, 244M, FP16 | no disponible en la información |
| `sahillatif0/faster-whisper-small-sindhi-int8` | STT (sindhi) | ~250 MB INT8 | no disponible en la información |
| `sahillatif0/whisper-tiny-sindhi` | STT (sindhi) | Whisper Tiny, 39M, FP16 (79,5 MB) | no disponible en la información |
| `sahillatif0/faster-whisper-tiny-sindhi-int8` | STT (sindhi) | 43,9 MB INT8 | no disponible en la información |

## Limitaciones y advertencias

- Entrenado únicamente con voz de estudio limpia (AI4Bharat Rasa); el rendimiento puede degradarse con texto que requiera estilos expresivos, emocionales o ruido de fondo.
- Las palabras perso-árabe sin vocalizar que no estén en `lexicon.json` recurren a reglas contextuales de G2P, lo que puede producir pronunciaciones ambiguas o incorrectas; añadir diacríticos (اِعراب) mejora la desambiguación.
- Solo cubre el idioma sindhi en escritura perso-árabe; no soporta otros idiomas ni la variante en escritura devanagari.
- Solo incluye dos voces (femenina y masculina); no hay clonación de voz ni control fino de prosodia documentado.
- No se han publicado métricas objetivas de calidad (MOS u otras) ni benchmarks frente a alternativas, por lo que la evaluación de calidad se basa en la prueba de escucha humana del autor.
- No se documentan sesgos específicos del modelo, pero al entrenarse sobre un corpus de estudio concreto puede reflejar las características de los hablantes de ese corpus.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, aunque conviene revisar las condiciones del corpus AI4Bharat Rasa para usos derivados.
- El modelo es exclusivamente TTS; no debe esperarse ninguna capacidad de comprensión, razonamiento o generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahillatif0/sindhi-tts
- StyleTTS2 (repositorio base): https://github.com/yl4579/StyleTTS2
- StyleTTS2 en Hugging Face: https://huggingface.co/yl4579/StyleTTS2-LibriTTS
- Corpus AI4Bharat Rasa: no se proporciona enlace directo en la información disponible
- STT relacionado (Whisper Small sindhi): https://huggingface.co/sahillatif0/whisper-small-sindhi
- STT relacionado (faster-whisper Small sindhi INT8): https://huggingface.co/sahillatif0/faster-whisper-small-sindhi-int8
- STT relacionado (Whisper Tiny sindhi): https://huggingface.co/sahillatif0/whisper-tiny-sindhi
- STT relacionado (faster-whisper Tiny sindhi INT8): https://huggingface.co/sahillatif0/faster-whisper-tiny-sindhi-int8
