# wq2012/univ_full_ecapa_c1024_arcface

## Resumen
`univ_full_ecapa_c1024_arcface` es un modelo de verificacion e identificacion de hablante (feature extraction de embeddings de voz de 256 dimensiones) implementado en JAX/Flax por el autor `wq2012` dentro del proyecto abierto FlaxSpeaker. Utiliza una arquitectura ECAPA-TDNN de tamano "large" con pooling atencional (`asp`) y una funcion de perdida ArcFace, y se distribuye con 14.856.832 parametros de inferencia (el encoder y la cabeza de scoring; el repo ocupa 1,2 GB e incluye tambien pesos de clasificacion solo para entrenamiento).

Su relevancia radica en ser una reimplementacion "from scratch" en JAX/Flax basada exclusivamente en articulos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios, entrenada ademas como modelo universal multi-corpus sobre 12.193 hablantes y 464.557 utterances de VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h. El checkpoint se entrega listo para despliegue sin JAX mediante exportaciones ONNX (longitud dinamica) y TFLite (int8/fp32), junto con cohorte AS-Norm y calibrador QMF precalculados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`ecapa_tdnn`, variante `large`) con pooling atencional (`asp`) |
| Parametros totales | 14.886.272 (metadatos del Hub); 14.856.832 en inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica como contexto de lenguaje; ventana de inferencia hasta 3000 frames (~30 s) en JAX; 180 frames (1,8 s) en las exportaciones TFLite |
| Tipos de cuantizacion | float32 e int8 (exportaciones TFLite y ONNX); pesos nativos en safetensors y Flax msgpack |
| Idiomas soportados | no disponible (el autor no declara lista de idiomas; el entrenamiento cubre ingles y chino via LibriSpeech y CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Flax msgpack, TFLite (fp32/int8), ONNX (opset 17, fp32/int8) |

## Arquitectura y entrenamiento
El backbone es una ECAPA-TDNN "large" con pooling temporal atencional (`asp`), que produce un embedding de 256 dimensiones por utterance. La funcion de perdida de entrenamiento es ArcFace y la verificacion se realiza por similitud coseno. El frontend de audio es propio de FlaxSpeaker (no es un `AutoFeatureExtractor` de Hugging Face): Mel logaritmico natural de 80 dimensiones a 16.000 Hz, VAD a nivel de frame basado en energia y CMVN.

El modelo se entreno durante 81.000 pasos de gradiente con batch de 512 utterances (aproximadamente 85,97 epocas, semilla 42) sobre un pool universal de 12.193 hablantes y 464.557 utterances limpios (VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h), expandido con perturbacion de velocidad x3 y aumento con MUSAN/RIR, sin solapamiento de hablantes con los conjuntos de evaluacion. Los recortes de entrenamiento fueron variables en `U(140, 200)` frames con mascara de validez exacta. El autor documenta pruebas de reproducibilidad del loss en el paso 0 y una desviacion estandar entre semillas de 0,08-0,41 % absoluto en EER agrupada 1-utt.

## Capacidades
- Extraccion de embeddings de hablante de 256 dimensiones para verificacion (1:1) e identificacion (1:N).
- Scoring por similitud coseno y scoring atencional sin parametros PFAS.
- Calibracion de puntuaciones lista para usar mediante cohorte AS-Norm incluida (`cohort_centroids.npz`) y calibrador QMF (`calibration.json`).
- Inferencia sin JAX mediante `ONNXSpeakerRunner` (entrada dinamica `(B, T, 80)`) y exportaciones TFLite para movil/edge.
- Procesamiento de audio largo hasta 30 s en inferencia JAX con mascara completa.
- Robustez multivariedad: diseno multi-corpus para ingles y chino, con aumento de ruido y reverberacion.
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento.

## Casos de uso
- Verificacion de acceso por voz en aplicaciones moviles: el modelo permite confirmar la identidad de un usuario comparando el embedding de 256 dimensiones con el registrado, y las exportaciones TFLite int8 (5,83 % EER en VoxCeleb1-O con recorte de 180 frames) permiten inferencia en dispositivo.
- Identificacion forense o archivistas de audio: con embeddings normalizados y calibracion AS-Norm incluida se agrupan y comparan locutores dentro de grabaciones de hasta 30 s por segmento.
- Transcripcion diarizada de reuniones: usar los embeddings como componente de clustering de hablantes para separar intervenciones en grabaciones por turnos.
- Deteccion y mitigacion de fraude en call centers: comparacion de la voz entrante con registros autorizados para detectar suplantaciones en llamadas multi-corpus (ingles y chino).
- Triaje de clips de consulta de atencion al cliente: etiquetado de llamadas por hablante para enrutamiento y analitica sin necesidad de framework JAX (via ONNX).
- Evaluacion de calidad acustica en estudios de datos: extraccion masiva de embeddings sobre corpus para estudios de variabilidad de hablante y control de datos.
- Integracion en pipelines MLOps con `flaxspeaker[onnx]`: por su licencia Apache 2.0 y entrega en ONNX int8/fp32, puede desplegarse en servicios de inferencia estandar sin dependencia de JAX.

## Benchmarks y rendimiento
El autor publica metricas en `eval_results.json` y en la model card. Los datos disponibles:

| Metrica y conjunto | Configuracion | Valor |
|---|---|---|
| EER 1-utt, VoxCeleb1-O oficial (37.611 trials) | JAX, secuencia completa con mascara | 2,54 % |
| EER 1-utt, VoxCeleb1-O oficial (37.611 trials) | TFLite FP32, recorte central 180 frames | 5,84 % |
| EER 1-utt, VoxCeleb1-O oficial (37.611 trials) | TFLite INT8, recorte central 180 frames | 5,83 % |
| Fidelidad coseno FP32 vs INT8 | 180 frames | 0,999187 |
| EER agrupada 1-utt (desviacion entre semillas 0-2) | Presupuesto `S_safe` | 0,08-0,41 % absoluto |
| Semiancho IC bootstrap 95 % (8.000 trials) | - | ~0,8 % |
| minDCF y ROC-AUC (multi-dominio) | JAX y TFLite | Publicados en `eval_results.json`, valores no disponibles en la informacion proporcionada |

## Requisitos de hardware
- Parametros de inferencia: 14,86 M; el checkpoint completo pesa 1,2 GB (incluye pesos de entrenamiento y exportaciones TFLite/ONNX).
- VRAM: el modelo float32 de inferencia requiere aproximadamente 60-120 MB solo de pesos; con activaciones y secuencias de hasta 30 s, muy pocos GB son suficientes.
- GPU recomendadas: GPU de consumo (RTX 4090) y GPUs de datacenter (A100, H100) son perfectamente capaces; el modelo es mas limitado por CPU/audio frontal que por cómputo.
- Cabida en consumer GPU: si, en cualquier GPU consumer moderna (incluso gama media), y asi mismo en CPU para despliegues de bajo coste.
- Opciones de despliegue: Flax/JAX nativo, `flaxspeaker.ONNXSpeakerRunner` (ONNX, sin JAX), TFLite (movil/edge), paquete PyPI `flaxspeaker`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato relacionado es que los TFLite con convertidor operan sobre 180 frames (1,8 s).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_ecapa_c1024_arcface` | ECAPA-TDNN large + ArcFace | 14,86 M (inferencia) | 256 | Apache 2.0 | Hugging Face, ONNX, TFLite, PyPI |
| ECAPA-TDNN (SpeechBrain, `spkrec-ecapa-voxceleb`) | ECAPA-TDNN | ~20 M (aproximado, no confirmado en la informacion) | 192 | Apache 2.0 | Hugging Face |
| WinCLAP / ResNet de hablante en Pyannote/WeSpeaker | CNN/ResNet | no disponible | 256 | Varia (MIT/Apache) | PyPI/repositorios |

La comparativa cuantitativa con modelos equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- No es un producto oficialmente soportado por Google; es una reimplementacion independiente.
- El EER empeora significativamente con los TFLite (5,83-5,84 % frente a 2,54 % en JAX a secuencia completa) por el recorte fijo a 180 frames y la falta de mascara; el despliegue edge debe asumir esa diferencia.
- Los embeddings estan entrenados sobre corpus predominantemente ingles y chino; el comportamiento en otros idiomas no esta documentado.
- No se declara robustez frente a ataques de suplantacion (replay, deepfakes, TTS); no usar como unica factor de autenticacion en entornos de alta seguridad.
- Riesgo de sesgo por dominio y locutor (edad, genero, microfono, canal) no documentado.
- Las metricas principales no incluyen intervalos por genero/edad, solo bootstrap global.
- El frontend es propio de FlaxSpeaker (`flaxspeaker.AudioFrontend`) y no equivale a un feature extractor estandar de Hugging Face; requiere usar la libreria o reimplementar el pipeline con exactitud.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_ecapa_c1024_arcface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP: https://arxiv.org/abs/2202.12163
- PFAS: https://arxiv.org/abs/2203.05642
