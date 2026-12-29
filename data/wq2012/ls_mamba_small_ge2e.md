# wq2012/ls_mamba_small_ge2e

## Resumen

ls_mamba_small_ge2e es un modelo de extraccion de embeddings de hablante (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Mamba de tamano "small" con pooling temporal de tipo ASP y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out, produciendo embeddings de 192 dimensiones que se comparan mediante similitud coseno.

Con 1.028.674 parametros de inferencia (encoder y cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y un frontend de audio propio basado en Mel log-natural de 80 dimensiones a 16 kHz con VAD por energia y CMVN, el modelo resuelve la tarea de generar representaciones vectoriales de voz utiles para verificar o identificar hablantes. Su relevancia actual no esta en el rendimiento absoluto, sino en su papel como checkpoint de una "ablation zoo" controlada: permite comparativas relativas reproducibles sobre un corpus pequeno y abierto, con pesos en safetensors, licencia Apache 2.0 y trazabilidad completa de presupuesto de entrenamiento.

Conviene advertir desde el principio que este checkpoint esta entrenado solo con LibriSpeech (232 hablantes, 5.788 enunciados, ~13,27 epocas con semilla 42) y esta pensado para tablas de ablacion, no como modelo de produccion ni como reproduccion a gran escala de los papers originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Mamba (variante small) con pooling temporal ASP |
| Parametros totales | 1.028.674 (metadatos del Hub); 1.028.674 parametros de inferencia (encoder + cabeza de scoring, excluye clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de atencion; el modelo opera sobre audio variable con recortes de 90-180 frames durante entrenamiento y pooling temporal ASP |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en precision de entrenamiento; no se documentan variantes GGUF o int8) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (archivo model.safetensors) y flax_model.msgpack (serializacion nativa de Flax) |
| Dimension del embedding de salida | 192 |
| Funcion de perdida (entrenamiento) | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia por frame + CMVN (flaxspeaker.AudioFrontend, no un AutoFeatureExtractor de Hugging Face) |
| Libreria de inferencia | flaxspeaker (JAX/Flax) |
| Pipeline de Hugging Face | feature-extraction |
| Metricas declaradas | EER, minDCF, ROC-AUC |
| Datasets declarados | librispeech_asr, cnceleb, voxceleb (el entrenamiento descrito usa solo LibriSpeech) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Mamba de tamano small, es decir, una arquitectura de espacio de estados selectivo en lugar de un transformer clasico, sobre la que se aplica pooling temporal atentivo (ASP, repurposado del paper de Attentive Temporal Pooling para identificacion de idioma) para colapsar la secuencia de features en un unico vector de 192 dimensiones. La cabeza de entrenamiento es GE2E softmax con centroides leave-one-out exactos, que fuerza a que las utterance del mismo hablante queden cerca en el espacio de embeddings. El repo incluye asimismo pesos de las cabezas Dr-Vector y PFAS, y el scoring final se realiza con similitud coseno.

El entrenamiento se realizo sobre un subconjunto controlado de LibriSpeech con 232 hablantes y 5.788 enunciados (hasta 25 utterances por hablante), durante 2.400 pasos de gradiente con lotes de 32 utterances (8 hablantes x 4 utterances), lo que equivale a unas 13,27 epocas, con warmup de 240 pasos y semilla 42, en una estacion de trabajo con CPU. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta; el config.json refleja variable_length_training: true. La curva de EER en LibriSpeech in-domain paso de 21,50% (1-utt) y 18,20% (3-utt) en el paso 400 a 14,00% y 10,50% en el paso 2000, y a 14,43% y 10,40% en el paso final 2400; con Universal Pooled los valores finales fueron 21,38% (1-utt) y 17,63% (3-utt). La desviacion estandar entre semillas 0-2 del EER 1-utt agrupado es de 0,08-0,41% absoluto, y el intervalo de confianza bootstrap del 95% (8.000 ensayos) tiene semiancho ~0,8%. No se documentan pasos de RLHF ni DPO.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz con frontend Mel de 80 dimensiones y VAD por energia.
- Verificacion de hablante (1:1) mediante similitud coseno entre embeddings, con metricas EER, minDCF y ROC-AUC soportadas.
- Identificacion y reconocimiento de hablante (1:N) mediante comparacion de coseno contra una galeria de enrolamiento.
- Agrupamiento y diarizacion basica: los embeddings pueden usarse con clustering para separar voces en una grabacion.
- Robustez a longitud variable de audio mediante mascara de validez y recortes de 90-180 frames en entrenamiento.
- Integracion con el ecosistema JAX/Flax a traves de la libreria flaxspeaker (PyPI) y exposicion como pipeline de feature-extraction en el Hub.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio generativo: es un modelo puramente discriminativo de embeddings.

## Casos de uso

- Verificacion de identidad en aplicaciones de acceso por voz: se compara el embedding coseno de una utterance contra la huella enrolada del usuario; con 192 dimensiones el almacenamiento por usuario es minimo y la inferencia es compatible con JAX/CPU.
- Control de calidad de locutores en datasets de ASR: el modelo puede validar que las utterances de un dataset pertenecen realmente al hablante declarado, filtrando mezclas o etiquetados erroneos antes de entrenar modelos de reconocimiento de voz.
- Estudio academico de ablaciones de arquitectura: al ser parte de una ablation zoo controlada con el mismo corpus y presupuesto (2.400 pasos, semilla 42), permite comparar de forma reproducible el efecto de Mamba frente a otras familias de backbone, de distintos pooling temporal o de distintas funciones de perdida.
- Diarizacion ligera en grabaciones cortas: los embeddings permiten agrupar segmentos de voz en clusters de hablantes mediante clustering simple, util en reuniones o entrevistas de pocos participantes con recursos computacionales limitados.
- Generacion de huellas de hablante para indexacion y busqueda de audio: indexar embeddings en una base vectorial y recuperar segmentos de un mismo locutor por similitud coseno, con coste de inferencia muy bajo por ser un modelo de ~1M de parametros.
- Pruebas de integracion y regresion en pipelines de voz: con 1,03M de parametros y pesos safetensors, el modelo sirve como fixture rapido en CI para validar que la extraccion de features, el frontend Mel+VAD y el scoring coseno funcionan de extremo a extremo antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Los datos publicados en la informacion disponible corresponden a EER in-domain sobre LibriSpeech durante el propio entrenamiento (no son tablas de benchmark externas contra modelos state-of-the-art). Se presentan tal cual figuran:

| Evaluacion (LibriSpeech in-domain) | Paso 400 | Paso 2000 | Paso 2400 (final) |
|---|---|---|---|
| EER 1-utt | 21,50% | 14,00% | 14,43% |
| EER 3-utt | 18,20% | 10,50% | 10,40% |
| EER Universal Pooled 1-utt | No disponible | No disponible | 21,38% |
| EER Universal Pooled 3-utt | No disponible | No disponible | 17,63% |

Notas tecnicas de reproducibilidad:

- Varianza entre semillas 0-2 del EER 1-utt agrupado: 0,08-0,41% absoluto.
- Intervalo de confianza bootstrap del 95% con 8.000 ensayos: semiancho ~0,8%.
- Huella de perdida en el paso 0 con semilla publicada: 2,0742 con recortes U(90, 180); 2,0839 con recortes fijos de 180 frames (coincidencia con el checkpoint archivado: variable).
- Como referencia orientativa, los autores citan que ECAPA-TDNN entrenado sobre VoxCeleb2-dev alcanza ~0,9% EER en VoxCeleb1-O y sistemas sub-1M de parametros ~2%, pero con 5.994 hablantes y ~1,1M utterances, muy lejos del corpus de 232 hablantes usado aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; 1,03M de parametros ocupan pocos MB en float32 y el cuello de botella es el frontend Mel/VAD sobre audio, no el backbone Mamba.
- GPU recomendadas: no requiere GPU. El modelo se entreno en CPU y la inferencia en CPU con JAX es viable para cargas por lotes; cualquier GPU NVIDIA con soporte CUDA acelera el proceso si se dispone de ella.
- Cabe en consumer GPU: si, en cualquier GPU consumer (incluso integradas) si se usa JAX con backend CPU o CUDA; tambien cabe con holgura en GPUs de gama baja como GTX 16xx o RTX con 4 GB.
- Opciones de despliegue: la ruta oficial es la libreria flaxspeaker (JAX/Flax) sobre PyPI; el checkpoint tambien puede cargarse con la libreria safetensors en Python. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de generacion de texto y usar formato nativo de Flax.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; dado el tamanio, se espera latencia por debajo de decenas de milisegundos en CPU para utterances cortas, pero es una estimacion no medida en este documento.

## Comparativa con modelos similares

La informacion disponible no incluye una tabla comparativa propia contra modelos concretos, solo referencias orientativas de la literatura. Se recogen aqui con el dato disponible y marcando lo que no se conoce:

| Modelo | Parametros | Contexto / datos de entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ls_mamba_small_ge2e (este) | 1.028.674 | Mamba small + ASP; LibriSpeech, 232 hablantes, 5.788 utterances | 14,43% (1-utt) / 10,40% (3-utt) in-domain LibriSpeech | Apache-2.0 | Hugging Face (safetensors, flaxspeaker) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | VoxCeleb2-dev, 5.994 hablantes, ~1,1M utterances | ~0,9% en VoxCeleb1-O | No disponible | Referencia bibliografica; no incluido en este repo |
| EfficientTDNN sub-1M (Wang et al., 2022) | Menos de 1M | VoxCeleb (diversidad de miles de hablantes) | ~2% | No disponible | Referencia bibliografica; no incluido en este repo |
| Otros checkpoints de FlaxSpeaker Ablation Zoo | Variable segun backbone | Mismo corpus controlado de 381 hablantes para calculo de embedding | Relativos al zoo | Apache-2.0 (segun modelo) | Hugging Face, coleccion "FlaxSpeaker Ablation Zoo" |

No se dispone de datos comparativos con modelos comerciales de speaker verification ni con otros modelos Mamba de speaker embeddings; indicar "no disponible" para esas comparaciones.

## Limitaciones y advertencias

- Diversidad de hablantes muy reducida: el entrenamiento usa solo 232 hablantes de LibriSpeech (<= 25 utterances por hablante), por lo que el EER absoluto (~14,4% en 1-utt) esta muy lejos de sistemas industriales entrenados con miles de hablantes (~0,9%).
- No es un modelo de produccion: la model card indica explicitamente que es un checkpoint de ablacion para tablas de la zoo, y que para uso en produccion deben usarse los 6 flagship de la coleccion principal de FlaxSpeaker.
- No es un producto oficial de Google, pese a hacer referencia a papers de Google; los experimentos originales se ejecutaron con infraestructura y datos internos de Google, no con esta libreria.
- Riesgo de sesgo: LibriSpeech contiene principalmente locutores de habla inglesa leidos en condiciones relativamente controladas; se espera degradacion en otros idiomas, acentos, audio telefonico, ruido de fondo y grabaciones espontaneas. No se documentan evaluaciones fuera de dominio (los datasets cnceleb y voxceleb figuran como tags pero el entrenamiento descrito es solo LibriSpeech).
- Riesgo de alucinacion no aplica: el modelo no genera texto, solo produce embeddings; el riesgo equivalente es que dos hablantes diferentes obtengan embeddings demasiado proximos y se produzca una falsa aceptacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion siempre que se conserve el aviso de copyright y la licencia. Conviene revisar tambien las condiciones de los datasets de entrenamiento (LibriSpeech) en caso de redistribuir derivados.
- Frontend no estandar: no es un AutoFeatureExtractor de Hugging Face; el frontend Mel de 80 dimensiones, VAD y CMVN estan implementados en flaxspeaker, por lo que integrar el modelo fora de esa libreria exige replicar exactamente el preprocesado o el rendimiento no sera comparable.
- Variables de azar y ruido metrico: el intervalo de confianza bootstrap del 95% tiene semiancho ~0,8%, y la variacion entre semillas del EER 1-utt es de 0,08-0,41% absoluto; diferencias menores que esos margenes entre checkpoints no deben interpretarse como mejoras reales.
- No se documentan tipos de cuantizacion ni exportaciones a GGUF/ONNX; para despliegues sin JAX habria que convertir los pesos de forma manual y verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_mamba_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP para Conformer streaming LID (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
