# pythainlp/MaFaiTTS

## Resumen

MaFaiTTS (มะไฟ TTS) es un modelo de texto a voz (TTS) en tailandés e inglés desarrollado por PyThaiNLP, el proyecto comunitario de procesamiento de lenguaje natural en tailandés. Está construido como un ajuste fino de openbmb/VoxCPM2, un modelo de síntesis de voz basado en difusión, y se distribuye con 2.290.004.544 parámetros en formato safetensors.

El modelo resuelve dos problemas concretos: la síntesis de voz nativa en tailandés a 48 kHz, frecuencia de muestreo que hasta hace poco era poco común en modelos TTS abiertos, y el control de la voz mediante descripciones en lenguaje natural (voice design) sin necesidad de traductor ni de grabaciones de referencia. Además, permite clonación de voz zero-shot y entre idiomas a partir de un audio de referencia.

Es relevante ahora porque combina licencia Apache-2.0, uso comercial libre y un conjunto de capacidades (diseño de voz, clonación, 48 kHz) que en modelos de voz abiertos para idiomas de bajos recursos como el tailandés era difícil de encontrar. El modelo se entrenó exclusivamente con 29,91 horas de voz tailandesa de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (modelo TTS basado en VoxCPM2) |
| Parametros totales | 2.290.004.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | 29 idiomas en metadatos (zh, en, ar, my, da, nl, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi); el autor declara entrenamiento centrado en tailandés e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 48 kHz (salida) |
| Tamano del repositorio | 5.0 GB |
| Biblioteca de inferencia | voxcpm |

## Arquitectura y entrenamiento

MaFaiTTS hereda la arquitectura de difusión de openbmb/VoxCPM2 y la ha afinado como modelo standalone de TTS. Con 2.290.004.544 parámetros y pesos safetensors de 5 GB, el modelo opera a 48 kHz, lo que supone una salida de audio de banda ancha muy superior a los 16-24 kHz habituales en modelos TTS abiertos de menor tamaño.

El entrenamiento se realizó sobre el dataset pythainlp/MaFaiTTS-v1-dataset, que el autor describe como 29,91 horas de voz tailandesa exclusivamente de estudio. No se indican datos adicionales como número total de tokens de audio, proporción de mezcla con inglés, ni si se utilizaron técnicas de RLHF o DPO; no disponibles. La model card menciona que el modelo se construyó sobre VoxCPM2 mediante fine-tuning, pero no detalla hiperparámetros, número de pasos ni estrategia de congelado de capas. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La capacidad de voice design y clonación está integrada en el pipeline de difusión, pero el README no describe el mecanismo interno.

## Capacidades

- Síntesis de voz nativa en tailandés e inglés sin traductor intermedio.
- Voice design en lenguaje natural: control de género, edad, tono, estilo anime, emociones (angry, sad, happy), estilo de locutor de noticias, documental y susurro, escribiendo una descripción entre paréntesis antes del texto.
- Clonación de voz zero-shot en tailandés, inglés y japonés mediante `reference_wav_path`.
- Clonación de voz entre idiomas (cross-lingual) usando `prompt_wav_path` + `prompt_text`.
- Salida de audio a 48 kHz.
- Generación controlada con `cfg_value` (valor recomendado 2.0) e `inference_timesteps` (valor recomendado 10).
- Soporte de guía de clasificador (CFG) para ajustar la adherencia al prompt.
- Parámetro `load_denoiser=False` en la carga, lo que sugiere la existencia de un módulo de reducción de ruido opcional.
- No disponible: soporte de tool calling o function calling; capacidades de razonamiento o agentes; visión o audio como entrada más allá de la referencia de voz.

## Casos de uso

- Audiolibros en tailandés: el modelo permite narrar texto extenso y asignar voces diferenciadas por personaje mediante descripciones de voice design (por ejemplo, «voz masculina grave de documental»), con salida a 48 kHz adecuada para publicación comercial.
- Locución de noticias y boletines: con una descripción del estilo «locutor de noticias serio» y la emoción ajustable, se generan boletines en idioma tailandés e inglés sin grabación humana.
- Doblaje y clonación de voz para contenido en vídeo: la clonación zero-shot con `reference_wav_path` permite sustituir la voz de un locutor por una referencia autorizada y traducir el contenido a inglés o japonés manteniendo el timbre.
- Atención al cliente en tailandés: el modelo permite construir una voz corporativa coherente describiendo género, edad y tono una sola vez, y generar respuestas habladas dinámicamente desde un motor de diálogo.
- Accesibilidad y lectura de contenidos: generación de voz para personas con discapacidad visual o para interfaces de lectura de noticias y artículos, usando las etiquetas de estilo de VoxCPM para ajustar la velocidad percibida (susurro, neutral).
- Producción de material didáctico multilingüe: creación de pistas de audio en inglés y tailandés con la misma voz mediante clonación cross-lingual, útil para cursos de idiomas con pares contrastados.
- Post-producción y diseño de voces sintéticas: generación rápida de voces sintéticas para prototipos de videojuegos o contenido breve, controlando la emoción con las etiquetas incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2.290.004.544 parámetros y 5 GB de pesos safetensors, la inferencia en precisión completa requiere del orden de 5-6 GB de VRAM solo para pesos, más memoria de activaciones y del módulo de difusión; no disponible una cifra medida.
- GPU recomendadas: no disponibles. Por volumen de pesos, GPU de 16-24 GB como RTX 4090 o A10 resultan el rango razonable; no confirmado por el autor.
- Cabe en GPU de consumo: presumiblemente en tarjetas de 8-12 GB si se dispone de cuantización o carga parcial, pero no hay confirmación oficial. El modelo no publica variantes cuantizadas.
- Opciones de despliegue: la única vía documentada es la biblioteca `voxcpm` con `VoxCPM.from_pretrained(...)`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda `inference_timesteps=10`, lo que indica un coste de decodificación de aproximadamente diez pasos de difusión por generación, pero sin mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Frecuencia de muestreo | Licencia | Clonacion de voz | Voice design |
|---|---|---|---|---|---|---|
| MaFaiTTS (pythainlp) | 2.290.004.544 | No disponible | 48 kHz | Apache-2.0 | Si (zero-shot y cross-lingual) | Si (lenguaje natural) |
| VoxCPM2 (openbmb) | No disponible | No disponible | No disponible | No disponible | Si (modelo base) | Si (modelo base) |
| Modelos TTS tailandeses abiertos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros TTS abiertos en tailandés en la documentación consultada. El modelo base openbmb/VoxCPM2 comparte arquitectura y capacidades, pero las especificaciones concretas de ese modelo no figuran en la información disponible.

## Limitaciones y advertencias

- Sesgos no documentados: la model card no describe sesgos de género, edad o dialecto, pero el entrenamiento con 29,91 horas de voz únicamente de estudio y probablemente un número limitado de hablantes puede no cubrir la variación dialectal del tailandés.
- Riesgo de alucinación: en TTS, el riesgo se manifiesta como errores de pronunciación o prosodia en texto fuera de dominio; no se documentan evaluaciones de inteligibilidad (WER/MOS) que lo cuantifiquen.
- Idiomas: aunque los metadatos listan 29 idiomas, la model card solo reclama capacidades en inglés y tailandés, y clonación cross-lingual con japonés. El entrenamiento se realizó con datos tailandeses exclusivamente, por lo que el rendimiento en los demás idiomas del listado no está garantizado.
- Licencia: Apache-2.0 permite uso comercial libre; el autor recomienda pruebas exhaustivas y evaluación de seguridad para despliegues en producción.
- Producción: no se publ
