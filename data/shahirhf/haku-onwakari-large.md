# ShahirHF/haku-onwakari-large

## Resumen

Haku Onwakari Large es un modelo de reconocimiento fonético multilingüe desarrollado por ShahirHF que transcribe audio directamente al Alfabeto Fonético Internacional (IPA) sin necesidad de indicar el idioma de entrada. Está construido sobre el backbone podado de `facebook/omniASR-W2V-3B` (1.250 millones de parámetros activos) y añade una cabeza Conformer CTC de 8 capas con 80,63 millones de parámetros y un vocabulario de 552 tokens IPA, alcanzando 1.330 millones de parámetros activos totales.

El modelo forma parte de la familia Haku Onwakari, junto con la variante Small basada en EmbeddingGemma 2. Resuelve el problema de la transcripción fonética universal: en lugar de depender de un sistema de reconocimiento de voz orientado a texto ortográfico, produce secuencias de fonemas IPA que pueden usarse para análisis lingüístico, evaluación de pronunciación o síntesis de voz. Su enfoque es agnóstico al idioma, sin prompts por lengua.

Se distribuye en dos checkpoints cuantizados bajo licencia Apache-2.0: una variante NF4 de 750 MB para GPU CUDA con bitsandbytes y una variante INT8 de 1,34 GB que funciona en CPU y GPU sin dependencias adicionales. Según la model card, alcanza 85× tiempo real en una NVIDIA T4 con NF4 y 77× con INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone W2V podado (24 capas) + cabeza Conformer CTC (8 capas) |
| Parametros totales | 1.330 millones activos (1.250 M backbone + 80,63 M cabeza) |
| Parametros activos | 1.330 millones (no es MoE) |
| Longitud de contexto | No disponible (audio en chunks de hasta 20 s; 50 frames/s) |
| Tipos de cuantizacion | NF4 4-bit (tronco) + INT8 (cabeza); INT8 puro (tronco y cabeza) |
| Idiomas soportados | Multilingüe agnóstico al idioma; entrenado con en, es, hi, fr, nl, pt, it, pl entre otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`slim_teacher_bnb_nf4_int8h.safetensors`, `slim_teacher_int8_all.safetensors`) |

## Arquitectura y entrenamiento

El modelo combina un backbone de representación de voz derivado de `facebook/omniASR-W2V-3B`, podado a 24 capas y 1.250 millones de parámetros activos, con una cabeza Conformer CTC de 8 capas y 80,63 millones de parámetros. La cabeza proyecta a un vocabulario de 552 tokens IPA y opera a 50 frames por segundo. La decodificación es CTC greedy sobre logits, lo que permite inferencia por lotes y streaming por chunks de audio de hasta 20 segundos.

El entrenamiento se realizó exclusivamente con datos de voz bajo licencias CC BY 4.0 y CC0 1.0, sin datos CC BY-SA ni CC BY-NC, según la model card. Las ocho corpora utilizadas son `facebook/multilingual_librispeech`, `MushanW/GLOBE`, `ai4bharat/IndicVoices`, `google/fleurs`, `facebook/voxpopuli`, `openslr/librispeech_asr`, `ai4bharat/Kathbath` y `facebook/omnilingual-asr-corpus`. No se detalla el número total de tokens de audio ni si hubo etapas de RLHF o DPO; la model card no menciona tales etapas, coherente con una tarea de reconocimiento fonético supervisado con CTC. La innovación principal es la cuantización agresiva con pérdida mínima: la variante NF4 presenta una diferencia de PFER de +0,01 a +0,22 pp frente a FP16, y la INT8 una diferencia máxima de 0,06 pp en 14 benchmarks.

## Capacidades

