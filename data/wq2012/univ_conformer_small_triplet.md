# wq2012/univ_conformer_small_triplet

## Resumen
`univ_conformer_small_triplet` es un checkpoint de extracción de embeddings de locutor publicado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos clásicos de verificación de locutor (GE2E, Dr-Vectors, ATP y PFAS) basada únicamente en papers publicados. El modelo usa un backbone Conformer de tamaño "small" con pooling temporal atento (ATP), entrenado con una pérdida triplet y evaluado mediante similitud coseno, y produce vectores de representación de 192 dimensiones a partir de audio de 16 kHz.

Con 2.029.892 parámetros de inferencia (encoder más cabeza de scoring, excluyendo el clasificador de entrenamiento), está pensado como checkpoint de ablación en un zoo controlado de 55 modelos, no como un sistema de producción. Se entrenó en un subconjunto controlado de 9.447 utterances y 381 locutores procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, durante 4.600 pasos (~15,58 épocas) con batch de 32 utterances (8 locutores x 4 utterances), semilla 42 y margen de seguridad de 2 épocas.

Su relevancia es metodológica: permite comparar de forma reproducible variantes de arquitectura, pooling y función de pérdida dentro de FlaxSpeaker en un entorno autocontenido, además de servir como referencia ligera (poco más de 2M de parámetros) que puede ejecutarse en CPU. Los EER absolutos están limitados por la diversidad de locutores del corpus de entrenamiento, muy inferior a la de benchmarks industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`), backbone de extracción de características de audio |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio variable con recortes de 90-180 frames durante entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de locutor independiente del idioma; entrenado con LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension de salida | 192 |
| Pooling temporal | ATP (Attentive Temporal Pooling) |
| Objetivo de entrenamiento | Triplet |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel logarítmico natural de 80 dimensiones a 16.000 Hz + VAD por energía a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline HF | feature-extraction |
| Datasets de entrenamiento | LibriSpeech ASR, CN-Celeb2, VoxCeleb1 |

## Arquitectura y entrenamiento
El modelo emplea un backbone Conformer de tamaño `small` (convolución + atención multi-cabeza en cada bloque) seguido de un pooling temporal atento (ATP) que agrega la secuencia en un vector de 192 dimensiones. Sobre ese embedding se aplica una pérdida triplet y la verificación se realiza con similitud coseno, siguiendo la línea de trabajos GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642). El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino el componente `flaxspeaker.AudioFrontend`, que calcula Mel logarítmico natural de 80 dimensiones a 16 kHz, aplica VAD por energía por frame y normalización CMVN.

El entrenamiento se realizó con 4.600 pasos de gradiente, batch de 32 utterances (8 locutores x 4 utterances), warmup de 460 pasos y semilla 42 sobre 9.447 utterances de 381 locutores (LibriSpeech + CN-Celeb2 + VoxCeleb1), lo que equivale a ~15,58 épocas con márgenes de recorte variable `U(90, 180)` frames y máscara de validez exacta. El EER universal pooled evolucionó de 28,89% (1 utterance) / 25,97% (3 utterances) en el paso 400 a 23,79% / 20,13% en el paso 4000 y 23,23% / 19,57% en el paso 4600. La desviación estándar entre semillas (0-2) del EER pooled a 1 utterance es de 0,08-0,41% absoluto, y el intervalo de confianza bootstrap al 95% con 8.000 ensayos tiene una semianchura de ~0,8%.

## Capacidades
- Extracción de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de locutor (1:1) mediante similitud coseno entre embeddings.
- Identificación de locutor (1:N) agrupando o comparando embeddings contra una galería.
- Reconocimiento de locutor a nivel de utterance con recortes variables (90-180 frames en entrenamiento).
- Procesado de audio multidominio (inglés de LibriSpeech, chino de CN-Celeb2 y VoxCeleb1) gracias al entrenamiento "universal" combinado.
- Inferencia en JAX/Flax, ejecutable en CPU según la model card.
- Métricas de evaluación del propio zoo: EER, minDCF y ROC-AUC.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso; es un extractor de características de audio.

## Casos de uso
- Verificación de locutor en aplicaciones de acceso: se extrae el embedding del audio de entrada y se compara por coseno con el embedding de referencia del usuario; el modelo es adecuado por su tamaño reducido (2M de parámetros) y su ejecución en CPU.
- Identificación de locutor en grabaciones cortas: generar embeddings de una galería de locutores y buscar el más cercano; útil en tareas de diarización sencilla a nivel de utterance.
- Ablación metodológica: servir como checkpoint de referencia para comparar variantes de pooling (ATP frente a otras alternativas) o de pérdida (triplet frente a GE2E/Dr-Vectors/PFAS) dentro de FlaxSpeaker.
- Prototipado de sistemas de autenticación por voz en entornos con recursos limitados, aprovechando que el modelo cabe en CPU y no requiereGPU.
- Evaluación reproducible de pipelines de audio multilingües: emplear LibriSpeech (inglés), CN-Celeb2 (chino) y VoxCeleb1 como conjunto controlado para validar el frontend y la normalización CMVN.
- Integración en herramientas de anonimización o control de calidad de audio, detectando cambios de locutor mediante comparación de embeddings consecutivos.
- Punto de partida para fine-tuning en dominios específicos (por ejemplo, un conjunto reducido de locutores de una organización) antes de escalar a modelos entrenados con corpus de miles de locutores.

## Benchmarks y rendimiento
Los únicos resultados publicados en la información disponible son las métricas EER universal pooled del propio zoo durante el entrenamiento, no comparables de forma directa con benchmarks externos:

| Metrica | Valor |
|---|---|
| EER pooled 1 utterance (paso 4600, final) | 23,23 % |
| EER pooled 3 utterances (paso 4600, final) | 19,57 % |
| EER pooled 1 utterance (paso 4000, codo) | 23,79 % |
| EER pooled 3 utterances (paso 4000, codo) | 20,13 % |
| EER pooled 1 utterance (paso 400) | 28,89 % |
| EER pooled 3 utterances (paso 400) | 25,97 % |
| Desviacion entre semillas 0-2 (EER pooled 1 utterance) | 0,08 - 0,41 % absoluto |
| IC bootstrap 95 % (8.000 ensayos) | semianchura ~0,8 % |

La model card cita, a modo de orientación, que sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020) y que sistemas de menos de 1M de parámetros rondan el 2 % (Wang et al., EfficientTDNN, 2022). Esos números corresponden a corpus de miles de locutores, mientras que este checkpoint se entrenó con 381 locutores, por lo que la comparación no es equivalente. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de texto.

## Requisitos de hardware
- VRAM estimada para inferencia: mínima. Con 2.029.892 parámetros en precisión completa (~8 MB de pesos en float32), cabe con holgura en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se necesitan GPU; la model card indica que el entrenamiento se hizo en una estación de trabajo con CPU. Cualquier GPU (RTX 4090, A100, H100) acelera la inferencia pero es innecesaria.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo modernas (por ejemplo RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: la librería `flaxspeaker` (PyPI) sobre JAX/Flax; los pesos en SafeTensors y Msgpack son compatibles con flujos de JAX, aunque no se ha documentado integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El tamaño del modelo y la ejecución en CPU indican latencias potencialmente bajas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_triplet` (wq2012) | 2,03 M (inferencia) | Audio a 16 kHz, recortes variables | EER pooled 23,23 % (1 utt) / 19,57 % (3 utt) en corpus controlado de 381 locutores | Apache 2.0 | Hugging Face + GitHub + PyPI |
| Syst. ECAPA-TDNN (Desplanques et al., 2020) | No disponible | Audio a 16 kHz | ~0,9 % EER en VoxCeleb1-O | No disponible en la informacion | Publicado en paper; pesos no especificados |
| Syst. EfficientTDNN (Wang et al., 2022) | < 1 M | Audio a 16 kHz | ~2 % EER | No disponible en la informacion | Publicado en paper; pesos no especificados |
| Otros modelos del FlaxSpeaker Ablation Zoo | Variable | Audio a 16 kHz | Métricas propias del zoo (EER, minDCF, ROC-AUC) | Apache 2.0 | Hugging Face (colección de 55 modelos) |

