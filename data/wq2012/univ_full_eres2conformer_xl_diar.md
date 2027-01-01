# wq2012/univ_full_eres2conformer_xl_diar

## Resumen

`univ_full_eres2conformer_xl_diar` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el autor de Hugging Face wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone ERes2Conformer en configuracion XL con un pooling temporal de tipo CArT (concatenacion de attention temporal) y un objetivo de entrenamiento Sub-Center ArcFace, produciendo embeddings de 256 dimensiones comparables mediante similitud coseno.

Con 64,4 millones de parametros de inferencia y un presupuesto de entrenamiento de 162.000 pasos sobre 24.110 locutores y 2,48 millones de enunciados limpios procedentes de siete corpus (VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), el checkpoint esta orientado a tareas de verificacion e identificacion de locutor y segmentacion de hablantes (diarizacion). Su relevancia actual radica en que ofrece una alternativa open source completa (codigo, pesos en safetensors/msgpack/TFLite, licencia Apache 2.0) a implementaciones propietarias de reconocimiento de locutor, con trazabilidad de reproducibilidad documentada.

El autor lo archiva como checkpoint legacy/baseline dentro de la coleccion FlaxSpeaker Ablation Zoo para comparaciones de linea base del articulo; para despliegues nuevos recomienda usar las variantes flagship de la coleccion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (backbone conformer con atencion por resonancia) en variante XL, con pooling temporal CArT y cabeza de scoring coseno |
| Parametros totales | 64.485.852 (metadatos del Hub); 64.376.300 de parametros de inferencia (encoder + cabeza de scoring, excluyendo clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa segmentos de audio variable; entrenado con recortes de 80 a 220 tramas) |
| Tipos de cuantizacion | fp32 y int8 (exportaciones `model_fp32.tflite` y `model_int8.tflite`); pesos nativos en safetensors y Flax msgpack |
| Idiomas soportados | no disponible (es un modelo acustico de locutor, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), Flax msgpack (`flax_model.msgpack`), TFLite fp32 e int8 |

## Arquitectura y entrenamiento

El modelo emplea un backbone ERes2Conformer de tamano XL (familia conformer con atencion por resonancia, pensada para capturar informacion global y local de la voz) seguido de un pooling temporal CArT que agrega las tramas en una representacion de locutor de 256 dimensiones. La cabeza de entrenamiento es Sub-Center ArcFace (Deng et al. 2020) con K=3 subcentros, escala 32 y margen 0,32, mientras que la verificacion en inferencia se realiza por similitud coseno. El frontend de audio es un Mel logaritmico natural de 80 dimensiones a 16 kHz con VAD por energia a nivel de trama y CMVN (gestionado por `flaxspeaker.AudioFrontend`, no por un `AutoFeatureExtractor` estandar de Hugging Face).

El entrenamiento se realizo durante 162.000 pasos con lote de 512 enunciados (unas 32,19 epocas, semilla 42) sobre 24.110 locutores y 2.481.542 enunciados limpios procedentes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales con solapamiento restado), ampliados con perturbacion de velocidad en 3 vias y aumentos MUSAN/RIR, sin solapamiento de locutores con los conjuntos de evaluacion. El checkpoint se entreno con recortes de longitud variable U(80, 220) tramas y mascara de validez exacta; el autor documenta la huella de la perdida en el paso 0 (12,4283 archivado frente a 12,4294 con recortes variables en CPU float32, diferencia de 0,0011) como garantia de reproducibilidad. La desviacion estandar entre semillas del EER agrupado a 1 enunciado es de 0,08 a 0,41 puntos absolutos, frente a una semianchura del intervalo bootstrap del 95 % de aproximadamente 0,8 puntos con 8.000 ensayos.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones para verificacion (mismo locutor o distinto) mediante similitud coseno.
- Reconocimiento e identificacion de locutor contra una galeria de voces registradas.
- Segmentacion de hablantes (diarizacion) en audio conversacional, segun el sufijo `_diar` y el corpus de entrenamiento con turnos solapados restados.
- Evaluacion con metricas estandar de la tarea: EER a 1 y 3 enunciados, minDCF y ROC-AUC.
- Ejecucion en tres formatos de despliegue: JAX/Flax nativo, SafeTensors portable y TFLite (fp32 e int8) via `jax2tf`.
- Sin capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo de extraccion de caracteristicas acusticas.
- Capacidades multilingues no documentadas explicitamente; el entrenamiento incluye corpus en ingles (VoxCeleb, LibriSpeech, Fisher, AMI, ICSI, CallHome) y chino (CN-Celeb), lo que sugiere cobertura de ambos idiomas, aunque la model card no publica una lista de idiomas.

