# sahillatif0/faster-whisper-medium-sindhi-int8

## Resumen

`sahillatif0/faster-whisper-medium-sindhi-int8` es un modelo de reconocimiento automatico del habla (ASR) para sindhi, derivado de `openai/whisper-medium` (769 millones de parametros) mediante ajuste fino con LoRA y posterior cuantizacion a INT8 en formato CTranslate2. Lo publica el usuario `sahillatif0` y su proposito es transcribir voz en sindhi a escritura perso-arabe sindhi, preservando caracteres propios del idioma como `ڪ`, `ڳ`, `ٻ` o `ڏ`, que los modelos genericos de Whisper suelen confundir o sustituir por texto en devanagari, jemer o ingles.

El modelo resulta relevante porque el sindhi es un idioma de bajos recursos: el `whisper-medium` original obtiene tasas de error superiores al 100 % en este idioma, mientras que esta version alcanza un 19,97 % de WER y un 8,60 % de CER en el conjunto de test de `google/fleurs` (`sd_in`). El repositorio pesa 738 MB y esta pensado para inferencia rapida en CPU con un consumo de RAM estimado de 1,5 a 2 GB, lo que lo hace utilizable en entornos sin GPU.

La ficha se centra en la variante cuantizada INT8; el autor publica tambien las versiones en `safetensors` FP16 y CTranslate2 `float16` del mismo modelo base ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con ajuste fino LoRA fusionado en los pesos |
| Parametros totales | 769 millones (heredados de `openai/whisper-medium`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | INT8 (CTranslate2); el autor ofrece tambien FP16 en `safetensors` y CTranslate2 `float16` |
| Idiomas soportados | Sindhi (`sd`), salida en escritura perso-arabe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`int8`), 738 MB |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder de 769 millones de parametros disenado para transcripcion y traduccion de voz. El ajuste fino se realizo con LoRA (`r=32`, `lora_alpha=64`) sobre los modulos `q_proj`, `v_proj`, `k_proj`, `out_proj`, `fc1` y `fc2`, y los adaptadores se fusionaron posteriormente en los pesos finales para producir un modelo independiente. Despues se convirtio a CTranslate2 y se cuantizo a INT8 para reducir el tamano a 738 MB y acelerar la inferencia en CPU.

Los datos de entrenamiento provienen de `google/fleurs` (`sd_in`, 3.443 clips de entrenamiento) y de `ai4bharat/Rasa` (4.500 clips en sindhi transliterados a escritura perso-arabe). No se indica en la informacion disponible el numero total de tokens ni si se aplicaron tecnicas de RLHF o DPO. El autor documenta una paridad de cuantizacion medida sobre 25 segundos de radio sindhi no vista: el CER de PyTorch FP16 frente a CTranslate2 INT8 es de 5,42 %, y el de CTranslate2 FP16 frente a CTranslate2 INT8 es de 5,47 %, con una inferencia en CPU aproximadamente dos veces mas rapida y la mitad de tamano de descarga. La evaluacion emplea decodificacion con haz de 5 y normalizacion de texto perso-arabe sindhi.

## Capacidades

- Transcripcion de voz en sindhi a texto en escritura perso-arabe, preservando caracteres especificos del idioma.
- Reconocimiento automatico del habla (ASR) con marcas de tiempo opcionales; el autor recomienda desactivarlas (`without_timestamps=True`) para este modelo.
- Filtrado de voz mediante VAD (`vad_filter=True`) y control de repeticiones con `no_repeat_ngram_size=6` y `repetition_penalty=1.05`.
- Inferencia en CPU con `faster-whisper` y CTranslate2 en INT8, con un consumo de RAM estimado de 1,5 a 2 GB.
- No se documentan capacidades de traduccion, vision, audio mas alla de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de radio y boletines informativos en sindhi: el modelo se evaluo sobre 25 segundos de radio sindhi no vista con un CER del 5,42 % en FP16 y 5,47 % en INT8, lo que lo hace adecuado para archivo y subtitulado de emisiones.
- Subtitulado de videos y contenido audiovisual en sindhi: la salida en escritura perso-arabe con caracteres correctos permite generar subtitulos directamente utilizables sin postprocesado de transliteracion.
- Atencion al cliente y centros de llamadas en sindhi: la inferencia en CPU con 1,5 a 2 GB de RAM permite desplegar el modelo en servidores modestos o en el borde para transcribir llamadas y alimentar sistemas de analitica.
- Aplicaciones de accesibilidad para hablantes de sindhi: dictado y conversion de voz a texto en dispositivos sin GPU, gracias al formato INT8 de 738 MB.
- Investigacion en ASR de bajos recursos: el modelo sirve como linea base ajustada para sindhi y como punto de partida para experimentos de cuantizacion y evaluacion en `google/fleurs` y `ai4bharat/Rasa`.
- Procesamiento de corpus y mineria de datos en sindhi: transcripcion masiva de grabaciones para construir conjuntos de datos de texto en perso-arabe sindhi con coste computacional reducido.
- Despliegue en el borde y entornos con restricciones de memoria: el modelo cabe en 738 MB de descarga y 1,5 a 2 GB de RAM, lo que permite integrarlo en dispositivos con CPU y poca memoria.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en la model card (5-beam decoding, texto normalizado en perso-arabe sindhi):