La comparación con ECAPA-TDNN y EfficientTDNN es meramente orientativa: esos sistemas se entrenaron en corpus con miles de locutores (VoxCeleb2-dev, 5.994 locutores), mientras que este checkpoint se entrena en 381 locutores, por lo que la brecha de EER refleja principalmente la escala del corpus de entrenamiento.

## Limitaciones y advertencias
- No es un producto oficialmente soportado por Google: la implementación y el modelo son una reimplementación independiente basada en papers.
- Checkpoint de ablación, no de producción: la model card recomienda usar los 6 modelos completos de la colección principal de FlaxSpeaker para uso real.
- EER altos en términos absolutos (23,23 % con 1 utterance): limitado por la diversidad del corpus de entrenamiento (381 locutores, ≤25 utterances por locutor) frente a benchmarks industriales con miles de locutores.
- Riesgo de sesgo por dominio e idioma: el entrenamiento combina tres fuentes (LibriSpeech, CN-Celeb2, VoxCeleb1); el rendimiento fuera de esos dominios no está documentado.
- La verificación depende del frontend `flaxspeaker.AudioFrontend` (VAD + CMVN): no es un `AutoFeatureExtractor` de Hugging Face, lo que puede complicar la integración con pipelines estándar de Hugging Face.
- El margen de confianza es relevante: el IC bootstrap al 95 % tiene una semianchura de ~0,8 % y la variación entre semillas llega a 0,41 % en EER pooled a 1 utterance.
- Licencia Apache 2.0: permite uso comercial, pero dado el carácter de checkpoint de ablación y la falta de garantías, no se recomienda desplegarlo en producción sin validación en el dominio objetivo.
- No se han publicado datos de cuantización específicos ni resultados de latencia/throughput.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_triplet
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
