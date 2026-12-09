# oluwagbotty/w2vbert-ky-ft-3ep

## Resumen

w2vbert-ky-ft-3ep es un modelo de reconocimiento automatico del habla (ASR) para kinyarwanda, obtenido mediante fine-tuning de badrex/w2v-bert-2.0-kinyarwanda-asr sobre el conjunto CDLI Rwandan Kinyarwanda non-standard speech v1.0. Lo desarrolla el usuario oluwagbotty en el marco de un Rwanda Innovation Sprint coordinado por el Centre for Digital Language Inclusion (UCL), con financiacion de UK International Development (AT2030) y apoyo de Google.org. El objetivo es transcribir habla no estandar, en particular de personas jovenes que tartamudean, un escenario poco cubierto por los sistemas ASR comerciales.

El modelo parte de una arquitectura w2v-BERT 2.0 con cabeza CTC de aproximadamente 600 millones de parametros (580.525.920 segun los pesos en safetensors), preentrenada por badrex sobre unas 1.000 horas de kinyarwanda. El fine-tuning anade 47,7 horas de audio no estandar (11.536 grabaciones de 46 hablantes) y ajusta el modelo para preservar repeticiones y disfluencias propias del habla tartamuda. La decodificacion CTC en una sola pasada evita los bucles de repeticion tipicos de los modelos encoder-decoder en audio degradado.

La relevancia actual es doble: por un lado, demuestra que un modelo de 0,6B puede igualar en WER agrupado a Whisper large-v3 (1,55B) en este dominio concreto; por otro, publica una evaluacion honesta con intervalos de confianza y solo 9 hablantes de test, lo que ayuda a interpretar sus resultados con cautela. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 con cabeza CTC (Wav2Vec2BertForCTC) |
| Parametros totales | 580.525.920 (~0,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana dependiente del processor, no declarada) |
| Tipos de cuantizacion | fp32 (pesos publicados, 2,3 GB); int8 dinamico de capas lineales verificado por el autor (0,8 GB) |
| Idiomas soportados | kinyarwanda (rw) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un w2v-BERT 2.0, un transformer auto-supervisado para audio que combina aprendizaje contrastivo y enmascarado, adaptado a ASR mediante una cabeza CTC lineal. La decodificacion CTC greedy se realiza en una unica pasada, lo que elimina la posibilidad de entrar en bucles de repeticion, un fallo frecuente en modelos encoder-decoder tipo Whisper cuando el audio es disfluente. El vocabulario de salida se limita a letras minusculas del kinyarwanda, espacios y apostrofos, sin puntuacion.

El fine-tuning parte de badrex/w2v-bert-2.0-kinyarwanda-asr (entrenado sobre ~1.000 horas de kinyarwanda) y usa solo el split de train del dataset CDLI (11.536 grabaciones, 46 hablantes, 47,7 horas). Se emplea AdamW con learning rate 2e-5, scheduler lineal con 10% de warm-up, batch efectivo de 16 (2 por GPU en 2 GPUs con 4 pasos de acumulacion), precision mixta y hasta 5 epocas con evaluacion cada 250 pasos y early stopping tras 4 evaluaciones sin mejora. El mejor checkpoint se alcanzo en el paso 1.250 (epoca 1,7) con WER de validacion de 41,28%. Las transcripciones objetivo se pasaron a minusculas y se filtraron al juego de caracteres del modelo, conservando las repeticiones propias de la tartamudez. No se menciona RLHF ni DPO; es un fine-tuning supervisado puro.

## Capacidades

- Transcripcion de voz a texto en kinyarwanda con salida en minusculas, espacios y apostrofos, sin puntuacion.
- Reconocimiento de habla no estandar, incluyendo tartamudez y otras diferencias del habla, con preservacion de repeticiones verbatim.
- Decodificacion CTC en una pasada, sin bucles de repeticion.
- Entrada de audio a 16 kHz mono.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue limitada al kinyarwanda; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de entrevistas y sesiones clinicas con personas que tartamudean: el modelo conserva las repeticiones verbatim y evita bucles, lo que resulta adecuado para documentar el habla real sin normalizarla en exceso.
- Subtitulado de contenido audiovisual en kinyarwanda: al ser CTC y rapido en GPU, puede integrarse en pipelines de subtitulado por lotes para videos en este idioma.
- Investigacion linguistica sobre disfluencias: la salida verbatim permite analizar patrones de repeticion y severidad de la tartamudez en corpus de habla.
- Asistentes de voz para accesibilidad: sirve como capa ASR en aplicaciones que transcriben la voz del usuario antes de pasarla a un LLM, con la ventaja de funcionar sobre habla no estandar.
- Digitalizacion de archivos orales en kinyarwanda: transcripcion de grabaciones de campo o entrevistas historicas con hablantes jovenes.
- Evaluacion comparativa de ASR de bajo coste: el modelo y su model card detallada (intervalos de confianza, splits, normalizacion) sirven como referencia reproducible para proyectos de ASR en lenguas de bajos recursos.
- Despliegue en entornos con CPU: la cuantizacion int8 dinamica reduce los pesos a 0,8 GB con un incremento de WER de solo 0,5 puntos, util para prototipos en portatiles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset CDLI (1.169 grabaciones, 9 hablantes, decodificacion greedy, apostrofos eliminados y normalizador basico de Whisper):

