# sijirama/naija-asr-nano

## Resumen

naija-asr-nano es un checkpoint de investigación publicado por el usuario sijirama en Hugging Face, consistente en un ajuste fino completo del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (aproximadamente 450 millones de parámetros) para cuatro lenguas de Nigeria: yoruba, hausa, igbo y pidgin nigeriano. El modelo base, desarrollado por Cohere, no estaba entrenado específicamente para estas lenguas, y el autor documenta que en pruebas informales el modelo original llegaba a devolver caracteres japoneses ante audio en yoruba. El ajuste fino busca corregir ese comportamiento y proporcionar transcripciones reconocibles en las cuatro lenguas objetivo.

La relevancia del checkpoint es doble. Por un lado, aborda una carencia real de herramientas ASR para lenguas africanas de bajos recursos, donde los modelos multilingües genéricos suelen fallar estrepitosamente. Por otro, el autor publica una evaluación interna honesta que muestra reducciones relativas de WER de entre el 62 % y el 86 % respecto al modelo base, aunque con la advertencia explícita de que se trata de resultados internos sobre 100 clips por lengua y no de un benchmark independiente.

El modelo se distribuye con pesos en safetensors, licencia compuesta apache-2.0-and-cc-by-4.0, y está pensado para investigación, no para producción. El autor lo describe como "early research, not a finished or state-of-the-art model" y solicita activamente retroalimentación de hablantes nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere transcribe 2.0 nano (modelo seq2seq de reconocimiento de voz, según `AutoModelForSpeechSeq2Seq`) |
| Parametros totales | 455.986.551 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de entrenamiento de 448 tokens de audio) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; safetensors) |
| Idiomas soportados | yoruba (yo), hausa (ha), igbo (ig), pidgin nigeriano (pcm) |
| Licencia | apache-2.0-and-cc-by-4.0 (modelo base Apache 2.0; datos CC BY 4.0) |
| Formato de pesos | safetensors |
| Tamano del repo | 1.0 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano (revision 5c711e69110b) |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Cohere transcribe 2.0 nano, un modelo seq2seq para transcripción de audio cargado mediante `AutoModelForSpeechSeq2Seq` en la librería transformers. El ajuste fino es completo (todos los parámetros), sin adaptadores LoRA. Se entrenó con AdamW de 8 bits, tasa de aprendizaje de 1e-5 con schedule coseno, precisión bfloat16, micro-batch de tamaño 1 y longitud de secuencia de 448. El checkpoint final corresponde al paso 140.000, reanudado desde un checkpoint guardado en el paso 55.000.

Los datos de entrenamiento consisten en 70.000 enunciados seleccionados de los conjuntos African Voices / WaZoBiaSpeech: 28.000 en pidgin nigeriano, 14.000 en yoruba, 14.000 en hausa y 14.000 en igbo. Los clips se convirtieron a mono 16 kHz, se filtraron a duraciones de entre 4 y 35 segundos, se eliminaron transcripciones vacías y audios duplicados, y se excluyeron los hablantes de evaluación del conjunto de entrenamiento. Con 140.000 pasos sobre 70.000 filas, el entrenamiento cubrió aproximadamente dos pasadas sobre los datos seleccionados. No se documenta el uso de RLHF ni DPO.

Una innovación destacable es la incorporación de controles explícitos de lengua (`yo`, `ha`, `ig`, `pcm`) que el modelo base no reconocía de serie. El autor incluye un script auxiliar `patch_cohere_language_controls.py` para entornos donde transformers no reconoce esos códigos, que debe aplicarse antes de importar el procesador de Cohere.

## Capacidades

