# pipit-ai/cohere-transcribe-2.0-nano-coreml-8bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 450 millones de parámetros, desarrollado por Cohere y Cohere Labs. Cubre 14 idiomas, genera marcas de tiempo a nivel de palabra, detecta el idioma hablado y puede producir transcripciones literales o limpias; además funciona como alineador forzado. Es el hermano pequeño de Cohere Transcribe 2, con las mismas funciones, y supera en media a la versión anterior sobre los 14 idiomas con una cuarta parte de los parámetros.

La ficha que nos ocupa no es el modelo original, sino una conversión a Core ML de 8 bits para el Neural Engine de Apple, cuantizada por FluidVoice y redistribuida sin cambios por pipit-ai (repositorio Pipit). El artefacto ocupa 508 MB, aproximadamente la mitad del tamaño en fp16, y mantiene una precisión prácticamente idéntica al original: error de palabra medio de 4,526 frente a 4,531 sobre ocho conjuntos de prueba en inglés.

Su relevancia actual radica en que permite ejecutar ASR de calidad multilingüe íntegramente en dispositivo, sobre Macs con Apple Silicon y iPhone, a 104 veces tiempo real en el Neural Engine de un M5 Max. Esto habilita transcripción local sin enviar audio a la nube, con marcas de tiempo de palabra y sin coste por inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atención cruzada y cabezas de temporización (según los ficheros Core ML: encoder en 4 bloques, cabezas de timing, cross-attention KV, paso de decoder con caché KV) |
| Parametros totales | 450 M (modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 5, 15 y 35 s (según los ficheros Core ML); no disponible un contexto en tokens |
| Tipos de cuantizacion | 8 bits con tablas de búsqueda (lookup tables) por cada 16 filas en encoder, atención cruzada y decoder; cabezas de timing en fp32 sobre CPU |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc); el modelo base en safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo original es un transformer encoder-decoder para ASR con atención cruzada, que incorpora cabezas específicas de temporización para producir marcas de tiempo a nivel de palabra. La conversión a Core ML segmenta el encoder en cuatro piezas (bloques 0-5, 6-11, 12-17 y 18-23), separa las claves y valores de atención cruzada en un modelo propio y expone el decoder como un paso único con caché de clave/valor. Las cabezas de timing se mantienen en fp32 sobre CPU, mientras que el resto de pesos se cuantizan a 8 bits con lookup tables por cada 16 filas.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original menciona que el modelo detecta el idioma hablado, admite modo literal y limpio, y puede actuar como alineador forzado, lo que sugiere un entrenamiento multitarea, pero no se aportan cifras concretas.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Generación de marcas de tiempo a nivel de palabra.
- Detección automática del idioma hablado.
- Transcripción en modo literal (tal como se habla) o en modo limpio.
- Función de alineador forzado para audio con transcripción conocida.
- Procesamiento de grabaciones largas: la conversión 8-bit se evaluó con ficheros de 1 a 15 minutos sin pérdida de frases.
- Ejecución en dispositivo sobre el Neural Engine de Apple, sin dependencia de la nube.
- No se documenta soporte de tool calling, agentes ni otras modalidades (visión, audio-vision) en la información disponible.

## Casos de uso

- Transcripción local de reuniones en Mac: el modelo procesa audio con ventanas de 5, 15 y 35 s y devuelve marcas de tiempo por palabra, lo que permite generar actas con referencias temporales sin enviar el audio a servidores externos.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra facilitan la segmentación de subtítulos por frase y su sincronización, con una precisión de temporización del 99,7 % dentro de 40 ms respecto al original.
- Dictado por voz en aplicaciones de escritorio y móviles: al ejecutarse en el Neural Engine a 104× tiempo real, permite transcripción en vivo con baja latencia en Macs con Apple Silicon e iPhone.
- Anonimización y análisis de llamadas de atención al cliente: la transcripción en local sobre grabaciones de hasta 15 minutos (evaluadas en llamadas de resultados empresariales) evita sacar datos sensibles de la organización.
- Generación de actas y búsqueda en archivos de audio multilingües: con 14 idiomas y detección automática de lengua, se puede indexar contenido hablado en distintos idiomas y recuperarlo por palabra clave.
- Alineación forzada para corpus lingüísticos: el modo de alineador permite obtener tiempos por palabra de grabaciones con transcripción previa, útil en investigación fonética y en la preparación de datasets de voz.
- Transcripción en entornos sin conectividad: al no requerir red, encaja en escenarios de campo, sanidad o administración pública donde el audio no puede salir del dispositivo.

## Benchmarks y rendimiento

Datos de la model card de FluidVoice comparando el original (fp32 en Transformers) con la conversión 8-bit en Core ML. Menor es mejor.

