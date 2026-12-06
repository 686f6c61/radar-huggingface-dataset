# wq2012/univ_full_eres2conformer_v2_large

## Resumen

`univ_full_eres2conformer_v2_large` es un extractor de embeddings de locutor (speaker embeddings) implementado en JAX/Flax y publicado por el autor `wq2012` dentro del proyecto FlaxSpeaker. No se trata de un modelo de lenguaje generativo, sino de un sistema de verificacion y reconocimiento de locutor: recibe audio y produce un vector de 256 dimensiones que representa la identidad vocal de la persona, de modo que dos audios del mismo hablante quedan proximos en el espacio de embeddings y dos audios de hablantes distintos quedan alejados. El checkpoint se entrenó desde cero reimplementando únicamente a partir de papers publicados (GE2E, Dr-Vectors, ATP y PFAS), sin código ni datos propietarios.

La arquitectura es un backbone `eres2conformer` en variante `large` con pooling temporal atencional (`catp`) y un objetivo de entrenamiento Sub-Center ArcFace (K=3, scale=32, margin=0.32). El modelo de inferencia (encoder más cabezas de scoring) tiene 36.324.302 parámetros y genera embeddings de 256 dimensiones. Se entrenó sobre un pool multilingüe y multidominio de 12.193 hablantes y 1.708.852 enunciados limpios procedentes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con aumentación MUSAN/RIR y perturbación de velocidad a tres vías.

