# wq2012/univ_full_eres2conformer_large

## Resumen

`univ_full_eres2conformer_large` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo produce vectores de 256 dimensiones a partir de audio a 16 kHz, pensados para tareas de verificacion e identificacion de locutor mediante similitud coseno.

La arquitectura es un backbone ERes2Conformer en variante `large` con pooling temporal `catp` y un objetivo de entrenamiento Sub-Center ArcFace (K=3, scale=32, margin=0.3). El checkpoint cuenta con 31.834.352 parametros de inferencia (encoder mas cabeza de scoring, excluyendo pesos de clasificador solo de entrenamiento) y se entreno sobre un pool universal multi-corpus de 12.193 locutores y 972.254 utterances limpios procedentes de VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h, con aumentado MUSAN/RIR y perturbacion de velocidad.

Su relevancia es acotada: el propio autor lo archiva como checkpoint legacy/baseline del FlaxSpeaker Ablation Zoo, destinado a comparaciones de paper y compatibilidad con codigo existente, y recomienda para despliegues nuevos los modelos flagship de la coleccion principal. La licencia Apache 2.0 y la disponibilidad en SafeTensors, Msgpack y TFLite (int8/fp32) lo hacen util como referencia reproducible en pipelines de investigacion en JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`) con pooling temporal `catp` |
| Parametros totales | 31.834.352 de inferencia (31.906.992 en metadatos del Hub, incluyendo pesos de clasificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 180 frames (1,8 s) en exportaciones TFLite; inferencia JAX con mascara hasta 3000 frames (30 s) |
| Tipos de cuantizacion | float32 y int8 (exportaciones TFLite) |
| Idiomas soportados | no disponible (modelo de locutor, independiente del idioma; entrenado con corpus en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer `large` que procesa features de 80 dimensiones de Mel en escala logaritmica natural a 16 kHz, con VAD por energia a nivel de frame y CMVN. Sobre el encoder se aplica pooling temporal `catp` y se entrena con Sub-Center ArcFace (Deng et al. 2020) con K=3 subcentros, escala 32 y margen 0,3. La verificacion se realiza por similitud coseno sobre el embedding de 256 dimensiones. El frontend de audio es propio de FlaxSpeaker (`flaxspeaker.AudioFrontend`), no un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se ejecuto durante 93.000 pasos de gradiente con batch de 512 utterances, warmup de 2.000 pasos y semilla 42, equivalentes a unas 46,87 epocas sobre 12.193 locutores base y 972.254 utterances limpios expandidos con perturbacion de velocidad de 3 vias mas MUSAN/RIR. El modelo se entreno con recortes de longitud variable U(140, 200) frames y mascara de validez exacta. El autor documenta la reproducibilidad con huellas de perdida en paso 0 (11,7771 archivada, 11,781 con recortes variables) y una desviacion estandar entre semillas de 0,08-0,41 % absoluto en EER agrupada de 1 utterance, frente a una semivida de intervalo bootstrap del 95 % de aproximadamente 0,8 % en 8.000 ensayos.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones para verificacion (misma persona / persona distinta) e identificacion.
- Puntuacion por similitud coseno mediante la cabeza PFAS.
- Robustez multicorpus derivada del entrenamiento en VoxCeleb, CN-Celeb y LibriSpeech, con aumentado MUSAN y RIR.
- Inferencia en JAX/Flax con mascara de validez y secuencias de hasta 3000 frames (30 s).
- Exportacion a TFLite fp32 e int8 para despliegue en edge, con ventana fija de 1,8 s.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo: es un modelo de extraccion de features.
- No se documentan capacidades multilingues explicitas mas alla de los corpus de entrenamiento en ingles y chino.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de acceso: extraer el embedding de una utterance de consulta y compararlo por coseno con el embedding enrolado del usuario, con umbral calibrado sobre `eval_results.json`.
- Identificacion forense o de investigacion sobre grabaciones cortas: el modelo funciona con ventanas de hasta 30 s en JAX y 1,8 s en TFLite, util para segmentar y agrupar locutores en material de archivo.
- Agrupacion y diarizacion como bloque de embeddings: integrar el extractor dentro de un pipeline de clustering (por ejemplo, agglomerative clustering o spectral clustering) para separar locutores en reuniones o llamadas.
- Control de calidad en call centers: puntuar similitud entre la voz del agente registrado y la voz de las llamadas para detectar suplantaciones.
- Deteccion de fraude o locutor unico en locuciones sinteticas: comparar la consistencia de embeddings entre segmentos para detectar cambios anomales de locutor.
- Linea base reproducible para investigacion: el checkpoint forma parte del FlaxSpeaker Ablation Zoo, por lo que es adecuado como referencia en comparativas de paper y para validar reimplementaciones de ERes2Conformer.
- Despliegue en dispositivos: los ficheros `model_int8.tflite` y `model_fp32.tflite` permiten ejecutar el encoder en moviles o sistemas embebidos con ventana fija de 1,8 s, por ejemplo en cerraduras inteligentes o terminales de acceso.

## Benchmarks y rendimiento

El repositorio incluye `eval_results.json` con metricas de evaluacion multidominio (EER de 1 y 3 utterances, minDCF, ROC-AUC, intervalos bootstrap al 95 % y subconjunto VoxCeleb1-O de 10 locutores), pero los valores numericos concretos no se detallan en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para un modelo de 31,9 M de parametros (unos 128 MB de pesos) mas activaciones; las exportaciones TFLite int8 ocupan aproximadamente entre 30 y 40 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) sirve con holgura; tambien CPU en JAX, dado el reducido tamano del modelo.
- Cabe en consumer GPU: si, y tambien en CPU y dispositivos moviles mediante TFLite.
- Opciones de despliegue: JAX/Flax (via paquete `flaxspeaker`), TensorFlow Lite (runtime TFLite para fp32/int8) y conversion ONNX no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada; el encoder TFLite opera sobre ventanas fijas de 180 frames (1,8 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_large` | 31,8 M (inferencia) | hasta 30 s en JAX; 1,8 s fijo en TFLite | ERes2Conformer `large` + CATP | Apache 2.0 | Hugging Face, PyPI `flaxspeaker` |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | no disponible | no disponible | ERes2Conformer XL adaptado a diarizacion | no disponible | Hugging Face (flagship recomendado por el autor) |
| `wq2012/univ_full_eres2conformer_base_diar` | no disponible | no disponible | ERes2Conformer base adaptado a diarizacion | no disponible | Hugging Face (flagship recomendado por el autor) |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | no disponible | no disponible | ERes2Conformer XL adaptado a VoxCeleb2 + diarizacion | no disponible | Hugging Face (flagship recomendado por el autor) |

