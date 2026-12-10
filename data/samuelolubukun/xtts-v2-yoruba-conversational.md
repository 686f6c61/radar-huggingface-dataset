# samuelolubukun/xtts-v2-yoruba-conversational

## Resumen

XTTS-v2 Yoruba Conversational es un modelo de síntesis de voz (text-to-speech) derivado de Coqui XTTS-v2, ajustado específicamente para yoruba conversacional (`yo`). Lo desarrolla el usuario samuelolubukun como segunda etapa de una estrategia de entrenamiento en dos fases: una primera etapa de fundamento entrenada sobre audio de OpenBible para dominar la ortografía yoruba, sus diacríticos (`ẹ, ọ, ṣ`) y los tonos (alto, medio, bajo), y esta segunda etapa que adapta ese modelo base al registro coloquial usando el split yoruba del dataset Nigerian Common Voice.

El modelo resuelve un problema concreto: los modelos TTS multilingües genéricos y los ajustes basados solo en texto bíblico producen una cadencia rígida y arrastrada, poco adecuada para diálogo. Esta adaptación busca romper ese patrón mediante un ajuste fino conservador sobre 2.367 muestras conversacionales filtradas, manteniendo la estabilidad fonética de la etapa anterior sin olvido catastrófico.

Arquitectura XTTS-v2 (encoder autorregresivo GPT de texto/mel más vocoder VAE discreto de espectrograma), 521,8 millones de parámetros y un tokenizador BPE extendido a 9.987 tokens con etiqueta de idioma `[yo]`. Es relevante para la comunidad de lenguas africanas porque aborda explícitamente el modelado tonal y la coarticulación del yoruba, dos aspectos que los TTS multilingües suelen degradar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Coqui XTTS-v2 (encoder autorregresivo GPT de texto/mel + vocoder VAE discreto de espectrograma) |
| Parámetros totales | 521,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | Coqui Public Model License (coqui-mrcul), enlace: https://coqui.ai/cpml |
| Formato de pesos | no disponible (repo de 5,9 GB con pesos, tokenizador extendido y ficheros de configuración) |

## Arquitectura y entrenamiento

El modelo parte de XTTS-v2 de Coqui, un sistema TTS con clonación de voz que combina un encoder autorregresivo de tipo GPT para texto y mel-espectrograma con un vocoder basado en VAE discreto. El checkpoint base es samuelolubukun/xtts-v2-yoruba-openbible, un modelo de fundamento entrenado durante 8 épocas (31.360 pasos) sobre audio de OpenBible de alta fidelidad, orientado a fijar la ortografía yoruba, los diacríticos y los marcadores tonales. El tokenizador es un BPE extendido con etiqueta de idioma `[yo]` y un vocabulario de 9.987 tokens.

La etapa 2, que corresponde a este repositorio, se entrenó sobre el split yoruba de benjaminogbonna/nigerian_common_voice_dataset. Tras filtrar por duración, calidad y diacríticos válidos, quedaron 2.367 muestras conversacionales limpias. El ajuste se hizo durante 5 épocas completas (7.895 pasos de optimización) con tasa de aprendizaje conservadora de 1,5e-6, acumulación de gradiente 4 y tamaño de lote 2, sobre una NVIDIA A10G de 24 GB. La pérdida de entrenamiento bajó de 0,9682 a 0,8298, la pérdida CE de texto de 0,0461 a 0,0385 y la pérdida de mel-espectrograma de 3,8420 a 3,2082. El autor reporta que no hubo olvido catastrófico y que la pérdida de texto mejoró durante la adaptación.

## Capacidades

- Síntesis de voz en yoruba con soporte de diacríticos (`ẹ, ọ, ṣ`) y marcadores tonales de tres niveles (alto, medio, bajo).
- Clonación de voz a partir de audio de referencia, heredada de la arquitectura XTTS-v2.
- Modelado de entonación conversacional: el autor reporta un aumento del 22,3% en la desviación estándar de los barridos tonales (de 31,3 Hz a 38,3 Hz), lo que se traduce en glissandos de tono y entonación interrogativa más expresivos.
- Coarticulación silábica mejorada: puntuación reportada del 91,0% frente al 52,0% de la etapa 1, con palabras que se enlazan de forma fluida en expresiones coloquiales.
- Ritmo natural en cláusulas complejas: 6,12 segundos frente a 17,64 segundos de la etapa 1 (reducción del 65%), y duración media de enunciado de 5,09 segundos frente a 8,81 segundos (reducción del 42%).
- Etiqueta de idioma `[yo]` en el tokenizador para forzar la síntesis en yoruba.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Atención al cliente en yoruba: el modelo sintetiza respuestas conversacionales con entonación interrogativa natural, adecuada para sistemas de respuesta de voz interactiva (IVR) dirigidos a hablantes nativos.
- Audiolibros y contenido narrado en yoruba: la cadencia conversacional y la coarticulación mejorada permiten narrar diálogos y prosa coloquial sin el ritmo arrastrado de un modelo entrenado solo con escrituras.
- Asistentes de voz y altavoces inteligentes: la clonación de voz permite generar una voz de marca consistente y el ritmo natural reduce la fatiga de escucha en interacciones multi-turno.
- Accesibilidad: lectura en voz alta de textos en yoruba para personas con discapacidad visual, con pronunciación tonal correcta en palabras donde el tono cambia el significado.
- Localización de contenidos audiovisuales: doblaje de vídeos educativos o divulgativos al yoruba clonando la voz del narrador original a partir de una muestra de referencia.
- Preservación y enseñanza del idioma: generación de material de práctica auditiva con diacríticos y tonos correctos para cursos de yoruba, incluyendo frases de diálogo cotidiano.
- Prototipado de interfaces conversacionales: integración en pipelines de TTS para probar flujos de voz en yoruba antes de invertir en grabaciones profesionales.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MOS, WER, MCD) en la información disponible. La model card incluye métricas acústicas y lingüísticas comparativas entre la etapa 1 y la etapa 2 sobre hablantes de test no vistos de Common Voice:

