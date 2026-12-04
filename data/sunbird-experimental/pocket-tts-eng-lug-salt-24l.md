# Sunbird-experimental/pocket-tts-eng-lug-salt-24l

## Resumen

pocket-tts-eng-lug-salt-24l es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Sunbird AI, una organización ugandesa centrada en tecnologías del lenguaje para lenguas africanas. Se trata de una de las ramas de un experimento controlado que investiga si entrenar el modelo Pocket TTS con menos idiomas elimina el acento antinatural que presenta el luganda en el modelo multilingüe de 20 idiomas. Concretamente, esta variante cubre inglés (el conjunto v2 de la ejecución multilingüe) y un único hablante de luganda (salt_lug_0001).

El modelo parte de los pesos de Pocket TTS de Kyutai (licencia CC-BY 4.0) y se afina sobre grabaciones de Sunbird AI. La arquitectura es un transformer de 24 capas con 316 millones de parámetros (336.068.290 según los pesos en safetensors) y una receta de entrenamiento idéntica a la del modelo profesor multilingüe, salvo por el conjunto de idiomas y hablantes. El checkpoint servido corresponde al paso 2000, seleccionado mediante reconocimiento automático de voz sobre el conjunto de evaluación compartido.

Es relevante ahora porque documenta de forma transparente una comparación controlada de recetas de ajuste fino para TTS de bajo recurso, con métricas detalladas (CER, WER, similitud de hablante, UTMOS, dispersión de tono) frente al modelo multilingüe de 24 y 6 capas. No obstante, el propio autor lo marca explícitamente como experimental y no apto para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (transformer de 24 capas, derivado de Kyutai Pocket TTS) |
| Parámetros totales | 336.068.290 (316 M según la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio máximo de entrenamiento: 30 s; prompt de voz máximo: 5 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (eng) y luganda (lug) |
| Licencia | other / see-card (derivada de pesos CC-BY 4.0 de Kyutai) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Pocket TTS de 24 capas con 316 M de parámetros, construido sobre los pesos preentrenados de Kyutai. El entrenamiento parte de esos pesos (`start_from_pretrained: true`) con reinicio del embedding de texto (`reset_text_embedding: true`) y un tokenizador propio de Sunbird. La receta usa flujo de tipo LSD, pérdida EOS con peso 0.1, dropout de texto y de voz de 0.2, optimizador con lr constante de 2e-4 y 1000 pasos de warmup, batch de 64, 10.000 pasos máximos, EMA con decaimiento 0.999 y semilla 42 (hash de configuración `776b13ef8c96`). El audio se procesa con latentes Mimi y duración máxima de 30 s.

Los datos de entrenamiento suman 7,2 h únicas y 6468 filas por época (7,19 h), con 80 filas de validación. El inglés representa el 56 % de la época (4087 filas, 4,49 h, con 46 hablantes, entre ellos salt_eng_*, slr32_afr_*, slr32_sot_*, slr32_tsn_* y slr32_xho_*) y el luganda el 44 % (2395 filas, 2,72 h), todo procedente del único hablante salt_lug_0001. Las filas y latentes Mimi provienen de `Sunbird/sunflower-pocket-tts-training-data` (manifests v2). Se evaluaron checkpoints en los pasos 1000 a 10000; el paso 2000 fue el seleccionado por menor CER excedente (+0,432) y menor número de generaciones truncadas (18).

## Capacidades

- Síntesis de voz a partir de texto en inglés y luganda.
- Clonación de voz mediante prompt de audio de 4 a 10 s del hablante objetivo.
- Generación de audio con control de prosodia implícito en el prompt de voz.
- Manejo de frases en luganda con terminología cotidiana (negocios, salud, etc.).
- Inferencia mediante la librería `pocket_tts` con carga de configuración desde Hugging Face.
- No dispone de tool calling, capacidades de agente, visión ni audio de entrada más allá del prompt de voz.

## Casos de uso

- Investigación comparativa de recetas TTS: sirve como brazo de control en experimentos que aíslan el efecto del número de idiomas sobre el acento en lenguas de bajo recurso, replicando la configuración documentada en el repositorio Pocket-TTS-Lab.
- Generación de voces sintéticas para luganda en prototipos de accesibilidad: permite producir audio a partir de texto en luganda con una voz concreta, útil para validar la viabilidad antes de invertir en un modelo de producción.
- Evaluación de calidad con ASR: al estar acompañado de un pipeline de evaluación con SunflowerASR, se puede usar para medir CER/WER de nuevas variantes y comparar contra el modelo multilingüe de referencia.
- Pruebas de clonación de voz en inglés: con un prompt de 4-10 s se puede generar habla en inglés con la identidad del hablante de referencia, adecuado para experimentos de personalización de voz.
- Docencia y reproducción de experimentos: el repositorio incluye configuraciones YAML, estadísticas de datos y scripts, lo que facilita reproducir el ajuste fino en entornos académicos.
- Integración en demos de TTS bilingüe: mediante la API de `pocket_tts` se puede montar una demo que alterne frases en inglés y luganda para evaluar el cambio de idioma dentro de una misma sesión.

## Benchmarks y rendimiento

Evaluación sobre el conjunto `bilingual_eng_lug_v1` (198 pares fijos de texto y prompt de voz). CER se expresa como exceso sobre el CER del propio ASR en las grabaciones originales; menor es mejor.

| Condición | Modelo | n | CER excedente | WER | Truncadas | Desbocadas | Similitud hablante | LID p(idioma) | UTMOS | Dispersión tono (st) |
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

Los resultados muestran que esta variante de dos idiomas empeora de forma notable frente al modelo multilingüe de 24 capas en CER y WER en luganda y en inglés, con más generaciones truncadas en lug_waxal (15 frente a 0). La similitud de hablante se mantiene alta (0,92-0,94) y la naturalidad percibida (UTMOS) es comparable o ligeramente superior, pero la inteligibilidad medida por ASR es claramente inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 336 M de parámetros, en fp32 ocuparía aproximadamente 1,3 GB de pesos, y en fp16 cerca de 0,7 GB, más memoria para latentes y buffers de audio.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090), aunque no hay cifras oficiales publicadas.
- Opciones de despliegue: librería `pocket_tts` mediante `TTSModel.load_model` con configuración remota; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER excedente (lug_salt) | WER (lug_salt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pocket-tts-eng-lug-salt-24l (este) | 336 M | eng, lug | +0,436 | 0,707 | other / see-card | Hugging Face |
| sunflower-pocket-tts-multilingual (24l) | 24 capas (parámetros no disponibles) | 20 idiomas | +0,039 | 0,192 | no disponible en la información | Hugging Face |
| sunflower-pocket-tts-multilingual (6l) | 6 capas (parámetros no disponibles) | 20 idiomas | +0,010 | 0,201 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental y no apto para producción por el propio autor.
- Rendimiento ASR claramente inferior al modelo multilingüe de referencia: CER excedente de +0,436 en lug_salt y +0,641 en lug_waxal, frente a +0,039 y -0,001 del multilingüe de 24 capas.
- Elevado número de generaciones truncadas en lug_waxal (15 de 40) y tres en lug_salt, lo que indica inestabilidad en la duración de la salida.
- Solo cubre un hablante de luganda (salt_lug_0001), por lo que la diversidad de voces en ese idioma es nula.
- El conjunto de datos es pequeño (7,2 h únicas) y el inglés incluye hablantes de otras lenguas (afrikáans, sotho, tsuana, xhosa) que pueden introducir variabilidad acentual.
- Licencia "other / see-card": es necesario revisar los términos concretos antes de cualquier uso comercial, y respetar la licencia CC-BY 4.0 de los pesos originales de Kyutai.
- Riesgo de alucinación acústica y de pronunciación incorrecta en textos fuera del dominio de entrenamiento (negocios, salud).
- No se documentan sesgos específicos más allá del desequilibrio de hablantes y la sobrerrepresentación del inglés en la época de entrenamiento.
- UTMOS está entrenado en inglés, por lo que su valor como indicador de naturalidad en luganda es solo orientativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunbird-experimental/pocket-tts-eng-lug-salt-24l
- Repositorio del laboratorio: https://github.com/SunbirdAI/Pocket-TTS-Lab
- Modelo profesor multilingüe: https://huggingface.co/Sunbird/sunflower-pocket-tts-multilingual
- Datos de entrenamiento: https://huggingface.co/Sunbird/sunflower-pocket-tts-training-data
- Pesos originales de Kyutai Pocket TTS: no disponible en la información proporcionada.