Los modelos comparables disponibles dentro del propio ecosistema FlaxSpeaker no publican en la informacion proporcionada sus parametros ni metricas; el autor recomienda explicitamente los tres flagships anteriores para despliegues nuevos frente a este checkpoint legacy.

## Limitaciones y advertencias

- Checkpoint legacy: el autor lo archiva como baseline del Ablation Zoo y recomienda los modelos `xl_diar_adapt`, `xl_vox2_diar` o `base_diar` para produccion.
- No es un producto oficial soportado por Google; es una reimplementacion comunitaria en JAX/Flax.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: los consumidores deben usar `flaxspeaker.AudioFrontend` (80-dim natural-log Mel a 16 kHz, VAD por energia, CMVN), lo que complica la integracion con pipelines estandar.
- Las exportaciones TFLite tienen ventana fija de 180 frames sin mascara de validez, por lo que no reproducen las metricas de JAX con secuencias largas.
- Las metricas archivadas se obtuvieron con inferencia JAX enmascarada de hasta 3000 frames; los intervalos bootstrap al 95 % (~0,8 % de semivida en 8.000 ensayos) y la desviacion entre semillas (0,08-0,41 %) deben tenerse en cuenta al comparar contra otros modelos.
- Solo se documentan corpus en ingles y chino; el comportamiento en otros idiomas no esta evaluado.
- No hay informacion sobre sesgos demograficos, acento o calidad de canal en la model card proporcionada.
- No apto para generacion de texto, agentes ni tool calling: cualquier uso fuera de extraccion de embeddings no esta soportado.
- Riesgo de interpretacion erronea de umbrales de coseno si no se recalibran sobre los datos del usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_large
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion FlaxSpeaker principal: https://huggingface.co/collections/wq2012/flaxspeaker
- Flagship recomendado XL diar adapt: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Flagship recomendado XL Vox2 diar: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Flagship recomendado base diar: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
