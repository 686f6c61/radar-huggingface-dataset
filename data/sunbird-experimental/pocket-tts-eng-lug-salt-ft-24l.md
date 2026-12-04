# Sunbird-experimental/pocket-tts-eng-lug-salt-ft-24l

## Resumen

pocket-tts-eng-lug-salt-ft-24l es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Sunbird AI, una organización centrada en tecnologías del lenguaje para lenguas africanas. Se trata de un checkpoint de 24 capas con 336 millones de parámetros, derivado de los pesos de Pocket TTS de Kyutai, especializado en inglés y luganda con un único hablante de luganda (salt_lug_0001). Forma parte de un experimento controlado que investiga si entrenar Pocket TTS con menos lenguas elimina el acento antinatural en luganda que produce el modelo multilingüe de 20 lenguas.

El modelo no está pensado para producción: es un brazo de comparación dentro de una investigación reproducible, con la misma receta, tokenizador, datos de inglés y pesos iniciales que el profesor multilingüe (Sunbird/sunflower-pocket-tts-multilingual, tag run3-best). Solo cambian el conjunto de lenguas y los hablantes de luganda. El repositorio sirve el checkpoint del paso 500, seleccionado mediante reconocimiento automático de voz (ASR) sobre el conjunto de evaluación compartido.

