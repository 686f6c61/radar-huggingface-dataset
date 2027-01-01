# Scicom-intl/Expressive-Prompts-Whisper-Large-V3

## Resumen

Expressive-Prompts-Whisper-Large-V3 es un modelo de reconocimiento automático del habla (ASR) basado en Whisper large-v3, desarrollado por Scicom-intl y afinado para transcribir no solo las palabras sino también la interpretación expresiva y los sonidos paralingüísticos que aparecen en ellas. El modelo escribe cada clip en un formato enriquecido con 59 etiquetas de prompt expresivo entre llaves (por ejemplo, `{breathy}`, `{very sad, on the verge of tears}`, `{threatening}`) y sonidos entre corchetes en su posición exacta dentro de la frase (`[laughs]`, `[sighs]`, `[coughs]`, `[clears throat]`, `[cries]`, `[breathes]`, `[gasps]`, `[groans]`).

Se trata de un fine-tune de Scicom-intl/Expressive-Tags-Whisper-Large-V3, con 1.543.490.560 parámetros y un repositorio de 6,2 GB en formato safetensors. Su propósito declarado es verificar si los sistemas text-to-speech que consumen este tipo de prompts actúan según lo solicitado, tanto en malayo como en inglés de Malasia. La versión actual, publicada el 29 de diciembre de 2026, incorpora la detección de toses y carraspeos, ausentes en la primera versión.

