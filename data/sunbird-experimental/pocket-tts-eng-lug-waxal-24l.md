# Sunbird-experimental/pocket-tts-eng-lug-waxal-24l

## Resumen

pocket-tts-eng-lug-waxal-24l es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Sunbird AI, una organización centrada en tecnologías del lenguaje para lenguas africanas. Se trata de una de las ramas de un experimento controlado que investiga si entrenar Pocket TTS con menos idiomas elimina el acento antinatural que se percibía en el luganda generado por el modelo multilingüe de 20 idiomas. El modelo cubre inglés y luganda, este último con ocho hablantes del corpus Waxal.

Arquitectura Pocket TTS de 24 capas con 316 millones de parámetros (336.068.290 según los pesos en safetensors), derivada de los pesos originales de Kyutai (licencia CC-BY 4.0) y reentrenada sobre grabaciones propias de Sunbird AI. El checkpoint servido es el del paso 3000 de entrenamiento, seleccionado mediante evaluación ASR sobre el conjunto compartido de validación.

La relevancia del modelo es fundamentalmente investigadora: forma parte de una comparación controlada reproducible (mismo recetario, tokenizador, datos de inglés y pesos de partida que el profesor multilingüe) y no está pensado para producción. Su interés radica en documentar el efecto de la composición del dataset sobre la naturalidad y la inteligibilidad en lenguas de bajos recursos como el luganda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (transformer de 24 capas con flow matching, tipo LSD) |
| Parámetros totales | 336.068.290 (316 M según model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (duración máxima de audio de entrenamiento: 30 s; prompt de voz: 5 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (eng), luganda (lug) |
| Licencia | other (see-card; pesos base CC-BY 4.0 de Kyutai) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Pocket TTS de 24 capas con 316 M de parámetros, construido sobre los pesos de Kyutai (CC-BY 4.0) y adaptado con un tokenizador propio de Sunbird (`tokenizer.json`). El entrenamiento emplea flow matching de tipo LSD con un multiplicador de batch de flujo de 4, pérdida EOS con peso 0,1, dropout de texto y de voz de 0,2, optimizador con learning rate constante de 2e-4, warmup de 1000 pasos, batch de 64, EMA con decaimiento 0,999 y 10.000 pasos máximos. Se parte de pesos preentrenados (`start_from_pretrained: true`) y se reinicia el embedding de texto (`reset_text_embedding: true`). La semilla es 42 y el hash de configuración es `4334e0cf0736`.

Los datos de entrenamiento suman 20,03 horas únicas en 9735 filas (20,07 h por época) más 80 filas de validación. El inglés aporta 4087 filas y 4,49 h (35 % de la época, repetido ×1,56) con 46 hablantes de los corpus salt_eng, salt_swa, slr32_afr, slr32_sot, slr32_tsn y slr32_xho. El luganda aporta 4007 filas y 15,55 h (65 % de la época, repetido ×0,84) con ocho hablantes waxal_lug_0001 a waxal_lug_0008, cada uno con entre 1,42 y 2,15 h. Las filas y los latentes Mimi provienen de `Sunbird/sunflower-pocket-tts-training-data` (manifests v2). La selección del checkpoint se hizo por CER excedente medio sobre lug_salt, lug_waxal y eng_salt: el paso 3000 obtuvo +0,174, el mejor de la curva (paso 1000: +0,766; paso 10000: +0,498).

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto y un prompt de audio de 4 a 10 segundos del hablante objetivo.
- Clonación de voz zero-shot mediante `get_state_for_audio_prompt` sobre un fragmento de referencia.
- Generación bilingüe inglés-luganda en un mismo modelo.
- Manejo de textos de hasta 30 segundos de audio de salida por generación (límite de duración de entrenamiento).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente TTS.
- No dispone de modo thinking, visión ni audio de entrada más allá del prompt de voz.
- Capacidad multilingüe limitada a los dos idiomas entrenados.

## Casos de uso

- Investigación sobre equidad lingüística en TTS: sirve como brazo controlado para medir si reducir el número de idiomas mejora la naturalidad del luganda respecto al modelo multilingüe de 20 idiomas, usando el mismo conjunto de evaluación `bilingual_eng_lug_v1`.
- Generación de audiolibros y contenido divulgativo en luganda: el modelo puede narrar textos largos dividiéndolos en fragmentos de hasta 30 s y manteniendo la voz de un hablante de referencia.
- Locución para radios comunitarias y medios locales en Uganda: permite producir cuñas y boletines en luganda e inglés con una voz consistente a partir de un prompt de pocos segundos.
- Accesibilidad para personas con discapacidad visual: lectura de textos en inglés y luganda en aplicaciones móviles, siempre que se valide la inteligibilidad con ASR antes de desplegar.
- Prototipado de asistentes de voz bilingües en entornos de investigación: útil para estudiar el cambio de código inglés-luganda y la consistencia de hablante, aunque no para producción.
- Evaluación comparativa de pipelines TTS: al compartir recetario y datos con el profesor multilingüe, permite aislar el efecto de la composición del dataset en métricas como CER, WER, similitud de hablante (WavLM) y UTMOS.
- Docencia y reproducción de experimentos: el repositorio Pocket-TTS-Lab incluye configuración, estadísticas y scripts para replicar el entrenamiento.

## Benchmarks y rendimiento

Evaluación sobre `bilingual_eng_lug_v1` (198 pares fijos de texto y prompt de voz). CER se expresa como exceso sobre el CER del propio ASR en las grabaciones originales (menor es mejor).

| Condición | Modelo | n | CER excedente | WER | Cortes | Desbordes | Sim. hablante | LID p(idioma) | UTMOS | Rango tonal (st) |
|---|---|---|---|---|---|---|---|---|---|---|
| lug_salt | ground_truth | 39 | (0,017 CER) | 0,111 | 0 | 0 | 0,962 | 1,00 | 3,71 | 3,69 |
| lug_salt | multilingual-24l | 39 | +0,039 | 0,192 | 0 | 0 | 0,950 | 0,98 | 3,86 | 3,35 |
| lug_salt | multilingual-6l | 39 | +0,010 | 0,201 | 0 | 0 | 0,937 | 1,00 | 3,78 | 3,01 |
| lug_salt | eng-lug-waxal-step-3000 | 39 | +0,337 | 0,560 | 4 | 0 | 0,944 | 0,88 | 4,09 | 3,23 |
| lug_waxal | ground_truth | 40 | (0,038 CER) | 0,152 | 0 | 0 | 0,960 | 0,24 | 2,57 | 3,55 |
| lug_waxal | multilingual-24l | 40 | -0,001 | 0,170 | 0 | 0 | 0,959 | 0,33 | 3,26 | 2,60 |
| lug_waxal | multilingual-6l | 40 | -0,014 | 0,120 | 0 | 0 | 0,960 | 0,52 | 3,33 | 2,84 |
| lug_waxal | eng-lug-waxal-step-3000 | 40 | +0,045 | 0,251 | 1 | 0 | 0,961 | 0,30 | 3,30 | 2,52 |
| eng_salt | ground_truth | 39 | (0,009 CER) | 0,028 | 0 | 0 | 0,967 | 0,67 | 3,90 | 4,17 |
| eng_salt | multilingual-24l | 39 | +0,039 | 0,087 | 0 | 0 | 0,925 | 0,54 | 3,93 | 3,19 |
| eng_salt | multilingual-6l | 39 | +0,029 | 0,075 | 0 | 0 | 0,925 | 0,59 | 3,90 | 3,85 |

En la condición eng_salt no se dispone de la fila completa del modelo eng-lug-waxal en la información proporcionada. La tabla de checkpoints intermedios muestra que el paso 3000 minimiza el CER excedente (+0,174) frente a pasos posteriores, lo que sugiere sobreajuste a partir del paso 4000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 336 M de parámetros en fp32 el peso ronda 1,3 GB; en fp16, unos 0,7 GB, más memoria para el codificador de voz y el decodificador Mimi.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU consumer con 4-8 GB de VRAM debería poder alojar los pesos, aunque no hay datos oficiales de latencia ni throughput.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) con margen amplio por el tamaño del modelo, aunque conviene verificar con el stack real.
- Opciones de despliegue: la librería oficial `pocket_tts` (carga vía `TTSModel.load_model` con `config.yaml` en HF). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Idiomas | CER excedente (lug_salt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pocket-tts-eng-lug-waxal-24l | 336 M (24 capas) | audio hasta 30 s; prompt 5 s | eng, lug | +0,337 | other (see-card) | Hugging Face |
| sunflower-pocket-tts-multilingual (24l) | no disponible (misma familia) | no disponible | 20 idiomas (incluye eng, lug) | +0,039 | no disponible | Hugging Face (Sunbird) |
| sunflower-pocket-tts-multilingual (6l) | no disponible (variante 6 capas) | no disponible | 20 idiomas | +0,010 | no disponible | Hugging Face (Sunbird) |

Los tres modelos comparten recetario y conjunto de evaluación, por lo que la comparación es directa. El modelo multilingüe de 24 capas obtiene mejor CER en lug_salt y lug_waxal que la variante bilingüe experimental, mientras que esta última logra mayor UTMOS en lug_salt (4,09 frente a 3,86), lo que sugiere mayor naturalidad percibida a costa de inteligibilidad.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental y no apto para producción por el autor.
- Inteligibilidad limitada en luganda: CER excedente de +0,337 en lug_salt y WER de 0,560, con 4 generaciones cortadas, muy por encima del modelo multilingüe.
- LID baja en luganda: probabilidad de 0,88 en lug_salt y 0,30 en lug_waxal de que MMS-LID identifique el idioma correcto, lo que indica posibles desviaciones de pronunciación o idioma.
- Riesgo de sobreajuste: el CER empeora a partir del paso 4000, por lo que el checkpoint servido es una instantánea temprana.
- Dataset reducido: 20,03 h únicas, con solo 8 hablantes de luganda y 46 de inglés; la cobertura de voces y acentos es limitada.
- Duración máxima de generación de 30 s derivada del entrenamiento; textos más largos requieren troceado manual.
- Licencia `other`/`see-card`: es necesario revisar los términos del autor antes de cualquier uso comercial; los pesos base de Kyutai son CC-BY 4.0 y exigen atribución.
- UTMOS está entrenado en inglés y solo sirve como guía relativa para luganda.
- No se documentan sesgos demográficos, de género ni de acento más allá de la composición del corpus.
- No hay datos publicados sobre cuantización, latencia ni consumo de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunbird-experimental/pocket-tts-eng-lug-waxal-24l
- Repositorio de código y experimentos: https://github.com/SunbirdAI/Pocket-TTS-Lab
- Modelo profesor multilingüe: https://huggingface.co/Sunbird/sunflower-pocket-tts-multilingual
- Datos de entrenamiento: https://huggingface.co/Sunbird/sunflower-pocket-tts-training-data
- Pesos base de Kyutai (Pocket TTS, CC-BY 4.0): no disponible en la información proporcionada
