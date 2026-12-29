# Scicom-intl/Drama3-Expressive-Tags-Whisper-Large-V3

## Resumen

Drama3-Expressive-Tags-Whisper-Large-V3 es un modelo de reconocimiento automático del habla basado en Whisper large-v3, desarrollado por Scicom-intl, que transcribe audio e inserta etiquetas de expresividad paralingüística sobre el texto resultante. A partir de un clip de voz, el modelo elige una de 59 etiquetas de estilo interpretativo (incluida `neutral`) y detecta seis sonidos no verbales (`[laughs]`, `[cries]`, `[sighs]`, `[breathes]`, `[gasps]`, `[groans]`), generando salidas como `{very embarrassed, giggling nervously} [laughs] It's no skin off my nose...`. Está afinado sobre el modelo base Scicom-intl/Gemini-Expressive-Tags-Whisper-Large-V3 (finetune) y cubre malayo (ms) e inglés de Malasia (en).

El caso de uso principal del autor es verificar si la síntesis de voz expresiva (text-to-speech) actúa según lo solicitado, y los datos de la model card comparan su rendimiento frente al modelo Gemini-Expressive-Tags en clips generados y grabados. El modelo rinde notablemente mejor que su base en voz generada (F1 medio de 78 en sonidos y 75 en emociones y susurro) y detecta el 100 % de los 87 clips susurrados frente al 2 % de la base.