Su relevancia radica en que cubre una capa del habla que los ASR convencionales descartan: la prosodia, la emoción y los eventos no verbales. Las métricas publicadas por el autor muestran mejoras sustanciales frente a su modelo predecesor en habla generada (F1 medio de 76 en sonidos frente a 54) y en voces grabadas del corpus Expresso (75 frente a 38).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), fine-tune de Whisper large-v3 |
| Parámetros totales | 1.543.490.560 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de audio de Whisper large-v3, no especificada en la información) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Malayo (ms) e inglés de Malasia (en) |
| Licencia | fish-audio-community-license (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper large-v3, un transformer encoder-decoder con 1.543.490.560 parámetros, y se afina a partir del checkpoint Scicom-intl/Expressive-Tags-Whisper-Large-V3. El entrenamiento se centra en habla malaya e inglés de Malasia y produce transcripciones en un formato estructurado: una etiqueta de prompt expresivo tomada de un conjunto de 59 opciones (incluida `neutral`) seguida de la transcripción con los sonidos no verbales insertados donde ocurren.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el modelo no se entrenó con los conjuntos grabados utilizados para evaluar (Expresso, CREMA-D y NonverbalTTS), y que la evaluación se realizó tanto sobre habla generada como sobre voces grabadas de personas reales.

## Capacidades

- Transcripción de voz a texto con marcas de interpretación expresiva: 59 prompts expresivos que cubren emociones (feliz, enfadado, triste, temeroso, sorprendido, asqueado), estilos de habla (susurro, grito, etc.) y matices actitudinales.
- Detección de sonidos paralingüísticos insertados en su posición exacta dentro de la línea: `[laughs]`, `[sighs]`, `[coughs]`, `[clears throat]`, `[cries]`, `[breathes]`, `[gasps]` y `[groans]`.
- Reconocimiento de susurros con alta fiabilidad (encuentra el 100% de los susurros generados y el 94% de los 600 susurros de Expresso).
- Reconocimiento de emociones en habla grabada (F1 medio de 75 en Expresso, 30 en CREMA-D) y generada (F1 medio de 75 en emociones).
- Detección de toses y carraspeos, capacidad nueva en esta versión.
- Soporte bilingüe malayo e inglés de Malasia.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de visión o audio adicionales más allá del ASR con etiquetado expresivo.

## Casos de uso

- Evaluación de sistemas text-to-speech expresivos: el modelo sirve para comprobar si un TTS que acepta prompts expresivos actúa según lo pedido, transcribiendo el audio generado y verificando que la etiqueta de emoción o el sonido solicitado aparecen donde corresponden.
- Análisis de calidad en producción de doblaje y locución: transcripción automática de clips malayos e ingleses con marcas de emoción y sonidos que permiten auditar la actuación verbal y no verbal sin revisión manual completa.
- Anotación de corpus de habla para entrenamiento: generar transcripciones con etiquetas expresivas a partir de grabaciones de actores o locutores, útiles para construir datasets de habla emocional en malayo e inglés de Malasia.
- Investigación en habla paralingüística: extracción de eventos no verbales (risas, suspiros, toses) para estudios de prosodia o para alimentar modelos downstream de detección de emoción.
- Moderación y accesibilidad de audio: identificar susurros, llanto o gritos en grabaciones de atención al cliente o llamadas para enrutar o priorizar revisión humana.
- Benchmarking interno de modelos ASR: usar las métricas de error de palabra y F1 por etiqueta como referencia al comparar otros ASR con Whisper large-v3 en escenarios bilingües malayo-inglés.
- Prototipado de asistentes de voz con respuestas expresivas: analizar la entrada del usuario y capturar no solo sus palabras sino su tono, para condicionar la respuesta del sistema.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo con su predecesor Expressive-Tags-Whisper-Large-V3:

| Conjunto | Métrica | Este modelo | Expressive-Tags |
|---|---|---:|---:|
| Habla generada, sonidos | F1 medio | 76 | 54 |
| Habla generada, emociones y susurro | F1 medio | 75 | 22 |
| Expresso (grabado) | F1 medio | 75 | 38 |
| CREMA-D (grabado) | F1 medio | 30 | 25 |
| NonverbalTTS (grabado) | F1 medio | 63 | 66 |
| Errores de palabra (generado) | WER | 0,2% | 0,3% |
| Errores de palabra (Expresso) | WER | 6,4% | 5,7% |
| Errores de palabra (CREMA-D) | WER | 2,1% | 2,2% |
| Errores de palabra (NonverbalTTS) | WER | 8,5% | 8,3% |

En detección de sonidos en habla generada (837 clips), el modelo logra un 98% de detección de `[laughs]`, 92% de `[sighs]`, 99% de `[clears throat]` y 97% de `[coughs]`. En 344 clips sin sonido, escribe uno en 2. En Expresso encuentra el 94% de los 600 susurros; en CREMA-D encuentra el 35% de los clips tristes (3% en el predecesor) y el 47% de los prompts tristes son correctos. No se facilitan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño de los pesos (1.543.490.560 parámetros, repositorio de 6,2 GB en safetensors), se infiere un requisito del orden de 7-8 GB en fp16; no hay datos oficiales sobre cuantizaciones específicas.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información; el tamaño del repositorio (6,2 GB) sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no hay confirmación del autor.
- Opciones de despliegue: la model card declara compatibilidad con el pipeline de `transformers` (librería transformers, tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| Expressive-Prompts-Whisper-Large-V3 (este) | 1.543.490.560 | ms, en | No disponible | fish-audio-community-license | Referencia de la comparativa |
| Expressive-Tags-Whisper-Large-V3 | No disponible | ms, en y otros | No disponible | No disponible | F1 medio 54 en sonidos generados, 22 en emociones/susurro generados; 38 en Expresso; 25 en CREMA-D; 66 en NonverbalTTS |
| Whisper large-v3 (modelo base) | No disponible en la información | Multilingüe | No disponible | No disponible en la información | No se ofrecen datos comparativos directos |

Además de los modelos anteriores, el autor menciona Tiny-TTS (voces malayas de Scicom-intl) como sistema evaluado con este modelo, y los corpus Expresso, CREMA-D y NonverbalTTS como referencias de habla grabada. No se aportan más modelos de la misma categoría.

## Limitaciones y advertencias

- En CREMA-D (actores que leen palabras neutras), el modelo encuentra el 29% de los clips enfadados frente al 61% del predecesor, y las emociones de miedo y asco se detectan en el 5% o menos en ambos modelos.
- Una lectura neutra suele sonar feliz para el modelo: de 600 clips neutros de Expresso, etiqueta el 38% como felices. Sesgo de interpretación hacia la felicidad en habla plana.
- En NonverbalTTS, en 40 de 359 clips omite el prompt o deja sin cerrar el corchete; conviene validar la salida del modelo.
- Para emociones en otras voces sintéticas (por ejemplo, las voces malayas de Tiny-TTS), el predecesor obtiene mejor resultado (69% frente al 31%); este modelo escribe `shouting` para la mayoría de clips enfadados.
- La detección de asco en habla generada se apoya en solo 4 clips, por lo que esa métrica es poco significativa.
- Licencia fish-audio-community-license: revisar los términos antes de uso comercial; no es una licencia permisiva estándar.
- No hay datos sobre cuantizaciones, latencia o requisitos de hardware oficiales; validar el despliegue en el entorno de destino.
- El modelo no se entrenó con los conjuntos grabados de evaluación, lo que puede afectar a la generalización a otras voces y acentos más allá de malayo e inglés de Malasia.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Scicom-intl/Expressive-Prompts-Whisper-Large-V3)
- [Modelo base: Expressive-Tags-Whisper-Large-V3](https://huggingface.co/Scicom-intl/Expressive-Tags-Whisper-Large-V3)
- [Tiny-TTS (voces malayas)](https://huggingface.co/Scicom-intl/Tiny-TTS)
- [Dataset Expresso](https://huggingface.co/datasets/ylacombe/expresso)
- [Dataset CREMA-D](https://huggingface.co/datasets/AbstractTTS/CREMA-D)
- [Dataset NonverbalTTS](https://huggingface.co/datasets/deepvk/NonverbalTTS)
- [Licencia (fish-audio-community-license)](https://huggingface.co/Scicom-intl/Expressive-Prompts-Whisper-Large-V3/blob/main/LICENSE)
