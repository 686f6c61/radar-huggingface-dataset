# wq2012/univ_ecapa_tdnn_tiny_ge2e

## Resumen
`univ_ecapa_tdnn_tiny_ge2e` es un modelo de extraccion de embeddings de locutor (feature-extraction) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion en JAX/Flax de algoritmos de reconocimiento de locutor. El modelo toma audio a 16 kHz y produce un vector de 128 dimensiones util para tareas de verificacion e identificacion de locutor mediante similitud coseno. Pertenece a la arquitectura ECAPA-TDNN en su variante "tiny", con 626.722 parametros de inferencia (629.600 pesos completos segun metadatos del Hub).

Su relevancia es metodologica mas que de rendimiento: se trata de un checkpoint de ablation de la "Tier 1 Controlled Zoo", entrenado sobre un subconjunto controlado de LibriSpeech + CN-Celeb2 + VoxCeleb1 (381 locutores, 9.447 enunciados) para comparaciones relativas reproducibles, no como modelo de estado del arte. El autor advierte explicitamente de que no sirve para uso en produccion y remite a los seis modelos de datos completos de la coleccion principal.

La implementacion es desde cero usando solo articulos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios, y no es un producto oficialmente soportado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (backbone `ecapa_tdnn`, variante `tiny`), pooling temporal `asp` |
| Parametros totales | 626.722 (encoder + cabeza de scoring, excluye pesos de clasificador solo de entrenamiento); 629.600 pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; modelo de segmento variable, entrenado con recortes `U(90, 180)` tramas |
| Tipos de cuantizacion | no disponible (pesos en safetensors/Flax) |
| Idiomas soportados | no disponible (modelo agnostico al idioma; entrenado en corpus en ingles y mandarin/chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `flax_model.msgpack` |
| Dimension de embedding de salida | 128 |
| Funcion objetivo de entrenamiento | GE2E softmax |
| Fin de scoring de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia por trama + CMVN (`flaxspeaker.AudioFrontend`) |
| Biblioteca | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento
El modelo emplea un backbone ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation TDNN) en tamano "tiny", con pooling temporal de tipo `asp` (attentive statistics pooling). La cabeza de entrenamiento es GE2E softmax con centroides exactos leave-one-out, y la verificacion se realiza por similitud coseno entre embeddings de 128 dimensiones. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino un componente propio de `flaxspeaker` que calcula 80 coeficientes Mel log-naturales a 16 kHz con VAD por energia y normalizacion CMVN.

El entrenamiento se realizo sobre un corpus controlado de tres dominios (LibriSpeech ASR, CN-Celeb2 y VoxCeleb1) con 381 locutores y 9.447 enunciados, un maximo de 25 enunciados por locutor. Se ejecutaron 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 locutores x 4 enunciados), equivalentes a unas 15,58 epocas, con warmup de 460 pasos, semilla 42 y un margen de seguridad de 2 epocas, en una estacion de trabajo de CPU. La epoca de convergencia se situa en torno al paso 4.000. No se menciona RLHF ni DPO: es un modelo discriminativo de embeddings, no generativo.

La innovacion tecnica respecto a la implementacion de referencia es haber reescrito todas las piezas desde los articulos: la perdida GE2E, las cabezas Dr-Vector, el pooling atencional ATP (reapropiado de un articulo de identificacion de idioma) y el scoring PFAS. El checkpoint se libera con `variable_length_training: true` y recortes variables de 90 a 180 tramas con mascara de validez exacta; la huella de perdida en el paso 0 coincide con la version archivada (`2.1651`).

## Capacidades
- Extraccion de embeddings de locutor de 128 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor (uno-a-uno) por similitud coseno entre embeddings.
- Identificacion de locutor (uno-a-muchos) mediante busqueda en galeria de embeddings.
- Evaluacion multi-utterance: agregacion de embeddings de varias ventanas para un mismo locutor (la EER mejora de 1-utt a 3-utt).
- Deteccion de actividad vocal (VAD) basada en energia integrada en el frontend de audio.
- Operacion con audios de longitud variable (ventanas de 90 a 180 tramas durante entrenamiento).
- No soporta generacion de texto, tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es exclusivamente un extractor de caracteristicas.

