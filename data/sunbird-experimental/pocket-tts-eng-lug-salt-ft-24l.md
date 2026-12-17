# Sunbird-experimental/pocket-tts-eng-lug-salt-ft-24l

## Resumen

pocket-tts-eng-lug-salt-ft-24l es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Sunbird AI, una organización centrada en tecnologías del lenguaje para lenguas africanas. Se trata de un checkpoint de 24 capas con 336 millones de parámetros (316 M según la model card), derivado de los pesos de Pocket TTS de Kyutai (licencia CC-BY 4.0) y entrenado sobre grabaciones propias de Sunbird AI. El modelo está especializado en inglés y lugandés, concretamente en un único hablante de lugandés identificado como salt_lug_0001.

El propósito del modelo es servir como un brazo de un experimento controlado: comprobar si entrenar Pocket TTS con menos lenguas elimina el acento artificial que se percibía en el lugandés generado por el modelo multilingüe de 20 lenguas. Comparte receta, tokenizador, datos de inglés y pesos de partida con el modelo profesor multilingüe (Sunbird/sunflower-pocket-tts-multilingual, etiqueta run3-best); solo cambian el conjunto de lenguas y los hablantes de lugandés. El repositorio sirve el checkpoint del paso 500, seleccionado mediante ASR sobre el conjunto de evaluación compartido.