- Reconocimiento fonético multilingüe agnóstico al idioma: transcribe audio a secuencias de fonemas IPA sin prompt de idioma.
- Transcripción de voz a IPA con vocabulario de 552 tokens y resolución de 50 frames/s.
- Procesamiento por lotes de audio de 16 kHz mono, con chunking para audios superiores a 20 s.
- Inferencia en CPU y GPU: la variante INT8 funciona sin bitsandbytes; la NF4 requiere CUDA y bitsandbytes.
- Decodificación CTC greedy integrada (`decode_ctc_greedy`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado de reconocimiento fonético, no un LLM generativo.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Evaluación de pronunciación en aprendizaje de idiomas: el modelo produce la secuencia IPA del audio del estudiante, que puede compararse con la transcripción de referencia para calcular distancias fonéticas y generar retroalimentación concreta sobre fonemas mal pronunciados.
- Análisis lingüístico y fonológico: investigadores pueden transcribir corpus de habla en múltiples idiomas a IPA de forma automática, facilitando estudios comparativos de inventarios fonéticos y procesos fonológicos sin anotación manual.
- Preprocesamiento para síntesis de voz (TTS): la salida IPA sirve como entrada fonética para sistemas TTS que requieren secuencias de fonemas, evitando la conversión ortografía-a-fonema específica por idioma.
- Búsqueda y recuperación por pronunciación: indexar audio por su representación fonética permite búsquedas que toleran variaciones ortográficas o de acento entre idiomas.
- Subtitulado fonético y accesibilidad: generar transcripciones IPA para herramientas de enseñanza de fonética o para sistemas de lectura que necesitan la pronunciación real del habla.
- Investigación en reconocimiento de voz de bajos recursos: al ser agnóstico al idioma y entrenado con corpora abiertas, puede aplicarse a lenguas sin sistema ortográfico estandarizado o con pocos datos transcritos.
- Detección de acento y variación dialectal: comparar las secuencias IPA producidas para un mismo texto entre hablantes permite cuantificar diferencias fonéticas sistemáticas.

## Benchmarks y rendimiento

Resultados de PFER (PanPhon Phone Error Rate, %; menor es mejor) en el conjunto oficial PRiSM de 5 datasets (31.454 enunciados, 1.089.692 fonemas de referencia):

| Modelo | Licencia | Comercial | Tamano | PR-vox | PR-tsm | PR-arc | PR-saa | PR-drc |
|---|---|---|:---:|---:|---:|---:|---:|---:|
| Haku Onwakari Large (int8_all) | Apache-2.0 | Sí | 1,34 GB | 13,85 | 22,32 | 10,92 | 9,03 | 17,45 |
| Haku Onwakari Large (bnb_nf4) | Apache-2.0 | Sí | 750 MB | 13,87 | 22,39 | 10,95 | 9,04 | 17,62 |
| Haku Onwakari Small (b=0) | CC-BY-SA-4.0 | Sí (SA) | 726 MB | 13,84 | 24,31 | 11,43 | 9,52 | 19,27 |
| W2V2P-XLSR53 | Apache-2.0 | Sí | 1,26 GB | 13,89 | 22,93 | 11,38 | 8,98 | 17,60 |
| POWSM-CTC (`<eng>`) | CC-BY-4.0 | Sí | 1,70 GB | 15,3 (pub) | 32,2 (pub) | 10,34 | 9,25 (LF) | 18,1 (pub) |
| ZIPA-Large-CCBY | CC-BY-4.0 | Sí | 310 MB int8 | 17,0 (pub) | 23,7 (pub) | 9,7 (pub) | 9,0 (pub) | 18,0 (pub) |
| POWSM (AR S2T) | CC-BY-4.0 | Sí | 1,37 GB | 17,1 (pub) | — | 11,3 (pub) | 27,6 (pub) | 17,1 (pub) |
| ZIPA-Large-NS | CC-BY-NC-SA-4.0 | No | 310 MB int8 | 17,1 (pub) | 23,1 (pub) | 9,7 (pub) | 8,9 (pub) | 16,8 (pub) |
| PhoneticXeus | CC-BY-NC-SA-4.0 | No | 2,30 GB | 14,4 (pub) | 21,9 (pub) | 9,9 (pub) | 8,5 (pub) | 16,8 (pub) |

La model card indica que las filas marcadas como "pub" provienen de publicaciones y no de una reevaluación directa, y que las diferencias de partición en PR-arc y PR-tsm impiden comparaciones estrictas con las filas evaluadas en vivo. También se reportan intervalos de confianza bootstrap del 95% con 2.000 remuestreos para comparaciones pareadas (por ejemplo, Large int8_all − W2V2P en PR-vox: −0,04 [−0,50, ...]), aunque el texto proporcionado está truncado.

## Requisitos de hardware

- VRAM estimada: 1,47 GB pico para la variante NF4 (750 MB de pesos) y 2,03 GB pico para la variante INT8 (1,34 GB de pesos).
- GPU recomendadas: NVIDIA T4 es la referencia de la model card (85× tiempo real con NF4, 77× con INT8); cualquier GPU CUDA con más de 2 GB de VRAM es suficiente. A100 y H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Despliegue: PyTorch puro para INT8 (CPU o GPU, sin bitsandbytes); bitsandbytes + CUDA para NF4. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo CTC de reconocimiento fonético, no un LLM generativo.
- Latencia y throughput: 85× tiempo real en T4 con NF4 y 77× con INT8, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | PFER medio (PRiSM) | Licencia | Comercial |
|---|---|---|---|---|---|
| Haku Onwakari Large | 1,33 B activos | chunks de 20 s | ~14,7 (media 5 datasets) | Apache-2.0 | Sí |
| W2V2P-XLSR53 | ~1,26 GB pesos | no especificado | ~14,9 | Apache-2.0 | Sí |
| POWSM-CTC | 1,70 GB pesos | long-form con prompt | ~17,0 (pub) | CC-BY-4.0 | Sí |
| ZIPA-Large-CCBY | 310 MB int8 | no especificado | ~15,5 (pub) | CC-BY-4.0 | Sí |
| PhoneticXeus | 2,30 GB pesos | no especificado | ~14,3 (pub) | CC-BY-NC-SA-4.0 | No |

Haku Onwakari Large se sitúa en la banda alta de precisión entre los modelos de reconocimiento fonético abiertos, con la ventaja de ser agnóstico al idioma (sin prompt) y de usar una licencia Apache-2.0 plenamente permisiva para uso comercial, frente a alternativas con licencias CC-BY-NC-SA como PhoneticXeus o ZIPA-Large-NS.

## Limitaciones y advertencias

- El modelo es especializado en reconocimiento fonético: no genera texto ortográfico, no responde a instrucciones y no soporta tool calling ni razonamiento.
- La ventana de audio práctica es de 20 s por chunk; audios más largos requieren segmentación manual, lo que puede introducir errores en fronteras de chunk.
- El rendimiento depende de la calidad del audio de entrada (16 kHz mono); no se documentan robustez frente a ruido, reverberación o codecs de telefonía.
- La cobertura de idiomas se limita a los ocho idiomas de entrenamiento (en, es, hi, fr, nl, pt, it, pl) y a las lenguas presentes en las corpora utilizadas; para idiomas no vistos el rendimiento no está garantizado.
- La variante NF4 requiere CUDA y bitsandbytes, lo que limita su despliegue en entornos sin GPU NVIDIA.
- Riesgo de alucinación fonética: en segmentos con habla solapada, silencios largos o ruido, la decodificación CTC puede producir secuencias de fonemas espurias.
- No se han publicado análisis de sesgos por variedad dialectal o de género en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las licencias de las corpora de entrenamiento (todas CC BY 4.0 o CC0 1.0 según la model card) y los ficheros LICENCES.md y NOTICE del repositorio.
- El modelo fue creado el 1 de diciembre de 2026 y cuenta con 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShahirHF/haku-onwakari-large
- Variante Small: https://huggingface.co/ShahirHF/haku-onwakari-small
- Proyecto Haku Kikiwake: https://github.com/shershah1024/haku-kikiwake
- Modelo base: https://huggingface.co/facebook/omniASR-W2V-3B
- Modelo base SSL: https://huggingface.co/ylacombe/omniASR_W2V_3B_SSL
- W2V2P-XLSR53: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- POWSM-CTC: https://huggingface.co/espnet/powsm_ctc
- POWSM: https://huggingface.co/espnet/powsm
- ZIPA-Large-CCBY: https://huggingface.co/anyspeech/zipa-large-crctc-500k
- ZIPA-Large-NS: https://huggingface.co/anyspeech/zipa-large-crctc-ns-800k
- PhoneticXeus: https://huggingface.co/changelinglab/PhoneticXeus
- Corpus multilingual_librispeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Corpus GLOBE: https://huggingface.co/datasets/MushanW/GLOBE
- Corpus IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Corpus FLEURS: https://huggingface.co/datasets/google/fleurs
- Corpus VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Corpus LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Corpus Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Corpus omnilingual-asr-corpus: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
