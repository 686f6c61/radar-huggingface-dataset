# speech-uk/w2v-bert-v4

## Resumen

w2v-bert-v4 es un modelo de reconocimiento automático del habla (ASR) desarrollado por speech-uk, un proyecto centrado en tecnologías del habla para el ucraniano. Se trata de un ajuste fino de w2v-bert-v3 (Wav2Vec2-BERT 2.0 con cabeza CTC, 606M parámetros) sobre 150 horas de audio de YouTube en ucraniano, ruso e inglés, 50 horas por idioma. El modelo es la línea base de una serie: versiones posteriores se entrenarán del mismo modo con más datos.

El modelo resuelve la transcripción de voz a texto con salida en mayúsculas, puntuación y dígitos tal y como aparecen en subtítulos, y admite decodificación con modelos de lenguaje KenLM (4-gramas de palabras) para reducir el WER mediante fusión superficial. Su relevancia radica en que cubre tres idiomas con un único modelo compacto (~607M parámetros) y ofrece resultados competitivos en FLEURS dev, con un WER global de 10,03 usando el LM de Wikipedia.

La arquitectura es Wav2Vec2-BERT con CTC, con un tokenizador SentencePiece de 1801 piezas compartido para los tres idiomas y una cabeza CTC ampliada desde 512 hasta 1801 salidas. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT 2.0 con cabeza CTC |
| Parametros totales | 607.524.425 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada por ventanas; clips de hasta 80 s en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tokenizador SentencePiece; KenLM en binarios trie |

## Arquitectura y entrenamiento

El modelo parte de w2v-bert-v3 (Wav2Vec2-BERT 2.0 + CTC, 606M parámetros) y se ajusta con 5 épocas (18.230 pasos de optimizador) sobre 150,18 horas de audio (112.314 clips, 1.432 vídeos) procedentes de YODAS v3.1, cortados por actividad de voz (PulseVAD de extract-speech) y tiempos de subtítulos, y transcritos por tinyasr. Solo se conservaron los clips donde tinyasr coincidía con los subtítulos (CER ≤ 0,15, sin palabras alucinadas ni palabras de subtítulo faltantes en los bordes, proporción de habla ≥ 0,3). El texto de entrenamiento son las hipótesis de tinyasr, que aportan mayúsculas y puntuación donde los subtítulos carecían de ellas.

El entrenamiento usó tasa de aprendizaje 3e-5 con 912 pasos de calentamiento, lotes de clips de longitud similar hasta 80 s de audio rellenado, 2 lotes por paso, bf16, SpecAugment con enmascaramiento temporal de 0,05 y una única RTX 3090 durante 5,8 horas, con los kernels de w2v-bert-fast. El tokenizador es el SentencePiece `uk-ru-en` de 1801 piezas de w2v-bert-v3, con las 512 piezas originales intactas y la cabeza CTC ampliada de 512 a 1801 salidas (las filas nuevas inicializadas como la media de las antiguas). La validación por época en FLEURS dev fue de 24,46, 19,94, 17,50, 15,99 y 15,34 de WER.

## Capacidades

- Transcripción de voz a texto en ucraniano, ruso e inglés con un único modelo.
- Salida con mayúsculas, puntuación y dígitos tal y como los escriben los subtítulos.
- Decodificación greedy (CTC argmax con colapso de repeticiones y eliminación de blank y `<unk>`).
- Decodificación con modelos de lenguaje KenLM (4-gramas de palabras, Kneser-Ney modificado) mediante fusión superficial: `lm/` (transcripciones de entrenamiento) y `lm-wiki/` (Wikipedia, 127 M palabras), usables por separado o combinados.
- Extracción de características log-mel de 160 dimensiones mediante el paquete `asr_features` (rueda Linux x86-64, glibc 2.34+, Python 3.10+).
- Audio de entrada a 16 kHz mono, con media eliminada y normalización de pico.
- No soporta tool calling, agentes, visión ni audio más allá de ASR; no dispone de modo thinking.

## Casos de uso

- Subtitulado automático de vídeo en ucraniano, ruso e inglés: el modelo genera texto con mayúsculas y puntuación listo para publicar, y su ventana de procesamiento por clips permite trocear vídeos largos por actividad de voz.
- Transcripción de reuniones y entrevistas multilingües: al cubrir los tres idiomas con un solo modelo, se evita mantener tres pipelines separados y se simplifica el enrutamiento por idioma.
- Generación de corpus para entrenamiento de ASR: las hipótesis del modelo pueden servir como pseudoetiquetas para ampliar datasets, como ya se hizo con tinyasr en su propio entrenamiento.
- Indexación y búsqueda de contenido audiovisual: la transcripción con puntuación y dígitos facilita la búsqueda por texto sobre archivos de audio y vídeo.
- Accesibilidad: subtítulos para personas con discapacidad auditiva en contenido de YouTube y plataformas similares, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Análisis de contenido en redes sociales y medios: transcripción de clips cortos de YouTube para moderación, análisis de tendencias o resumen posterior con un LLM.
- Integración en pipelines de CI/CD para evaluación de calidad de audio: el modelo es lo bastante pequeño (607M) para ejecutarse en una GPU de consumo y validar transcripciones en pruebas automatizadas.

