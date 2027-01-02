# Zeyad89/kamip2026-selftraining-arabic-tts

## Resumen

Repositorio de ocho modelos de síntesis de voz (text-to-speech) en árabe dialectal, publicados por Zeyad Asayed (usuario Zeyad89) como material del artículo "Text-Only Self-Training for Arabic Dialect Speech Synthesis: Where an ASR Verifier Helps and Where It Cannot", presentado en el workshop KAMIP 2026 del IEEE BigData 2026 (paper S49205). El método propone entrenar TTS dialectal sin audio grabado: el modelo base lee transcripciones de texto dialectal, genera cuatro tomas por frase, un verificador ASR (Whisper-large-v3) selecciona la toma con menor CER si este es menor o igual que 0,15, y el modelo se reajusta sobre sus propias tomas conservadas.

Los ocho checkpoints cubren cinco dialectos (egipcio, saudí, del Golfo, marroquí y tunecino) partiendo de tres modelos base distintos: k2-fsa/OmniVoice (seis modelos), mohammedaly22/VoiceTut-TTS (uno) y SWivid/Habibi-TTS (dos). El repositorio ocupa 10,1 GB en formato safetensors y tiene pipeline `text-to-speech`. Es relevante porque demuestra una vía de adaptación dialectal que no requiere corpus de voz etiquetados, con verificación automática de calidad y resultados reproduciblemente documentados por toma conservada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos TTS derivados de k2-fsa/OmniVoice, mohammedaly22/VoiceTut-TTS y SWivid/Habibi-TTS; los Habibi usan checkpoint F5-TTS con `ema_model_state_dict`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada de texto; no se indica límite máximo de caracteres ni de tokens) |
| Tipos de cuantizacion | No disponible (pesos OmniVoice guardados en fp16; no se listan cuantizaciones) |
| Idiomas soportados | Árabe dialectal: egipcio (arz), saudí (ars), del Golfo (afb), marroquí (ary) y tunecino (aeb) |
| Licencia | `other` / `see-per-model-section`: OmniVoice según modelo base, VoiceTut Apache 2.0, Habibi CC BY-NC-SA 4.0 (no comercial) |
| Formato de pesos | safetensors (OmniVoice en fp16; Habibi como checkpoint F5-TTS `ema_model_state_dict`) |

Desglose por carpeta:

| Carpeta | Modelo base | Dialecto y fuente de transcripciones | Tomas conservadas | Entrenamiento | Licencia |
|---|---|---|---|---|---|
| `omnivoice-egyptian-selftrained/` | k2-fsa/OmniVoice | Egipcio, MGB-3 train split | 1.553 de 1.878 | 2.000 pasos | segun modelo base |
| `voicetut-egyptian-selftrained/` | mohammedaly22/VoiceTut-TTS | Egipcio, MGB-3 train split | 1.570 de 1.878 | 2.000 pasos | Apache 2.0 |
| `omnivoice-saudi-selftrained/` | k2-fsa/OmniVoice | Saudí, Saudi Podcasts ASR (fragmentos de unas 20 palabras) | 1.835 de 1.878 | 2.000 pasos | segun modelo base |
| `omnivoice-gulf-selftrained/` | k2-fsa/OmniVoice | Golfo, Omnilingual afb (100 enunciados de test reservados) | 200 de 209 | 2.000 pasos | segun modelo base |
| `omnivoice-moroccan-selftrained/` | k2-fsa/OmniVoice | Marroquí, Omnilingual ary | 402 de 515 | 2.000 pasos | segun modelo base |
| `omnivoice-tunisian-selftrained/` | k2-fsa/OmniVoice | Tunecino, TuniFra | 1.413 de 1.878 | 2.000 pasos | segun modelo base |
| `habibi-saudi-selftrained/` | SWivid/Habibi-TTS, Specialized/SAU | Saudí, Saudi Podcasts ASR (fragmentos de unas 20 palabras) | 959 de 1.000 | 1.045 actualizaciones | CC BY-NC-SA 4.0 |
| `habibi-moroccan-selftrained/` | SWivid/Habibi-TTS, Specialized/MAR | Marroquí, Omnilingual ary | 480 de 515 | 1.136 actualizaciones | CC BY-NC-SA 4.0 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de los modelos (capas, tipo de decoder, codec acústico o vocoder): la model card solo identifica los modelos base y el formato de los checkpoints. Los seis modelos OmniVoice se basan en k2-fsa/OmniVoice y se cargan como cualquier checkpoint de esa familia, seleccionando el identificador de dialecto como idioma (arz, ars, afb, ary o aeb). Los dos modelos Habibi se basan en SWivid/Habibi-TTS (configuración F5-TTS, con `ema_model_state_dict`) y exigen el vocabulario especializado de Habibi correspondiente y una voz de referencia.