| Conjunto de evaluacion | Clips | Base `openai/whisper-medium` (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| `google/fleurs` (`sd_in` test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| `google/fleurs` (`sd_in` test, sindhi puro sin latin ni digitos) | 737 | no disponible | 16,17 % / 5,56 % |
| `ai4bharat/Rasa` (validacion retenida) | 500 | no disponible | 8,22 % / 2,35 % |
| `SaUrSiSynth` test (voces no vistas, zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| Barrido de ruido FLEURS (limpio / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (limpio) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Paridad de cuantizacion medida sobre 25 segundos de radio sindhi no vista: CER de 5,42 % en PyTorch FP16 frente a CTranslate2 INT8, y de 5,47 % en CTranslate2 FP16 frente a CTranslate2 INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; en CPU el autor indica un consumo de RAM de aproximadamente 1,5 a 2 GB con la variante INT8.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el autor indica que las variantes FP16 y CTranslate2 `float16` estan pensadas para GPU y la INT8 para CPU.
- Cabe en GPU de consumo: no disponible; el modelo esta optimizado para CPU y el autor no documenta requisitos de GPU de consumo.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (`device="cpu"`, `compute_type="int8"`); para GPU, las variantes `float16` o `int8_float16`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor indica que CTranslate2 INT8 es aproximadamente dos veces mas rapido en CPU que CTranslate2 FP16, con la mitad de tamano de descarga; no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sindhi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sahillatif0/faster-whisper-medium-sindhi-int8` (este modelo) | 769 M | no disponible (audio de 30 s) | 19,97 % WER / 8,60 % CER en FLEURS `sd_in` | CC-BY-4.0 | Hugging Face, 738 MB, CTranslate2 INT8 |
| `openai/whisper-medium` | 769 M | no disponible (audio de 30 s) | >100 % WER en FLEURS `sd_in`; 101,25 % WER en `SaUrSiSynth` | MIT (modelo base de OpenAI) | Hugging Face, `safetensors` |
| `sahillatif0/whisper-medium-sindhi` | 769 M | no disponible (audio de 30 s) | Mismo ajuste fino en FP16; paridad de CER con INT8 (5,42 % vs. 5,47 %) | CC-BY-4.0 | Hugging Face, 1,46 GB, `safetensors` |
| `sahillatif0/faster-whisper-medium-sindhi` | 769 M | no disponible (audio de 30 s) | Mismo ajuste fino en CTranslate2 `float16` | CC-BY-4.0 | Hugging Face, 1,46 GB, CTranslate2 FP16 |

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precision se degrada con ruido de fondo intenso (el WER sube del 26,03 % en limpio al 40,50 % a 5 dB SNR) y con cambio de codigo rapido entre ingles y sindhi.
- Los acronimos en latin incrustados pueden provocar repeticiones si no se aplican las guardas de decodificacion; el autor recomienda mantener `no_repeat_ngram_size=6` y `without_timestamps=True`.
- Al forzar la decodificacion en sindhi, el habla que no sea sindhi (por ejemplo, hindi o urdu) se transcribe de forma forzada y previsiblemente incorrecta.
- Riesgo de alucinacion: el modelo base `openai/whisper-medium` alucina texto en devanagari, jemer o ingles en sindhi; aunque el ajuste fino lo reduce, no se documenta una evaluacion especifica de alucinaciones en esta variante.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial y no comercial con atribucion; es obligatorio citar la autoria.
- Caveat para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index); conviene reproducirlos en el dominio de despliegue antes de usarlos como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Variante PyTorch `safetensors` FP16: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Variante CTranslate2 `float16`: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Sahillatif0/sindhi-asr
- Conjunto de datos `google/fleurs`: https://huggingface.co/datasets/google/fleurs
- Conjunto de datos `ai4bharat/Rasa`: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo base `openai/whisper-medium`: https://huggingface.co/openai/whisper-medium
