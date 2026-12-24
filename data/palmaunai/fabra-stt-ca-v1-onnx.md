# palmaunai/fabra-stt-ca-v1-onnx

## Resumen

FABRA STT v1 ONNX es la exportacion a formato ONNX del modelo de reconocimiento automatico del habla (ASR) en catalan FABRA STT v1, desarrollado por Unai Palma (palmaunai). Resuelve el problema de la transcripcion de audio en catalan en entornos de produccion sin dependencias de PyTorch ni NeMo, ya que se ejecuta directamente con sherpa-onnx en Windows, macOS y Linux. Es el motor ASR que emplea la herramienta de subtitulado fabra-subs.

El modelo parte del base model palmaunai/fabra-stt-ca-conformer-transducer-large-v1, un conformer transducer entrenado sobre el modelo de Projecte AINA (BSC) stt_ca-es_conformer_transducer_large. La exportacion conserva la arquitectura EncDecRNNTBPEModel con subsampling_factor=4 y normalize_type=per_feature, y se ofrecen dos variantes de pesos: fp32 (500 MB) e int8 dinamico (142 MB). El repo completo ocupa 0,9 GB e incluye, ademas del ASR, modelos auxiliares de puntuacion y capitalizacion en las carpetas `punct/` y `caps/`.

Su relevancia radica en la combinacion de licencia permeable (CC BY 4.0), ejecucion ligera en CPU via ONNX Runtime y un WER propio del 5,13 % en FLEURS catalan dev (5,23 % en int8), practicamente identico al .nemo original (5,18 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer transducer (EncDecRNNTBPEModel), subsampling_factor=4, normalize_type=per_feature |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | chunks de audio de hasta 30 s (entrada mono a 16 kHz) |
| Tipos de cuantizacion | fp32 y int8 dinamico (onnxruntime) |
| Idiomas soportados | catalan (ca) |
| Licencia | CC BY 4.0 (fitxers FABRA); punct/ MIT; caps/ Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, joiner.onnx; versiones int8) + tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Conformer transducer (RNN-T) en formato NeMo EncDecRNNTBPEModel, exportada mediante encoder.export(), decoder.export() y joint.export() de NeMo, el mismo procedimiento de los scripts oficiales de sherpa-onnx para modelos NeMo. Los metadatos de exportacion son model_type=EncDecRNNTBPEModel, subsampling_factor=4 y normalize_type=per_feature. La cuantizacion int8 se realizo de forma dinamica con onnxruntime.

El modelo base es un fine-tune sobre stt_ca-es_conformer_transducer_large de Projecte AINA (BSC). No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF/DPO. La medicion de calidad indicada por el autor es WER propio (no oficial) sobre FLEURS ca dev: 5,13 % fp32 y 5,23 % int8, frente al 5,18 % del .nemo original.

## Capacidades

- Reconocimiento automatico del habla en catalan a partir de audio mono de 16 kHz.
- Entrada por fragmentos de hasta 30 s; salida en minusculas y sin puntuacion, igual que el modelo original.
- Devolucion de marcas de tiempo (timestamps) por stream en sherpa-onnx.
- Inferencia sin PyTorch ni NeMo mediante sherpa-onnx / ONNX Runtime en Windows, macOS y Linux.
- Puntuacion opcional con el modelo Softcatala fullstop-catalan-punctuation-prediction (RoBERTa-ca del BSC) exportado a ONNX e int8, en `punct/`.
- Restauracion de mayusculas y puntuacion con UMUTeam/catalan_capitalization_punctuation_restoration_int8 en `caps/` (la herramienta fabra-subs usa solo las mayusculas de nombres propios).
- No dispone de tool calling, modo thinking, vision ni audio-audio; es un modelo ASR puro.

## Casos de uso

- Subtitulado automatico de video: es el motor de la herramienta fabra-subs, que combina la transcripcion con timestamps y los modelos `punct/` y `caps/` para generar subtitulos punctuados y con mayusculas en catalan sin depender de frameworks pesados.
- Transcripcion de reuniones y actas en catalan: al ejecutarse en CPU y permitir chunks de hasta 30 s, permite procesar grabaciones por lotes en servidores sin GPU y reconstruir el texto con puntuacion usando `punct/`.
- Atencion al cliente automatizada en catalan: la variante int8 (142 MB) cabe en entornos modestos y permite transcribir llamadas o mensajes de voz para alimentar un sistema de tickets o busqueda.
- Indexacion y busqueda de contenido audiovisual: los timestamps permiten alinear transcripciones con el audio para buscar por palabras en archivos de radio, television o podcasts en catalan.
- Aplicaciones de escritorio multiplataforma: la exportacion ONNX y sherpa-onnx permiten integrar transcripcion offline en herramientas Windows, macOS y Linux sin distribuir PyTorch.
- Investigacion y evaluacion de ASR en catalan: sirve como baseline reproducible para comparar cuantizaciones (fp32 frente a int8) y para participación en el Catalan ASR Arena.