El entrenamiento sigue un procedimiento de autoentrenamiento solo texto ("self-training"): para cada transcripción dialectal el modelo genera cuatro tomas, Whisper-large-v3 transcribe cada toma y se mide el CER frente a la transcripción original; se conserva la mejor toma siempre que su CER sea menor o igual que 0,15, y el modelo se reajusta sobre el conjunto de tomas conservadas. No se emplea voz grabada. Hiperparámetros comunes: tasa de aprendizaje 1e-5. En los modelos OmniVoice: 2 GPU, lote de 8.192 tokens, semilla 42 y pesos guardados en fp16. Los modelos Habibi se regeneraron primero y las 1.439 tomas regeneradas produjeron la misma transcripción de Whisper que las originales. Los ocho modelos fueron reentrenados en diciembre de 2026 con los mismos datos, configuraciones, semillas y versiones de modelo base, porque los checkpoints del artículo se perdieron en un reinicio de nodo, por lo que las métricas pueden diferir ligeramente de las publicadas.

## Capacidades

- Síntesis de voz a partir de texto en árabe dialectal para cinco variantes: egipcio, saudí, del Golfo, marroquí y tunecino.
- Selección de dialecto mediante identificador de idioma en los modelos OmniVoice (arz, ars, afb, ary, aeb).
- Clonación o condicionamiento por voz de referencia en los modelos Habibi, que requieren voz de referencia y vocabulario especializado.
- Generación de múltiples tomas por frase (hasta cuatro en el procedimiento de autoentrenamiento) y filtrado automático de calidad mediante CER con Whisper-large-v3.
- Entrada de texto de aproximadamente 20 palabras o más en los modelos entrenados con fragmentos de Saudi Podcasts ASR (no se especifica un límite formal de longitud).
- No se declara soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Investigación en TTS dialectal de bajo recurso: reproducir o extender el método de autoentrenamiento usando transcripciones de texto sin grabaciones, evaluando el efecto del verificador ASR con el umbral de CER 0,15.
- Evaluación comparativa de modelos base: contrastar OmniVoice frente a VoiceTut en egipcio con el mismo conjunto de tomas conservadas (1.553 y 1.570 de 1.878) y los mismos 2.000 pasos, para aislar el efecto del modelo base.
- Estudio del filtrado por CER: analizar la relación entre tomas conservadas y calidad final en dialectos con distinto porcentaje de aceptación (Golfo 200/209 frente a Marroquí 402/515 y Tunecino 1.413/1.878).
- Generación de habla dialectal para prototipos de accesibilidad en árabe: convertir texto en voz con dialectos egipcio o saudí, verificando manualmente la calidad antes de cualquier uso real, dado que el uso declarado es solo de investigación.
- Creación de conjuntos sintéticos de habla para experimentos de ASR dialectal en laboratorio, siempre que no se redistribuyan las tomas y se respeten las licencias no comerciales de los modelos Habibi.
- Docencia y demostraciones sobre autoentrenamiento con verificación automática: mostrar cómo un modelo puede ser su propio etiquetador y cómo un verificador ASR define los límites del método ("dónde ayuda y dónde no").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existe un artículo con resultados, pero no incluye métricas (CER, MOS, etc.) ni comparativas numéricas; además advierte de que los modelos del repositorio fueron reentrenados y que los números pueden diferir ligeramente de los del artículo.

## Requisitos de hardware

