# wq2012/ls_conformer_tiny_ge2e

## Resumen

`ls_conformer_tiny_ge2e` es un modelo de extracción de embeddings de hablante (speaker verification y speaker recognition) desarrollado por el autor independiente wq2012 dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje: recibe audio y devuelve un vector de 128 dimensiones que representa la identidad vocal del hablante, de modo que dos fragmentos del mismo hablante quedan próximos en espacio coseno y dos de hablantes distintos quedan alejados. Resuelve el problema clásico de verificación biométrica por voz sin depender de infraestructura propietaria.

La arquitectura es un backbone Conformer de tamaño "tiny" con pooling temporal atento (ATP) y una cabeza de entrenamiento GE2E softmax con centroides leave-one-out exactos. La puntuación en inferencia se hace por similitud coseno. El modelo tiene 693.126 parámetros en el encoder más la cabeza de scoring, lo que lo sitúa en la categoría de modelos sub-1M, pensados para despliegues con recursos muy limitados.

Es relevante ahora porque es una reimplementación desde cero en JAX/Flax, basada únicamente en papers publicados, de algoritmos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP, PFAS), publicada con licencia Apache 2.0 y pesos en safetensors. Su utilidad principal es como referencia reproducible y ligera para comparaciones controladas dentro del benchmark FlaxSpeaker, no como sistema de producción a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (tiny) con pooling temporal ATP y cabeza GE2E softmax |
| Parámetros totales | 693.126 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa recortes variables de 90 a 180 frames de audio) |
| Tipos de cuantización | no disponible (pesos en safetensors y msgpack; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrenado solo con LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |
| Dimensión del embedding | 128 |
| Frontend de audio | Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD por energía a nivel de frame y CMVN |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6) con centroides leave-one-out exactos |
| Scorer de verificación | Similitud coseno |
| Datos de entrenamiento | LibriSpeech (232 hablantes, 5.788 utterances) |
| Pasos de entrenamiento | 2.400 pasos, batch de 32 utterances (8 hablantes x 4), ~13,27 épocas, semilla 42 |
| Librería | flaxspeaker >= 0.8.0 |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de configuración "tiny" que procesa representaciones Mel de 80 dimensiones extraídas con un frontend propio de FlaxSpeaker (no es un `AutoFeatureExtractor` de Hugging Face). Sobre las representaciones del encoder se aplica un pooling temporal atento (ATP), tomado de un paper de identificación de idioma, que agrega la secuencia en un único vector de 128 dimensiones. La cabeza de entrenamiento es GE2E softmax con centroides leave-one-out exactos, según la formulación de Wan et al. (2018). En inferencia, la verificación se realiza por similitud coseno entre embeddings.

El entrenamiento se hizo desde cero en JAX/Flax y solo con LibriSpeech: 232 hablantes y 5.788 utterances, con recortes de longitud variable U(90, 180) frames y máscara de validez exacta. Se ejecutaron 2.400 pasos de gradiente con batch de 32 utterances (8 hablantes x 4 utterances), lo que equivale a unas 13,27 épocas, con warmup de 240 pasos y semilla 42, sobre una estación de trabajo con CPU. La pérdida de entrenamiento y el EER de validación alcanzaron su meseta de convergencia en este corpus pequeño. No se documenta RLHF, DPO ni decodificación especulativa; las innovaciones técnicas destacables son el uso de ATP para pooling y la implementación exacta de centroides GE2E.

## Capacidades

- Extracción de embeddings de hablante de 128 dimensiones a partir de audio.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) por comparación contra un conjunto de embeddings de referencia.
- Reconocimiento de hablante en audio con recortes variables de 90 a 180 frames.
- Puntuación robusta con VAD por energía a nivel de frame y CMVN en el frontend.
- Evaluación con métricas EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap del 95 %.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni generación de texto.
- No dispone de capacidades multimodales más allá del audio (sin visión, sin audio-texto).
- Capacidades multilingües no documentadas; el entrenamiento se limita a LibriSpeech en inglés.

## Casos de uso

