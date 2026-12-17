# quicodomingo/murmur-models

## Resumen

`quicodomingo/murmur-models` es un repositorio que agrupa cuatro modelos de reconocimiento automático del habla (ASR) y puntuación, exportados y cuantizados para su uso local dentro de Murmur, una aplicación de escritorio para macOS, Windows y Linux que transcribe reuniones en directo sin conexión. El repositorio no entrena modelos nuevos: redistribuye pesos de terceros convertidos a formatos de inferencia eficientes (ONNX para sherpa-onnx y GGML para whisper.cpp).

El componente principal es `conformer-ca-es-sherpa/`, una exportación a ONNX del modelo `projecte-aina/stt_ca-es_conformer_transducer_large` del Projecte AINA (Barcelona Supercomputing Center), un Conformer-Transducer bilingüe catalán-castellano. Se distribuye en dos variantes: fp32 (499 MB) e int8 (142 MB). El repositorio incluye además un modelo equivalente para euskera-castellano de HiTZ, un modelo de puntuación en catalán de Softcatalà y una conversión a GGML de Whisper large-v3 afinado para catalán del BSC.

Su relevancia radica en que facilita el despliegue local y sin GPU de ASR de calidad para lenguas ibéricas, con formatos listos para sherpa-onnx y whisper.cpp, lo que simplifica su integración en aplicaciones de escritorio y pipelines offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-Transducer (encoder, decoder y joiner); Whisper large-v3 en el componente `whisper-3cat-ggml/` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR por segmentos; `subsampling_factor` 4, fbank de 80 dimensiones a 16 kHz) |
| Tipos de cuantizacion | fp32 e int8 (Conformer); q5_0 de 5 bits (Whisper GGML); int8 (modelo de puntuación) |
| Idiomas soportados | Catalán y castellano (`conformer-ca-es-sherpa/`); euskera y castellano (`conformer-eu-es-sherpa/`); catalán (`punct-ca/`, `whisper-3cat-ggml/`) |
| Licencia | CC BY 4.0 (repositorio y `conformer-ca-es-sherpa/`); Apache 2.0 (`conformer-eu-es-sherpa/`, `whisper-3cat-ggml/`); MIT (`punct-ca/`) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx` y variantes `.int8.onnx`), `tokens.txt`, `tokenizer.json`, GGML (`ggml-3cat-balearic-q5_0.bin`) |

## Arquitectura y entrenamiento

El componente principal es un Conformer-Transducer clásico con `subsampling_factor` 4 y características fbank de 80 dimensiones muestreadas a 16 kHz. Los pesos provienen del modelo original de Projecte AINA y no se han reentrenado: la única transformación es la exportación a ONNX en el formato de transductor offline de sherpa-onnx mediante el script `tools/export_conformer_sherpa.py` de Murmur, adaptado de los scripts de NeMo.

El resto de componentes sigue la misma filosofía de conversión sin reentrenamiento: `conformer-eu-es-sherpa/` exporta el modelo de HiTZ y Aholab (UPV/EHU); `punct-ca/` exporta y cuantiza a int8 el modelo de predicción de puntuación de Softcatalà; y `whisper-3cat-ggml/` convierte a GGML con cuantización q5_0 el Whisper large-v3 afinado con el corpus 3CatParla del BSC, usando `models/convert-h5-to-ggml.py` y `whisper-quantize` de whisper.cpp. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla offline en catalán y castellano (modelo principal), y en euskera y castellano (modelo de HiTZ).
- Transcripción en streaming o por segmentos mediante el transductor offline de sherpa-onnx.
- Predicción de puntuación (puntos, comas y mayúsculas) para texto en catalán con `punct-ca/`.
- Transcripción de alta calidad para catalán central, valenciano y balear con `whisper-3cat-ggml/`, usado como pasada final en Murmur.
- Ejecución local sin conexión y sin GPU dedicada, con variantes int8 y q5_0 para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones en directo: Murmur usa el Conformer bilingüe catalán-castellano para transcribir en local mientras la reunión avanza, y aplica Whisper afinado como pasada final para mejorar la precisión en catalán central, valenciano y balear.
- Subtitulado offline de vídeo y audio en catalán o castellano: el formato ONNX de sherpa-onnx permite procesar ficheros por lotes en un servidor sin GPU con la variante int8 de 142 MB.
- Aplicaciones de escritorio multiplataforma: los modelos GGML y ONNX se integran en apps para macOS, Windows y Linux sin depender de servicios en la nube, como hace Murmur.
- Post-procesado de transcripciones en catalán: encadenar la salida del ASR con `punct-ca/` para restaurar puntos, comas y mayúsculas antes de mostrar o almacenar el texto.
- Atención al cliente y toma de notas en euskera y castellano: el modelo de HiTZ permite transcribir conversaciones bilingües en el País Vasco con WER de 3,9 % en euskera y 5,1 % bilingüe según las pruebas de Murmur en el test del Parlamento Vasco.
- Archivado y búsqueda de contenido audiovisual: transcribir grabaciones históricas o corpora de audio en catalán y castellano para indexarlas y hacerlas consultables.
- Evaluación de modelos ASR en entornos de investigación: el repositorio sirve como referencia de exportación a sherpa-onnx y whisper.cpp para comparar variantes fp32 frente a int8 o q5_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo principal en la información disponible. El único dato de rendimiento documentado corresponde al componente `conformer-eu-es-sherpa/` en pruebas de Murmur:

| Modelo | Benchmark | Resultado |
|---|---|---|
| `conformer-eu-es-sherpa/` (HiTZ) | Test del Parlamento Vasco (`HiTZ/composite_corpus_eseu_v1.0`) | WER 3,9 % en euskera; WER 5,1 % bilingüe |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaños de fichero, la variante int8 del Conformer ocupa 142 MB y la fp32 499 MB, y el Whisper q5_0 ocupa 1,1 GB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no se especifican; el diseño está orientado a ejecución local en CPU dentro de una app de escritorio.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM para las variantes int8 y q5_0, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: sherpa-onnx (formato de transductor offline) para los Conformer y el modelo de puntuación; whisper.cpp para el componente GGML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `conformer-ca-es-sherpa/` (exportación de Projecte AINA) | No disponible | No disponible | No disponible | CC BY 4.0 | Hugging Face, ONNX para sherpa-onnx |
| `projecte-aina/stt_ca-es_conformer_transducer_large` (original) | No disponible | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| `conformer-eu-es-sherpa/` (exportación de HiTZ) | No disponible | No disponible | WER 3,9 % euskera / 5,1 % bilingüe (Parlamento Vasco) | Apache 2.0 | Hugging Face, ONNX para sherpa-onnx |
| `whisper-3cat-ggml/` (exportación de BSC) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, GGML para whisper.cpp |

## Limitaciones y advertencias

- Los modelos no se han reentrenado: cualquier sesgo o limitación del modelo original se hereda íntegramente.
- El componente `whisper-3cat-ggml/` escribe sin puntuación ni mayúsculas, como el original; es necesario aplicar después `punct-ca/` para obtener texto puntuado.
- La cobertura lingüística se limita a catalán, castellano y euskera según el componente; no hay soporte documentado para otras lenguas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria amplia.
- Las licencias varían por componente (CC BY 4.0, Apache 2.0 y MIT); es obligatorio respetar la atribución a Projecte AINA, Softcatalà, HiTZ y BSC en cada caso.
- No se documentan requisitos de hardware, latencia ni benchmarks del modelo principal, lo que dificulta estimar su rendimiento en producción.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con acentos no representados en los datos de entrenamiento: no disponible en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quicodomingo/murmur-models
- Modelo base principal: https://huggingface.co/projecte-aina/stt_ca-es_conformer_transducer_large
- Modelo base euskera-castellano: https://huggingface.co/HiTZ/stt_eseu_conformer_transducer_large
- Modelo base de puntuación: https://huggingface.co/softcatala/fullstop-catalan-punctuation-prediction
- Modelo base Whisper: https://huggingface.co/BSC-LT/whisper-3cat-balearic
- Aplicación Murmur: https://quicodomingo.com
- Projecte AINA: https://projecteaina.cat
- HiTZ: https://www.hitz.eus
- Softcatalà: https://www.softcatala.org
- Barcelona Supercomputing Center: https://www.bsc.es
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Corpus de evaluación: https://huggingface.co/HiTZ/composite_corpus_eseu_v1.0
