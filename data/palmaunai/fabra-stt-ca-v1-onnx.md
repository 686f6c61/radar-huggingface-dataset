# palmaunai/fabra-stt-ca-v1-onnx

## Resumen

FABRA STT v1 ONNX es la exportacion a formato ONNX del modelo de reconocimiento automatico del habla en catalan FABRA STT v1 (autor: Unai Palma, cuenta `palmaunai`), derivado a su vez del modelo base `projecte-aina/stt_ca-es_conformer_transducer_large` del Projecte AINA (Barcelona Supercomputing Center). El modelo original es un conformer transducer (RNN-T) de tamano "large" orientado a transcripcion de audio en catalan, y esta version ONNX permite ejecutarlo con `sherpa-onnx` sin dependencias de PyTorch ni NeMo en Windows, macOS y Linux.

El paquete incluye tres ficheros de red (encoder, decoder y joiner) en fp32 (500 MB) y en int8 (142 MB), ademas de un tokenizador BPE (`tokens.txt`) y dos carpetas auxiliares: `punct/` con un modelo de puntuacion en catalan de Softcatala (MIT) y `caps/` con un modelo de restauracion de mayusculas y puntuacion de UMUTeam (Apache-2.0). Segun la model card, el modelo original figura como 1.º de 46 en el Catalan ASR Arena del BSC con un WER medio ponderado del 3,83 %, dato oficial del modelo base y no de esta exportacion.

