# shenasa/whisper-large-v3-turbo-persian-colloquial-lora

## Resumen

El modelo `shenasa/whisper-large-v3-turbo-persian-colloquial-lora` es una colección de siete adaptadores LoRA (Low-Rank Adaptation) sobre el modelo base `openai/whisper-large-v3-turbo` de OpenAI, especializados en reconocimiento automático del habla (ASR) en persa coloquial. Lo desarrolla el autor identificado como shenasa y está vinculado al artículo *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparación). El problema que aborda es la brecha entre el persa formal que dominan los corpus multilingües y el registro coloquial hablado, para el que los modelos ASR multilingües rinden notablemente peor.

Cada adaptador corresponde a una condición de entrenamiento distinta del artículo y reside en su propio subdirectorio del repositorio. Se entrenaron 27,9 millones de parámetros de un total de 836,7 millones del modelo base, con rango 32, alpha 64, tasa de aprendizaje 5e-4 y lote efectivo de 8. Los datos de entrenamiento combinan 130 emisiones leídas en registro coloquial con discurso radiofónico verificado por consenso procedente del corpus Hamtech.

El modelo es relevante para investigadores que trabajan en ASR de lenguas de bajos recursos y en adaptación eficiente de modelos multilingües, ya que documenta con detalle el efecto de añadir datos de dominio (radio) frente a entrenar solo con datos leídos, y publica una tabla comparativa de WER sobre cuatro conjuntos de evaluación. Es una publicación de investigación, sin garantías para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptadores LoRA (rango 32, alpha 64) en todas las proyecciones de atención y feed-forward |
| Parametros totales | 836,7 M (modelo base); 27,9 M entrenados por adaptador LoRA |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye pesos safetensors del adaptador) |
| Idiomas soportados | Persa (fa), en registro coloquial y radiofónico |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); requiere el modelo base en formato Transformers |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3-turbo, un transformer encoder-decoder con atención estándar diseñado para transcripción de audio en ventanas de 30 segundos. Sobre él se aplican adaptadores LoRA de rango 32 y alpha 64 en todas las proyecciones de atención y de feed-forward, lo que entrena únicamente 27,9 M de los 836,7 M de parámetros totales. La configuración de entrenamiento usa tasa de aprendizaje 5e-4 y lote efectivo de 8.

Los datos de entrenamiento son dos fuentes: 130 emisiones leídas en persa coloquial (partición de prompts no vistos, repetidas cinco veces) y discurso radiofónico verificado por consenso del corpus Hamtech (`shenasa/persian-radio-verified-asr`). Las siete variantes cubren distintas combinaciones: solo datos propios, datos propios más 1, 5 o 10 horas de radio, solo 5 horas de radio, y dos ablaciones (aumento de datos con perturbación de velocidad y SpecAugment, y concatenación de clips de radio en segmentos de hasta 28 s). Las etiquetas de radio están verificadas automáticamente (6,9 % de WER frente a corrección humana en 300 clips), no transcritas manualmente.

## Capacidades

- Transcripción automática de voz a texto en persa coloquial y radiofónico.
- Reconocimiento de habla leída, radiofónica y conversacional espontánea (grabaciones telefónicas).
- Normalización ortográfica configurable: el artículo evalúa dos variantes de normalización (básica y estándar) que producen WER ligeramente distintos.
- Adaptación eficiente mediante LoRA: los adaptadores se pueden cargar y descargar sobre el modelo base sin reentrenar.
- Siete adaptadores especializados según el volumen y tipo de datos de dominio disponibles.
- No soporta tool calling, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de archivos radiofónicos en persa: el adaptador `ours_plus_10h` alcanza 21,3 % de WER en el conjunto de prueba de radio, por lo que es adecuado para indexar y buscar contenido de emisoras persas.
- Subtitulado de entrevistas y programas de registro coloquial: el adaptador `ours_plus_5h` obtiene 33,6 % de WER en habla espontánea (grabaciones telefónicas), útil para transcripción asistida con revisión humana.
- Investigación en ASR de bajos recursos: los siete adaptadores permiten reproducir los experimentos del artículo sobre el efecto de añadir datos de dominio.
- Evaluación comparativa de estrategias de adaptación: las ablaciones (`ours_plus_5h_augmented`, `ours_plus_5h_concatenated`) sirven como línea base para estudiar aumento de datos y segmentación.
- Ajuste fino sobre dominio específico: el adaptador `ours` (solo 130 emisiones leídas) demuestra que un conjunto mínimo de datos propios mejora el WER en lectura (18,3 %), útil cuando no se dispone de corpus de dominio.
- Prototipado de pipelines ASR en persa: al ser adaptadores LoRA de 27,9 M de parámetros, se pueden cargar junto al modelo base en entornos con recursos limitados para pruebas de concepto.

