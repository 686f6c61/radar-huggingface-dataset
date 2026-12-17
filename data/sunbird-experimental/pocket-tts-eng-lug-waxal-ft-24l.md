# Sunbird-experimental/pocket-tts-eng-lug-waxal-ft-24l

## Resumen

pocket-tts-eng-lug-waxal-ft-24l es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Sunbird AI, derivado de los pesos de Pocket TTS de Kyutai (licencia CC-BY 4.0) y entrenado sobre grabaciones propias de Sunbird. Se trata de un modelo de 24 capas con 336 millones de parámetros (316 M según la model card) especializado en inglés y lugandés, con foco en ocho hablantes concretos de lugandés (`waxal_lug_0001` a `waxal_lug_0008`).

El modelo forma parte de un experimento controlado que investiga si reducir el número de idiomas de entrenamiento elimina el acento no natural en lugandés que produce el modelo multilingüe de 20 idiomas del que parte (`Sunbird/sunflower-pocket-tts-multilingual`, tag `run3-best`). Comparte receta, tokenizador, datos de inglés y pesos iniciales con ese profesor multilingüe; solo cambian el conjunto de idiomas y los hablantes de lugandés.

Es relevante ahora porque Sunbird publica el código, las configuraciones y el análisis completo en abierto, lo que permite reproducir y auditar el experimento. El propio autor advierte explícitamente que se trata de un modelo experimental y no apto para producción. El repositorio ocupa 1,4 GB y sirve el checkpoint del paso 500, seleccionado mediante ASR sobre el conjunto de evaluación compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS de 24 capas (derivada de Kyutai Pocket TTS) |
| Parametros totales | 336.068.290 (metadatos del Hub); 316 M según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (eng) y lugandés (lug) |
| Licencia | other / see-card (derivada de CC-BY 4.0 de Kyutai) |
| Formato de pesos | safetensors |
| Libreria | pocket-tts |
| Pipeline | text-to-speech |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un Pocket TTS de 24 capas con 316 M de parámetros, construido a partir de los pesos de Kyutai Pocket TTS (CC-BY 4.0) y afinado sobre grabaciones de Sunbird AI. La configuración del entrenador (`experiment/train.yaml`) indica un `model_config` de `pocket_tts/config/english_2026-04_24l.yaml`, con el tokenizador de Sunbird y carga de pesos iniciales desde el profesor multilingüe (`start_from_pretrained: true`, `reset_text_embedding: false`). El flujo de entrenamiento usa `flow.type: lsd`, `flow_batch_multiplier: 4`, `eos_loss_weight: 0.1`, `text_dropout: 0.2` y `voice_dropout: 0.2`. La optimización emplea learning rate constante de 2e-4 con 1000 pasos de warmup, batch size 64, 4000 pasos máximos, EMA con decaimiento 0.999 y semilla 42 (hash de configuración `b9562a928263`).

Los datos de entrenamiento suman 20,03 horas únicas y 9735 filas (20,07 h) por época, con 80 filas de validación. El reparto es de un 35 % para inglés (46 hablantes, 4087 filas, 4,49 h, repetido x1,56) y un 65 % para lugandés (8 hablantes, 4007 filas, 15,55 h, repetido x0,84). Las filas y los latentes Mimi provienen de `Sunbird/sunflower-pocket-tts-training-data` (manifests v2). La duración máxima por muestra es de 30 s y el prompt de voz máximo de 5 s. Se evaluaron checkpoints en los pasos 500, 1000, 2000, 3000 y 4000; el paso 500 fue el seleccionado por su menor CER excedente (+0,031) y cero generaciones cortadas.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés y lugandés.
- Clonación de voz mediante prompt de audio de 4 a 10 segundos del hablante objetivo (`get_state_for_audio_prompt`).
- Generación de audio condicionada por voz y texto con `TTSModel.generate_audio`.
- Soporte de dos idiomas: inglés y lugandés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del prompt de voz.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Síntesis de voz en lugandés para contenidos informativos: el modelo está especializado en ocho hablantes de lugandés y puede generar locuciones a partir de texto en ese idioma, útil para radios comunitarias o boletines en Uganda.
- Clonación de voz con pocos segundos de referencia: el flujo `get_state_for_audio_prompt` acepta 4-10 s de audio del hablante, lo que permite adaptar la voz a un locutor concreto sin reentrenamiento.
- Evaluación comparativa de recetas de entrenamiento: al compartir receta, tokenizador y datos de inglés con el profesor multilingüe, sirve como brazo de control en experimentos sobre reducción de idiomas.
- Generación de audiolibros o material educativo bilingüe inglés-lugandés: el modelo cubre ambos idiomas y permite alternar entre ellos en un mismo pipeline.
- Prototipado de asistentes de voz locales: al ser un modelo de 316 M de parámetros en safetensors, puede desplegarse en entornos con recursos moderados para pruebas de concepto.
- Investigación en TTS de bajos recursos: el repositorio incluye código, configuraciones y análisis reproducible en `SunbirdAI/Pocket-TTS-Lab`, lo que facilita replicar el experimento con otros idiomas o hablantes.

## Benchmarks y rendimiento

El conjunto de evaluación `bilingual_eng_lug_v1` contiene 198 pares fijos (texto, prompt de voz) del split de test reservado, con una semilla de muestreo fija por ítem. Las métricas incluyen CER de SunflowerASR por encima del CER sobre las grabaciones originales (con tope por frase), WER, generaciones más cortas que la mitad de la grabación, generaciones desbocadas, similitud de hablante WavLM, probabilidad de idioma MMS-LID, UTMOS y dispersión de tono en semitonos.