## Casos de uso

- Verificacion biometrica de voz en acceso a sistemas: extraer el embedding del audio entrante y compararlo por coseno con la plantilla del usuario registrado; la salida de 256 dimensiones y la cabeza ArcFace estan disenadas especificamente para esta tarea.
- Diarizacion de reuniones y transcripciones: generar embeddings por segmento y agruparlos para etiquetar quien habla en grabaciones de AMI, ICSI o call centers, tarea para la que el modelo se entreno con corpus conversacionales.
- Autenticacion antifraude en banca telefonica: comparar la voz del llamante con la voz enrolada en llamadas previas para detectar suplantacion, usando el EER y el minDCF publicados en `eval_results.json` como referencia de umbral.
- Control de calidad de datasets de habla: deduplicar locutores entre particiones de entrenamiento y validacion calculando la similitud coseno entre embeddings y fijando un umbral de EER.
- Indexado y busqueda de archivos de audio: convertir horas de grabaciones en embeddings y construir un indice vectorial para recuperar fragmentos de un locutor concreto.
- Despliegue en dispositivo: usar las exportaciones TFLite int8 en moviles o sistemas embebidos para verificacion de voz offline sin dependencia de la nube.
- Evaluacion comparativa de investigacion: servir como linea base reproducible en estudios de reconocimiento de locutor, dado que el autor documenta semillas, huellas de perdida y resultados archivados.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card referencia un archivo `eval_results.json` con metricas multi-dominio (EER a 1 y 3 enunciados, minDCF, ROC-AUC, intervalos bootstrap del 95 % y subconjunto VoxCeleb1-O de 10 locutores), pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,25 GB para 64,4 millones de parametros, mas el estado de activaciones, que depende del segmento de audio procesado; probablemente cabe con holgura por debajo de 2 GB.
- VRAM estimada en int8 (TFLite): aproximadamente 0,07 GB de pesos, mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria para inferencia; en entrenamiento no se dispone de datos, aunque el checkpoint se entreno en TPU en bfloat16 segun las notas de reproducibilidad.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 4 GB o mas (GTX 1650, RTX 3060, RTX 4090), y en CPU mediante JAX o TFLite, con la salvedad de que el model card documenta una sonda CPU float32 usada para reproducir la perdida del paso 0.
- Opciones de despliegue: `flaxspeaker` (paquete PyPI oficial), JAX/Flax con carga de `flax_model.msgpack` o `model.safetensors`, y TFLite via `jax2tf` para movil y edge. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_xl_diar` (este) | 64,4 M | Embedding de 256 dim | VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI, CallHome (24.110 locutores) | Apache 2.0 | Hugging Face, TFLite, Flax |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | no disponible | Embedding | Variante flagship recomendada por el autor | no disponible | Hugging Face |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | no disponible | Embedding | Variante flagship centrada en VoxCeleb2 | no disponible | Hugging Face |
| `wq2012/univ_full_eres2conformer_base_diar` | no disponible | Embedding | Variante flagship de tamano base | no disponible | Hugging Face |

No hay en la informacion proporcionada resultados de benchmarks que permitan comparar el rendimiento numerico con estos u otros modelos de la misma categoria (por ejemplo, los checkpoints oficiales de ERes2Conformer del toolkit WeSpeaker), por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint legacy/baseline archivado en el Ablation Zoo; el propio autor recomienda las variantes flagship para despliegues nuevos en produccion.
- Sesgos no documentados: no se publica analisis de sesgo por genero, edad, acento o canal; el entrenamiento esta dominado por corpus en ingles y chino.
- Riesgo de degradacion fuera de dominio: el audio limpio de los corpus de entrenamiento puede no representar condiciones de ruido severo, telefono o reverberacion no vistas en MUSAN/RIR.
- La frontera de decision depende de la similitud coseno y de umbrales calibrados; sin recalibrar en el dominio objetivo, las tasas de falsa aceptacion y falso rechazo pueden desplazarse respecto a las metricas publicadas.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: usar `flaxspeaker.AudioFrontend` con el VAD y CMVN configurados, o los resultados diferiran.
- Proteccion de datos: los embeddings de voz son datos biometricos; su almacenamiento y uso estan sujetos al RGPD en la Union Europea y requieren consentimiento explicito.
- A nivel de licencia, Apache 2.0 permite uso comercial, pero el autor advierte de que no es un producto oficialmente soportado por Google.
- Reproducibilidad en hardware distinto: las notas reportan diferencias de perdida de bfloat16 en TPU frente a float32 en CPU; conviene validar metricas tras el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Articulo del modelo (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
