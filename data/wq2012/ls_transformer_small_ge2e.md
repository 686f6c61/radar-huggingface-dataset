# wq2012/ls_transformer_small_ge2e

## Resumen

`ls_transformer_small_ge2e` es un modelo de extraccion de embeddings de hablante desarrollado por el usuario `wq2012` dentro del ecosistema FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo convierte fragmentos de audio de 16 kHz en un vector de 192 dimensiones que representa la identidad del hablante, pensado para tareas de verificacion y reconocimiento de hablante mediante similitud coseno.

Arquitectonicamente es un transformer "small" con pooling temporal atencional (ATP) y entrenamiento con la funcion de perdida GE2E softmax de centroides leave-one-out. Cuenta con 1.239.622 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador solo de entrenamiento) y fue entrenado exclusivamente sobre LibriSpeech: 232 hablantes y 5.788 enunciados, en 2.400 pasos (unas 13,27 epocas) sobre una estacion de trabajo con CPU.

Su relevancia actual es metodologica mas que de rendimiento absoluto: forma parte del FlaxSpeaker Ablation Zoo, una coleccion controlada de checkpoints destinados a comparativas relativas reproducibles. El autor advierte explicitamente que no es un producto oficial de Google ni una reproduccion a gran escala de los papers originales, sino un punto de referencia convergido sobre un corpus pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`small`) con pooling temporal atencional ATP y cabeza GE2E softmax; implementado en JAX/Flax |
| Parametros totales | 1.239.622 (encoder + cabeza de scoring; excluye el clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio procesado con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | No disponible en los metadatos del repositorio; los datos de entrenamiento son LibriSpeech (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y `flax_model.msgpack` |

| Parametro adicional | Valor |
|---|---|
| Dimension del embedding de salida | 192 |
| Scorer de verificacion | Similitud coseno |
| Objetivo de entrenamiento | GE2E softmax (Wan et al., 2018, Eq. 6; centroides leave-one-out exactos) |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Metrica objetivo | EER, minDCF, ROC-AUC |
| Datasets referenciados | LibriSpeech, CN-Celeb, VoxCeleb |
| Datos de entrenamiento efectivos | LibriSpeech unicamente (232 hablantes, 5.788 enunciados) |
| Pipeline declarado | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tamano "small" que procesa caracteristicas Mel log-naturales de 80 dimensiones extraidas a 16 kHz, con deteccion de actividad de voz por energia a nivel de frame y normalizacion CMVN. Sobre las representaciones del encoder aplica pooling temporal atencional (ATP), una cabeza de pooling tomada de un trabajo de identificacion de idioma (arXiv:2202.12163), y proyecta a un embedding de 192 dimensiones. La cabeza de entrenamiento es GE2E softmax con centroides leave-one-out exactos, siguiendo la formulacion de Wan et al. (2018). El score de verificacion se calcula por similitud coseno entre embeddings.

El entrenamiento se realizo durante 2.400 pasos de gradiente con warmup de 240 pasos y mini-batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a aproximadamente 13,27 epocas sobre 5.788 enunciados de LibriSpeech con 232 hablantes, con semilla 42 y sobre una estacion de trabajo en CPU. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta; el fingerprint de perdida en el paso 0 del checkpoint publicado es 2,1544. No se documenta RLHF, DPO ni ajuste por preferencias: es un modelo de embeddings entrenado con una funcion de perdida de clasificacion metric.

Innovaciones tecnicas destacables: la implementacion sigue los algoritmos Dr-Vectors (arXiv:2104.01989), el pooling ATP (arXiv:2202.12163) y el scoring atencional PFAS (arXiv:2203.05642), reimplementados desde cero a partir de los papers, sin codigo ni datos propietarios. El autor documenta una desviacion importante respecto a los papers: aqui no hay infraestructura de Google ni datos a gran escala, el entrenamiento es sobre un subconjunto controlado y los resultados absolutos no son comparables con los de los articulos originales.

## Capacidades

- Extraccion de embeddings de hablante: dado un fragmento de audio, devuelve un vector de 192 dimensiones utilizable para tareas biometricas y de identidad de voz.
- Verificacion de hablante (speaker verification): comparacion entre dos embeddings mediante similitud coseno para decidir si pertenecen al mismo hablante.
- Reconocimiento de hablante (speaker recognition): identificacion cerrada o abierta comparando contra un galleries de embeddings.
- Scoring en una unica pasada (1-utt) y con pooling de multiples pasadas (3-utt): el autor reporta metricas para ambos regimenes.
- Preprocesado de audio integrado: frontend Mel de 80 dimensiones, VAD por energia y CMVN incluidos en la libreria `flaxspeaker`.
- Ejecucion en JAX/Flax con pesos exportados a SafeTensors, lo que permite integrarlo en pipelines que ya usan el ecosistema Flax.
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo discriminativo de extraccion de caracteristicas, no un LLM.

## Casos de uso

- Verificacion biometrica en aplicaciones internas: comparar el embedding de una frase de audio con el enrollment del usuario y aplicar un umbral sobre la similitud coseno; el modelo es ligero y ejecutable en CPU, adecuado para pruebas de concepto o demos sobre vocabulario en ingles.
- Control de acceso en dispositivos edge: con 1,24 millones de parametros y un frontend Mel integrado, puede desplegarse en dispositivos con recursos limitados para reconocer un numero pequeno de hablantes previamente enrolados.
- Ablaciones y reproductibilidad de investigacion: es su proposito principal, servir como checkpoint controlado de referencia para comparar variantes de pooling (ATP), objetivo (GE2E) y arquitectura dentro del FlaxSpeaker Ablation Zoo.
- Segmentacion de reuniones y diarizacion ligera: extraer embeddings por segmento de voz y agruparlos por similitud coseno para separar interlocutores en grabaciones de pocos hablantes.
- Filtrado de audio para datasets de ASR: detectar hablantes no autorizados o duplicados en corpora de voz antes de entrenar modelos de reconocimiento, usando los embeddings como clave de deduplicacion.
- Deteccion de locuciones sinteticas o anomalias: usar la distancia coseno respecto al embedding de referencia de un usuario para marcar fragmentos que se alejan de su perfil de voz tipico.
- Benchmark educativo: ilustrar un pipeline completo de speaker verification (frontend, encoder, pooling, embedding, scoring) con una implementacion JAX/Flax de codigo abierto y licencia permisiva.

## Benchmarks y rendimiento

El autor proporciona metricas internas de EER (Equal Error Rate) en dominio LibriSpeech a lo largo de la trayectoria de entrenamiento; no se han publicado resultados comparativos completos (MMLU, HumanEval, etc., no aplican a este tipo de modelo).

| Paso de entrenamiento | EER 1-utt (dominio LibriSpeech) | EER 3-utt (dominio LibriSpeech) |
|---|---|---|
| 400 | 22,03 % | 18,20 % |
| 2000 (codo de convergencia) | 14,00 % | 8,50 % |
| 2400 (final) | 13,53 % | 8,10 % |

Metricas finales adicionales reportadas:

| Metrica | Valor |
|---|---|
| Universal Pooled final, EER 1-utt | 21,35 % |
| Universal Pooled final, EER 3-utt | 17,00 % |
| Desviacion estandar entre semillas 0-2 (EER 1-utt pooled) | 0,08-0,41 % absoluto |
| Ancho de intervalo bootstrap al 95 % (8.000 ensayos) | ~0,8 % |

Referencia de contexto citada por el autor (no resultados de este modelo): sistemas ECAPA-TDNN publicados sobre VoxCeleb2-dev alcanzan en torno a 0,9 % EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y sistemas de menos de 1 millon de parametros alrededor del 2 % (Wang et al., EfficientTDNN, 2022). Esta comparacion no es directa, porque las condiciones de entrenamiento y el corpus son muy distintas.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1,24 millones de parametros, lo que supone aproximadamente 5 MB en float32 (unos 2,5 MB en float16/bfloat16). El cuello de botella no sera la memoria sino el coste del frontend Mel y del encoder sobre secuencias de 90 a 180 frames.
- GPU recomendadas: practicamente cualquier GPU con soporte JAX/CUDA sirve; el autor lo entreno en CPU, por lo que incluso un portatil moderno puede ejecutar inferencia. GPUs de datacenter como A100 o H100 no aportan ventaja relevante salvo en lotes masivos.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (por ejemplo, RTX 3060 o superiores). Tambien ejecuta razonablemente en CPU.
- Opciones de despliegue: la libreria oficial es `flaxspeaker` (JAX/Flax) y el checkpoint se distribuye en SafeTensors y `flax_model.msgpack`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de extraccion de embeddings de hablante de este tamano.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_transformer_small_ge2e` | 1.239.622 | Recortes de 90-180 frames; embedding de 192 dim | 13,53 % (1-utt) / 8,10 % (3-utt) en LibriSpeech dominin | Apache 2.0 | Hugging Face (FlaxSpeaker Ablation Zoo) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | VoxCeleb2-dev, 5.994 hablantes | ~0,9 % en VoxCeleb1-O | No disponible en la informacion | Implementaciones de terceros (SpeechBrain) |
| EfficientTDNN (Wang et al., 2022) | Menos de 1 millon | No disponible en la informacion | ~2 % | No disponible en la informacion | No disponible en la informacion |
| Otros checkpoints del FlaxSpeaker Collection | Variable | Variable | Variable | Apache 2.0 | Hugging Face |

La comparacion con ECAPA-TDNN y EfficientTDNN no es homogenea: aquellos se entrenaron con corpus de miles de hablantes, mientras que este checkpoint se entreno con 232 hablantes de LibriSpeech. Para comparacio relativa dentro del zoo de FlaxSpeaker, el propio autor recomienda usar los checkpoints de datos pequenos como puntos de control controlados.

## Limitaciones y advertencias

- No es un producto oficial de Google: es una reimplementacion independiente de los papers y el propio autor lo senala en la model card.
- El entrenamiento se hizo sobre un corpus pequeno (232 hablantes, 5.788 enunciados), por lo que el EER absoluto es mucho peor que el de sistemas industriales; no debe usarse como referencia de estado del arte.
- Sesgo de dominio: los datos son LibriSpeech (ingles, lectura limpia); no hay garantia en audio en ruido, conversacional, telefónico ni en otros idiomas. Los metadatos no declaran idiomas soportados.
- Riesgo de sobreajuste a 232 hablantes: la generalizacion a hablantes no vistos puede degradarse; el autor reporta metricas "universal pooled" peores (21,35 % 1-utt, 17,00 % 3-utt) que las "en dominio".
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe el riesgo de falsos positivos y falsos negativos en verificacion, dependientes del umbral de similitud coseno; el autor no publica una curva DET ni umbrales recomendados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card insiste en la procedencia academica y en que no es una reproduccion a gran escala.
- Dependencia practica de la libreria `flaxspeaker` y de su frontend de audio propietario (`AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face): integrarlo exige replicar exactamente Mel, VAD y CMVN, o los embeddings seran inconsistentes.
- El checkpoint esta marcado como "Paper Ablation Checkpoint (Tier 1 Controlled Zoo)"; para produccion, el autor remite a los 6 modelos flagship de la coleccion principal FlaxSpeaker.
- Configuracion de recorte variable (U(90, 180) frames): usar recortes fijos de 180 frames produce un fingerprint distinto (2,1363 frente a 2,1544) y puede alterar ligeramente los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_transformer_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Datasets referenciados: LibriSpeech, CN-Celeb, VoxCeleb (enlaces no proporcionados en la informacion disponible)
