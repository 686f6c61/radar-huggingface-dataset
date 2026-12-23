# syncrea/swiss-german-transcribe

## Resumen

Swiss German Transcribe es un modelo de reconocimiento automático del habla (ASR) desarrollado por syncrea GmbH como ajuste fino de Cohere Transcribe 2.0 Nano, un modelo de 450 millones de parámetros. Su propósito es transcribir habla en suizo alemán (Schweizerdeutsch, código `gsw`) y generar la salida en alemán estándar, una tarea especialmente difícil porque los dialectos suizos no tienen una ortografía estandarizada y difieren notablemente del alemán estándar.

El modelo parte de la arquitectura `cohere_asr_v2` de CohereLabs y se ha entrenado con 789 horas de audio, principalmente debates parlamentarios suizos (corpus del Gran Consejo de Berna y del Ayuntamiento de Zúrich) más datos multilingües de MLS y AISHELL-1. El resultado es una reducción del WER del 34,1 % al 22,6 % en el conjunto de test ASGDTS respecto al modelo base.

Su relevancia actual radica en que ofrece transcripción de dialecto suizo con un modelo pequeño (450M) que, según el autor, se ejecuta varias veces más rápido que el tiempo real en una CPU convencional, con licencia Apache 2.0 y pesos disponibles en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (transformers, speech-seq2seq) |
| Parametros totales | 455.985.527 (~456M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe version GGUF para llama.cpp) |
| Idiomas soportados | gsw (suizo alemán), de (alemán estándar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo se basa en Cohere Transcribe 2.0 Nano (`cohere_asr_v2`), una arquitectura de reconocimiento de voz seq2seq de 456M de parámetros. El ajuste fino se realizó en tres fases: primero se afinó el modelo base sobre debates en suizo alemán con transcripciones parlamentarias oficiales; después se afinó Cohere Transcribe 2.0 (2B, Apache-2.0) con LoRA sobre los mismos datos para transcribir 545 horas de debates sin transcripción, de las que se conservaron 480 horas; finalmente se entrenó el modelo base con ambos conjuntos junto a otros idiomas (789 horas en total) y se promediaron los pesos de varios checkpoints y del modelo base.

Los datos de entrenamiento incluyen Swiss Parliaments Corpus v2 (252,8 h, MIT), Gemeinderat Zürich Audio Corpus con transcripciones propias (480,1 h, MIT), Multilingual LibriSpeech en 8 idiomas (46,8 h, CC BY 4.0) y AISHELL-1 en mandarín (9,0 h, Apache-2.0). No se usaron datos ni salidas de modelos con licencias no comerciales, ni emisiones de radio, ni salidas de modelos propietarios. La evaluación se realizó sobre ASGDTS (5.238 clips no usados en entrenamiento ni selección) y FLEURS.

## Capacidades

- Transcripción de voz en dialecto suizo alemán con salida en alemán estándar.
- Reconocimiento de múltiples dialectos regionales suizos (Berna, Zúrich, Argovia, San Galo, Basilea, etc.).
- Soporte de otros idiomas (alemán estándar, inglés, francés, italiano, español, portugués, polaco, mandarín, neerlandés) con degradación del rendimiento respecto al modelo base.
- Ejecución en CPU varias veces más rápida que el tiempo real según el autor.
- Conversión a GGUF para uso con llama.cpp.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada más allá de la transcripción.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de actas parlamentarias y municipales: el modelo se entrenó específicamente con debates de parlamentos suizos, por lo que es adecuado para transcribir sesiones del Gran Consejo de Berna, del Ayuntamiento de Zúrich y de otros órganos regionales, generando texto en alemán estándar directamente utilizable en actas.
- Subtitulado y archivo de contenido en dialecto suizo: permite convertir grabaciones de entrevistas, podcasts o vídeos en suizo alemán a texto estándar para búsqueda y accesibilidad.
- Atención al cliente en Suiza germanófona: transcripción de llamadas o mensajes de voz de clientes que hablan dialecto, con salida en alemán estándar para su procesamiento posterior por sistemas de gestión.
- Investigación lingüística y dialectológica: generación de corpus anotados a partir de audio en dialectos regionales, aprovechando la cobertura de múltiples cantones.
- Transcripción en entornos con recursos limitados: al ser un modelo de 456M que corre en CPU más rápido que el tiempo real, es viable en servidores sin GPU o en dispositivos locales para transcripción por lotes.
- Integración en pipelines de documentación médica o legal en Suiza germanófona: con las advertencias de supervisión humana indicadas por el autor, puede asistir en la transcripción de consultas o declaraciones en dialecto.

## Benchmarks y rendimiento

Resultados de WER (menor es mejor) en el conjunto de test ASGDTS (5.238 clips no usados en entrenamiento ni selección):

| Modelo | WER |
|---|---|
| Cohere Transcribe 2.0 Nano | 34,1 % |
| Swiss German Transcribe | 22,6 % |

Desglose por región (antes / después):

| Region | Clips | Antes | Despues |
|---|---|---|---|
| Glarus | 36 | 13,1 | 11,8 |
| Nidwalden | 10 | 25,3 | 15,2 |
| Graubünden | 72 | 29,8 | 16,4 |
| Schwyz | 56 | 26,7 | 16,7 |
| Uri | 94 | 35,1 | 21,7 |
| Bern | 1.227 | 36,0 | 21,8 |
| Zürich | 864 | 32,8 | 21,8 |
| Aargau | 656 | 33,4 | 22,1 |
| Thurgau | 296 | 33,1 | 23,0 |
| Basel | 337 | 32,9 | 23,0 |
| Lucerne | 315 | 33,9 | 23,2 |
| Zug | 183 | 33,5 | 23,4 |
| St. Gallen | 693 | 35,1 | 23,5 |
| Schaffhausen | 30 | 32,3 | 26,0 |
| Solothurn | 225 | 34,6 | 26,9 |
| Valais | 99 | 38,7 | 30,1 |
| Fribourg | 45 | 41,3 | 31,4 |

Rendimiento en otros idiomas (FLEURS, 100 clips por idioma, antes / después): alemán estándar 3,8 → 6,1 %; inglés 4,6 → 6,9 %; francés 5,5 → 7,7 %; italiano 1,8 → 2,8 %; español 3,2 → 4,6 %; portugués 3,5 → 5,1 %; polaco 5,8 → 10,8 %; mandarín 9,4 → 13,4 % (caracteres); neerlandés 4,5 → 18,8 %. Árabe, griego, japonés, coreano y vietnamita dejaron de funcionar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 456M de parámetros en safetensors (repo de 0,9 GB), la inferencia en fp32 requiere aproximadamente 1,8 GB de VRAM y en fp16/bf16 alrededor de 0,9 GB (estimación basada en el tamaño de los pesos).
- GPU recomendadas: no disponible; el autor indica que el modelo corre muchas veces más rápido que el tiempo real en una CPU convencional, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4090) puede ejecutarlo con holgura.
- Opciones de despliegue: transformers (>=5.27.0 con extras `torch,audio`), llama.cpp mediante el repo GGUF `syncrea/swiss-german-transcribe-GGUF`, endpoints compatibles con el Hub.
- Latencia y throughput estimados: no disponible; el autor afirma que es varias veces más rápido que el tiempo real en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER ASGDTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swiss German Transcribe | 456M | no disponible | 22,6 % | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Cohere Transcribe 2.0 Nano | 456M | no disponible | 34,1 % | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 | 2B | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo base Cohere Transcribe 2.0 Nano es la referencia directa: misma arquitectura y tamaño, pero con un WER de 34,1 % frente al 22,6 % del ajuste fino en suizo alemán. Cohere Transcribe 2.0 (2B) se usó como modelo profesor para generar transcripciones pseudo-etiquetadas durante el entrenamiento, pero no se publican sus resultados en ASGDTS. No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Otros idiomas empeoran: el modelo está optimizado para suizo alemán y el rendimiento en alemán estándar, inglés, francés, italiano, español, portugués, polaco, mandarín y neerlandés se degrada respecto al modelo base. Árabe, griego, japonés, coreano y vietnamita dejan de funcionar.
- Solo se ha probado con frases leídas, no con habla espontánea, múltiples hablantes ni ruido.
- El audio de entrenamiento proviene de parlamentos: temas formales y mayoritariamente dialectos de Berna y Zúrich, lo que puede sesgar el rendimiento hacia esas variantes.
- Riesgo de alucinación: como todos los modelos ASR, puede omitir palabras, inventar palabras o repetirse. No debe usarse sin supervisión donde un error tenga consecuencias graves (medicina, derecho, actas con valor probatorio).
- Ortografía suiza (ss, sin ß); las palabras dialectales se traducen, no se marcan.
- Las marcas de tiempo por palabra del modelo base no se verificaron tras el ajuste fino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está hecho, revisado ni respaldado por Cohere; los cambios son de syncrea GmbH.
- El WER se calcula tras normalización NFC, minúsculas, ß a ss, puntuación a espacios y colapso de espacios; los números no se expanden y una reformulación correcta cuenta como error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syncrea/swiss-german-transcribe
- Version GGUF para llama.cpp: https://huggingface.co/syncrea/swiss-german-transcribe-GGUF
- Codigo, experimentos y notas de datos: https://github.com/syncrea/swiss-german-transcribe
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Swiss Parliaments Corpus v2 y Gemeinderat Zürich Audio Corpus (FHNW i4Ds): https://www.cs.technik.fhnw.ch/i4ds-datasets
- Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- AISHELL-1: https://huggingface.co/datasets/AISHELL/AISHELL-1
- FLEURS: https://huggingface.co/datasets/google/fleurs
