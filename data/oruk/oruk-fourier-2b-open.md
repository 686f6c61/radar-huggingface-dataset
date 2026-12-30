# oruk/oruk-fourier-2b-open

## Resumen

Oruk Fourier 2B Open es un modelo de reconocimiento automático del habla (ASR) publicado por Oruk, obtenido mediante ajuste fino de Cohere Transcribe 2.0 sobre voz en inglés con licencias abiertas. Mantiene la arquitectura del modelo base: un codificador FastConformer de 48 capas y un decodificador Transformer de 8 capas, con 2.147.302.279 parámetros totales y licencia Apache-2.0. El modelo se distribuye en formato safetensors y se carga con `transformers` (versión 5.27.0 o superior) mediante la clase `AutoModelForSpeechSeq2Seq`.

Su relevancia radica en que mejora ligeramente al modelo base en la media de los siete conjuntos públicos en inglés del Open ASR Leaderboard: 4,31 % de WER frente a 4,39 % del original. La mejora se concentra en AMI, GigaSpeech y SPGISpeech, mientras que en el resto de conjuntos la diferencia podría deberse al azar. Además, el modelo conserva las capacidades del modelo original, como marcas de tiempo a nivel de palabra, detección de idioma y procesamiento por lotes.

El entrenamiento se realizó exclusivamente con aprendizaje por refuerzo, sin ajuste fino supervisado. El autor advierte explícitamente de que los conjuntos de prueba públicos se usaron durante el desarrollo para guiar el entrenamiento y la selección del modelo, por lo que las mejoras reportadas pueden ser optimistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer de 48 capas y decodificador Transformer de 8 capas |
| Parámetros totales | 2.147.302.279 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (recomendado); FP8 no incluido, ya que las escalas de Cohere se midieron sobre los pesos originales |
| Idiomas soportados | 14 en metadatos (en, ar, de, el, es, fr, it, ja, ko, nl, pl, pt, vi, zh); el ajuste fino se realizó solo en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la misma arquitectura que Cohere Transcribe 2.0: un codificador FastConformer con 48 capas y un decodificador Transformer con 8 capas, con 2.147.302.279 parámetros totales. La decodificación se realiza con una única pasada voraz (greedy) y un solo modelo, sin decodificación especulativa. El modelo procesa audio con el pipeline `automatic-speech-recognition` de `transformers` y permite elegir entre modo de transcripción `"verbatim"` (predeterminado, conserva muletillas y repeticiones) y `"clean"` (elimina rellenos y palabras repetidas).

Oruk realizó el ajuste fino únicamente sobre habla en inglés con licencias abiertas, partiendo de Cohere Transcribe 2.0. Los datos citados en la model card incluyen Peoples Speech, YODAS, AMI, VoxPopuli, LibriSpeech ASR, Common Voice 19.0 y SLUE. El entrenamiento utilizó exclusivamente aprendizaje por refuerzo, sin ajuste fino supervisado: para cada clip de entrenamiento el modelo generó 12 transcripciones, cada una puntuada frente al texto de referencia, y el entrenamiento aumentó la probabilidad de las mejores. El objetivo de entrenamiento se ajustó para corregir palabras repetidas, palabras omitidas y guiones perdidos; los audios de VoxPopuli se retiraron del entrenamiento verbatim después de que empeorara su puntuación de prueba.

## Capacidades

- Transcripción de voz a texto en inglés para el modelo ajustado, con herencia de los 14 idiomas del modelo base.
- Marcas de tiempo a nivel de palabra.
- Detección de idioma.
- Procesamiento por lotes.
- Dos modos de transcripción: verbatim (conserva muletillas y repeticiones) y clean (elimina rellenos y palabras repetidas).
- Salida fiel a valores exactos como números de teléfono, direcciones de correo, rutas de archivo y comandos, con tendencia a escribir símbolos en lugar de deletrearlos.
- Decodificación voraz en una sola pasada, sin necesidad de un modelo adicional.
- No dispone de soporte explícito de tool calling, agentes ni modo de razonamiento según la información disponible.

## Casos de uso

- Transcripción de reuniones: el modelo puede transcribir grabaciones de reuniones con marcas de tiempo a nivel de palabra y modo clean para obtener actas legibles sin muletillas, usando su decodificación en una sola pasada para reducir la latencia.
- Generación de subtítulos: las marcas de tiempo a nivel de palabra permiten construir ficheros de subtítulos alineados con la voz, y el modelo se integra en pipelines de `transformers` con procesamiento por lotes.
- Atención al cliente telefónica: la transcripción de llamadas grabadas permite alimentar sistemas de análisis de calidad y búsqueda de información; el modelo alcanza un 1,94 % de WER en SPGISpeech, un conjunto de habla de dominio financiero y corporativo.
- Dictado técnico en entornos laborales: VoiceCodeBench evalúa la fidelidad en valores exactos como rutas, comandos y correos; el modelo obtiene un 88,46 % de coincidencia de entidades, por lo que es adecuado para documentos técnicos y notas de voz con nombres de fichero o comandos.
- Análisis de contenido en varios idiomas con el modelo base: aunque el ajuste fino se hizo solo en inglés, el modelo conserva los 14 idiomas de Cohere Transcribe 2.0, lo que permite transcribir contenido multilingüe si el rendimiento en inglés ajustado no es crítico.
- Investigación en ASR: el modelo sirve como base reproducible para estudiar aprendizaje por refuerzo en ASR, comparando sus resultados con Cohere Transcribe 2.0 en los conjuntos del Open ASR Leaderboard con el mismo contenedor y código.
- Transcripción de audio de dominio público o con licencia abierta: la licencia Apache-2.0 permite uso comercial y redistribución en productos propios sin obligaciones de atribución más allá de las estándar.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %) en los siete conjuntos públicos en inglés del Open ASR Leaderboard. Ambos modelos se ejecutaron en el mismo trabajo el 28 de diciembre de 2026, en una H200, con el contenedor y código del leaderboard, en BF16 y con los mismos tamaños de lote.