## Casos de uso
- Verificacion biomedica de acceso en dispositivos con recursos limitados: el modelo emite un embedding de 128 dimensiones y 626.722 parametros, por lo que puede compararse por coseno contra un embedding de referencia almacenado en el propio dispositivo sin subir audio a la nube.
- Deduplicacion de audios en un corpus de investigacion: se extraen embeddings por fragmento de cada grabacion y se agrupan por similitud coseno para detectar grabaciones del mismo locutor duplicadas en el conjunto.
- Evaluacion comparativa controlada en articulos academicos: al estar entrenado sobre una particion fija de 381 locutores y publicar la huella de perdida del paso 0, sirve como punto de referencia reproducible en ablaciones dentro de FlaxSpeaker.
- Segmentacion de hablantes en algo tipo diarizacion ligera: con ventanas de 90-180 tramas se generan embeddings por ventana y se clusterizan para etiquetar quien habla en cada tramo de una grabacion corta.
- Pruebas de regresion de pipelines de audio: gracias a las metricas archivadas (`eval_results.json`) y al margen de reproducibilidad entre semillas (0,08-0,41 % de EER), se puede usar como test de integracion cuando se cambie el frontend o la libreria.
- Filtrado de calidad en datasets de voz: puntuar la coherencia de locutor entre el inicio y el final de una grabacion para detectar audios con cambios de voz o grabaciones corruptas antes del entrenamiento de modelos mayores.
- Prototipado academico de sistemas de reconocimiento con JAX/Flax: el modelo permite validar el flujo completo (frontend, encoder, scoring) en entornos sin GPU, sobre CPU, antes de escalar a corpus de miles de locutores.

## Benchmarks y rendimiento

Datos de EER (Equal Error Rate) reportados en la model card sobre la particion controlada de 381 locutores:

| Metrica | Paso 400 | Paso 4.000 (rodilla) | Paso 4.600 (final) |
|---|---|---|---|
| EER pooled 1-utt | 27,24 % | 18,48 % | 17,80 % |
| EER pooled 3-utt | 23,37 % | 14,37 % | 14,20 % |

Estabilidad y otros datos:

| Aspecto | Valor |
|---|---|
| Desviacion tipica entre semillas 0-2 (EER pooled 1-utt) | 0,08-0,41 % absoluto |
| Intervalo de confianza bootstrap 95 % (8.000 ensayos) | ~0,8 % de semiancho |
| Huella de perdida en paso 0 (semilla liberada) | 2,1651 |
| Metrica a seguir | EER, min-DCF, ROC-AUC |