- Transcripción automática de voz a texto en yoruba, hausa, igbo y pidgin nigeriano con control explícito de lengua.
- Modo de transcripción `clean` mediante `apply_transcription_request`, que normaliza la salida.
- Procesamiento de audio en mono a 16 kHz, con clips de entre 4 y 35 segundos en el entrenamiento.
- Soporte de `trust_remote_code` para cargar procesador y modelo con código personalizado.
- Integración con el ecosistema transformers (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en pidgin nigeriano: el modelo ofrece un WER del 13,19 % en la evaluación interna, el mejor resultado de las cuatro lenguas, lo que lo hace adecuado para documentar conversaciones informales en este registro.
- Subtitulado de contenido audiovisual en yoruba: con un WER del 35,25 % y CER del 15,48 %, puede servir como primera pasada para generar subtítulos que un hablante nativo revise y corrija.
- Investigación lingüística en hausa: el CER del 3,13 % sugiere que la salida a nivel de carácter es razonablemente fiable, útil para tareas de anotación asistida o análisis fonético.
- Prototipado de asistentes de voz para igbo: con un WER del 22,27 %, permite construir demos y pruebas de concepto de interfaces habladas en esta lengua, siempre con revisión humana.
- Generación de corpus transcritos para entrenamiento de modelos posteriores: el checkpoint puede usarse para pre-anotar audio de African Voices y acelerar la creación de datasets etiquetados.
- Evaluación comparativa de ASR multilingüe en lenguas africanas: sirve como referencia reproducible para investigadores que quieran medir el salto respecto al modelo base Cohere nano en estas cuatro lenguas.
- Despliegue en entornos de investigación con GPU de gama media: con 456 millones de parámetros y pesos en bfloat16 (aproximadamente 1 GB), cabe en GPUs de consumo como una RTX 4090 o incluso una RTX 3090.

## Benchmarks y rendimiento

Evaluación interna del autor sobre un conjunto `dev_test` disjunto por hablante: 100 clips por lengua, 400 en total. El modelo base se evaluó en modo de detección automática de lengua; el ajustado, con control explícito de lengua.

| Lengua | nano auto WER / CER | naija-asr-nano WER / CER | Reducción relativa de WER |
|---|---:|---:|---:|
| Pidgin nigeriano | 34,79 % / 18,20 % | 13,19 % / 7,12 % | 62,1 % |
| Yoruba | 119,38 % / 90,28 % | 35,25 % / 15,48 % | 70,5 % |
| Hausa | 100,15 % / 89,61 % | 14,06 % / 3,13 % | 86,0 % |
| Igbo | 99,68 % / 85,12 % | 22,27 % / 6,71 % | 77,7 % |
| **Media macro** | **88,50 % / 70,80 %** | **21,19 % / 8,11 %** | **76,1 % WER / 88,5 % CER** |

Advertencia del autor: la comparación enfrenta el modelo base en modo automático con el ajustado usando control explícito de lengua, por lo que mide los dos modos de uso previstos y no aísla la ganancia atribuible solo al ajuste fino. Son resultados internos, no un benchmark independiente, y no establecen comportamiento en todos los acentos, regiones, condiciones de grabación ni cambio de código.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para los pesos en bfloat16; en torno a 2-3 GB con overhead de activaciones y procesador de audio para inferencia con batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3090, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares; también en GPUs con 4-6 GB.
- Opciones de despliegue: transformers con `AutoModelForSpeechSeq2Seq` y `trust_remote_code=True`; requiere el script `patch_cohere_language_controls.py` si la instalación de transformers no reconoce los códigos `yo`, `ha`, `ig`, `pcm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naija-asr-nano | 456 M | no disponible | yo, ha, ig, pcm | apache-2.0-and-cc-by-4.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | ~450 M | no disponible | multilingüe (sin entrenamiento específico en las cuatro lenguas) | Apache 2.0 | Hugging Face |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingüe (cobertura limitada en lenguas africanas) | MIT | Hugging Face, OpenAI |

El modelo base Cohere nano es la referencia directa: sin ajuste fino específico, su WER en yoruba supera el 100 % y en hausa e igbo ronda el 100 %, frente al 14-35 % del checkpoint ajustado. Whisper large-v3, con 1.550 millones de parámetros, es un competidor genérico multilingüe, pero no se dispone de cifras comparativas en las cuatro lenguas en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación experimental: el propio autor lo describe como no listo para producción ni estado del arte.
- Calidad inconsistente: puede omitir palabras, usar la lengua o el alfabeto equivocados y normalizar la ortografía de forma irregular.
- Riesgo de alucinación: el modelo base ya producía caracteres japoneses ante audio en yoruba; el ajuste lo mitiga pero no se documenta una eliminación completa del fenómeno.
- Evaluación limitada: 100 clips por lengua, resultados internos, sin archivos de comparación publicados; no cubre todos los acentos, regiones, condiciones de grabación ni cambio de código.
- La comparación de benchmarks no aísla el efecto del ajuste fino del de usar control explícito de lengua.
- Licencia compuesta: modelo base Apache 2.0 y datos CC BY 4.0; conviene revisar los términos de atribución antes de uso comercial.
- Requiere revisión por hablantes nativos antes de confiar en las transcripciones.
- Dependencia de `trust_remote_code` y de un script auxiliar para los controles de lengua, lo que añade fricción de despliegue y superficie de riesgo en entornos aislados.
- No se documentan sesgos específicos más allá de las limitaciones de cobertura dialectal y de calidad señaladas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sijirama/naija-asr-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset pidgin nigeriano: https://huggingface.co/datasets/Africanvoice/naija_african_voices
- Dataset yoruba: https://huggingface.co/datasets/Africanvoice/yoruba_african_voices
- Dataset hausa: https://huggingface.co/datasets/Africanvoice/hausa_african_voices
- Dataset igbo: https://huggingface.co/datasets/Africanvoice/igbo_african_voice
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