| Conjunto | Clips | Cohere Transcribe 2 | Este modelo | Cambio | Intervalo 95 % |
|---|---:|---:|---:|---:|---|
| AMI | 7.715 | 6,56 | 6,38 | −0,18 | −0,33 a −0,03 |
| Earnings22 | 341 | 4,26 | 4,20 | −0,06 | −0,16 a +0,06 |
| GigaSpeech | 18.757 | 7,11 | 7,03 | −0,08 | −0,12 a −0,05 |
| Monsoon | 2.102 | 2,73 | 2,73 | 0,00 | −0,06 a +0,06 |
| SPGISpeech | 39.341 | 1,98 | 1,94 | −0,04 | −0,05 a −0,03 |
| URGENT 2024 | 1.000 | 6,69 | 6,56 | −0,13 | −0,31 a +0,05 |
| VoxPopuli | 628 | 1,35 | 1,34 | −0,01 | −0,11 a +0,10 |
| **Media** | **69.884** | **4,39** | **4,31** | **−0,07** | **−0,11 a −0,03** |

VoiceCodeBench (300 grabaciones de entorno laboral):

| Métrica | Cohere Transcribe 2 | Este modelo |
|---|---:|---:|
| Coincidencia de entidades (%), mayor es mejor | 87,79 | 88,46 |
| Tasa de error de palabra (%), menor es mejor | 6,65 | 7,17 |

En VoiceCodeBench, este modelo acertó 10 valores más de los 1.482 totales, pero su WER es mayor porque escribe más símbolos (`--dry-run`) en lugar de deletrearlos; cuando ambas formas cuentan como correctas, su tasa de error baja a 5,79 % frente a 6,04 % en una ejecución anterior de Oruk con ambos modelos. Los resultados son mediciones propias de Oruk y los conjuntos privados del leaderboard solo pueden ejecutarlos sus mantenedores.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,3 GB, compatible con el peso en BF16 de un modelo de 2.147 millones de parámetros; la VRAM efectiva depende de la cuantización y del tamaño de lote. No se proporcionan cifras de memoria específicas.
- GPU recomendadas: el autor ejecutó la evaluación en una NVIDIA H200 en BF16. No se especifican otras GPU.
- Inferencia en GPU de consumo: no está confirmado en la información disponible; por tamaño, un modelo de 2B en BF16 requiere al menos 8 GB de VRAM, pero no hay datos publicados de pruebas en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: `transformers` (versión 5.27.0 o superior con `torch` y `audio`) mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`. Se menciona también `fast-gpu-asr`, que exige ejecutar el modelo en BF16. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no se proporcionan cifras concretas; el autor indica que los totales sin redondear, las velocidades y los ajustes están en `evaluations/open-asr.json`.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma de ajuste | Licencia | WER medio (Open ASR, 7 conjuntos en inglés) | Coincidencia de entidades en VoiceCodeBench |
|---|---|---|---|---|---|
| Oruk Fourier 2B Open | 2.147.302.279 | Inglés | Apache-2.0 | 4,31 % | 88,46 % |
| Cohere Transcribe 2 | No disponible | 14 idiomas | Apache-2.0 (según el autor del ajuste) | 4,39 % | 87,79 % |

No se proporcionan otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Los conjuntos de prueba públicos se usaron durante el desarrollo: las puntuaciones de prueba influyeron en el entrenamiento y en la elección del modelo, por lo que las mejoras reportadas pueden ser optimistas. Los conjuntos privados del leaderboard son una prueba más fiable.
- No se usaron grabaciones de prueba para entrenar, pero sí se usaron para ajustar el objetivo de entrenamiento y retirar datos de VoxPopuli.
- En VoiceCodeBench su WER es mayor que el del modelo base (7,17 % frente a 6,65 %) porque escribe más símbolos; en escenarios donde se espera texto deletreado literal, puede ser menos adecuado.
- El ajuste fino se realizó solo en inglés: el rendimiento en los otros 13 idiomas heredados no está verificado.
- Las escalas FP8 de Cohere no se incluyen; `fast-gpu-asr` exige ejecutar este modelo en BF16.
- No hay datos publicados sobre sesgos, riesgo de alucinación específico ni comportamiento del modelo fuera de los conjuntos evaluados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Cohere Transcribe 2.0 debe cumplir su propia licencia y condiciones.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta y fue creado el 30 de diciembre de 2026, por lo que su adopción y mantenimiento son desconocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oruk/oruk-fourier-2b-open
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- VoiceCodeBench: https://huggingface.co/datasets/besimple-ai/voice-code-bench
- Resultados sin redondear: `evaluations/open-asr.json` en el repositorio del modelo
- Sitio del autor: https://oruk.ai