| Modelo | Parametros | WER agrupado (%) | WER por enunciado (%) | CER (%) | Bucles |
|---|---|---|---|---|---|
| Este modelo | 0,6B | 38,7 | 40,6 | 11,7 | 0 |
| El mismo modelo antes del fine-tuning | 0,6B | 46,4 | 51,2 | 14,6 | 0 |
| NeMo Conformer-CTC (fine-tune propio) | 0,12B | 39,7 | 41,0 | 13,0 | 0 |
| CDLI Whisper large-v3 (bucles corregidos) | 1,55B | 39,9 | 38,4 | 13,7 | 17 corregidos |
| CDLI Whisper small (bucles corregidos) | 0,24B | 47,6 | 45,2 | 17,5 | 17 corregidos |

Datos adicionales aportados por el autor:

| Metrica | Valor |
|---|---|
| WER con puntuacion simple (sin paso de apostrofos) | 41,2 |
| CER con puntuacion simple | 12,2 |
| WER por enunciado con puntuacion simple | 42,8 |
| WER con prompts de texto (lectura) | 40,4 |
| WER con prompts de imagen (descripcion libre) | 41,4 |
| WER por enunciado, severidad leve | 39,4 |
| WER por enunciado, severidad moderada | 40,1 |
| WER por enunciado, severidad severa | 42,2 |
| WER de validacion en el checkpoint elegido | 41,3 |
| Diferencia frente al modelo zero-shot | -7,7 puntos (IC 95% -15,1 a -3,5) |
| Diferencia frente a Whisper large-v3 | -1,2 puntos (IC 95% -3,8 a +2,6) |
| Diferencia frente a Whisper small | -8,9 puntos (IC 95% -11,9 a -4,3) |
| Diferencia frente al fine-tune de una epoca | -1,1 puntos (IC 95% -2,6 a +0,2) |

Velocidad declarada en CPU Apple M1 Pro (10 grabaciones de 15 s de media, fp32): 6,7 s por grabacion con 10 hilos (factor de tiempo real 0,55) y 8,9 s con 2 hilos (factor 0,65). La cuantizacion int8 dinamica reduce los pesos a 0,8 GB con +0,5 puntos de WER agrupado (no significativo en 200 grabaciones de test), pero solo acelera con muchos hilos.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,5-3 GB en fp32 para inferencia (pesos de 2,3 GB mas activaciones); en torno a 1 GB con int8 dinamico.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es pequeno para su categoria.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna.
- Despliegue: transformers con Wav2Vec2BertForCTC y AutoProcessor; tambien es compatible con endpoints de Hugging Face (tag endpoints_compatible). No se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: en CPU Apple M1 Pro, 6,7 s por grabacion de 15 s con 10 hilos (RTF 0,55) y 8,9 s con 2 hilos (RTF 0,65). El autor indica que es mucho mas lento en CPU que el modelo NeMo Conformer-CTC de 0,12B. No se aportan datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | WER test CDLI (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| w2vbert-ky-ft-3ep | 0,6B | w2v-BERT 2.0 + CTC, fine-tune sobre 47,7 h no estandar | 38,7 agrupado / 40,6 por enunciado | CC-BY-4.0 | Hugging Face, abierto |
| badrex/w2v-bert-2.0-kinyarwanda-asr | 0,6B | w2v-BERT 2.0 + CTC, ~1.000 h kinyarwanda | 46,4 agrupado / 51,2 por enunciado (zero-shot) | no disponible en la informacion | Hugging Face |
| NeMo Conformer-CTC (fine-tune CDLI) | 0,12B | Conformer + CTC, fine-tune sobre el mismo dataset | 39,7 agrupado / 41,0 por enunciado | no disponible en la informacion | no disponible |
| CDLI Whisper large-v3 (bucles corregidos) | 1,55B | Whisper encoder-decoder, bucles corregidos | 39,9 agrupado / 38,4 por enunciado | no disponible en la informacion | no disponible |
| CDLI Whisper small (bucles corregidos) | 0,24B | Whisper encoder-decoder, bucles corregidos | 47,6 agrupado / 45,2 por enunciado | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- El split de test tiene solo 9 hablantes (3 leves, 3 moderados, 3 severos); diferencias inferiores a unos 3 puntos de WER no pueden confirmarse con esta muestra. Los grupos por severidad tienen 3 hablantes cada uno y no permiten extraer conclusiones.
- Salida verbatim: el modelo reproduce repeticiones y disfluencias propias de la tartamudez, lo que puede no ser deseable en aplicaciones que esperan texto normalizado.
- Sin puntuacion ni mayusculas: la salida se limita a minusculas, espacios y apostrofos; requiere postprocesado para texto legible.
- Solo kinyarwanda; no se ha evaluado en otros idiomas ni en habla estandar fuera del dominio de entrenamiento.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser CTC, el riesgo de bucles es nulo, pero no se descartan errores de sustitucion en audio ruidoso.
- Sesgos demograficos: los hablantes son mayoritariamente adultos jovenes grabados en interiores con bajo ruido en Ruanda (2026); el rendimiento en otros grupos de edad, acentos o entornos ruidosos no esta caracterizado.
- El dataset CDLI esta sujeto a acceso restringido (gated) y no se incluye en el repositorio; su uso requiere aceptar los terminos de CDLI.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo base y los datos de origen pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El nombre del repositorio ("3ep") no refleja el entrenamiento real (5 epocas configuradas con early stopping; mejor checkpoint en el paso 1.250, epoca 1,7).
- En CPU es notablemente mas lento que el modelo NeMo Conformer-CTC de 0,12B, lo que limita su uso en dispositivos de bajos recursos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oluwagbotty/w2vbert-ky-ft-3ep
- Modelo base: https://huggingface.co/badrex/w2v-bert-2.0-kinyarwanda-asr
- Dataset CDLI Rwandan Kinyarwanda non-standard speech v1.0: https://huggingface.co/datasets/cdli/rwandan_kinyarwanda_nonstandard_speech_v1.0
- Centre for Digital Language Inclusion (UCL): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