| Métrica | Etapa 1 (OpenBible) | Etapa 2 (conversacional) | Cambio |
|---|---|---|---|
| Ritmo en cláusulas complejas | 17,64 s | 6,12 s | -65% |
| Duración media de enunciado | 8,81 s | 5,09 s | -42% |
| Desviación estándar de barridos tonales | 31,3 Hz | 38,3 Hz | +22,3% |
| Puntuación de coarticulación silábica | 52,0% | 91,0% | +39 puntos |

Además, la evolución de la pérdida durante el ajuste fue la siguiente:

| Etapa / paso | Paso global | Pérdida de entrenamiento | Pérdida CE de texto | Pérdida de mel |
|---|---|---|---|---|
| Inicio de adaptación | 0 | 0,9682 | 0,0461 | 3,8420 |
| Mitad de época 2 | 2.650 | 0,8696 | 0,0460 | 3,4325 |
| Mitad de época 4 | 5.500 | 0,8411 | 0,0430 | 3,3215 |
| Final de adaptación | 7.895 | 0,8298 | 0,0385 | 3,2082 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- El ajuste se realizó en una NVIDIA A10G de 24 GB, lo que da una referencia del consumo durante entrenamiento con lote pequeño.
- El repo ocupa 5,9 GB, coherente con pesos en precisión completa o mixta de un modelo de 521,8 M de parámetros más el vocoder y el tokenizador extendido.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint, una GPU consumer con 8-12 GB debería ser suficiente en fp16, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: A10G (validada en entrenamiento), A100 y H100 para despliegues de mayor throughput; RTX 4090 y RTX 3090 como opciones consumer plausibles por capacidad de memoria.
- Opciones de despliegue: no se documentan en la model card; al estar basado en Coqui XTTS-v2, cabría esperar compatibilidad con el ecosistema Coqui TTS, pero no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XTTS-v2 Yoruba Conversational (este) | 521,8 M | yoruba | no disponible | Coqui Public Model License | Hugging Face |
| XTTS-v2 Yoruba OpenBible (etapa 1) | 521,8 M | yoruba | no disponible | Coqui Public Model License | Hugging Face |
| Coqui XTTS-v2 original | no disponible en la información | multilingüe (incluye yoruba) | no disponible | Coqui Public Model License | Hugging Face / Coqui |
| Otros TTS específicos de yoruba | no disponible | yoruba | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la única comparación cuantitativa disponible es la de la etapa 1 frente a la etapa 2 dentro de esta misma familia.

## Limitaciones y advertencias

- El modelo solo soporta yoruba (`yo`); no se ha validado para otros idiomas ni para code-switching con inglés u otras lenguas.
- El conjunto de adaptación es pequeño (2.367 muestras tras filtrado), lo que puede limitar la cobertura de acentos regionales, registros formales y vocabulario especializado.
- Riesgo de alucinación acústica y de pronunciación incorrecta en palabras con diacríticos poco frecuentes o en neologismos no vistos durante el entrenamiento.
- La clonación de voz plantea riesgos de suplantación y uso indebido; no se documentan salvaguardas técnicas en la model card.
- La licencia Coqui Public Model License (coqui-mrcul) impone restricciones al uso comercial; es necesario revisar los términos en https://coqui.ai/cpml antes de desplegar en producción.
- No se publican evaluaciones subjetivas (MOS) ni métricas objetivas estándar de inteligibilidad, por lo que las mejoras reportadas son internas y no comparables con la literatura.
- El modelo es una adaptación de un checkpoint intermedio (31.360 pasos de la etapa 1); la calidad final depende de la estabilidad de esa base.
- No se documentan requisitos de hardware para inferencia ni opciones de cuantización, lo que dificulta planificar despliegues en entornos con recursos limitados.
- El número de descargas (9) y de likes (0) indica que el modelo es muy reciente y no ha sido validado de forma independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelolubukun/xtts-v2-yoruba-conversational
- Modelo base (etapa 1): https://huggingface.co/samuelolubukun/xtts-v2-yoruba-openbible
- Dataset de adaptación: https://huggingface.co/datasets/benjaminogbonna/nigerian_common_voice_dataset/
- Dataset Open Bible (usado en la etapa 1): https://huggingface.co/datasets/multilingual-tts/open-bible
- Licencia Coqui Public Model License: https://coqui.ai/cpml
