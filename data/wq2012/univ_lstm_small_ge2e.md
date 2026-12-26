# wq2012/univ_lstm_small_ge2e

## Resumen
`univ_lstm_small_ge2e` es un modelo de extraccion de embeddings de voz (speaker embeddings) de 1,71 millones de parametros entrenado para tareas de verificacion e identificacion de locutor. Lo desarrolla el usuario `wq2012` como parte de la libreria `FlaxSpeaker`, una reimplementacion desde cero en JAX/Flax de algoritmos publicados de reconocimiento de locutor (GE2E, Dr-Vectors, ATP y PFAS) sin codigo ni datos propietarios. El modelo combina un backbone LSTM con pooling temporal por atencion (ASP) y una cabeza de clasificacion GE2E softmax con centroides leave-one-out exactos, produciendo vectores de 192 dimensiones.

Es relevante porque ofrece un checkpoint ligero, reproducible y de codigo abierto (Apache 2.0) para comparativas controladas de verificacion de locutor, con pesos en SafeTensors, Flax Msgpack y exportaciones TFLite (fp32 e int8) del encoder. No obstante, es un modelo de benchmark de corpus pequeno: 381 locutores y 9.447 enunciados, con un EER absoluto lejos de los sistemas industriales entrenados con miles de locutores. Su utilidad principal es como referencia relativa y como ejemplo didactico de pipeline completo (frontend de audio, VAD, CMVN y scoring coseno) en JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (`small`) con pooling temporal ASP y cabeza GE2E softmax; scorer coseno |
| Parametros totales | 1.710.914 (1.710.912 segun metadatos del Hub; encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 180 frames (1,8 s) en la exportacion TFLite; entrenado con recortes variables `U(90, 180)` frames |
| Tipos de cuantizacion | `model_int8.tflite` (encoder cuantizado a int8) y `model_fp32.tflite` (encoder en fp32) |
| Idiomas soportados | no disponible (modelo de locutor, agnostico al idioma; datos multilingues: LibriSpeech, CN-Celeb2, VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

Otras especificaciones de la model card: dimension de salida 192, frontend de audio de 80 dimensiones log-Mel a 16 kHz con VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face), pipeline `feature-extraction`, tamano del repo 0,1 GB.

## Arquitectura y entrenamiento
El modelo sigue un diseno clasico de verificacion de locutor end-to-end. Un frontend acustico convierte el audio a 16 kHz en 80 coeficientes log-Mel naturales con VAD por energia y normalizacion CMVN; un encoder LSTM (`small`) procesa la secuencia de frames y un cabezal de pooling temporal atento (ASP) resume la secuencia en un embedding de 192 dimensiones. El entrenamiento usa la perdida GE2E softmax (Wan et al. 2018, Eq. 6) con centroides leave-one-out exactos; la verificacion se realiza por similitud coseno. La libreria incorpora ademas los enfoques Dr-Vectors, ATP y PFAS descritos en los papers de referencia.

El entrenamiento se realizo con 4.600 pasos de gradiente, batches de 32 enunciados (8 locutores x 4 enunciados), aproximadamente 15,58 epochs sobre 9.447 enunciados y 381 locutores de un corpus controlado de tres dominios (LibriSpeech + CN-Celeb2 + VoxCeleb1), con semilla 42 y warmup de 460 pasos. No se menciona RLHF ni DPO; el objetivo es una funcion de perdida de metric learning. El autor advierte explicitamente de que el checkpoint esta convergido para ese corpus pequeno (<= 25 enunciados por locutor) y que no supone una reproduccion de gran escala de los resultados de los papers originales.

## Capacidades
- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificacion de locutor (comprobar si dos audios pertenecen a la misma persona) mediante similitud coseno.
- Identificacion de locutor por comparacion contra un conjunto de embeddings de referencia.
- Tareas de diarizacion auxiliares: segmentacion por embeddings para agrupar tramos del mismo hablante.
- Robustez multidominio por entrenamiento combinado de Estados Unidos (LibriSpeech), chino (CN-Celeb2) y VoxCeleb1.
- Exportacion ligera a TFLite (fp32 e int8) para despliegue en entornos sin JAX.
- No soporta generacion de texto, vision ni tool calling; es un modelo puro de representacion.

## Casos de uso
- Verificacion biomedica de voz en aplicaciones de acceso: se compara el embedding de la frase del usuario con el embedding de referencia del propietario mediante similitud coseno; adecuado por su tamano reducido (1,7 M de parametros) y su exportacion int8.
- Diarizacion en grabaciones de reuniones: extraer embeddings por ventanas y agrupar mediante clustering coseno para separar interlocutores; el modelo cabe sobradamente en CPU.
- Autenticacion de llamadas en centros de atencion: comprobar que el cliente que llama coincide con el titular registrado, con un checkpoint ligero que puede ejecutarse en edge.
- Procesado por lotes en corpus de investigacion: generar embeddings para analisis comparativo de sistemas de verificacion dentro del benchmark `FlaxSpeaker`.
- Integracion en pipelines embebidos: usar `model_int8.tflite` del encoder en dispositivos con recursos limitados, con ventana fija de 1,8 s.
- Evaluacion de pipelines de audio propios: servir como referencia controlada al comparar rendimiento (EER, minDCF, ROC-AUC) con otros modelos del mismo benchmark.
- Generacion de features para sistemas de recomendacion o clasificacion de audios de voz: los embeddings de 192 dimensiones sirven como entrada a clasificadores posteriores.

## Benchmarks y rendimiento
No se han publicado tablas de benchmarks comparativas exhaustivas con otros modelos en la informacion disponible. La model card aporta las siguientes metricas de evaluacion propias, con EER agrupado universal (1-utt / 3-utt) a lo largo del entrenamiento:

| Paso | EER (1 enunciado) | EER (3 enunciados) |
|---|---|---|
| 400 | 26,90 % | 23,77 % |
| 4.000 (rodilla) | 19,34 % | 15,40 % |
| 4.600 (final) | 19,14 % | 14,87 % |

La desviacion estandar de EER 1-utt agrupado entre semillas 0-2 es de 0,08-0,41 % absoluto; el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semilongitud de ~0,8 %. El archivo `eval_results.json` contiene ademas EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap y una submuestra de 10 locutores de VoxCeleb1-O.

Para contexto comparativo, el autor reserva valores publicados de referencia: sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en la lista completa VoxCeleb1-O, y sistemas de menos de 1 M de parametros ~2 % (EfficientTDNN, Wang et al. 2022). El checkpoint aqui descrito no es comparable directamente porque entrena sobre 381 locutores, no sobre los 5.994 de VoxCeleb2-dev.

## Requisitos de hardware
- Inferencia en CPU: viable y rapida; 1,71 M de parametros y ventana de 1,8 s implican un coste minimo.
- VRAM estimada: por debajo de 100 MB con pesos fp32; menos deunos pocos MB con int8 TFLite.
- GPU: no requiere GPU; en caso de usarla, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) cubre con holgura.
- Cabe en cualquier GPU consumer y en dispositivos embebidos via `model_int8.tflite`.
- Despliegue: libreria `flaxspeaker` (JAX/Flax), TFLite para entorno movil, y los pesos SafeTensors pueden convertirse a otros formatos; vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| `univ_lstm_small_ge2e` | 1,71 M | 80-dim log-Mel, ventana 1,8 s en TFLite | Apache 2.0 | 19,14 % / 14,87 % EER (1/3 utt) en split propio | Hub, GitHub, PyPI |
| ECAPA-TDNN | del orden de 20 M | mel spectrograma | codigo e implementaciones abiertas | ~0,9 % EER en VoxCeleb1-O | referencias publicadas |
| EfficientTDNN (<1M) | <1 M | mel | no verificada aqui | ~2 % EER en VoxCeleb1-O | referencias publicadas |
| Otros checkpoints FlaxSpeaker | no disponible | mismo frontend | Apache 2.0 | comparativas internas | coleccion FlaxSpeaker |

La comparativa directa de rendimiento no es posible con el split propio de 381 locutores; las cifras de los sistemas de referencia proceden de listas VoxCeleb1-O completas y no son intercambiables.

## Limitaciones y advertencias
- Corpus de entrenamiento pequeno: 381 locutores y 9.447 enunciados; el EER absoluto (19,14 % en 1-utt) esta muy por encima de sistemas industriales entrenados con miles de locutores. Uso principal: comparativas relativas y aprendizaje.
- Sesgos potenciales derivados de la mezcla de tres dominios (estadounidense, chino y VoxCeleb); puede degradar en otros acentos, canales o condiciones no representadas.
- Riesgo de error en verificacion con audios cortos o ruidosos; la ventana TFLite fija de 1,8 s obliga a rellenar o recortar.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face: hay que usar `flaxspeaker.AudioFrontend` para reproducir exactamente las metricas.
- La exportacion TFLite solo contiene el encoder (no las cabezas de scoring) y con ventana fija sin mascara.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no cuenta con soporte oficial (declaracion explicita de que no es un producto de Google) y no se garantiza su idoneidad en produccion sin validacion previa.
- No hay direcciones de locutores ni metadatos como idioma; los datos de idiomas figuran como no disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_lstm_small_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
