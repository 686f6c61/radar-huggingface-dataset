# strangelab/SenseVoiceSmall-audio.cpp-GGUF-Q4_K

## Resumen

SenseVoiceSmall-audio.cpp-GGUF-Q4_K es una cuantizacion en formato GGUF de tipo Q4_K del modelo de reconocimiento automatico del habla SenseVoiceSmall, desarrollado originalmente por FunAudioLLM (equipo de Alibaba) y empaquetado por el usuario strangelab para su uso con los runtimes audio.cpp y FunASR. El modelo resuelve el problema de la transcripcion de voz multilingue en entornos sin GPU, ofreciendo un unico archivo de 138 MB (138.090.208 bytes) que se ejecuta en CPU con deteccion automatica del idioma.

Se trata de un modelo compacto de aproximadamente 234 millones de parametros, especializado en reconocimiento de voz para cinco idiomas: mandarin (zh), cantonés (yue), ingles (en), japones (ja) y coreano (ko). Su relevancia actual radica en que proporciona una alternativa de baja huella de memoria (unos 205 MB de RSS maximo medido en FunASR) con una tasa de error media del 10,28 % en FLEURS, muy cercana al 9,7 % del Q8_0 oficial de 254 MB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados y transcripcion offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento del habla basado en SenseVoiceSmall; el detalle interno de la arquitectura no se especifica en la informacion disponible) |
| Parametros totales | 233.999.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (este repositorio); en la evaluacion comparativa se mencionan Q4_0, Q5_0 y Q8_0 de otros paquetes |
| Idiomas soportados | chino mandarin (zh), cantonés (yue), ingles (en), japones (ja), coreano (ko) |
| Licencia | funasr-model-license-v1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SenseVoiceSmall en los datos proporcionados. El modelo deriva de FunAudioLLM/SenseVoiceSmall y esta cuantizado a Q4_K para su uso con los runtimes audio.cpp y FunASR (runtime-llamacpp-v0.2.6). La cuantizacion reduce el tamano del archivo a 138.090.208 bytes frente a los 254.211.200 bytes del Q8_0 oficial.

El autor proporciona mediciones de calidad que cuantifican el efecto de la compresion: la tasa de error media en cinco idiomas pasa del 9,7 % (Q8_0 oficial) al 10,28 % (Q4_K), con un incremento de 0,58 puntos porcentuales a cambio de ahorrar 116 MB de descarga. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) en offline para cinco idiomas: mandarin, cantonés, ingles, japones y coreano.
- Deteccion automatica del idioma en la evaluacion (las pruebas en FLEURS se realizaron con automatic language detection).
- Transcripcion de grabaciones cortas (200 clips de 40 por idioma en la evaluacion).
- Ejecucion en CPU sin necesidad de GPU.
- Compatibilidad con los runtimes audio.cpp (version 0.9.8) y FunASR (runtime-llamacpp-v0.2.6).
- El modelo base pertenece a la familia FunAudioLLM/SenseVoiceSmall, asociada a tareas Sense_ASR, aunque las capacidades de etiquetado de eventos o emociones no se detallan en la informacion disponible.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio generativo en la informacion disponible.

## Casos de uso

- **Transcripcion offline en dispositivos sin GPU**: el archivo Q4_K de 138 MB se ejecuta en CPU con unos 205,3 MB de RSS maximo medido, lo que permite integrar ASR en portatiles, mini-PC o sistemas embebidos con poca memoria.
- **Procesamiento por lotes de grabaciones cortas en servidor**: con un tiempo mediano de 0,617 segundos por proceso CLI en Apple M4 (un proceso por WAV, sin VAD), es adecuado para colas de transcripcion de clips cortos en entornos de CPU.
- **Subtitulado y transcripcion multilingue de contenido asiatico**: cubre mandarin, cantonés, japones y coreano, lo que lo hace util para transcribir contenido audiovisual de Asia oriental sin modelos separados por idioma.
- **Asistentes de voz para aplicaciones de bajo consumo**: la huella de 138 MB permite empaquetar el modelo dentro de aplicaciones de escritorio o moviles (via runtime compatible) para dictado y comandos de voz.
- **Sistemas de actas y notas de reunion**: transcripcion de segmentos de audio de reuniones con deteccion automatica de idioma, combinada con un VAD externo (el runtime evaluado no lo incorpora).
- **Investigacion comparativa de cuantizaciones**: el repositorio documenta metricas comparables entre Q4_K, Q4_0, Q5_0 y Q8_0 sobre el mismo conjunto de FLEURS, lo que sirve de referencia para estudiar el impacto de la cuantizacion en ASR.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card (no verificados por el Hub). Evaluacion sobre FLEURS test, 40 clips por idioma, cinco idiomas, 200 clips en total, con deteccion automatica del idioma.

**Resultados en audio.cpp 0.9.8 (CPU):**

