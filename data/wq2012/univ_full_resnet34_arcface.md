# wq2012/univ_full_resnet34_arcface

## Resumen

`univ_full_resnet34_arcface` es un modelo de extraccion de embeddings de hablante (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de locutor. El modelo combina un backbone ResNet-34 de tamano "large" con pooling temporal de tipo estadistico y una funcion de perdida ArcFace, y produce vectores de 256 dimensiones comparables mediante similitud coseno. Resuelve el problema de verificar o identificar quien habla en un audio, generando representaciones robustas independientes del contenido linguistico.

Con 24.551.472 parametros de inferencia (24.589.488 en los metadatos del Hub, incluyendo pesos de clasificacion solo de entrenamiento) y un repositorio de 0,4 GB, es un modelo de tamano medio disenado para ejecutarse en CPU, GPU o aceleradores moviles. Se entreno sobre un corpus universal abierto de 12.193 hablantes y 464.557 utterances limpios procedentes de VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h, con aumento de datos MUSAN/RIR y perturbacion de velocidad.

Su relevancia actual es doble: por un lado sirve como checkpoint de referencia para comparaciones de ablacion del paper asociado (archivado en la FlaxSpeaker Ablation Zoo); por otro, su naturaleza Apache-2.0, sus exportaciones ONNX y TFLite y su implementacion pura en JAX lo hacen util como linea base reproducible y auditable en pipelines de biometria de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (backbone `resnet`, tamano `large`) con pooling temporal estadistico (`stats`) y cabeza de scoring coseno |
| Parametros totales | 24.589.488 (pesos completos en el Hub); 24.551.472 de inferencia (encoder + cabeza de scoring, excluye el clasificador solo de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; secuencia de audio de hasta 3000 frames (30 s) en inferencia JAX con mascara; ventana fija de 180 frames (1,8 s) en los modelos TFLite exportados |
| Tipos de cuantizacion | float32 e int8 (exportaciones TFLite `model_fp32.tflite` y `model_int8.tflite`); `bfloat16` durante el entrenamiento en TPU |
| Idiomas soportados | no disponible (tarea independiente del idioma; datos en ingles y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, Flax Msgpack, TFLite (float32 e int8), ONNX |
| Dimension del embedding | 256 |
| Funcion de perdida | ArcFace |
| Frontend de audio | Mel natural-log de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea un backbone ResNet-34 con pooling temporal estadistico que agrega las activaciones a lo largo del eje temporal, seguido de una funcion de perdida ArcFace durante el entrenamiento y similitud coseno en la verificacion. Esta construccion se inspira en las tecnicas descritas en los papers de GE2E ([arXiv:1710.10467](https://arxiv.org/abs/1710.10467)), Dr-Vectors ([arXiv:2104.01989](https://arxiv.org/abs/2104.01989)), ATP ([arXiv:2202.12163](https://arxiv.org/abs/2202.12163)) y PFAS ([arXiv:2203.05642](https://arxiv.org/abs/2203.05642)), reimplementadas en JAX/Flax sin codigo ni datos propietarios.

El entrenamiento se realizo durante 81.000 pasos de gradiente con warmup de 2500 pasos, batch de 512 utterances y semilla 42, lo que equivale a unas 85,97 epocas sobre un pool universal de 12.193 hablantes y 464.557 utterances limpios provenientes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, sin solapamiento de hablantes con los conjuntos de evaluacion. Los datos se ampliaron con perturbacion de velocidad de tres vias y MUSAN/RIR. El checkpoint se entreno con crops variables de entre 140 y 200 frames y una mascara de validez exacta, coherente con la configuracion `variable_length_training: true` incluida en `config.json`. La huella de perdida del paso 0 del checkpoint archivado es 12,4063, frente a 12,4057 reproducidos con el codigo actual y crops U(140, 200), una coincidencia del tipo `variable_approx`.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor (1-utt y 3-utt) mediante similitud coseno entre embeddings.
- Reconocimiento e identifiacion de hablante frente a galerias de referencia.
- Deteccion de actividad de voz y normalizacion de caracteristicas integradas en el frontend (`flaxspeaker.AudioFrontend`).
- Inferencia sobre secuencias largas de audio (hasta 30 s) con mascara de validez exacta en JAX.
- Exportacion a TFLite (float32 e int8) para despliegue en dispositivos con ventana fija de 1,8 s.
- Exportacion ONNX para integracion en motores de inferencia externos.
- Capacidad de generacion de texto: no aplica (es un modelo de extraccion de caracteristicas, no un modelo generativo).
- Tool calling, agentes y razonamiento multi-paso: no aplica.

## Casos de uso

- Verificacion biometrica en control de acceso: el modelo genera un embedding de 256 dimensiones para cada utterance y compara con similitud coseno frente al patron registrado del usuario; su entrenamiento sobre VoxCeleb y CN-Celeb lo hace adecuado para condiciones de audio variadas.
- Identificacion de hablante en grabaciones de reuniones: se segmenta el audio con el VAD incluido y se comparan los embeddings resultantes con una galeria de participantes para etiquetar quien habla en cada tramo.
- Diarizacion sencilla basada en clustering: los embeddings por segmento se agrupan por similitud coseno; con secuencias de hasta 30 s y pooling estadistico, es adecuado para reuniones y llamadas.
- Analisis forense de audio: comparar la voz de una muestra con una base de referencia para tareas de peritaje preliminar, con la advertencia de que no debe usarse como prueba concluyente.
- Integracion en pipelines CI/CD de verificacion de datos de audio: el checkpoint puede ejecutarse como paso de control para detectar locutores inesperados en corpus de entrenamiento o evaluacion.
- Despliegue en aplicaciones moviles o edge: las exportaciones TFLite float32 e int8 con ventana fija de 1,8 s permiten ejecutar la extraccion de embeddings en dispositivo sin depender de backend JAX.
- Linea base de investigacion para comparativas de ablacion: al estar archivado en la Ablation Zoo con metricas reproducibles y huellas de paso 0, sirve para contrastar arquitecturas o funciones de perdida alternativas.
- Autenticacion de voz en call centers: verificar la identidad del cliente en llamadas multivuelta usando la variante de 3-utt, que agrega varios embeddings por hablante.

## Benchmarks y rendimiento

La model card menciona el uso de las metricas EER, minDCF y ROC-AUC, ademas de intervalos de confianza bootstrap al 95 % (8000 ensayos, semiancho ~0,8 %) y la variabilidad entre semillas del EER agrupado de 1 utterance (0,08-0,41 % absoluto). Sin embargo, los valores numericos de estas metricas no se aportan en el texto disponible. Ademas, se indica que el TFLite opera sobre un recorte central y que su fidelidad coseno respecto a la inferencia JAX es mayor o igual a 0,9999, pero la frase quedo truncada en el material disponible.

No se han publicado resultados numericos de benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 100 MB solo para pesos (24,55 M parametros x 4 bytes), mas activaciones y buffers; en la practica, menos de 1 GB en la mayoria de configuraciones de secuencia de 30 s.
- VRAM estimada en int8: aproximadamente 25 MB de pesos, con reduccion adicional de memoria de activaciones.
- GPUs recomendadas: no disponible de forma explicita; por tamano, cualquier GPU con al menos 2 GB de memoria es suficiente, incluidas NVIDIA T4, L4, A100, H100 o GPUs de consumo como RTX 3060, 4070 o 4090.
- Cabe en GPU de consumo: si, ampliamente; el modelo de 24,5 M parametros puede ejecutarse en cualquier GPU de consumo e incluso en CPU.
- En CPU: viable para inferencia en linea; las exportaciones TFLite int8 estan pensadas para dispositivos moviles y embebidos.
- Opciones de despliegue: JAX/Flax nativo, exportaciones TFLite (float32 e int8) y ONNX; los TFLite permiten despliegue en moviles. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de embeddings de audio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la model card solo indica que los resultados de la evaluacion provienen de inferencia JAX enmascarada sobre secuencias completas de hasta 3000 frames.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_resnet34_arcface` (wq2012) | 24,55 M | hasta 30 s (JAX), 1,8 s fijo (TFLite) | ArcFace, similitud coseno | Apache-2.0 | Hugging Face, FlaxSpeaker |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | no disponible | no disponible | speaker embedding / diarizacion (recomendado como flagship) | no disponible | Hugging Face |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | no disponible | no disponible | speaker embedding / diarizacion (recomendado como flagship) | no disponible | Hugging Face |
| `wq2012/univ_full_eres2conformer_base_diar` | no disponible | no disponible | speaker embedding / diarizacion (recomendado como flagship) | no disponible | Hugging Face |

La model card recomienda los tres checkpoints ERes2Conformer anteriores para despliegues nuevos y sugiere este ResNet-34 como referencia de abortacion y compatibilidad con estudios previos. No se dispone de comparativas numericas con otros ecosistemas (por ejemplo, modelos de las familias ECAPA-TDNN o WavLM) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de datos: el entrenamiento se realizo con VoxCeleb (principalmente ingles) y CN-Celeb (chino), por lo que el rendimiento puede degradarse en otros idiomas o acentos no representados.
- Dependencia de la calidad del audio: el modelo usa un frontend Mel de 80 bandas y VAD por energia, sensible a ruido, reverberacion y canales de grabacion muy distintos a los de entrenamiento.
- Riesgo de falsos positivos y negativos: el modelo reduce el EER pero no anula errores; en aplicaciones de control de acceso debe acompanarse de umbrales calibrados y factores adicionales.
- La propia model card advierte que no es un producto oficialmente soportado por Google.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, pero no se valoran implicaciones legales de discriminacion etnica ni privacidad biometrica; el uso de reconocimiento de voz de personas esta sujeto a normativa como el RGPD, y no se recomienda el perfilado etnico.
- El checkpoint esta descrito como legacy o linea base de ablacion; para produccion los autores recomiendan modelos ERes2Conformer mas recientes.
- Las exportaciones TFLite usan una ventana fija de 180 frames (1,8 s) con recorte central, lo que limita la cantidad de audio disponible para generar el embedding frente a la inferencia JAX de hasta 30 s.
- La model card no documenta evaluaciones externas mas alla de los conjuntos usados en entrenamiento y evaluacion, por lo que no hay evidencia independiente de generalizacion.
- El frontend de audio no es un `AutoFeatureExtractor` estandar de Hugging Face, lo que exige usar la clase `flaxspeaker.AudioFrontend` y puede complicar la interoperabilidad directa con pipelines de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_resnet34_arcface
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Checkpoint flagship recomendado (ejemplo): https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper citado en los tags (`arxiv:2612.45261`): no disponible como enlace verificado; el identificador aparece en los metadatos del Hub.