- El repositorio completo ocupa 10,1 GB, pero no se indica el tamaño de cada checkpoint; la VRAM necesaria por modelo no está disponible.
- Los modelos OmniVoice se entrenaron en 2 GPU con lote de 8.192 tokens y pesos en fp16; no se especifica el modelo de GPU ni la memoria empleada.
- GPU recomendadas: no disponible. No se indica compatibilidad con GPU de consumo (RTX 4090 u otras).
- Opciones de despliegue: los modelos OmniVoice se cargan como checkpoints estándar de k2-fsa/OmniVoice; los Habibi se cargan como checkpoints F5-TTS (`ema_model_state_dict`) con vocabulario especializado y voz de referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son habituales para TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dialectos árabes | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAMIP 2026 self-training (este repo) | Fine-tunes TTS | Egipcio, saudí, Golfo, marroquí, tunecino | no disponible | Mixta: según base, Apache 2.0 y CC BY-NC-SA 4.0 | Pública en Hugging Face; tomas de entrenamiento no liberadas |
| k2-fsa/OmniVoice | Modelo base TTS | No disponible | no disponible | Código Apache 2.0; términos del modelo en su página | Pública en Hugging Face |
| mohammedaly22/VoiceTut-TTS | Modelo base TTS | No disponible | no disponible | Apache 2.0 | Pública en Hugging Face |
| SWivid/Habibi-TTS | Modelo base TTS (F5-TTS) | Saudí (SAU) y marroquí (MAR) según variantes especializadas | no disponible | CC BY-NC-SA 4.0 | Pública en Hugging Face |

No hay datos de rendimiento (CER, MOS) de ninguno de los modelos en la información disponible para establecer comparación cuantitativa.

## Limitaciones y advertencias

- Uso declarado exclusivamente de investigación; la model card prohíbe su uso para suplantar a personas reales.
- Los modelos Habibi derivados son CC BY-NC-SA 4.0 y, por tanto, no comerciales.
- Los modelos OmniVoice heredan los términos del modelo base k2-fsa/OmniVoice ("see base model"), que no se detallan en la model card.
- Las tomas de entrenamiento conservadas no se publican por restricciones de licencia (MGB-3 en su copia de Hugging Face, Saudi Podcasts ASR, TuniFra y el corpus Omnilingual ASR), lo que impide replicar exactamente el entrenamiento.
- Los checkpoints originales evaluados en el artículo se perdieron; los aquí publicados son reentrenamientos y las métricas pueden variar ligeramente respecto al artículo.
- Algunos dialectos se entrenaron con muy pocas tomas conservadas (Golfo: 200; Marroquí: 402 en OmniVoice, 480 en Habibi), lo que reduce la cobertura y aumenta el riesgo de sobreajuste y de voz inestable.
- Los modelos se ajustaron sobre su propia salida generada, lo que puede propagar artefactos del modelo base y del verificador Whisper (por ejemplo, penalizar variantes dialectales que Whisper transcribe peor).
- La cobertura dialectal es limitada a cinco variantes; no se indican otros dialectos árabes ni registro de sesgo de género o de hablante.
- No se ofrecen garantías de calidad ni de inteligibilidad; no se han publicado métricas objetivas en la información disponible.
- Riesgo de alucinación acústica o de pronunciación errónea en textos fuera del dominio de entrenamiento (transcripciones de podcasts, corpus ASR y grabaciones de TuniFra/MGB-3).

## Enlaces

- Hugging Face: https://huggingface.co/Zeyad89/kamip2026-selftraining-arabic-tts
- Artículo: Z. Asayed, H. Elsafty, F. Aldabbas, D. Berghaus, R. Sifa. "Text-Only Self-Training for Arabic Dialect Speech Synthesis: Where an ASR Verifier Helps and Where It Cannot." Workshop KAMIP 2026, IEEE BigData 2026 (paper S49205); sin URL en la información disponible.
- Repositorio de código, resultados y fuente del artículo: GitHub `Zeyad-01/diacritic-fusion-adapter`, carpeta `kamip2026_selftraining/` (privado; sin URL directa en la información disponible).
- Modelos base: https://huggingface.co/k2-fsa/OmniVoice, https://huggingface.co/mohammedaly22/VoiceTut-TTS, https://huggingface.co/SWivid/Habibi-TTS
- Verificador ASR: Whisper-large-v3 (no se incluye enlace en la model card).