Es relevante ahora porque documenta de forma transparente una comparación controlada sobre especialización lingüística en TTS de bajo recursos, un área con poca evidencia empírica publicada, y porque publica código, configuraciones y métricas de evaluación reproducibles. No obstante, el propio autor lo marca explícitamente como modelo experimental y no apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS de 24 capas (flow matching con tipo de flujo lsd, según la configuración de entrenamiento) |
| Parametros totales | 336.068.290 según metadatos del Hub; 316 M según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (duración máxima de audio de entrenamiento: 30 s; prompt de voz máximo: 5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (eng) y lugandés (lug) |
| Licencia | other / see-card (pesos base de Kyutai Pocket TTS bajo CC-BY 4.0; condiciones del checkpoint no detalladas) |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Libreria | pocket-tts |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un Pocket TTS de 24 capas derivado de los pesos de Kyutai Pocket TTS (CC-BY 4.0) y ajustado sobre grabaciones de Sunbird AI. La configuración de entrenamiento indica un flujo de tipo lsd (flow matching), con un multiplicador de lote de flujo de 4, peso de pérdida EOS de 0,1, dropout de texto de 0,2 y dropout de voz de 0,2. El ajuste parte de los pesos del modelo multilingüe Sunbird/sunflower-pocket-tts-multilingual (run3-best) con `start_from_pretrained: true` y `reset_text_embedding: false`, es decir, sin reiniciar el embedding de texto.

Los datos de entrenamiento suman 7,2 horas únicas y 6468 filas (7,19 h) por época, con 80 filas de validación. El inglés representa el 56% de la época (4087 filas, 4,49 h, con repetición x0,90) repartido entre 46 hablantes de varios conjuntos (salt_eng_*, slr32_afr_*, slr32_sot_*, slr32_tsn_*, slr32_xho_*), mientras que el lugandés representa el 44% (2395 filas, 2,72 h, repetición x1,16) y proviene íntegramente de un único hablante, salt_lug_0001. Las filas y los latentes Mimi proceden de Sunbird/sunflower-pocket-tts-training-data (manifests v2).

La configuración de optimización usa semilla 42, hash de configuración 4799f9ff79a4, tasa de aprendizaje constante de 2e-4 con 1000 pasos de calentamiento, tamaño de lote 64, 4000 pasos máximos, EMA con decaimiento 0,999 y coeficiente de CFG de muestreo de 2,0. Se evaluaron checkpoints en los pasos 500, 1000, 2000, 3000 y 4000 mediante CER excedente medio sobre los conjuntos lug_salt, lug_waxal y eng_salt: +0,029 (paso 500, seleccionado), +0,055 (1000), +0,095 (2000), +0,222 (3000) y +0,328 (4000), con 0, 0, 3, 5 y 14 generaciones cortadas respectivamente. El sobreajuste es evidente a partir del paso 1000.

## Capacidades

- Síntesis de voz a partir de texto en inglés y lugandés, con clonación de voz mediante un prompt de audio de 4 a 10 segundos del hablante objetivo.
- Generación de audio condicionada por prompt de voz (`get_state_for_audio_prompt`) y texto (`generate_audio`).
- Soporte de frases en lugandés con caracteres y diacríticos propios, como se aprecia en las frases de muestra del entrenamiento.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente de texto a voz.
- No tiene modo de visión, audio de entrada más allá del prompt de voz, ni capacidades multimodales adicionales.
- Capacidad multilingüe limitada a dos lenguas (inglés y lugandés).

## Casos de uso

- Investigación comparativa sobre especialización lingüística en TTS: el modelo sirve como brazo experimental para medir si reducir el número de lenguas de entrenamiento mejora la naturalidad del lugandés frente al modelo multilingüe de 20 lenguas, usando el conjunto fijo bilingual_eng_lug_v1 de 198 pares (texto, prompt de voz).
- Evaluación de métricas de TTS en lenguas de bajos recursos: permite reproducir el protocolo de evaluación con CER de SunflowerASR, WER, similitud de hablante con WavLM, probabilidad de idioma con MMS-LID, UTMOS y dispersión de tono en semitonos.
- Generación de voz sintética para un hablante concreto de lugandés (salt_lug_0001) en prototipos de lectura de textos, anuncios o contenidos educativos, siempre que se acepte su carácter experimental.
- Clonación de voz con prompts cortos: la API acepta 4-10 s de audio del hablante objetivo, lo que facilita experimentos de adaptación de voz sin reentrenamiento.
- Banco de pruebas para pipelines de ASR: las muestras generadas pueden usarse para comprobar la robustez de SunflowerASR ante voz sintética en inglés y lugandés.
- Estudio de sobreajuste y selección de checkpoints: la tabla de CER excedente por paso (500 a 4000) sirve como referencia para decidir cuántos pasos de ajuste son razonables en recetas similares.
- Validación de infraestructura de despliegue TTS: al ser un modelo pequeño (336 M parámetros, repo de 1,4 GB), es adecuado para probar integraciones con la librería pocket-tts antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados corresponden al conjunto de evaluación bilingual_eng_lug_v1 (198 pares fijos de texto y prompt de voz, una semilla de muestreo por elemento). La columna CER above recordings es el CER de SunflowerASR por encima de su CER sobre las grabaciones originales (limitado por frase); valores más bajos son mejores. UTMOS es un predictor de naturalidad entrenado en inglés y solo sirve como guía relativa.

| Condicion | Modelo | n | CER above recordings | WER | Cut short | Runaway | Speaker sim. | LID p(language) | UTMOS | Pitch spread (st) |
|---|---|---|---|---|---|---|---|---|---|---|
| lug_salt | ground_truth | 39 | (0,017 CER) | 0,111 | 0 | 0 | 0,962 | 1,00 | 3,71 | 3,69 |
| lug_salt | multilingual-24l | 39 | +0,039 | 0,192 | 0 | 0 | 0,950 | 0,98 | 3,86 | 3,35 |
| lug_salt | multilingual-6l | 39 | +0,010 | 0,201 | 0 | 0 | 0,937 | 1,00 | 3,78 | 3,01 |
| lug_salt | eng-lug-salt-ft-step-500 | 39 | +0,045 | 0,234 | 0 | 0 | 0,944 | 1,00 | 3,80 | 3,37 |
| lug_waxal | ground_truth | 40 | (0,038 CER) | 0,152 | 0 | 0 | 0,960 | 0,24 | 2,57 | 3,55 |
| lug_waxal | multilingual-24l | 40 | -0,001 | 0,170 | 0 | 0 | 0,959 | 0,33 | 3,26 | 2,60 |
| lug_waxal | multilingual-6l | 40 | -0,014 | 0,120 | 0 | 0 | 0,960 | 0,52 | 3,33 | 2,84 |
| lug_waxal | eng-lug-salt-ft-step-500 | 40 | +0,005 | 0,158 | 0 | 0 | 0,958 | 0,29 | 3,18 | 2,57 |
| eng_salt | ground_truth | 39 | (0,009 CER) | 0,028 | 0 | 0 | 0,967 | 0,67 | 3,90 | 4,17 |
| eng_salt | multilingual-24l | 39 | +0,039 | 0,087 | 0 | 0 | 0,925 | 0,54 | 3,93 | 3,19 |
| eng_salt | multilingual-6l | 39 | +0,029 | 0,075 | 0 | 0 | 0,925 | 0,59 | 3,90 | 3,85 |
| eng_salt | eng-lug-salt-ft-step-500 | 39 | +0,039 | 0,098 | 0 | 0 | 0,936 | 0,53 | 3,88 | 3,00 |

Selección de checkpoint por CER excedente medio sobre lug_salt, lug_waxal y eng_salt:

| Paso | CER excedente | Generaciones cortadas |
|---|---|---|
| 500 | +0,029 | 0 (seleccionado) |
| 1000 | +0,055 | 0 |
| 2000 | +0,095 | 3 |
| 3000 | +0,222 | 5 |
| 4000 | +0,328 | 14 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 336 M parámetros en safetensors y un repositorio de 1,4 GB, la inferencia en precisión completa ronda los 1,5-2 GB de pesos, más overhead de activaciones y del códec de audio.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o inferiores con suficiente VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no se publican requisitos oficiales.
- Opciones de despliegue: librería pocket-tts (API `TTSModel.load_model` con configuración `hf://Sunbird-experimental/pocket-tts-eng-lug-salt-ft-24l/config.yaml`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican o no están soportados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER above recordings (lug_salt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eng-lug-salt-ft-step-500 (este modelo) | 336 M | no disponible | +0,045 | other / see-card | Hugging Face, experimental |
| multilingual-24l (Sunbird/sunflower-pocket-tts-multilingual) | 24 capas (mismo tamaño de familia) | no disponible | +0,039 | no disponible en la información | Hugging Face |
| multilingual-6l | 6 capas | no disponible | +0,010 | no disponible en la información | Hugging Face |

En lug_salt, el modelo especializado obtiene +0,045 de CER excedente frente a +0,039 del multilingüe de 24 capas y +0,010 del de 6 capas; en lug_waxal, +0,005 frente a -0,001 y -0,014; en eng_salt, +0,039 frente a +0,039 y +0,029. La similitud de hablante es ligeramente superior en eng_salt (0,936 frente a 0,925 en ambos multilingües). No se dispone de comparación con otros sistemas TTS externos.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental y no apto para producción por el autor.
- Entrenado con un único hablante de lugandés (salt_lug_0001); la calidad en otros hablantes de lugandés no está garantizada y el conjunto de evaluación lug_waxal muestra un comportamiento distinto (LID p(language) de 0,29 frente a 0,24 en las grabaciones originales).
- Sobreajuste claro a partir del paso 1000: el CER excedente sube de +0,029 en el paso 500 a +0,328 en el paso 4000, con 14 generaciones cortadas.
- El lugandés tiene solo 2,72 h de datos de entrenamiento (44% de la época) y un único hablante, lo que limita la diversidad de voces y estilos.
- El inglés representa el 56% de la época con 46 hablantes de varios conjuntos, lo que puede introducir sesgos hacia acentos y registros concretos de esos corpus.
- Riesgo de alucinación o artefactos de audio: la evaluación mide generaciones cortadas y runaway, que aparecen en checkpoints posteriores al paso 500; en el paso 500 son cero en el conjunto evaluado, pero no hay garantía fuera de él.
- UTMOS está entrenado en inglés y solo es una guía relativa; no mide naturalidad en lugandés.
- Licencia "other / see-card": los pesos base de Kyutai Pocket TTS son CC-BY 4.0, pero las condiciones del checkpoint de Sunbird AI no están detalladas en la información disponible; es necesario consultar la model card y el repositorio antes de cualquier uso comercial.
- No se documentan tipos de cuantización ni requisitos de hardware oficiales.
- El modelo solo cubre dos lenguas y no tiene capacidades de tool calling, agentes ni multimodalidad más allá del prompt de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Sunbird-experimental/pocket-tts-eng-lug-salt-ft-24l
- Repositorio de código, configuraciones y write-up: https://github.com/SunbirdAI/Pocket-TTS-Lab (carpeta `experiments/`)
- Modelo profesor multilingüe: Sunbird/sunflower-pocket-tts-multilingual (etiqueta run3-best), referenciado en la model card
- Datos de entrenamiento: Sunbird/sunflower-pocket-tts-training-data (manifests v2), referenciado en la model card
- Pesos base: Kyutai Pocket TTS (CC-BY 4.0), referenciado en la model card
