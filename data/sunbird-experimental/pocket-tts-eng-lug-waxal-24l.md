# Sunbird-experimental/pocket-tts-eng-lug-waxal-24l

## Resumen

`pocket-tts-eng-lug-waxal-24l` es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Sunbird AI, derivado de los pesos de Pocket TTS de Kyutai (CC-BY 4.0) y entrenado con grabaciones propias de Sunbird. Se trata de un modelo de 24 capas con 316 millones de parámetros (336.068.290 parámetros en los metadatos del Hub) que cubre dos idiomas: inglés y lugandés, este último con ocho hablantes del corpus Waxal.

El modelo forma parte de un brazo de comparación controlada cuyo objetivo es determinar si entrenar Pocket TTS con menos idiomas elimina el acento no natural que se percibe en el lugandés generado por el modelo multilingüe de 20 idiomas (`Sunbird/sunflower-pocket-tts-multilingual`, tag `run3-best`). Comparte receta, tokenizador, datos de inglés y pesos iniciales con el modelo profesor; solo cambian el conjunto de idiomas y los hablantes de lugandés.

El checkpoint publicado corresponde al paso 3000, seleccionado mediante ASR sobre el conjunto de evaluación compartido. El autor indica explícitamente que es un modelo experimental y no apto para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS de 24 capas, derivada de los pesos de Kyutai |
| Parámetros totales | 316 M (336.068.290 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (texto condicionado a prompt de voz de 4-10 s; `max_duration_sec` 30 s y `max_voice_prompt_sec` 5 s en entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (eng) y lugandés (lug) |
| Licencia | other / see-card (derivada de CC-BY 4.0 de Kyutai) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, con 24 capas y un objetivo de flujo de tipo LSD (`flow.type: lsd`) sobre latentes Mimi. Se inicializa desde pesos preentrenados (`start_from_pretrained: true`) con reinicio del embedding de texto (`reset_text_embedding: true`) y tokenizador propio (`tokenizer.json` de Sunbird). El entrenamiento usa semilla 42, batch de 64, learning rate constante de 2e-4 con 1000 pasos de calentamiento, `text_dropout` y `voice_dropout` de 0.2, `eos_loss_weight` de 0.1 y EMA con decaimiento 0.999. Se planificaron 10.000 pasos, con validación y checkpoint cada 1.000 pasos.

Los datos de entrenamiento de `eng-lug-waxal` suman 20,03 horas únicas y 9.735 filas (20,07 horas por época), con 80 filas de validación. El inglés aporta 4.087 filas y 4,49 horas (35 % de la época, repetido ×1,56) y el lugandés 4.007 filas y 15,55 horas (65 %, repetido ×0,84) procedentes de los hablantes `waxal_lug_0001` a `waxal_lug_0008`. Las filas y los latentes Mimi provienen de `Sunbird/sunflower-pocket-tts-training-data` (manifiestos v2).

La selección del checkpoint se hizo con CER excedente medio (capped) sobre `lug_salt`, `lug_waxal` y `eng_salt`: el paso 3000 obtuvo +0,174, el mejor de la serie (paso 1000: +0,766; paso 2000: +0,210; paso 4000: +0,235; paso 10000: +0,498).

## Capacidades

- Síntesis de voz condicionada a un prompt de audio de 4 a 10 segundos del hablante objetivo.
- Generación de audio en inglés y lugandés.
- Clonación de voz mediante `get_state_for_audio_prompt` a partir de un WAV de referencia.
- Generación de audio de hasta 30 segundos por muestra en entrenamiento (`max_duration_sec: 30.0`).
- API de Python mediante la librería `pocket_tts` (`TTSModel.load_model`, `generate_audio`).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada (prompt de voz) y salida (audio).

## Casos de uso

- Investigación comparativa de entrenamiento multilingüe en TTS: el modelo sirve como brazo controlado para medir si reducir el número de idiomas elimina el acento no natural en lugandés frente al modelo multilingüe de 20 idiomas.
- Evaluación de clonación de voz en lenguas de bajos recursos: permite comparar similitud de hablante (WavLM) y naturalidad (UTMOS) entre hablantes de Waxal y grabaciones reales.
- Generación de voz sintética para lugandés en prototipos de accesibilidad: lectura de textos en lugandés con voces de los ocho hablantes disponibles, siempre en entorno experimental.
- Benchmarking de pipelines ASR-TTS: el modelo se integra en ciclos de evaluación con SunflowerASR para medir CER excedente y WER sobre conjuntos fijos como `bilingual_eng_lug_v1`.
- Estudio de degradación por paso de entrenamiento: los checkpoints intermedios (1000 a 10000) permiten analizar la relación entre pasos y métricas de calidad.
- Validación de recetas de ajuste fino desde pesos preentrenados: la configuración reproducible (semilla, hash de config, YAML de entrenamiento) sirve como referencia para replicar experimentos en otras combinaciones de idiomas.
- Docencia y divulgación sobre TTS multilingüe: el código, configuraciones y análisis están publicados en el repositorio `SunbirdAI/Pocket-TTS-Lab`.

## Benchmarks y rendimiento

Evaluación sobre `bilingual_eng_lug_v1` (198 pares fijos de texto y prompt de voz del split de test, una semilla de muestreo por ítem). CER se mide como exceso sobre las grabaciones originales con SunflowerASR (capped por frase); UTMOS es un predictor de naturalidad entrenado en inglés y solo sirve como guía relativa.

| Condición | Modelo | n | CER sobre grabaciones | WER | Cortadas | Runaway | Similitud de hablante | LID p(idioma) | UTMOS | Dispersión de tono (st) |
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

La tabla de la model card queda truncada en la fila de `eng_salt` para `eng-lug-waxal-step-3000`; no se dispone de esos valores. En los datos visibles, el modelo obtiene peor CER y WER que las alternativas multilingües en `lug_salt` y `lug_waxal`, con similitud de hablante comparable (0,944-0,961).

## Requisitos de hardware

- Tamaño del repositorio: 1,4 GB, lo que sugiere pesos en precisión de 32 bits o mixta para 316 M de parámetros.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de pesos, cabría en GPUs de consumo con 4-8 GB en cuantización de 16 bits.
- GPU recomendadas: no disponible; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el tamaño de 316 M de parámetros es compatible con GPUs de consumo medias.
- Opciones de despliegue: librería `pocket_tts` (carga vía `hf://`), con configuración `config.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eng-lug-waxal-24l (este) | 316 M | eng, lug | no disponible | other / see-card | Hugging Face, experimental |
| sunflower-pocket-tts-multilingual (24l) | no disponible (misma familia) | 20 idiomas | no disponible | no disponible | Hugging Face (Sunbird) |
| sunflower-pocket-tts-multilingual (6l) | no disponible (misma familia) | 6 idiomas | no disponible | no disponible | Hugging Face (Sunbird) |
| Pocket TTS (Kyutai, base) | no disponible | no disponible | no disponible | CC-BY 4.0 | Pesos base de Kyutai |

En la evaluación compartida, los modelos multilingües de 24 y 6 capas superan a este modelo en CER y WER en las tres condiciones visibles, con similitud de hablante similar.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explícitamente que no es apto para producción.
- Peor rendimiento que los modelos multilingües de la misma familia en CER y WER en `lug_salt` y `lug_waxal` según los datos visibles.
- En `lug_salt` genera 4 muestras cortadas (frente a 0 en los multilingües) y el WER sube a 0,560.
- La probabilidad de identificación de idioma (LID) en `lug_salt` baja a 0,88 frente a 0,98-1,00 de los multilingües.
- La evaluación con UTMOS usa un predictor entrenado en inglés, por lo que la naturalidad en lugandés solo es orientativa.
- La tabla de evaluación de la model card está truncada en `eng_salt` para este modelo; faltan métricas de inglés.
- Licencia `other` con nombre `see-card`: es necesario revisar la tarjeta para conocer las restricciones de uso comercial, ya que los pesos derivan de CC-BY 4.0 de Kyutai y de grabaciones de Sunbird AI.
- Solo cubre inglés y lugandés; no hay soporte para otras lenguas.
- No se han publicado datos de cuantización, latencia ni requisitos de hardware específicos.
- Riesgo de alucinación en el sentido de audio no fiel al texto (runaway y cortes), aunque en la evaluación visible el runaway es 0.

## Enlaces

- Hugging Face: https://huggingface.co/Sunbird-experimental/pocket-tts-eng-lug-waxal-24l
- Repositorio de código, configuraciones y análisis: https://github.com/SunbirdAI/Pocket-TTS-Lab
- Modelo multilingüe de referencia: `Sunbird/sunflower-pocket-tts-multilingual` (tag `run3-best`)
- Conjunto de datos de entrenamiento: `Sunbird/sunflower-pocket-tts-training-data` (manifiestos v2)
- Pesos base de Kyutai Pocket TTS (CC-BY 4.0)