| Condición | Modelo | n | CER sobre grabaciones | WER | Cortadas | Desbocadas | Sim. hablante | LID p(idioma) | UTMOS | Tono (st) |
|---|---|---|---|---|---|---|---|---|---|---|
| lug_salt | ground_truth | 39 | (0,017 CER) | 0,111 | 0 | 0 | 0,962 | 1,00 | 3,71 | 3,69 |
| lug_salt | multilingual-24l | 39 | +0,039 | 0,192 | 0 | 0 | 0,950 | 0,98 | 3,86 | 3,35 |
| lug_salt | multilingual-6l | 39 | +0,010 | 0,201 | 0 | 0 | 0,937 | 1,00 | 3,78 | 3,01 |
| lug_salt | eng-lug-waxal-ft-step-500 | 39 | +0,056 | 0,234 | 0 | 0 | 0,947 | 0,98 | 3,82 | 3,50 |
| lug_waxal | ground_truth | 40 | (0,038 CER) | 0,152 | 0 | 0 | 0,960 | 0,24 | 2,57 | 3,55 |
| lug_waxal | multilingual-24l | 40 | -0,001 | 0,170 | 0 | 0 | 0,959 | 0,33 | 3,26 | 2,60 |
| lug_waxal | multilingual-6l | 40 | -0,014 | 0,120 | 0 | 0 | 0,960 | 0,52 | 3,33 | 2,84 |
| lug_waxal | eng-lug-waxal-ft-step-500 | 40 | -0,004 | 0,154 | 0 | 0 | 0,961 | 0,33 | 3,22 | 2,57 |
| eng_salt | ground_truth | 39 | (0,009 CER) | 0,028 | 0 | 0 | 0,967 | 0,67 | 3,90 | 4,17 |
| eng_salt | multilingual-24l | 39 | +0,039 | 0,087 | 0 | 0 | 0,925 | 0,54 | no disponible en el extracto | no disponible en el extracto |

La tabla de checkpoints evaluados muestra el CER excedente medio con tope sobre `lug_salt`, `lug_waxal` y `eng_salt`: paso 500 con +0,031 (0 cortadas, seleccionado), paso 1000 con +0,039, paso 2000 con +0,095 (1 cortada), paso 3000 con +0,120 (1 cortada) y paso 4000 con +0,160 (3 cortadas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 336 M de parámetros en safetensors (aproximadamente 1,3 GB en FP32 o unos 0,67 GB en FP16), el peso del modelo cabe holgadamente en GPUs de consumo, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la documentación; por tamaño de parámetros es plausible en GPUs de consumo, pero no hay confirmación del autor.
- Opciones de despliegue: la librería `pocket-tts` mediante `TTSModel.load_model` con configuración remota `hf://Sunbird-experimental/pocket-tts-eng-lug-waxal-ft-24l/config.yaml`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocket-tts-eng-lug-waxal-ft-24l | 336 M (24 capas) | eng, lug | no disponible | other / see-card | Hugging Face |
| multilingual-24l (`Sunbird/sunflower-pocket-tts-multilingual`, run3-best) | no disponible en el extracto (24 capas) | multilingüe (20 idiomas) | no disponible | no disponible en el extracto | Hugging Face |
| multilingual-6l | no disponible en el extracto (6 capas) | multilingüe | no disponible | no disponible en el extracto | Hugging Face |
| Kyutai Pocket TTS | no disponible en el extracto | no disponible | no disponible | CC-BY 4.0 | pesos base citados por el autor |

En la evaluación compartida, `eng-lug-waxal-ft-step-500` obtiene en `lug_salt` un CER excedente de +0,056 frente a +0,039 de multilingual-24l y +0,010 de multilingual-6l; en `lug_waxal` obtiene -0,004 frente a -0,001 y -0,014; y en similitud de hablante queda en 0,947, 0,961 y 0,947 respectivamente. La comparativa completa con `eng_salt` no está disponible en el extracto proporcionado.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explícitamente que no es apto para producción.
- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento se limita a ocho hablantes de lugandés y 46 de inglés, lo que restringe la diversidad de voces.
- Riesgo de alucinación: en TTS se manifiesta como generaciones desbocadas o cortadas; en la evaluación del paso 500 no se observaron cortadas ni desbocadas, pero en pasos posteriores sí aparecieron.
- Limitaciones de idioma: solo inglés y lugandés; no hay soporte documentado para otros idiomas.
- Restricciones de licencia: licencia `other` con nombre `see-card`; es necesario consultar la model card y la licencia de los pesos base (CC-BY 4.0 de Kyutai) antes de cualquier uso comercial.
- El checkpoint servido es el del paso 500; los pasos posteriores empeoran el CER excedente y aumentan las generaciones cortadas.
- La métrica UTMOS está entrenada en inglés y se ofrece solo como guía relativa, no como medida absoluta de naturalidad.
- El conjunto de evaluación es pequeño (198 pares) y las condiciones por idioma tienen entre 39 y 40 ítems, por lo que las diferencias deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Sunbird-experimental/pocket-tts-eng-lug-waxal-ft-24l
- Repositorio del laboratorio (código, configuraciones y análisis): https://github.com/SunbirdAI/Pocket-TTS-Lab
- Modelo profesor multilingüe citado: `Sunbird/sunflower-pocket-tts-multilingual` (tag `run3-best`)
- Dataset de entrenamiento citado: `Sunbird/sunflower-pocket-tts-training-data` (manifests v2)
- Pesos base de Kyutai Pocket TTS (CC-BY 4.0), citados por el autor; enlace directo no disponible en la información proporcionada.
