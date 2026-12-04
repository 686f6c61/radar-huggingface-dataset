# Sunbird-experimental/pocket-tts-eng-lug-waxal-ft-24l

## Resumen

pocket-tts-eng-lug-waxal-ft-24l es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Sunbird AI, una organización centrada en tecnologías de lenguaje para lenguas africanas. Se trata de un ajuste fino del modelo multilingüe `Sunbird/sunflower-pocket-tts-multilingual` (etiqueta `run3-best`), especializado en inglés y luganda (Luganda), y derivado a su vez de los pesos originales de Pocket TTS de Kyutai. El modelo cuenta con 336 millones de parámetros y una arquitectura de 24 capas.

El propósito del modelo no es la producción, sino la experimentación controlada: forma parte de un estudio comparativo que investiga si entrenar Pocket TTS con menos idiomas elimina el acento antinatural en luganda que produce el modelo multilingüe de 20 idiomas. La receta, el tokenizador, los datos en inglés y los pesos iniciales son idénticos al profesor multilingüe; solo cambian el conjunto de idiomas y los hablantes de luganda empleados.

La relevancia del modelo es metodológica: permite aislar el efecto de la composición lingüística del dataset sobre la calidad de la síntesis en lenguas de bajos recursos. El checkpoint servido corresponde al paso 500 de entrenamiento, seleccionado mediante reconocimiento automático de voz (ASR) sobre un conjunto de evaluación compartido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (transformer de 24 capas, flow matching con tipo de flujo LSD) |
| Parámetros totales | 336.068.290 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio máximo de 30 s por muestra; prompt de voz de 4-10 s, máximo 5 s en entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (eng), luganda (lug) |
| Licencia | other (`see-card`; pesos base de Kyutai bajo CC-BY 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Pocket TTS, un sistema de síntesis de voz que combina un transformer de 24 capas con un módulo de flow matching (tipo `lsd`) para la generación de latentes de audio, empleando el códec Mimi para la representación del audio. El modelo parte de los pesos del profesor multilingüe `Sunbird/sunflower-pocket-tts-multilingual` con `start_from_pretrained: true` y `reset_text_embedding: false`, es decir, conserva el embedding de texto del modelo original.

El entrenamiento se realizó con semilla 42 y hash de configuración `b9562a928263`, durante 4000 pasos con batch de 64 (sin acumulación de gradiente), tasa de aprendizaje constante de 2e-4 y 1000 pasos de calentamiento. Se aplicó dropout de texto (0,2) y de voz (0,2), peso de pérdida EOS de 0,1 y EMA con decaimiento de 0,999. Los datos de entrenamiento suman 20,03 horas únicas (9735 filas, 20,07 h por época) con 80 filas de validación: un 35% corresponde a inglés (4087 filas, 4,49 h, repetido x1,56) y un 65% a luganda (4007 filas, 15,55 h, repetido x0,84), con hablantes `waxal_lug_0001` a `waxal_lug_0008`. Los latentes Mimi provienen de `Sunbird/sunflower-pocket-tts-training-data` (manifests v2). No se menciona RLHF ni DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés y luganda a partir de texto.
- Clonación de voz mediante prompt de audio de 4-10 segundos del hablante objetivo.
- Generación de audio de hasta 30 segundos por muestra.
- Control de naturalidad y prosodia mediante coeficiente de guía (sample_cfg_coef de 2,0).
- Soporte de frases mixtas inglés-luganda (el conjunto de evaluación es bilingüe).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto del prompt de voz ni modo de razonamiento.

## Casos de uso

- Investigación comparativa de cobertura lingüística en TTS: el modelo sirve como brazo de control para medir si reducir el número de idiomas mejora la naturalidad del luganda, comparándolo con el profesor multilingüe de 20 idiomas sobre el mismo conjunto de evaluación.
- Evaluación de acento en lenguas de bajos recursos: permite cuantificar el exceso de CER y la similitud de hablante (WavLM) frente a grabaciones reales, aislando el efecto del acento del efecto del modelo base.
- Prototipado de voces sintéticas en luganda para estudios de percepción: con prompts de 4-10 s de hablantes `waxal_lug_*`, útil para experimentos controlados de inteligibilidad antes de invertir en datos de producción.
- Desarrollo de pipelines de datos sintéticos bilingües: generación de pares texto-audio en inglés y luganda para aumentación de datasets de ASR en fase de investigación.
- Validación de recetas de ajuste fino: su configuración reproducible (semilla, hash, YAML) permite replicar el experimento y comparar checkpoints (pasos 500 a 4000) con métricas objetivas.
- Docencia y divulgación sobre TTS multilingüe: ejemplo práctico de cómo el desbalance de datos (65% luganda frente a 35% inglés) y la selección de hablantes afectan a métricas como LID, UTMOS y dispersión de tono.

## Benchmarks y rendimiento

Evaluación sobre `bilingual_eng_lug_v1` (198 pares fijos de texto y prompt de voz, una semilla de muestreo por ítem). CER expresado como exceso sobre el CER de las grabaciones originales (menor es mejor).

| Condición | Modelo | n | CER sobre grabaciones | WER | Similitud de hablante | LID p(idioma) | UTMOS | Dispersión de tono (st) |
|---|---|---|---|---|---|---|---|---|
| lug_salt | ground_truth | 39 | (0,017 CER) | 0,111 | 0,962 | 1,00 | 3,71 | 3,69 |
| lug_salt | multilingual-24l | 39 | +0,039 | 0,192 | 0,950 | 0,98 | 3,86 | 3,35 |
| lug_salt | multilingual-6l | 39 | +0,010 | 0,201 | 0,937 | 1,00 | 3,78 | 3,01 |
| lug_salt | eng-lug-waxal-ft-step-500 | 39 | +0,056 | 0,234 | 0,947 | 0,98 | 3,82 | 3,50 |
| lug_waxal | ground_truth | 40 | (0,038 CER) | 0,152 | 0,960 | 0,24 | 2,57 | 3,55 |
| lug_waxal | multilingual-24l | 40 | -0,001 | 0,170 | 0,959 | 0,33 | 3,26 | 2,60 |
| lug_waxal | multilingual-6l | 40 | -0,014 | 0,120 | 0,960 | 0,52 | 3,33 | 2,84 |
| lug_waxal | eng-lug-waxal-ft-step-500 | 40 | -0,004 | 0,154 | 0,961 | 0,33 | 3,22 | 2,57 |
| eng_salt | ground_truth | 39 | (0,009 CER) | 0,028 | 0,967 | 0,67 | 3,90 | 4,17 |
| eng_salt | multilingual-24l | 39 | +0,039 | 0,087 | 0,925 | 0,54 | 3,... | ... |

Selección de checkpoint por CER excedente medio (menor es mejor) sobre lug_salt, lug_waxal y eng_salt:

| Paso | CER excedente | Generaciones cortadas |
|---|---|---|
| 500 | +0,031 | 0 (seleccionado) |
| 1000 | +0,039 | 0 |
| 2000 | +0,095 | 1 |
| 3000 | +0,120 | 1 |
| 4000 | +0,160 | 3 |

Los datos de la fila `eng_salt` para los modelos multilingües y el modelo ajustado están incompletos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 336 M parámetros en safetensors, en FP32 ocuparía aproximadamente 1,3 GB de pesos, y en FP16/BF16 unos 0,7 GB, a lo que habría que sumar el códec Mimi y los buffers de generación.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente, pero el autor no publica requisitos.
- Cabe en GPU de consumo: probablemente sí (RTX 3060, 4060, 4090), aunque no está confirmado en la información disponible.
- Opciones de despliegue: librería `pocket-tts` (carga vía `TTSModel.load_model` con `config.yaml` del repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son motores de LLM, no aplicables directamente a este TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | CER excedente (lug_waxal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pocket-tts-eng-lug-waxal-ft-24l | 336 M | eng, lug | no disponible | -0,004 | other (see-card) | Hugging Face (experimental) |
| sunflower-pocket-tts-multilingual (24l) | no disponible (24 capas) | 20 idiomas | no disponible | -0,001 | no disponible | Hugging Face (Sunbird) |
| sunflower-pocket-tts-multilingual (6l) | no disponible (6 capas) | 20 idiomas | no disponible | -0,014 | no disponible | Hugging Face (Sunbird) |
| Pocket TTS original (Kyutai) | no disponible | no disponible | no disponible | no evaluado | CC-BY 4.0 | Kyutai |

La comparación se limita al ecosistema Pocket TTS porque no se dispone de datos de benchmarks frente a otros sistemas TTS (XTTS, VITS, Bark, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente experimental y no apto para producción, según la model card.
- Dataset de entrenamiento muy pequeño (20,03 h únicas) y desbalanceado: 65% luganda frente a 35% inglés, con solo 8 hablantes de luganda.
- El checkpoint servido (paso 500) muestra mayor CER excedente en lug_salt (+0,056) que el profesor multilingüe de 24 capas (+0,039) y que el de 6 capas (+0,010).
- El LID (identificación de idioma) sobre las grabaciones de lug_waxal es bajo (0,24 en ground truth, 0,33 en el modelo), lo que sugiere dificultades para que el detector reconozca el luganda generado.
- Riesgo de alucinación y de generaciones descontroladas: aunque en el paso 500 no se registraron generaciones cortadas ni runaway, en pasos posteriores aparecen (1-3 casos), indicando inestabilidad del entrenamiento.
- UTMOS es un predictor entrenado en inglés y solo sirve como guía relativa de naturalidad, no como medida absoluta.
- Licencia `other`/`see-card`: no se detallan los términos exactos de uso comercial; los pesos base de Kyutai son CC-BY 4.0, pero la licencia del ajuste fino requiere consultar la model card y el repositorio.
- Cobertura limitada a inglés y luganda; no se documentan otros idiomas.
- Sin datos publicados sobre cuantización, latencia, throughput ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunbird-experimental/pocket-tts-eng-lug-waxal-ft-24l
- Repositorio de código, configuraciones y write-up: https://github.com/SunbirdAI/Pocket-TTS-Lab (carpeta `experiments/`)
- Modelo profesor multilingüe: https://huggingface.co/Sunbird/sunflower-pocket-tts-multilingual
- Datos de entrenamiento: https://huggingface.co/Sunbird/sunflower-pocket-tts-training-data
- Pocket TTS de Kyutai (pesos base, CC-BY 4.0): no disponible en la información proporcionada