| Conjunto | Original | 8-bit | Diferencia |
|---|---:|---:|---:|
| AMI | 7,72 | 7,72 | 0,00 |
| GigaSpeech | 9,08 | 9,08 | 0,00 |
| LibriSpeech clean | 0,98 | 0,89 | −0,09 |
| LibriSpeech other | 2,51 | 2,51 | 0,00 |
| Monsoon (inglés indio) | 2,23 | 2,27 | +0,04 |
| SPGISpeech | 2,53 | 2,60 | +0,07 |
| URGENT 2024 (ruidoso) | 9,41 | 9,35 | −0,06 |
| VoxPopuli | 1,79 | 1,79 | 0,00 |
| Media (inglés) | 4,531 | 4,526 | −0,005 |

Otros idiomas (250 clips, FLEURS y clips de paridad de Cohere):

| Conjunto | Original | 8-bit |
|---|---:|---:|
| FLEURS alemán | 3,383 | 3,383 |
| FLEURS inglés | 5,185 | 5,185 |
| FLEURS francés | 8,415 | 8,415 |
| FLEURS japonés (CER) | 4,140 | 4,140 |
| FLEURS chino (CER) | 9,553 | 9,553 |
| Clips de paridad de Cohere | 10,976 | 10,976 |

Grabaciones largas (11 ficheros de 1 a 15 minutos): error igual o inferior al original en los 11, sin frases perdidas. Ejemplos: llamada de resultados en inglés 13,08 frente a 13,05; chino 7,82 frente a 7,58; francés 9,30 frente a 9,01; japonés 4,60 frente a 3,71.

En cuanto a velocidad, la model card indica 104× tiempo real en el Neural Engine de un M5 Max. No se han publicado en la información disponible resultados de benchmarks del modelo original frente a otros modelos ASR (por ejemplo, MMLU, HumanEval o GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- Tamaño del artefacto: 508 MB en 8 bits, aproximadamente la mitad del fp16.
- Ejecución prevista en el Neural Engine de Apple Silicon (Macs e iPhone).
- No se especifica VRAM ni memoria unificada mínima; el modelo está pensado para inferencia en dispositivo, no para GPU dedicadas tipo A100, H100 o RTX 4090.
- Despliegue mediante Core ML; el modelo original se ejecuta con Transformers y vLLM, pero esos runners no cargan los ficheros Core ML.
- Limitación crítica: en ejecución solo CPU (por ejemplo, el simulador de iOS) el encoder de 8 bits produce texto incorrecto, según la model card.
- Throughput conocido: 104× tiempo real en un M5 Max. No se dispone de latencia por clip ni de datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este, 8-bit Core ML) | 450 M | 14 | ventanas de 5/15/35 s | Apache 2.0 | Core ML, en dispositivo |
| Cohere Transcribe 2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| cohere-transcribe-03-2026 | no disponible (4× parámetros que Nano, según la card) | no disponible | no disponible | no disponible | Hugging Face |

La model card indica que Nano supera en media a `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de sus parámetros. No se dispone de comparativas numéricas con otros modelos ASR de la competencia en la información proporcionada.

## Limitaciones y advertencias

- Dependencia del Neural Engine: en ejecución solo CPU (por ejemplo, el simulador de iOS) el encoder de 8 bits genera texto incorrecto. No es apto para entornos sin Neural Engine.
- No es un modelo de lenguaje general: no admite tool calling, agentes ni razonamiento multi-paso; su única tarea es ASR y alineación.
- Riesgo de error en audio ruidoso: el error de palabra sube a 9,41 en URGENT 2024 y a 9,08 en GigaSpeech en el original, valores que la cuantización no corrige.
- Diferencias menores de tokenización: 970 de 990 clips en inglés dan los mismos tokens; el resto difiere en como máximo 5 tokens (comas, mayúsculas, números escritos con letras).
- Idiomas no cubiertos: solo 14 lenguas; no se documenta rendimiento fuera de ellas.
- Licencia Apache 2.0 permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` junto con los ficheros.
- Atribución requerida: la card pide acreditar como "Built by Cohere, quantized by FluidVoice".
- Repositorio de terceros: esta copia la mantiene pipit-ai para el proyecto Pipit; conviene verificar los SHA256SUMS y la revisión de origen (`50e66994fb31ee6d32d3945ccde0690ecbdcb14f`).
- No se aportan datos sobre sesgos demográficos o acústicos del modelo original en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pipit-ai/cohere-transcribe-2.0-nano-coreml-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión original de FluidVoice: https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-nano-coreml-8bit
- Cohere Transcribe 2 (hermano mayor): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Proyecto Pipit: https://github.com/Neeeser/Pipit
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- FluidVoice: https://fluidvoice.com