Es relevante ahora porque ofrece una alternativa de ASR en catalan lista para produccion en entornos donde no se quiere desplegar el stack de NeMo: inferencia offline a traves de sherpa-onnx con huella de 142 MB en int8 y una perdida de precision muy pequena (WER 5,23 % frente a 5,13 % en fp32, ambas medidas propias del autor en FLEURS ca dev). La licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer transducer (RNN-T / `EncDecRNNTBPEModel`), exportado a ONNX |
| Parametros totales | No disponible (repo de 0,9 GB con todos los artefactos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Fragmentos de audio de hasta 30 s por inferencia (entrada mono a 16 kHz) |
| Tipos de cuantizacion | fp32 y int8 dinamico (quantizacion con onnxruntime) |
| Idiomas soportados | Catalan (`ca`) |
| Licencia | CC BY 4.0 (ficheros FABRA); `punct/` MIT; `caps/` Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx` y variantes `.int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un conformer transducer (RNN-T) con metadatos de exportacion `model_type=EncDecRNNTBPEModel`, `subsampling_factor=4` y `normalize_type=per_feature`. Se compone de los tres modulos clasicos de un transducer: encoder (conformer con subsampling 4x), decoder (red de prediccion con embeddings BPE) y joiner, cada uno exportado de forma independiente mediante `encoder.export()`, `decoder.export()` y `joint.export()` de NeMo, siguiendo el mismo procedimiento que los scripts oficiales de sherpa-onnx para modelos NeMo. La quantizacion int8 es dinamica, aplicada con onnxruntime.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original empleo RLHF o DPO (no aplica habitualmente en ASR). El modelo base es `projecte-aina/stt_ca-es_conformer_transducer_large` del BSC/Projecte AINA. La model card indica que la salida del modelo original es en minusculas y sin puntuacion, motivo por el que el paquete incorpora los modelos auxiliares de puntuacion y capitalizacion.

## Capacidades

- Reconocimiento automatico del habla en catalan, en modo offline (sherpa-onnx `OfflineRecognizer.from_transducer`), sobre audio mono de 16 kHz.
- Transcripcion de fragmentos de audio de hasta 30 s con salida de texto y marcas de tiempo (`s.result.timestamps`), lo que facilita la generacion de subtitulos.
- Salida en minusculas y sin puntuacion, coherente con el modelo original; la puntuacion y las mayusculas se restauran con los modelos auxiliares incluidos (`punct/` y `caps/`).
- Modelo de puntuacion en catalan (`punct/`, Softcatala, RoBERTa-ca del BSC exportado a ONNX int8): F1 propio de 0,87 en punto y 0,75 en coma sobre FLEURS dev.
- Modelo de restauracion de mayusculas y puntuacion (`caps/`, UMUTeam): la herramienta `fabra-subs` utiliza solo la capitalizacion de nombres propios.
- Ejecucion multiplataforma sin PyTorch ni NeMo (Windows, macOS, Linux), ya que la unica dependencia de inferencia es `sherpa-onnx`.
- No se indica soporte de tool calling, razonamiento multi-paso, vision, audio generativo ni capacidades multimodales.

## Casos de uso

- Generacion de subtitulos: el modelo devuelve texto y timestamps para fragmentos de hasta 30 s; combinado con `punct/` y `caps/` produce subtitulos puntuados y capitalizados. Es el caso para el que fue empaquetado (herramienta `fabra-subs`).
- Transcripcion de actas y reuniones en catalan: procesado offline por bloques de 30 s con la variante int8 (142 MB), util en entornos sin GPU y con requisitos de confidencialidad.
- Indexacion y busqueda de archivos de audio en catalan: transcripcion en lote con timestamps para construir indices de texto sobre grabaciones de radio, television o podcasts.
- Accesibilidad en medios publicos: generacion de subtitulos para contenidos de administraciones o medios en catalan, con licencia CC BY 4.0 que permite uso comercial con atribucion.
- Aplicaciones de escritorio y movil sin stack Python pesado: la exportacion ONNX y sherpa-onnx permiten integrar ASR en Windows, macOS y Linux sin PyTorch ni NeMo.
- Pipelines de analisis de llamadas o atencion al cliente en catalan: transcripcion offline por segmentos y postprocesado con los modelos de puntuacion y mayusculas incluidos.

## Benchmarks y rendimiento

La model card advierte de que las cifras de la tabla son medidas propias no oficiales de la conversion ONNX; el dato oficial corresponde al modelo original.

| Variante | Tamano | WER FLEURS ca dev |
|---|---|---|
| `encoder.onnx`, `decoder.onnx`, `joiner.onnx` (fp32) | 500 MB | 5,13 % (modelo `.nemo` original: 5,18 %) |
| `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx` | 142 MB | 5,23 % |

Dato oficial del modelo original (no de esta exportacion): FABRA STT v1 es 1.º de 46 en el Catalan ASR Arena del BSC, con WER medio ponderado de 3,83 % y 3,89 % en AINA (consulta del 28-12-2026).

Resultados propios de los modelos auxiliares en FLEURS dev: `punct/` con F1 0,87 en punto y 0,75 en coma (mismo F1 que el original segun el autor). No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- Huella de almacenamiento: 500 MB para los tres ficheros fp32 y 142 MB para los tres int8; el repo completo ocupa 0,9 GB.
- VRAM/RAM para inferencia: no disponible de forma explicita en la model card; por el tamano de los ficheros, la variante int8 (142 MB) cabe con holgura en cualquier GPU de consumo e incluso en CPU, mientras que la fp32 (500 MB) tambien cabe en GPUs de consumo actuales.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en principio en cualquier GPU con al menos ~1 GB de memoria libre para la variante int8; no hay datos oficiales de compatibilidad por modelo.
- Opciones de despliegue: `sherpa-onnx` (libreria principal, API `OfflineRecognizer.from_transducer`), con soporte en Windows, macOS y Linux. El ejemplo de la model card usa `num_threads=4` y entrada de audio mono a 16 kHz en float32.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano / formato | Contexto (audio) | WER catalan | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| palmaunai/fabra-stt-ca-v1-onnx (este) | 142 MB int8 / 500 MB fp32, ONNX | Hasta 30 s por fragmento | 5,13 % (fp32) y 5,23 % (int8) en FLEURS dev, medidas propias | CC BY 4.0 | Hugging Face, sherpa-onnx |
| palmaunai/fabra-stt-ca-conformer-transducer-large-v1 (modelo base directo) | Formato NeMo (`.nemo`), 5,18 % en FLEURS dev segun la model card | No disponible | 5,18 % en FLEURS dev (medida propia del autor); 3,83 % WER ponderado en Catalan ASR Arena | CC BY 4.0 | Hugging Face |
| projecte-aina/stt_ca-es_conformer_transducer_large | Formato NeMo (Projecte AINA) | No disponible | No disponible en la informacion proporcionada | CC BY 4.0 | Hugging Face |
| softcatala/fullstop-catalan-punctuation-prediction | ONNX int8 (modelo de puntuacion, no ASR) | No aplica | No aplica | MIT (sobre RoBERTa-ca Apache-2.0) | Hugging Face |

## Limitaciones y advertencias

- Solo cubre el idioma catalan (`ca`); no hay soporte multilingue declarado.
- La salida del modelo es en minusculas y sin puntuacion; para texto legible hay que aplicar los modelos auxiliares `punct/` y `caps/`, con los errores que introduzcan (F1 de 0,75 en coma en `punct/`).
- La ventana de audio por inferencia es de hasta 30 s; audios mas largos requieren segmentacion previa.
- Las cifras de WER de la tabla de la model card son medidas propias del autor y no oficiales; el unico dato oficial (1.º de 46, 3,83 % WER ponderado) corresponde al modelo original, no a la conversion ONNX.
- Riesgo de alucinacion: no disponible de forma explicita en la informacion; como modelo ASR conviene revisar transcripciones en audio de baja calidad.
- La licencia CC BY 4.0 exige atribucion a FABRA STT v1 (Unai Palma) y al modelo base `projecte-aina/stt_ca-es_conformer_transducer_large` (Projecte AINA, BSC). Los directorios `punct/` (MIT) y `caps/` (Apache-2.0) conservan sus licencias propias y sus creditos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene validar la calidad en el dominio objetivo antes de usarlo en produccion.
- No hay informacion publicada sobre parametros totales, latencia, throughput ni GPUs recomendadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/palmaunai/fabra-stt-ca-v1-onnx
- Modelo original FABRA STT v1: https://huggingface.co/palmaunai/fabra-stt-ca-conformer-transducer-large-v1
- Modelo base del Projecte AINA: https://huggingface.co/projecte-aina/stt_ca-es_conformer_transducer_large
- sherpa-onnx (runtime): https://github.com/k2-fsa/sherpa-onnx
- Herramienta de subtitulos fabra-subs: https://github.com/unaipalma/fabra-subs
- Catalan ASR Arena (BSC): https://huggingface.co/spaces/BSC-LT/CATALAN-ASR-ARENA
- Modelo de puntuacion de Softcatala: https://huggingface.co/softcatala/fullstop-catalan-punctuation-prediction
- Modelo de mayusculas y puntuacion de UMUTeam: https://huggingface.co/UMUTeam/catalan_capitalization_punctuation_restoration_int8