## Benchmarks y rendimiento

Resultados en FLEURS dev (1075 enunciados, 3,07 h), WER con reglas de puntuación (minúsculas, sin puntuación, ё = е, apóstrofos unificados, números comparados tal cual se escriben):

| Configuracion | uk | ru | en | all |
|---|---:|---:|---:|---:|
| w2v-bert-v3 @ 33b1a48 (greedy) | | | | 37,71 |
| w2v-bert-v4, greedy | 10,17 | 11,48 | 22,08 | 15,35 |
| w2v-bert-v4 + `lm/` (alpha 0,2, beta -0,5) | 10,00 | 9,84 | 17,15 | 12,81 |
| w2v-bert-v4 + `lm/` 0,05 + `lm-wiki/` 0,4 (beta 0) | 8,30 | 7,75 | 13,83 | 10,34 |
| w2v-bert-v4 + `lm-wiki/` (alpha 0,4, beta -0,5) | 8,01 | 7,43 | 13,51 | 10,03 |

Haz de 64 en todas las filas con LM. El checkpoint elegido fue el último (paso 18.230, WER aún descendiendo) y los pesos del LM se seleccionaron con FLEURS dev; no se usó FLEURS test. El texto de Wikipedia se filtró eliminando frases que compartieran una secuencia de 8 palabras con FLEURS dev o test (4 frases). Dado que las frases de FLEURS provienen de Wikinews, Wikivoyage y Wikibooks, `lm-wiki/` es estilísticamente cercano a FLEURS, por lo que cabe esperar una ganancia menor en habla conversacional, donde `lm/` (transcripciones de YouTube) es más adecuado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 607M parámetros; en fp16 requiere aproximadamente 1,2 GB de pesos, y en fp32 unos 2,4 GB. Con activaciones y buffers de decodificación, cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: RTX 3090 (usada en entrenamiento), RTX 4090, A100, H100; cualquier GPU con al menos 6 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 3090, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` (versión >= 4.57, < 5), el paquete `asr_features` para extracción de características, y decodificación con `pyctcdecode` (instalado con `--no-deps`), `pygtrie` y `kenlm`.
- Latencia y throughput: no disponible en la información proporcionada; el entrenamiento de 5 épocas sobre 150 h requirió 5,8 horas en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | WER FLEURS dev |
|---|---|---|---|---|---|
| speech-uk/w2v-bert-v4 | 607M | no disponible | uk, ru, en | Apache 2.0 | 10,03 (con LM wiki) |
| speech-uk/w2v-bert-v3 | 606M | no disponible | uk, ru, en | no disponible | 37,71 (greedy, global) |
| whisper-large-v3 | 1550M | 30 s por ventana | multilingüe | MIT | no disponible en esta ficha |
| whisper-small | 244M | 30 s por ventana | multilingüe | MIT | no disponible en esta ficha |

La comparación con Whisper no incluye cifras de WER porque no se han proporcionado en la información disponible; la comparativa se limita a parámetros, contexto, licencia y disponibilidad. w2v-bert-v4 es notablemente más pequeño que whisper-large-v3 y está especializado en tres idiomas con LM específicos.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usa audio de YouTube (YODAS v3.1) y subtítulos, lo que puede introducir sesgos de dominio, acento y estilo; el rendimiento en habla conversacional puede diferir del de FLEURS.
- Riesgo de alucinación: la decodificación con LM puede introducir palabras no presentes en el audio, especialmente con pesos altos de alpha; se recomienda validar con datos propios.
- Limitaciones de contexto o idioma: solo cubre ucraniano, ruso e inglés; no soporta otros idiomas. La entrada se procesa por ventanas y clips de hasta 80 s en entrenamiento, por lo que audio muy largo debe trocearse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al autor.
- Caveats para producción: el modelo es una línea base (baseline) de una serie; versiones posteriores con más datos probablemente lo superen. El paquete `asr_features` solo está disponible para Linux x86-64 con glibc 2.34+ y Python 3.10+, lo que limita el despliegue en otros entornos. La selección de checkpoint y pesos del LM se hizo con FLEURS dev, no con test, por lo que las cifras pueden no generalizar exactamente.

## Enlaces

- Hugging Face: https://huggingface.co/speech-uk/w2v-bert-v4
- Modelo base: https://huggingface.co/speech-uk/w2v-bert-v3
- Commit del tokenizador: https://huggingface.co/speech-uk/w2v-bert-v3/commit/33b1a488ef73e8a42ce309ccc90955d3c017f6e6
- Dataset de entrenamiento: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-50h
- YODAS v3.1: https://huggingface.co/datasets/espnet/yodas3.1
- FLEURS: https://huggingface.co/datasets/google/fleurs
- Wikipedia monthly: https://huggingface.co/datasets/omarkamali/wikipedia-monthly
- extract-speech: https://github.com/RustedBytes/extract-speech
- tinyasr: https://github.com/dkaraush/tinyasr
- w2v-bert-fast: https://github.com/Wataru-Nakata/w2v-bert-fast
- KenLM: https://github.com/kpu/kenlm