La ficha se publica con fecha de creación y actualización del 28 de diciembre de 2026, sin descargas ni likes registrados hasta la fecha de consulta, y con pesos en safetensors de 1,54 mil millones de parámetros totales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder con decoder autoregresivo), afinado para ASR con etiquetado paralingüístico |
| Parámetros totales | 1.543.490.560 (metadatos del Hub) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de entrada de Whisper large-v3: 30 s de audio) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no hay GGUF en el repositorio) |
| Idiomas soportados | ms (malayo), en (inglés de Malasia); entrenamiento de etiquetas en malayo e inglés |
| Licencia | fish-audio-community-license (campo `license: other` con `license_name` y enlace a `LICENSE` en el repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Whisper large-v3 y se presenta como una continuación mediante finetune de Scicom-intl/Gemini-Expressive-Tags-Whisper-Large-V3. Mantiene el decodificador autoregresivo de Whisper para transcribir palabras y, además, emite una de 59 etiquetas de interpretación escrita (incluida `neutral`) y seis etiquetas de sonidos no verbales. El autor indica que el modelo "escribe cómo está interpretado el clip, las palabras y los sonidos entre ellas".

El entrenamiento de etiquetas se realizó en malayo e inglés (el modelo base aprendió etiquetas en más idiomas). La evaluación autorreportada se apoya en tres conjuntos: 837 clips generados (voz sintetizada en malayo e inglés), 359 clips del split de test de NonverbalTTS (personas grabadas con sonidos anotados a mano) y 900 clips de 46 actores de CREMA-D (150 por emoción según las anotaciones de los evaluadores y 150 neutrales). La decodificación empleada fue greedy con el idioma indicado, y los errores de palabra se calcularon excluyendo etiquetas, muletillas y apóstrofos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF/DPO. La principal innovación práctica es la evaluación específica de etiquetado de interpretación mediante un audio language model que transcribía sonidos y elegía la mejor de cinco prompts, con resultados de exactitud del prompt correcto del 85 % (intervalo 82-87) sobre 690 clips no vistos, del 99 % (98-99) en el top tres y del 87 % (82-92) en tres voces nunca vistas.

## Capacidades

- Reconocimiento automático del habla (ASR) con transcripción de palabras.
- Etiquetado de interpretación expresiva: selección de una de 59 etiquetas de estilo (por ejemplo `{very sad, on the verge of tears}`, `{threatening}`, `{disgusted}`, `{very excited, fast and high voice}`, `{whispering angrily}`), con `neutral` como una de las opciones.
- Detección de seis sonidos no verbales: `[laughs]`, `[cries]`, `[sighs]`, `[breathes]`, `[gasps]`, `[groans]`.
- Clasificación de emociones sobre habla generada: happy, angry, sad, fearful, surprised, disgusted, whisper.
- Detección de susurro: 100 % de recall y precisión en los 87 clips susurrados del conjunto generado.
- Soporte bilingüe malayo (ms) e inglés de Malasia (en).
- Identificación de tomas planas: escribe `neutral` en 59 de 70 clips generados que debían sonar planos y solo en 31 de 757 clips actuados.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada extremadamente largo ni razonamiento multi-paso.

## Casos de uso

- Control de calidad de TTS expresivo: el modelo permite verificar automáticamente si un audio sintetizado cumple la etiqueta solicitada (por ejemplo `{very excited, fast and high voice}`), valorando F1 de sonidos y emociones sobre cientos de clips generados. Es el caso principal declarado por el autor.
- Validación de datasets de voz con atributos emocionales: puede etiquetar clips de habla generada en malayo e inglés para evaluar cobertura de emociones y sonidos antes de publicar un conjunto de datos.
- Detección de susurro en audio generado: con recall y precisión del 100 % sobre los 87 clips susurrados de la evaluación, es adecuado para filtrar o verificar susurros en pipelines de TTS.
- Auditoría de naturalidad en tomas planas: permite confirmar que clips etiquetados como `neutral` se transcriben sin etiquetas expresivas, lo que resulta útil para modelos de voz neutra.
- Transcripción con anotación paralingüística en habla grabada de actores: pese a las limitaciones (F1 media de emociones del 31 % en CREMA-D), sirve como capa indicativa para priorizar etiquetado humano de clips dramáticos.
- Integración en pipelines de conversión de audio a texto para contenidos en malayo e inglés de Malasia, añadiendo una capa de marcas de estilo a la transcripción.
- Investigación sobre paralingüística en TTS: el conjunto de 59 prompts y la evaluación con F1 por etiqueta ofrecen una base reproducible para comparar sistemas de voz expresiva.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones propias publicadas en la model card, comparando con el modelo base Gemini-Expressive-Tags-Whisper-Large-V3 (no hay resultados de benchmarks públicos como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR).

Resumen comparativo:

| Métrica | Drama3-Expressive-Tags | Gemini-Expressive-Tags |
|---|---:|---:|
| Salida | una de 59 prompts y sonidos | 6 emociones, 5 formas de habla y sonidos |
| Idiomas de etiquetas | malayo, inglés | malayo, inglés y otros |
| Voz generada, sonidos: F1 medio | 78 | 54 |
| Voz generada, emociones y susurro: F1 medio | 75 | 22 |
| Personas grabadas, sonidos: F1 medio | 21 | 69 |
| Actores grabados, emociones: F1 medio | 31 | 24 |
| Errores de palabra: generada / personas / actores | 0,3 % / 9,6 % / 1,1 % | 0,3 % / 8,3 % / 2,2 % |

Recall / precisión por etiqueta en voz generada (clips entre paréntesis):

| Etiqueta | Clips | Drama3 (recall / precisión) | Gemini (recall / precisión) |
|---|---:|---:|---:|
| breathes | 127 | 87 / 91 | 94 / 44 |
| laughs | 124 | 98 / 100 | 100 / 80 |
| sighs | 72 | 81 / 91 | 43 / 67 |
| cries | 47 | 74 / 100 | 36 / 89 |
| gasps | 21 | 19 / 57 | 5 / 14 |
| groans | 9 | 78 / 88 | 44 / 100 |
| happy | 82 | 85 / 74 | 39 / 20 |
| angry | 114 | 79 / 88 | 79 / 47 |
| sad | 97 | 81 / 82 | 29 / 47 |
| fearful | 42 | 86 / 68 | 19 / 40 |
| surprised | 27 | 56 / 71 | 4 / 8 |
| disgusted | 4 | 50 / 40 | nunca escrita |
| whisper | 87 | 100 / 100 | 2 / 100 |

Recordado de personas y actores (solo Drama3, con Gemini para comparar):

| Conjunto y etiqueta | Clips | Drama3 (recall / precisión) | Gemini (recall / precisión) |
|---|---:|---:|---:|
| personas, laughs | 56 | 41 / 74 | 77 / 72 |
| personas, breathes | 306 | 5 / 78 | 45 / 93 |
| personas, coughs | 29 | nunca escrita | 59 / 89 |
| actores, angry | 150 | 37 / 85 | 64 / 81 |
| actores, disgusted | 150 | 6 / 82 | nunca escrita |
| actores, fearful | 150 | 7 / 38 | 4 / 100 |
| actores, happy | 150 | 31 / 82 | 27 / 85 |
| actores, sad | 150 | 35 / 39 | 0 / 0 |

Resultados de prompt exacto (690 clips retenidos, voces y frases nunca entrenadas): prompt correcto 85 % (82-87), dentro del top tres 99 % (98-99), con tres voces nuevas 87 % (82-92), errores de palabra 0,3 % (0,1-0,6). El 61 % de los clips de actores no recibe emoción alguna, frente al 77 % del modelo base. El autor advierte que la comparación de emociones en voz generada favorece a Drama3 porque una versión anterior del modelo base proponía solo una de cinco opciones, aunque las filas de sonidos no tienen ese sesgo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3 GB para 1,54 mil millones de parámetros, más memoria de activaciones y del encoder de audio; no disponible dato oficial de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar el modelo en bf16; no hay valores oficiales de referencia por modelo concreto (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de gama media con 6 GB o más; no hay pruebas publicadas de latencia.
- Opciones de despliegue: compatible con `transformers` (pipeline `automatic-speech-recognition`) y con endpoints del Hub (`endpoints_compatible`). No se publica GGUF, por lo que llama.cpp/Ollama requerirían conversión propia no facilitada por el autor. vLLM/TGI no están documentados para esta variante con etiquetado personalizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Rendimiento ASR+paralingüístico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Drama3-Expressive-Tags-Whisper-Large-V3 | 1,54 mil millones | no disponible (Whisper large-v3, ventana estándar de 30 s) | ms, en | Mejor F1 en voz generada (78 sonidos / 75 emociones+whisper) | fish-audio-community-license | Hugging Face |
| Gemini-Expressive-Tags-Whisper-Large-V3 | no disponible en la información (base de este finetune) | no disponible | ms, en y otros | Mejor en sonidos de habla grabada (69) y peor en voz generada | no disponible | Hugging Face |
| Whisper large-v3 estándar | 1,55 mil millones (aprox.) | 30 s de audio | multilingüe | Sin etiquetas de expresividad; comparativa de F1 no disponible | no disponible en la información | Hugging Face / OpenAI |
| Otros ASR con etiquetado paralingüístico | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación significativa se limita al modelo base Gemini-Expressive-Tags; otras alternativas con etiquetado expresivo no están documentadas en la información proporcionada. Un punto clave es que Drama3 supera a su base en habla sintética pero queda por debajo en sonidos de personas grabadas (21 frente a 69 de F1 medio).

## Limitaciones y advertencias

- Punto débil en habla grabada de personas: encuentra el 41 % de las risas frente al 77 % del modelo base y el 5 % de las respiraciones frente al 45 %, y carece de etiqueta para la tos.
- Bajo rendimiento en clips de actores (CREMA-D): 61 % de los clips sin emoción asignada; recall del 6 % en asco, 7 % en miedo, 31 % en felicidad y 35 % en tristeza. En un ejemplo documentado etiqueta como `{extremely excited, shouting with joy}` un clip que los evaluadores oyeron como miedo.
- Las comparativas de emociones en voz generada están sesgadas a favor de este modelo según el propio autor, porque el modelo base no elegía entre las cinco opciones en la versión previa (las filas de sonidos no están afectadas).
- Confusión entre tomas planas y actuadas: 31 de 757 clips actuados se etiquetan como `neutral`, y 59 de 70 clips planos se detectan correctamente, lo que implica un 16 % de falsos neutros.
- Riesgo de alucinación en la transcripción de palabras: los errores de palabra son del 9,6 % en habla de personas, aunque el 0,3 % en voz generada. Etiquetas emocionales inventadas pueden aparecer sobre clips neutros.
- La evaluación se realizó con decodificación greedy y con el idioma indicado; el comportamiento con decodificación beam o sin idioma especificado no está documentado.
- Solo cubre malayo e inglés de Malasia; el entrenamiento de etiquetas se limitó a malayo e inglés, así que no se garantiza etiquetado correcto en otras lenguas que el encoder Whisper sí entiende.
- Licencia fish-audio-community-license: aunque no se especifican en la información las restricciones concretas, el campo es `license: other` con nombre comunitario, por lo que hay que revisar el archivo `LICENSE` antes de uso comercial.
- El modelo está diseñado y evaluado principalmente para voz sintetizada; su uso como etiquetador de habla real no alcanza los umbrales de producción (F1 medio de 31 en emociones de actores).

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/Drama3-Expressive-Tags-Whisper-Large-V3
- Modelo base Gemini-Expressive-Tags-Whisper-Large-V3: https://huggingface.co/Scicom-intl/Gemini-Expressive-Tags-Whisper-Large-V3
- Dataset NonverbalTTS: https://huggingface.co/datasets/deepvk/NonverbalTTS
- Dataset CREMA-D: https://huggingface.co/datasets/AbstractTTS/CREMA-D
- Archivo de licencia: `LICENSE` dentro del repositorio de modelos
- Datos completos de evaluación: `scores/comparison.json` dentro del repositorio de modelos
- Gráficas incluidas en la model card: `figures/compare.png` y `figures/prompts.png`
- No se han encontrado en la información disponible papers, blogs ni demos adicionales.