- Verificación biométrica de acceso por voz: el modelo genera un embedding de 128 dimensiones de la frase del usuario y lo compara por coseno con el embedding de referencia almacenado, con un umbral calibrado sobre EER; su tamaño de 693K parámetros permite ejecutarlo en dispositivos con recursos mínimos.
- Autenticación en atención telefónica: se puede usar para confirmar la identidad del cliente en llamadas multi-turno comparando cada segmento de voz contra el perfil registrado, aprovechando el VAD del frontend para descartar silencios y ruido.
- Diarización ligera de reuniones: agrupando embeddings de segmentos cortos por similitud coseno se pueden separar los participantes de una grabación, útil como paso previo a la transcripción.
- Detección de suplantación o cambios de interlocutor: en un flujo de audio continuo, comparar embeddings consecutivos permite marcar tramos donde la voz no coincide con el hablante esperado.
- Benchmark de referencia para investigación: sirve como baseline reproducible en JAX/Flax para comparar variantes de arquitectura, pooling o funciones de pérdida dentro del benchmark FlaxSpeaker, con métricas EER y minDCF documentadas.
- Prototipado en entornos sin GPU: al ser un modelo sub-1M entrenado y ejecutable en CPU, permite validar pipelines de speaker verification en portátiles o contenedores pequeños antes de escalar a modelos mayores.
- Filtrado de datasets de audio: se puede usar para etiquetar o deduplicar hablantes en corpus de voz antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre LibriSpeech (in-domain) y el subconjunto de 10 hablantes de VoxCeleb1-O. EER en porcentaje, con 1 utterance y 3 utterances de enrollment.

| Métrica | Paso 400 | Paso 2000 (knee) | Paso 2400 (final) |
|---|---|---|---|
| LibriSpeech EER 1-utt | 18,80 % | 11,13 % | 11,07 % |
| LibriSpeech EER 3-utt | 14,80 % | 5,30 % | 6,30 % |
| Universal Pooled EER 1-utt (final) | no disponible | no disponible | 19,76 % |
| Universal Pooled EER 3-utt (final) | no disponible | no disponible | 15,73 % |

Datos adicionales de estabilidad: la desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo bootstrap del 95 % con 8.000 ensayos tiene una semi-amplitud de ~0,8 %. Como referencia externa citada por el autor, sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo, y sistemas sub-1M parámetros ~2 %; el checkpoint aquí descrito no es comparable en escala porque se entrenó solo con 232 hablantes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 693K parámetros los pesos ocupan unos pocos MB, y el consumo dominante es el buffer de audio y el frontend Mel.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU. El autor entrenó el modelo en una estación de trabajo con CPU.
- Opciones de despliegue: librería `flaxspeaker` (>= 0.8.0) sobre JAX/Flax; los pesos safetensors y msgpack permiten cargarlos con el runtime de Flax. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Al procesar recortes de 90 a 180 frames a 16 kHz, la carga por utterance es pequeña, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_tiny_ge2e` | 693.126 | recortes de 90-180 frames | 11,07 % (1-utt) / 6,30 % (3-utt) en LibriSpeech | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la información | VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O completo | no disponible | referencia académica |
| EfficientTDNN (Wang et al., 2022) | < 1M | no disponible | ~2 % | no disponible | referencia académica |

La comparación directa no es homogénea: los sistemas ECAPA-TDNN y EfficientTDNN se entrenaron con miles de hablantes y se evalúan en VoxCeleb1-O, mientras que este checkpoint se entrenó con 232 hablantes de LibriSpeech y se evalúa en su propio split. Los EER no son directamente comparables en escala.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reimplementación independiente.
- El entrenamiento se hizo solo con 232 hablantes y 5.788 utterances de LibriSpeech, por lo que la diversidad de hablantes es muy inferior a la de benchmarks industriales; los EER absolutos están acotados por esta limitación.
- El EER in-domain de 11,07 % (1-utt) es alto para producción; el modelo está pensado para comparaciones relativas controladas, no como sistema de estado del arte.
- Riesgo de sesgo por el corpus: LibriSpeech es audio de lectura en inglés con condiciones acústicas relativamente limpias; el rendimiento en otros idiomas, acentos o entornos ruidosos no está documentado.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face; requiere la clase `flaxspeaker.AudioFrontend` y la versión >= 0.8.0 de la librería, lo que añade dependencia del ecosistema JAX/Flax.
- No hay datos publicados sobre alucinación (no aplica a este tipo de modelo) ni sobre robustez ante ataques de spoofing o replay.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que el modelo no debe presentarse como reproducción a gran escala de los resultados de los papers citados.
- El repositorio tiene 0.0 GB de tamaño y muy pocas descargas (113), lo que indica una adopción limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_tiny_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