## Benchmarks y rendimiento

WER en % (normalización básica / estándar). Conjuntos: lectura (30 emisiones de hablantes y prompts no vistos), radio (300 clips), espontáneo (40 grabaciones telefónicas, 46 min) y Common Voice (200 emisiones, solo WER básico).

| Adaptador | Datos de entrenamiento | Lectura | Radio | Espontáneo | Common Voice |
|---|---|---|---|---|---|
| `ours/` | solo 130 emisiones leídas | 18,3 / 18,1 | 59,0 / 55,4 | – | 112,5 |
| `ours_plus_1h/` | propios + 1 h radio | 16,1 / 16,0 | 27,4 / 26,5 | – | 45,2 |
| `ours_plus_5h/` | propios + 5 h radio | 13,4 / 13,1 | 22,9 / 21,5 | 33,6 / 33,4 | 40,5 |
| `ours_plus_10h/` | propios + 10 h radio | 12,9 / 12,8 | 21,3 / 20,2 | 31,4 / 31,4 | 40,6 |
| `radio_5h_only/` | solo 5 h radio | 25,6 / 22,4 | 23,6 / 22,5 | – | 39,8 |
| `ours_plus_5h_augmented/` | propios + 5 h radio con perturbación de velocidad y SpecAugment | – | – | – | – |
| `ours_plus_5h_concatenated/` | propios + 5 h radio concatenada en segmentos de hasta 28 s | – | – | – | – |

Las dos ablaciones no reportan cifras en la model card; el autor indica que la aumentación no produce cambios significativos frente a `ours_plus_5h` y que la concatenación eleva el WER en Common Voice. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,8 GB en el repositorio; requiere además cargar el modelo base Whisper large-v3-turbo (836,7 M de parámetros, aproximadamente 3,3 GB en fp16).
- VRAM estimada para inferencia en fp16: en torno a 4-6 GB incluyendo activaciones y buffers de audio; en cuantización de 8 bits se reduce a unos 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Cabe en GPU de consumo.
- Despliegue: Transformers con PEFT (`PeftModel.from_pretrained`), vLLM no soporta Whisper de forma nativa, llama.cpp no soporta Whisper; se puede usar el pipeline de Transformers o Faster-Whisper si se exportan los pesos fusionados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | WER persa coloquial |
|---|---|---|---|---|---|
| `shenasa/whisper-large-v3-turbo-persian-colloquial-lora` | 836,7 M base + 27,9 M LoRA | ventanas de 30 s | Persa | MIT | 12,9-33,6 % según conjunto |
| `openai/whisper-large-v3-turbo` | 809 M | ventanas de 30 s | Multilingüe (99 idiomas) | MIT | no disponible en la información |
| `openai/whisper-large-v3` | 1,55 B | ventanas de 30 s | Multilingüe (99 idiomas) | MIT | no disponible en la información |

No se dispone de resultados de benchmarks de los modelos base de Whisper sobre los mismos conjuntos de prueba en la información proporcionada, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- Entrenado con aproximadamente 16 h de radio más 130 emisiones leídas; en conversación espontánea queda por detrás de modelos entrenados con corpus persas mucho mayores.
- El conjunto de prueba de lectura es pequeño (30 emisiones); los intervalos de confianza están en el artículo, no en la model card.
- Las etiquetas de radio están verificadas automáticamente (6,9 % de WER frente a corrección humana en 300 clips), no son transcripciones humanas.
- El adaptador `ours` (solo datos leídos) produce bucles de repetición en algunos clips cortos y un WER de 112,5 % en Common Voice; no se recomienda su uso aislado.
- Publicación de investigación: el autor no garantiza su uso en producción.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de silencio o ruido.
- Licencia MIT permite uso comercial, pero el modelo base de OpenAI también es MIT; verificar las condiciones de uso del corpus Hamtech si se redistribuyen datos derivados.
- Solo soporta persa; no se ha evaluado su comportamiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenasa/whisper-large-v3-turbo-persian-colloquial-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de radio verificado: https://huggingface.co/datasets/shenasa/persian-radio-verified-asr
- Artículo de referencia: *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparación); no se proporciona enlace en la información disponible.