## Benchmarks y rendimiento

Datos propios reportados por el autor (no oficiales) sobre FLEURS catalan dev:

| Variante | Tamano | WER FLEURS ca dev (propio) |
|---|---|---|
| fp32 (encoder/decoder/joiner.onnx) | 500 MB | 5,13 % |
| int8 (encoder/decoder/joiner.int8.onnx) | 142 MB | 5,23 % |
| .nemo original (referencia) | no disponible | 5,18 % |

| Modelo auxiliar | Metrica (FLEURS dev, propio) |
|---|---|
| Puntuacion Softcatala int8 | Punto F1 0,87; coma F1 0,75 |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K, WER en Common Voice, etc.) en la informacion disponible. El resultado oficial de referencia sera el del Catalan ASR Arena del BSC.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ejecutarse con ONNX Runtime puede correr en CPU, con huella de memoria acorde a 500 MB (fp32) o 142 MB (int8) de pesos.
- GPU recomendadas: no se especifican; al ser sherpa-onnx, la ejecucion tipica es en CPU y no requiere GPU dedicada.
- Cabe en cualquier equipo de consumo, incluidas CPU de portatiles y Raspberry Pi, especialmente con la variante int8.
- Opciones de despliegue: sherpa-onnx (OfflineRecognizer.from_transducer, model_type="nemo_transducer"), ONNX Runtime; no se emplea vLLM, TGI, Ollama ni llama.cpp (no es un LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada; el ejemplo oficial usa num_threads=4.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / entrada | WER | Licencia | Formato |
|---|---|---|---|---|---|---|
| FABRA STT v1 ONNX (int8) | Conformer transducer | Catalan | chunks hasta 30 s | 5,23 % (FLEURS ca dev, propio) | CC BY 4.0 | ONNX / sherpa-onnx |
| palmaunai/fabra-stt-ca-conformer-transducer-large-v1 | Conformer transducer | Catalan | chunks hasta 30 s | 5,18 % (FLEURS ca dev, propio) | CC BY 4.0 | NeMo (.nemo) |
| projecte-aina/stt_ca-es_conformer_transducer_large | Conformer transducer | Catalan, espanol | no disponible | no disponible | CC BY 4.0 | no disponible |

La ventaja diferencial de la variante ONNX frente a los .nemo es la ausencia de PyTorch y NeMo como dependencia y la reduccion de tamano (142 MB en int8 frente a un .nemo de tamano no disponible). El modelo de Projecte AINA es bilingue ca-es, mientras que FABRA se orienta solo al catalan.

## Limitaciones y advertencias

- Salida en minusculas y sin puntuacion; para texto legible en produccion es necesario encadenar los modelos de `punct/` y `caps/`.
- Entrada limitada a audio mono a 16 kHz en chunks de hasta 30 s; audio de mayor duracion requiere segmentacion previa.
- Solo catalan; no se declara soporte de otros idiomas, incluido el castellano, pese a provenir de un modelo ca-es.
- Las cifras de WER son mediciones propias del autor y no oficiales; el benchmark oficial es el Catalan ASR Arena del BSC.
- Riesgo de errores en nombres propios, terminologia tecnica y acentos dialectales no documentado; el modelo base no reporta datos sobre sesgos.
- Restricciones de licencia: CC BY 4.0 obliga a atribuir a FABRA STT v1 (Unai Palma) y al modelo base de Projecte AINA/BSC; las carpetas `punct/` (MIT, Softcatala) y `caps/` (Apache-2.0, UMUTeam) mantienen sus licencias y creditos propios.
- La variante int8 pierde 0,10 puntos porcentuales de WER frente a fp32 segun la medicion propia del autor; evaluar el impacto antes de usarla en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palmaunai/fabra-stt-ca-v1-onnx
- Modelo base: https://huggingface.co/palmaunai/fabra-stt-ca-conformer-transducer-large-v1
- Modelo de puntuacion Softcatala: https://huggingface.co/softcatala/fullstop-catalan-punctuation-prediction
- Modelo de mayusculas y puntuacion UMUTeam: https://huggingface.co/UMUTeam/catalan_capitalization_punctuation_restoration_int8
- Catalan ASR Arena (BSC): https://huggingface.co/spaces/BSC-LT/CATALAN-ASR-ARENA
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- fabra-subs: https://github.com/unaipalma/fabra-subs