| Metrica | Q4_K (este modelo) | AIRsLight Q4_0 | AIRsLight Q5_0 | Official Q8_0 |
|---|---|---|---|---|
| Tamano de descarga (bytes) | 138.090.208 | 138.086.976 | 167.117.312 | 254.211.200 |
| Error medio 5 idiomas (%) | 10,28 | 11,14 | 9,81 | 9,7 |
| CER mandarin (%) | 9,32 | 9,45 | 8,88 | 8,88 |
| CER cantonés (%) | 13,0 | 13,6 | 13,08 | 13,15 |
| WER ingles (%) | 11,15 | 12,79 | 10,6 | 10,38 |
| CER japones (%) | 8,06 | 8,94 | 7,36 | 7,27 |
| CER coreano (%) | 9,85 | 10,94 | 9,12 | 8,81 |

Unidades de referencia: 1577 caracteres en mandarin, 1346 en cantonés, 915 palabras en ingles, 2160 caracteres en japones y 1929 en coreano.

**Resultados en FunASR runtime-llamacpp-v0.2.6 (Apple M4 CPU, un proceso por WAV, sin VAD):**

| Metrica | Q4_K | AIRsLight Q4_0 | AIRsLight Q5_0 | Official Q8_0 |
|---|---|---|---|---|
| Error medio 5 idiomas (%) | 10,26 | 11,18 | 9,86 | 9,67 |
| Memoria pico mediana (MB decimales) | 205,3 | 205,1 | 235,7 | 327,9 |
| Tiempo mediano por proceso CLI (s) | 0,617 | 0,61 | 0,774 | 0,642 |

**Coincidencia y ediciones (Q4_K frente a Q4_0)**: 157 transcripciones identicas etiquetadas frente a audio.cpp sobre 200 clips; 71 clips con menos ediciones que Q4_0 y 35 clips con mas ediciones que Q4_0.

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- **VRAM estimada**: no aplica para ejecucion en GPU en los datos disponibles; el modelo esta pensado para CPU. En CPU requiere unos 205,3 MB de memoria residente pico (medido en FunASR con Apple M4) y el archivo de pesos ocupa 138.090.208 bytes.
- **GPU recomendadas**: no disponible; el paquete esta orientado a CPU segun los resultados de la model card.
- **Compatibilidad con GPU de consumo**: no disponible; el autor no documenta pruebas con GPU.
- **Opciones de despliegue**: audio.cpp 0.9.8 (CPU) y FunASR runtime-llamacpp-v0.2.6 (CPU). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: en FunASR sobre Apple M4, tiempo mediano de 0,617 s por proceso CLI nuevo para Q4_K (200 clips, un proceso por WAV, sin VAD). No se informa de throughput agregado ni de latencia en otros procesadores.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Error medio 5 idiomas (%) | Memoria pico FunASR (MB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SenseVoiceSmall Q4_K (este) | 233.999.728 | 138,09 MB | 10,28 (audio.cpp) / 10,26 (FunASR) | 205,3 | funasr-model-license-v1.1 | Hub de Hugging Face |
| AIRsLight Q4_0 (paquete comparable) | no disponible | 138,09 MB | 11,14 / 11,18 | 205,1 | no disponible | usado como referencia en la evaluacion |
| AIRsLight Q5_0 (paquete comparable) | no disponible | 167,12 MB | 9,81 / 9,86 | 235,7 | no disponible | usado como referencia en la evaluacion |
| Official Q8_0 (cuantizacion oficial) | no disponible | 254,21 MB | 9,7 / 9,67 | 327,9 | funasr-model-license-v1.1 | usado como referencia en la evaluacion |

La comparacion con modelos de terceros (por ejemplo Whisper small o similares) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados por el Hub.
- La licencia funasr-model-license-v1.1 impone condiciones especificas de uso; hay que revisar el texto enlazado antes de cualquier despliegue comercial.
- El modelo esta validado en cinco idiomas (zh, yue, en, ja, ko); no se documenta soporte fiable para castellano ni otros idiomas.
- La evaluacion se realizo solo con grabaciones cortas (40 clips por idioma); el rendimiento en audio largo o en condiciones acusticas dificiles no esta cuantificado.
- En FunASR la medicion se hizo sin VAD y con un proceso por WAV; el comportamiento en streaming no se documenta.
- El modelo cuantizado a Q4_K empeora ligeramente respecto al Q8_0 oficial (10,28 % frente a 9,7 % de error medio), con degradacion mas marcada en mandarin (9,32 % frente a 8,88 %) y japones (8,06 % frente a 7,27 %).
- Los riesgos de sesgo y alucinacion en transcripcion no estan evaluados en la informacion disponible.
- La deteccion automatica del idioma fue el modo de evaluacion; el impacto de declarar el idioma manualmente no se informa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/SenseVoiceSmall-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia del modelo (FunASR MODEL_LICENSE): https://raw.githubusercontent.com/modelscope/FunASR/58830eca4012644aac0c3218c3ccc7d98f003fda/MODEL_LICENSE
- Repositorio FunASR: https://github.com/modelscope/FunASR