Su relevancia actual radica en que es un checkpoint abierto (Apache 2.0) que cubre simultáneamente dominios de inglés y chino con un rendimiento de estado del arte en EER, y que además se distribuye con exports TFLite (FP32 e INT8) del encoder para despliegue en dispositivos, algo poco habitual en modelos de verificación de locutor. La ventana de contexto de audio es de hasta 3000 frames (30 s) en inferencia JAX completa, mientras que los exports TFLite usan una ventana fija de 180 frames (1,8 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `eres2conformer` (variante `large`), backbone conformer con pooling temporal atencional `catp` |
| Parametros totales | 36.324.302 (encoder + cabezas de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 3000 frames (~30 s) en inferencia JAX con máscara; 180 frames (1,8 s) fijos en exports TFLite |
| Tipos de cuantizacion | FP32 e INT8 (exports TFLite del encoder); pesos principales en safetensors sin cuantizar |
| Idiomas soportados | no disponible de forma explícita; entrenado con corpus en inglés (VoxCeleb, LibriSpeech) y chino (CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, `flax_model.msgpack`, `model_fp32.tflite`, `model_int8.tflite` |
| Dimension del embedding | 256 |
| Objetivo de entrenamiento | Sub-Center ArcFace (K=3, scale=32, margin=0.32) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel natural-log de 80 dimensiones a 16000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Pasos de entrenamiento | 162.000 pasos, batch 512, warmup 2500, seed 42 (~46,74 epocas) |

## Arquitectura y entrenamiento

El backbone es un conformer `eres2conformer` en tamaño `large`, una arquitectura que combina bloques de auto-atencion con convoluciones para capturar dependencias locales y globales en la secuencia de features acusticas. Sobre la salida del encoder se aplica un pooling temporal atencional `catp` (adaptado de un paper de identificación de idioma) que agrega la informacion a lo largo del tiempo en un vector de 256 dimensiones. La funcion de perdida es Sub-Center ArcFace con K=3 subcentros por clase, escala 32 y margen 0,32, un esquema que fuerza separacion angular entre identidades y mejora la discriminacion en verificacion.

El entrenamiento se realizó sobre un pool universal multidominio de 12.193 hablantes y 1.708.852 enunciados limpios, expandidos mediante perturbación de velocidad a tres vías y aumentación con MUSAN y RIR. Se usaron crops de longitud variable `U(140, 200)` frames con máscara de validez exacta, y se documenta un fingerprint de pérdida en el paso 0 (11,7756 archivado frente a 11,7803 con el código actual, coincidencia `variable_approx`). El checkpoint se entrenó en TPU con `bfloat16` y se valida en CPU `float32` con una desviación de 0,0047 en la pérdida del paso 0. La reproducibilidad se documenta con desviaciones estándar entre semillas de 0,08-0,41 % absoluto en EER agrupado de 1-utt, y un intervalo de confianza bootstrap del 95 % de aproximadamente 0,8 % en 8.000 ensayos.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio.
- Verificacion de locutor (1:1) mediante similitud coseno entre embeddings.
- Reconocimiento de locutor (1:N) por comparacion contra una galeria de embeddings.
- Agrupacion y diarizacion de hablantes como paso base (los embeddings sirven para clustering).
- Robustez multidominio: entrenado con ingles (VoxCeleb, LibriSpeech) y chino (CN-Celeb), con aumentación de ruido y reverberacion.
- Procesamiento de audio de hasta 30 s en inferencia JAX completa.
- Despliegue en dispositivo mediante exports TFLite FP32 e INT8 del encoder con ventana fija de 1,8 s.
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: cubre ingles y chino en entrenamiento; no se documenta una lista cerrada de idiomas.
- Capacidades especiales: VAD por energia integrado en el frontend, CMVN, y cabezas GE2E/Dr-Vector/PFAS incluidas en los pesos.

## Casos de uso

- Verificacion biométrica por voz en autenticacion telefónica: el modelo compara el embedding de una frase de enrolamiento con el de una frase de prueba usando similitud coseno, con EER de estado del arte en VoxCeleb1-O (0,66 % en JAX completo), lo que lo hace adecuado para control de acceso con segundo factor.
- Diarizacion de reuniones y transcripciones: extraer embeddings por segmento y agruparlos con clustering (por ejemplo, k-means o agglomerative) para asignar hablantes a cada turno en actas automáticas, aprovechando la ventana de hasta 30 s.
- Deteccion de fraude y suplantacion en call centers: comparar la voz del interlocutor contra una galeria de clientes legitimos para marcar posibles suplantaciones, apoyandose en la robustez multidominio del entrenamiento con MUSAN/RIR.
- Indexacion y busqueda por voz en archivos de audio: generar embeddings de todos los hablantes de un archivo y construir un índice vectorial para recuperar fragmentos por identidad vocal, útil en archivos periodísticos o judiciales.
- Personalización de asistentes de voz en dispositivo: usar el export TFLite INT8 (36 M parámetros, ventana de 1,8 s) para verificar al usuario en moviles o dispositivos embebidos sin enviar audio a la nube, con EER medido de 2,14 % en el recorte central de 180 frames.
- Control de calidad de datasets de voz: detectar hablantes duplicados o mal etiquetados en corpus de entrenamiento comparando embeddings entre enunciados, con umbrales calibrados a partir de las métricas EER y minDCF publicadas.
- Verificacion en plataformas de banca por voz: enrolar al cliente con varias frases y puntuar cada llamada con `model.verify`, usando el scorer coseno y las cabezas PFAS incluidas en el checkpoint.

## Benchmarks y rendimiento

Los datos disponibles en la model card se limitan a métricas de verificación de locutor. No se han publicado resultados de MMLU, HumanEval ni GSM8K porque el modelo no es generativo.

| Benchmark | Metrica | Resultado |
|---|---|---|
| VoxCeleb1-O (JAX, secuencia completa con máscara) | EER 1-utt | 0,66 % |
| VoxCeleb1-O (TFLite FP32, recorte central 180 frames, 37.611 trials) | EER 1-utt | 2,11 % |
| VoxCeleb1-O (TFLite INT8, recorte central 180 frames) | EER 1-utt | 2,14 % |
| Fidelidad coseno FP32 vs INT8 (entradas de 180 frames) | media cos | 0,999355 |
| Fidelidad coseno TFLite vs JAX (entradas de 180 frames) | cos minimo | >= 0,9999 |
| Reproducibilidad entre semillas 0-2 (EER agrupado 1-utt) | desviacion estandar | 0,08-0,41 % absoluto |
| Intervalo bootstrap 95 % (8.000 trials) | semiancho | ~0,8 % |

Las métricas completas de EER 1-utt y 3-utt, minDCF, ROC-AUC e intervalos bootstrap por dominio estan en `eval_results.json` del repositorio. No se dispone de la tabla desglosada por corpus en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en safetensors ocupa 0,5 GB en el repositorio; en FP32 los 36,3 M parámetros suponen aproximadamente 145 MB de pesos, con overhead adicional de activaciones segun la longitud de audio (hasta 3000 frames).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequeños en FP32; A100/H100 no son necesarias para inferencia, solo para reentrenamiento a gran escala.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU para audio corto.
- Despliegue: `flaxspeaker >= 0.8.0` (API `load_pretrained`, `extract_embedding`, `verify`), JAX/Flax nativo, y exports TFLite (`model_fp32.tflite`, `model_int8.tflite`) para movil y edge con entrada fija `[1, 180, 80]` -> `[1, 256]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; el coste dominante es el frontend Mel + VAD y el encoder conformer sobre la ventana de audio, y los exports TFLite están pensados para inferencia de baja latencia en dispositivo con ventanas de 1,8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_v2_large` (este) | 36,3 M | hasta 30 s (JAX), 1,8 s (TFLite) | 256 | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (SpeechBrain, `spkrec-ecapa-voxceleb`) | ~20 M (aprox.) | variable, tipicamente 3 s | 192 | Apache 2.0 | Hugging Face |
| WavLM-Large SV (fine-tune) | ~300 M (aprox.) | variable | 512 | MIT / CC (segun checkpoint) | Hugging Face |
| WeSpeaker ResNet (VoxCeleb) | variable segun variante | variable | 256 | Apache 2.0 | PyPI + Hugging Face |

Los datos de parámetros y dimensiones de los modelos comparados no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards. La comparativa de rendimiento EER entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un producto oficial de Google: el autor lo declara explícitamente; es una reimplementación desde cero basada en papers.
- El EER de 0,66 % corresponde a inferencia JAX con secuencia completa y máscara; los exports TFLite con recorte central de 180 frames degradan a 2,11 % (FP32) y 2,14 % (INT8), por lo que el despliegue en dispositivo pierde precision.
- La ventana TFLite es fija de 1,8 s y sin máscara, lo que puede descartar informacion en audios mas largos.
- Sesgos conocidos: el entrenamiento se limita a VoxCeleb (mayoritariamente celebridades en ingles), CN-Celeb (chino) y LibriSpeech (lectura en ingles); el rendimiento puede degradarse en acentos, edades, condiciones de grabacion o idiomas no representados.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos/negativos en la verificacion, con impacto directo en seguridad si se usa como factor unico de autenticacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los corpus de entrenamiento originales (VoxCeleb, CN-Celeb, LibriSpeech) si se redistribuyen derivados.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; requiere la libreria `flaxspeaker` y su pipeline especifico, lo que complica la integracion con ecosistemas estandar.
- La reproducibilidad exacta depende del pipeline de crops variables; el autor documenta pequenas desviaciones entre el código archivado y el actual.
- No se documenta una lista cerrada de idiomas soportados ni evaluaciones fuera de los corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_large
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
