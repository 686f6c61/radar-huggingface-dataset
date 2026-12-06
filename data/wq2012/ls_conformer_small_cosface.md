# wq2012/ls_conformer_small_cosface

## Resumen

`ls_conformer_small_cosface` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Se trata de una reimplementación desde cero en JAX/Flax de algoritmos de verificación e identificación de hablante descritos en la literatura académica (GE2E, Dr-Vectors, ATP y PFAS), sin usar código ni datos propietarios. El modelo resuelve la tarea de generar representaciones vectoriales de 192 dimensiones que capturan la identidad vocal de un fragmento de audio, permitiendo comparar hablantes mediante similitud coseno.

Con solo 2.029.892 parámetros de inferencia, es un checkpoint deliberadamente pequeño, entrenado hasta convergencia sobre un corpus reducido de LibriSpeech (232 hablantes, 5.788 enunciados). Su relevancia no está en competir con sistemas estado del arte entrenados sobre VoxCeleb2 (miles de hablantes), sino en servir como referencia reproducible y controlada dentro del benchmark FlaxSpeaker, con código abierto, licencia Apache 2.0 y ejecución viable en CPU.

La arquitectura combina un backbone Conformer de tamaño "small", pooling temporal atento (ATP) y una función de pérdida CosFace con margen angular. El modelo está pensado para experimentación y comparaciones relativas, no para producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (small) + pooling temporal ATP + cabeza CosFace |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio por recortes variables de 90-180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo modela identidad de hablante, no idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y flax_model.msgpack (Flax Msgpack) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuracion "small" que procesa caracteristicas Mel de 80 dimensiones en escala logaritmica natural a 16 kHz, con deteccion de actividad vocal (VAD) a nivel de frame y normalizacion CMVN mediante el frontend `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face). Sobre las representaciones del encoder se aplica un pooling temporal atento (ATP), una cabeza originalmente propuesta para identificacion de idioma y reutilizada aqui, y una cabeza de clasificacion CosFace con margen angular. La salida es un embedding de 192 dimensiones que se compara mediante similitud coseno (scorer `cosine`).

El entrenamiento se realizo con 2.400 pasos de gradiente (batch de 64 enunciados: 8 hablantes x 4 enunciados), equivalentes a unas 26,54 epocas sobre 5.788 enunciados de 232 hablantes de LibriSpeech, con semilla 42 y en una estacion de trabajo con CPU. El warmup del margen angular se rampa linealmente durante los primeros 300 pasos. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta. La EER en dominio paso de 23,73 % (1 utterance) en el paso 400 a 8,03 % en el paso 2.400. No se documenta uso de RLHF ni DPO; la innovacion principal es la reproducibilidad completa del pipeline en JAX/Flax con presupuesto de entrenamiento acotado.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio.
- Verificacion de hablante (misma persona o no) mediante similitud coseno.
- Identificacion de hablante por comparacion contra un conjunto de embeddings de referencia.
- Scoring con atencion sin parametros (PFAS) y cabezas GE2E/Dr-Vector disponibles en los pesos.
- Evaluacion multi-dominio con metricas EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Capacidades multilingues no documentadas; el modelo no modela idioma.

## Casos de uso

- Benchmark reproducible de verificacion de hablante: usar el checkpoint como referencia controlada en experimentos comparativos dentro de FlaxSpeaker, gracias a su convergencia documentada y semillas fijas.
- Prototipado de autenticacion por voz en entornos de laboratorio: generar embeddings de 192 dimensiones y comparar con similitud coseno para validar umbrales antes de escalar a un modelo mayor.
- Segmentacion y diarizacion de audio de investigación: agrupar fragmentos de una grabacion por similitud de embeddings para separar interlocutores en corpus pequenos.
- Educacion y docencia en aprendizaje profundo de audio: el modelo, con 2 millones de parametros y entrenamiento en CPU, sirve para ilustrar pipelines completos de JAX/Flax con frontend, VAD, pooling y perdida angular.
- Validacion de pipelines de extraccion de caracteristicas: comprobar que el frontend Mel+VAD+CMVN y el formato de pesos safetensors/msgpack se integran correctamente antes de migrar a checkpoints mayores.
- Investigacion sobre perdidas metricas: comparar CosFace frente a GE2E o Dr-Vectors usando las cabezas incluidas en los pesos y las metricas de `eval_results.json`.
- Filtrado de datos de habla: detectar si dos fragmentos pertenecen al mismo hablante para deduplicar o equilibrar corpus de entrenamiento a pequena escala.

## Benchmarks y rendimiento

Resultados publicados en la model card (EER en dominio LibriSpeech y evaluacion multi-dominio):

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER LibriSpeech (paso 400) | 23,73 % | 19,00 % |
| EER LibriSpeech (paso 2000) | 8,53 % | 4,50 % |
| EER LibriSpeech (paso 2400, final) | 8,03 % | 4,10 % |
| EER Universal Pooled (final) | 17,62 % | 13,67 % |

Referencias citadas por el autor (no resultados de este modelo): ECAPA-TDNN sobre VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O completo, y sistemas de menos de 1M de parametros ~2 % (EfficientTDNN, 2022). La desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto; el intervalo bootstrap del 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en FP32 dado el tamano de 2 millones de parametros; no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU moderna; el modelo fue entrenado en CPU, por lo que la inferencia en CPU es viable.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: libreria `flaxspeaker` (PyPI) con JAX/Flax; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ls_conformer_small_cosface | 2.029.892 | recortes 90-180 frames | 8,03 % (1-utt, LibriSpeech) | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | audio variable | ~0,9 % (VoxCeleb1-O) | no disponible | referencia academica |
| EfficientTDNN (Wang et al., 2022) | <1M | audio variable | ~2 % | no disponible | referencia academica |

La comparacion directa no es equitativa: los sistemas de referencia se entrenaron sobre VoxCeleb2-dev (5.994 hablantes, ~1,1M enunciados), mientras que este checkpoint usa 232 hablantes. El autor lo presenta como referencia para comparaciones relativas dentro de FlaxSpeaker.

## Limitaciones y advertencias

- Entrenado solo con LibriSpeech (232 hablantes), por lo que la diversidad de hablantes es muy inferior a la de sistemas industriales; la EER absoluta queda acotada por ese factor.
- EER pooled de 17,62 % (1-utt) en evaluacion multi-dominio, muy lejos de estado del arte.
- No es un producto oficialmente soportado por Google; es una reimplementacion independiente.
- Riesgo de sesgo hacia las caracteristicas acusticas de LibriSpeech (lectura de libros en ingles), con posible degradacion en otros dominios o idiomas.
- El frontend no es un `AutoFeatureExtractor` estandar de Hugging Face; requiere usar `flaxspeaker.AudioFrontend`.
- No se documentan capacidades multilingues ni robustez ante ruido, canales telefonicos o audio espontaneo.
- Aunque la licencia es Apache 2.0, el uso comercial no esta validado por el autor; el checkpoint esta pensado para benchmarking controlado.
- Riesgo de falsos positivos y negativos en verificacion segun el umbral elegido; no se publican curvas DET completas.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_cosface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
