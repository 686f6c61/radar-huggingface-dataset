# Sunbird-experimental/pocket-tts-eng-lug-salt-24l

## Resumen

pocket-tts-eng-lug-salt-24l es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Sunbird AI, una organización centrada en tecnología de voz para lenguas africanas. Se trata de una variante de 24 capas y 316 millones de parámetros derivada de los pesos de Pocket TTS de Kyutai (licencia CC-BY 4.0), reentrenada con grabaciones propias de Sunbird AI para cubrir inglés y lugandés con un único hablante de lugandés (salt_lug_0001).

El modelo forma parte de un experimento controlado que busca determinar si entrenar Pocket TTS con menos lenguas elimina el acento antinatural en lugandés que presentaba el modelo multilingüe de 20 lenguas. Comparte receta, tokenizador, datos de inglés y pesos iniciales con el profesor multilingüe (`Sunbird/sunflower-pocket-tts-multilingual`, tag `run3-best`); solo cambian el conjunto de lenguas y los hablantes de lugandés.

Es relevante ahora porque documenta de forma transparente una comparación controlada sobre calidad de TTS en lenguas de bajos recursos, un ámbito con pocos modelos abiertos y menos evaluaciones rigurosas. El checkpoint publicado corresponde al paso 2000, seleccionado mediante ASR sobre el conjunto de evaluación compartido. El autor lo marca explícitamente como experimental y no apto para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS de 24 capas (flow matching con flow tipo LSD, derivada de Kyutai Pocket TTS) |
| Parámetros totales | 316 M (336.068.290 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (duración máxima de audio de entrenamiento: 30,0 s; prompt de voz máximo: 5,0 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (eng) y lugandés (lug) |
| Licencia | other / see-card (derivada de pesos CC-BY 4.0 de Kyutai) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Pocket TTS de 24 capas con 316 millones de parámetros, construido sobre la arquitectura de flow matching de Kyutai (flow de tipo LSD, con `flow_batch_multiplier` de 4). Se inicializa desde los pesos preentrenados (`start_from_pretrained: true`) y reinicia el embedding de texto (`reset_text_embedding: true`), usando el tokenizador de Sunbird (`sunbird/tokenizer.json`). El entrenamiento emplea `text_dropout` de 0,2 y `voice_dropout` de 0,2, peso de pérdida EOS de 0,1, optimizador con learning rate constante de 2e-4, warmup de 1000 pasos, batch de 64, EMA con decaimiento 0,999 y semilla 42. El config hash es `776b13ef8c96` y el entrenamiento se planificó para 10 000 pasos.

Los datos de entrenamiento de `eng-lug-salt` suman 7,2 horas únicas y 6468 filas por época (7,19 h), con 80 filas de validación. El inglés representa el 56 % de la época (4087 filas, 4,49 h, repetido x0,90) con 46 hablantes repartidos entre `salt_eng_*` (3 hablantes, 3367 filas, 3,67 h), `slr32_sot_*` (13 hablantes, 224 filas), `slr32_tsn_*` (18 hablantes, 231 filas), `slr32_afr_*` (7 hablantes, 141 filas), `slr32_xho_*` (3 hablantes, 122 filas) y hablantes suajili/acholi residuales. El lugandés representa el 44 % (2395 filas, 2,72 h, repetido x1,16) y proviene íntegramente de un único hablante, `salt_lug_0001`. Las filas y los latentes Mimi proceden de `Sunbird/sunflower-pocket-tts-training-data` (manifests v2).

La selección del checkpoint se hizo evaluando el CER excedente medio (CER por encima del de las grabaciones, con tope por frase) sobre `lug_salt`, `lug_waxal` y `eng_salt`: el paso 2000 obtuvo +0,432 con 18 generaciones cortadas, el mejor resultado frente a los pasos 1000 (+0,778, 59 cortadas), 3000 (+0,447, 24), 4000 (+0,522, 33), 5000 (+0,559, 32), 6000 (+0,573, 36), 8000 (+0,642, 33) y 10000 (+0,665, 40).

## Capacidades

- Síntesis de voz (text-to-speech) condicionada por un prompt de audio de 4 a 10 segundos del hablante objetivo.
- Clonación de voz mediante `get_state_for_audio_prompt` con un clip de referencia.
- Generación de audio en inglés y lugandés, con frases de ejemplo en lugandés incluidas en la configuración de entrenamiento.
- Control de la duración máxima de generación (hasta 30 s por segmento en entrenamiento).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá del prompt de voz, ni modo de pensamiento.
- No se documenta soporte multilingüe más allá de los dos idiomas indicados.

## Casos de uso

- Investigación comparativa sobre TTS multilingüe: el modelo sirve como brazo de control en el experimento que mide si reducir el número de lenguas elimina el acento antinatural en lugandés, comparándolo con el profesor multilingüe de 20 lenguas y la variante de 6 capas.
- Evaluación de receta de entrenamiento: permite reproducir el pipeline completo (datos, config, selección de checkpoint por CER excedente) desde el repositorio `Pocket-TTS-Lab`, útil para investigadores que quieran replicar o extender el estudio.
- Generación de voz para un hablante concreto de lugandés en prototipos de accesibilidad: con un prompt de 4-10 s de `salt_lug_0001` se pueden sintetizar frases en lugandés para pruebas de interfaz, aunque la calidad medida es inferior a la del modelo multilingüe.
- Pruebas de ASR y pipelines de datos: las muestras generadas pueden usarse para estudiar el comportamiento de SunflowerASR frente a audio sintético, dado que la evaluación se basa en CER de ASR.
- Experimentos de similitud de hablante: el modelo alcanza similitud de hablante WavLM de 0,936 en `lug_salt` y 0,932 en `eng_salt`, lo que permite estudiar el compromiso entre similitud y naturalidad (UTMOS 3,88 y 3,94 respectivamente).
- Docencia y demostraciones sobre flow matching para audio: el código de carga (`TTSModel.load_model` con config remota) y la configuración de entrenamiento publicada facilitan usar el modelo como ejemplo didáctico de TTS basado en flow matching.

## Benchmarks y rendimiento

Conjunto de evaluación `bilingual_eng_lug_v1`: 198 pares fijos (texto, prompt de voz) del split de test retenido, con una semilla de muestreo fija por ítem. Las filas `ground_truth` son las grabaciones originales puntuadas del mismo modo. Las métricas son CER de SunflowerASR por encima del CER de las grabaciones (con tope por frase), WER, generaciones más cortas que la mitad de la grabación, generaciones desbocadas, similitud de hablante WavLM, probabilidad de idioma según MMS-LID, UTMOS (predictor entrenado en inglés, solo como guía relativa) y dispersión de tono en semitonos.

| Condición | Modelo | n | CER sobre grabaciones | WER | Cortadas | Desbocadas | Similitud hablante | LID p(idioma) | UTMOS | Dispersión de tono (st) |
|---|---|---|---|---|---|---|---|---|---|---|
| lug_salt | ground_truth | 39 | (0,017 CER) | 0,111 | 0 | 0 | 0,962 | 1,00 | 3,71 | 3,69 |
| lug_salt | multilingual-24l | 39 | +0,039 | 0,192 | 0 | 0 | 0,950 | 0,98 | 3,86 | 3,35 |
| lug_salt | multilingual-6l | 39 | +0,010 | 0,201 | 0 | 0 | 0,937 | 1,00 | 3,78 | 3,01 |
| lug_salt | eng-lug-salt-step-2000 | 39 | +0,436 | 0,707 | 3 | 0 | 0,936 | 0,95 | 3,88 | 2,72 |
| lug_waxal | ground_truth | 40 | (0,038 CER) | 0,152 | 0 | 0 | 0,960 | 0,24 | 2,57 | 3,55 |
| lug_waxal | multilingual-24l | 40 | -0,001 | 0,170 | 0 | 0 | 0,959 | 0,33 | 3,26 | 2,60 |
| lug_waxal | multilingual-6l | 40 | -0,014 | 0,120 | 0 | 0 | 0,960 | 0,52 | 3,33 | 2,84 |
| lug_waxal | eng-lug-salt-step-2000 | 40 | +0,641 | 0,934 | 15 | 0 | 0,920 | 0,32 | 3,68 | 1,66 |
| eng_salt | ground_truth | 39 | (0,009 CER) | 0,028 | 0 | 0 | 0,967 | 0,67 | 3,90 | 4,17 |
| eng_salt | multilingual-24l | 39 | +0,039 | 0,087 | 0 | 0 | 0,925 | 0,54 | 3,93 | 3,19 |
| eng_salt | multilingual-6l | 39 | +0,029 | 0,075 | 0 | 0 | 0,925 | 0,59 | 3,90 | 3,85 |
| eng_salt | eng-lug-salt-step-2000 | 39 | +0,218 | 0,329 | 0 | 0 | 0,932 | 0,65 | 3,94 | 3,66 |
| lug_salt_text_waxal_voice | ground_truth | 20 | (0,018 CER) | 0,121 | 0 | 0 | 0,735 | 1,00 | 3,67 | 3,61 |
| lug_salt_text_waxal_voice | multilingual-24l | 20 | +0,006 | 0,159 | 0 | 0 | no disponible | no disponible | no disponible | no disponible |

La tabla de la model card se interrumpe en la fila `lug_salt_text_waxal_voice` de `multilingual-24l`; los valores restantes no están disponibles en la información proporcionada. En términos generales, el modelo `eng-lug-salt-step-2000` obtiene CER excedente y WER peores que el profesor multilingüe en las tres condiciones de hablante, con un número notable de generaciones cortadas en `lug_waxal` (15 de 40).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,4 GB y los pesos suman 336 M de parámetros, lo que sugiere que un checkpoint en fp32 ocuparía aproximadamente 1,3 GB y en fp16/bf16 alrededor de 0,7 GB, pero no hay mediciones publicadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del modelo (316 M de parámetros) es plausible que quepa en GPU de consumo, pero no se documenta.
- Opciones de despliegue: la librería `pocket-tts` con `TTSModel.load_model(config="hf://...")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican directamente a este TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocket-tts-eng-lug-salt-24l | 316 M (24 capas) | no disponible (30 s máx. en entrenamiento) | eng, lug | other / see-card | Hugging Face (Sunbird-experimental) |
| multilingual-24l (Sunbird/sunflower-pocket-tts-multilingual, run3-best) | 24 capas (parámetros no disponibles) | no disponible | 20 lenguas (según model card) | no disponible | Hugging Face (Sunbird) |
| multilingual-6l | 6 capas (parámetros no disponibles) | no disponible | 20 lenguas (según model card) | no disponible | Hugging Face (Sunbird) |
| Pocket TTS original (Kyutai) | no disponible | no disponible | no disponible | CC-BY 4.0 | pesos base citados en la model card |

En la evaluación compartida, `multilingual-6l` obtiene el mejor CER excedente en `lug_waxal` (-0,014) y `lug_salt` (+0,010), mientras que `multilingual-24l` es el mejor en `eng_salt` (+0,039) y `eng-lug-salt-step-2000` queda por detrás en todas las condiciones.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explícitamente "not for production".
- Calidad inferior al profesor multilingüe en la evaluación publicada: CER excedente de +0,436 en `lug_salt`, +0,641 en `lug_waxal` y +0,218 en `eng_salt`, frente a valores cercanos a cero del modelo multilingüe.
- Generaciones cortadas: 15 de 40 en `lug_waxal` y 3 de 39 en `lug_salt`, lo que indica truncamiento frecuente de la salida.
- Un solo hablante de lugandés (`salt_lug_0001`): no hay cobertura de variabilidad de hablantes en lugandés.
- Dispersión de tono reducida en lugandés (2,72 st en `lug_salt` y 1,66 st en `lug_waxal`, frente a 3,69 y 3,55 de las grabaciones), lo que puede traducirse en prosodia menos expresiva.
- UTMOS es un predictor entrenado en inglés y solo debe interpretarse como guía relativa.
- Licencia "other / see-card": es necesario consultar la model card y la licencia de los pesos base de Kyutai (CC-BY 4.0) antes de cualquier uso comercial; no se detallan restricciones adicionales en la información disponible.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al ser un TTS, el riesgo se manifiesta como errores de pronunciación, truncamientos y posible deriva prosódica.
- La tabla de evaluación está incompleta en la model card para la condición `lug_salt_text_waxal_voice`.
- El checkpoint publicado corresponde al paso 2000 de un entrenamiento planificado a 10 000 pasos; no se publican los demás checkpoints en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Sunbird-experimental/pocket-tts-eng-lug-salt-24l
- Repositorio de código, configs y write-up: https://github.com/SunbirdAI/Pocket-TTS-Lab (carpeta `experiments/`)
- Modelo profesor multilingüe citado: `Sunbird/sunflower-pocket-tts-multilingual` (tag `run3-best`)
- Dataset de entrenamiento citado: `Sunbird/sunflower-pocket-tts-training-data` (manifests v2)