Comparacion referencial citada en la model card: los sistemas ECAPA-TDNN publicados entrenados con VoxCeleb2-dev alcanzan aproximadamente un 0,9 % de EER en VoxCeleb1-O (Desplanques et al., 2020), y los sistemas de menos de 1 millon de parametros cerca del 2 % (Wang et al., EfficientTDNN, 2022). Esa diferencia no debe atribuirse solo al tamano del modelo: este checkpoint se entrenó sobre 381 locutores (<=25 enunciados por locutor), frente a los 5.994 locutores y ~1,1 millones de enunciados de VoxCeleb2-dev. Los datos desglosados por metrica (min-DCF y ROC-AUC concretos) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: el modelo tiene 626.722 parametros (~2,5 MB en float32, ~1,3 MB en float16). Cabe sobradamente en cualquier GPU consumer, incluso en la memoria de un SoC movil; el cuello de botella es el frontend de audio, no el encoder.
- GPU recomendadas: no requiere GPU. El entrenamiento se realizo en CPU; cualquier RTX 3060 o superior (o incluso CPU x86 con AVX) ejecuta la inferencia con holgura.
- GPU consumer: si, practicamente cualquiera (GTX 1650, RTX 3060, RTX 4090, Apple M1 en adelante via CPU/Metal mediante JAX).
- Opciones de despliegue: la libreria de referencia es `flaxspeaker` sobre JAX/Flax (PyPI `flaxspeaker`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que son orientados a modelos generativos; para audio con estos formatos habria que exportar manualmente el encoder.
- Latencia y throughput: no disponible. No se publican mediciones de latencia ni de rendimiento por segundo en la informacion proporcionada.
- Almacenamiento: el repositorio ocupa menos de 0,1 GB segun los metadatos del Hub (tamano declarado 0.0 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | EER VoxCeleb1-O | Contexto/segmento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `wq2012/univ_ecapa_tdnn_tiny_ge2e` | 626.722 | 381 locutores, 9.447 enunciados (LibriSpeech + CN-Celeb2 + VoxCeleb1) | 17,80 % (1-utt) / 14,20 % (3-utt) en particion propia | ventanas de 90-180 tramas | Apache 2.0 | Hugging Face, PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la info | VoxCeleb2-dev (5.994 locutores, ~1,1M enunciados) | ~0,9 % | no disponible | codigo y codigo de referencia publicados (uso no comercial segun proceda) | implementaciones publicas (SpeechBrain y otras) |
| EfficientTDNN sub-1M (Wang et al., 2022) | < 1M | VoxCeleb2-dev | ~2 % | no disponible | no disponible | publicacion |
| Resto de la FlaxSpeaker Ablation Zoo (55 modelos) | variado (incluye "tiny", "small", etc.) | misma particion controlada, distintas configuraciones | no disponible en detalle | variable | Apache 2.0 | Hugging Face (coleccion `flaxspeaker-ablation-zoo`) |

La comparacion directa en igualdad de datos solo es posible contra los otros checkpoints de la Ablation Zoo; a nivel de arquitectura, el ECAPA-TDNN publicado y EfficientTDNN distan ordenes de magnitud en corpus de entrenamiento y resultados.

## Limitaciones y advertencias
- No es un modelo de produccion: la propia model card indica que para uso productivo deben usarse los seis modelos de datos completos de la coleccion principal de FlaxSpeaker.
- EER de 17,80 % (1-utt) y 14,20 % (3-utt) sobre la particion controlada: valores muy por encima de sistemas entrenados con corpus de miles de locutores. El autor atribuye la limitacion a la diversidad de locutores del entrenamiento (381).
- Entrenado con un maximo de 25 enunciados por locutor: probable sesgo hacia condiciones acusticas y grupos demograficos representados en esas grabaciones; no hay analisis de sesgo por genero, edad o acento en la informacion proporcionada.
- El frontend de audio no es un `AutoFeatureExtractor` estandar de Hugging Face: la integracion con pipelines `transformers` habituales no es directa y requiere usar `flaxspeaker.AudioFrontend`.
- La evaluacion solo cubre la particion controlada interna; no se aportan resultados en VoxCeleb1-O completo, CN-Celeb o LibriSpeech test con protocolo estandar, por lo que la comparacion con literatura no es directa.
- El seed-to-seed 0,08-0,41 % y el IC bootstrap de ~0,8 % implican que diferencias inferiores a ~1 % absoluto de EER entre configuraciones no son concluyentes.
- Sin soporte declarado de idiomas: el modelo es agnostico al idioma, pero solo se entreno con datos en ingles y chino.
- No es un producto oficialmente soportado por Google; reimplementacion desde articulos publicados (GE2E, Dr-Vectors, ATP, PFAS).
- Licencia Apache 2.0: permite uso comercial, pero el estado de experimento de ablation y el autor desaconsejan su uso en produccion.
- El repositorio ocupa 0,0 GB y tiene 80 descargas y 0 me gusta en el momento de la consulta: comunidad reducida y sin validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_tiny_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper mencionado en tags del Hub (`arxiv:2612.45261`): https://arxiv.org/abs/2612.45261
- GE2E - Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors - Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP - Attentive Temporal Pooling for Conformer-based Streaming Language Identification: https://arxiv.org/abs/2202.12163
- PFAS - Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