La relevancia actual reside en su valor metodológico: documenta de forma abierta cómo la composición del dataset multilingüe afecta a la naturalidad y la inteligibilidad en lenguas de bajos recursos, un problema central para la inclusión lingüística en sistemas de voz. El modelo usa la librería pocket-tts y se distribuye en formato safetensors con una licencia de tipo "see-card".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (24 capas), derivada de Kyutai Pocket TTS |
| Parámetros totales | 336.068.290 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (eng), luganda (lug) |
| Licencia | other (see-card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Pocket TTS de 24 capas y 316 M parámetros (336 M según safetensors), construido sobre los pesos de Kyutai Pocket TTS (CC-BY 4.0) y entrenado con grabaciones de Sunbird AI. La configuración de entrenamiento parte del checkpoint multilingüe run3-best con `start_from_pretrained: true` y sin reiniciar el embedding de texto. El flujo de entrenamiento usa pérdida de tipo LSD, con un multiplicador de batch de 4, peso de pérdida EOS de 0.1, dropout de texto y de voz de 0.2 cada uno, optimizador con tasa de aprendizaje constante de 2e-4, warmup de 1000 pasos, batch de 64, 4000 pasos máximos, EMA con decaimiento 0.999 y semilla 42.

Los datos de entrenamiento suman 7,2 horas únicas y 6468 filas por época (7,19 h), con 80 filas de validación. El inglés representa el 56% de la época (4087 filas, 4,49 h) con repetición x0.90, e incluye hablantes salt_eng_* (3 hablantes, 3367 filas, 3,67 h) y varias lenguas africanas de slr32 (afrikáans, sotho, tsn, xhosa). El luganda representa el 44% (2395 filas, 2,72 h) con repetición x1.16, todo del hablante salt_lug_0001. Las filas y latentes Mimi provienen de Sunbird/sunflower-pocket-tts-training-data (manifests v2). La duración máxima de audio es 30 s y el prompt de voz máximo 5 s. Se evaluaron checkpoints en los pasos 500, 1000, 2000, 3000 y 4000, seleccionando el de 500 por menor CER excedente (+0.029) y sin generaciones truncadas.

## Capacidades

- Síntesis de voz a partir de texto en inglés y luganda.
- Clonación de voz mediante prompt de audio de 4 a 10 segundos del hablante objetivo.
- Generación de audio con control de similitud de hablante (WavLM) y naturalidad (UTMOS como guía relativa).
- Manejo de frases en luganda con terminología cotidiana y nombres propios.
- Condicionamiento por prompt de voz cruzado entre lenguas (por ejemplo, texto en luganda con voz en otra variedad).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del prompt de voz.

## Casos de uso

- Investigación sobre multilingüismo en TTS: sirve como brazo de control para medir si reducir el número de lenguas de entrenamiento mejora la naturalidad del luganda frente al modelo de 20 lenguas, usando el conjunto bilingual_eng_lug_v1.
- Evaluación comparativa de recetas de entrenamiento: al compartir tokenizador, datos de inglés y pesos iniciales con el profesor multilingüe, permite aislar el efecto de la composición del dataset en métricas de CER, WER y similitud de hablante.
- Generación de voz para hablante único en luganda: útil para prototipos de lectura de textos o avisos con la voz salt_lug_0001, dado que el modelo está especializado en ese hablante.
- Pruebas de clonación de voz con prompts cortos: el modelo acepta prompts de 4 a 10 s, lo que permite experimentar con adaptación a distintas voces dentro de las lenguas soportadas.
- Docencia y divulgación sobre TTS de bajos recursos: el repositorio incluye configuraciones, estadísticas de datos y resultados de evaluación reproducibles para explicar el impacto del diseño de datasets.
- Validación de pipelines de ASR-TTS: el modelo se evalúa con SunflowerASR y MMS-LID, por lo que puede integrarse en pruebas de ida y vuelta (TTS a ASR) para medir inteligibilidad.
- No se recomienda su uso en producción ni en atención al cliente real, dado su carácter experimental y su limitación a un solo hablante de luganda.

## Benchmarks y rendimiento

Evaluación sobre el conjunto bilingual_eng_lug_v1 (198 pares fijos de texto y prompt de voz, una semilla por ítem). CER se expresa como exceso sobre el CER de las grabaciones originales; menor es mejor.

| Condición | Modelo | n | CER excedente | WER | Truncadas | Desbocadas | Similitud hablante | LID p(lengua) | UTMOS | Rango tonal (st) |
|---|---|---|---|---|---|---|---|---|---|---|
| lug_salt | ground_truth | 39 | (0.017 CER) | 0.111 | 0 | 0 | 0.962 | 1.00 | 3.71 | 3.69 |
| lug_salt | multilingual-24l | 39 | +0.039 | 0.192 | 0 | 0 | 0.950 | 0.98 | 3.86 | 3.35 |
| lug_salt | multilingual-6l | 39 | +0.010 | 0.201 | 0 | 0 | 0.937 | 1.00 | 3.78 | 3.01 |
| lug_salt | eng-lug-salt-ft-step-500 | 39 | +0.045 | 0.234 | 0 | 0 | 0.944 | 1.00 | 3.80 | 3.37 |
| lug_waxal | ground_truth | 40 | (0.038 CER) | 0.152 | 0 | 0 | 0.960 | 0.24 | 2.57 | 3.55 |
| lug_waxal | multilingual-24l | 40 | -0.001 | 0.170 | 0 | 0 | 0.959 | 0.33 | 3.26 | 2.60 |
| lug_waxal | multilingual-6l | 40 | -0.014 | 0.120 | 0 | 0 | 0.960 | 0.52 | 3.33 | 2.84 |
| lug_waxal | eng-lug-salt-ft-step-500 | 40 | +0.005 | 0.158 | 0 | 0 | 0.958 | 0.29 | 3.18 | 2.57 |
| eng_salt | ground_truth | 39 | (0.009 CER) | 0.028 | 0 | 0 | 0.967 | 0.67 | 3.90 | 4.17 |
| eng_salt | multilingual-24l | 39 | +0.039 | 0.087 | 0 | 0 | 0.925 | 0.54 | 3.93 | 3.19 |
| eng_salt | multilingual-6l | 39 | +0.029 | 0.075 | 0 | 0 | 0.925 | 0.59 | 3.90 | 3.85 |
| eng_salt | eng-lug-salt-ft-step-500 | 39 | +0.039 | 0.098 | 0 | 0 | 0.936 | 0.53 | 3.88 | 3.00 |

Selección de checkpoint por CER excedente medio sobre lug_salt, lug_waxal y eng_salt:

| Paso | CER excedente | Truncadas |
|---|---|---|
| 500 | +0.029 | 0 (seleccionado) |
| 1000 | +0.055 | 0 |
| 2000 | +0.095 | 3 |
| 3000 | +0.222 | 5 |
| 4000 | +0.328 | 14 |

Los datos completos de la condición lug_salt_text_waxal_voice no se incluyen en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 336 M parámetros en safetensors, la inferencia en fp32 requiere aproximadamente 1,3 GB de pesos, y en fp16 alrededor de 0,7 GB, más overhead de activaciones y del codificador/decodificador de audio.
- GPU recomendadas: no disponible; por tamaño, una GPU consumer con 4-8 GB de VRAM debería ser suficiente, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: probablemente sí en tarjetas tipo RTX 3060, RTX 4060 o superiores, pero no confirmado por el autor.
- Opciones de despliegue: librería pocket-tts (carga mediante `TTSModel.load_model` con config remota `hf://`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocket-tts-eng-lug-salt-ft-24l | 336 M | no disponible | eng, lug | other (see-card) | Hugging Face (experimental) |
| sunflower-pocket-tts-multilingual (run3-best) | no disponible (24 capas) | no disponible | 20 lenguas | no disponible | Hugging Face |
| multilingual-6l | no disponible (6 capas) | no disponible | no disponible | no disponible | Referenciado en la evaluación |
| Kyutai Pocket TTS | no disponible | no disponible | no disponible | CC-BY 4.0 | Pesos base referenciados |

En la evaluación, el modelo especializado no supera de forma consistente a las alternativas: en lug_salt su CER excedente (+0.045) es peor que el de multilingual-6l (+0.010), y en eng_salt empata con multilingual-24l (+0.039). La comparación con modelos TTS comerciales o de mayor tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental y no apto para producción por el autor.
- Solo cubre inglés y luganda, y en luganda únicamente un hablante (salt_lug_0001); no generaliza a otras voces de luganda.
- El checkpoint servido es el del paso 500; pasos posteriores muestran degradación clara (CER excedente hasta +0.328 y 14 generaciones truncadas en el paso 4000).
- Riesgo de alucinación y de generaciones desbocadas: aunque el paso 500 no muestra truncadas ni desbocadas en la evaluación, el entrenamiento solo alcanza 4000 pasos y el conjunto de validación es de 80 filas.
- UTMOS es un predictor entrenado en inglés y solo sirve como guía relativa de naturalidad, no como medida absoluta.
- La licencia es "other" con nombre "see-card"; deben revisarse los términos del repositorio antes de cualquier uso comercial, y los pesos base de Kyutai son CC-BY 4.0.
- Los datos de entrenamiento incluyen hablantes de otras lenguas africanas (slr32) en pequeña proporción, lo que puede introducir sesgos acústicos.
- No se documentan requisitos de hardware, latencia ni cuantizaciones, lo que dificulta planificar un despliegue.
- El conjunto de evaluación es pequeño (198 pares) y con una sola semilla por ítem, por lo que la significación estadística de las diferencias es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sunbird-experimental/pocket-tts-eng-lug-salt-ft-24l
- Código, configuraciones y write-up: https://github.com/SunbirdAI/Pocket-TTS-Lab
- Modelo profesor multilingüe: https://huggingface.co/Sunbird/sunflower-pocket-tts-multilingual
- Dataset de entrenamiento: https://huggingface.co/Sunbird/sunflower-pocket-tts-training-data
- Pesos base de Kyutai Pocket TTS: no disponible como enlace directo en la información proporcionada.
