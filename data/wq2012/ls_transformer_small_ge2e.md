# wq2012/ls_transformer_small_ge2e

## Resumen

`ls_transformer_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 como parte del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo resuelve la tarea de verificación e identificación de hablante: dada una grabación de audio, produce un vector de 192 dimensiones que representa la identidad vocal del hablante, permitiendo comparar muestras mediante similitud coseno.

Se trata de un transformer de tamaño "small" con 1.239.622 parámetros de inferencia (encoder más cabeza de scoring), entrenado exclusivamente sobre LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos de gradiente (~13,27 épocas) con semilla 42. Es relevante ahora porque ofrece un checkpoint reproducible y ligero que sirve como referencia controlada dentro del benchmark de FlaxSpeaker, con métricas publicadas (EER, minDCF, ROC-AUC) y código abierto en Apache 2.0.

El modelo no pretende ser un estado del arte: sus EER en dominio (13,53 % con 1 utterance y 8,10 % con 3 utterances) reflejan la diversidad limitada del corpus de entrenamiento en comparación con sistemas industriales entrenados sobre VoxCeleb2-dev. Su valor está en la reproducibilidad y en servir de base para comparaciones relativas dentro del ecosistema FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante `small`) con pooling temporal atento (ATP) |
| Parametros totales | 1.239.622 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio variable; entrenamiento con crops de 90-180 frames) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y msgpack; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (el modelo procesa audio; entrenado con LibriSpeech, corpus en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer de tamaño "small" con pooling temporal atento (ATP, Attentive Temporal Pooling), una cabeza de pooling adaptada de un artículo de identificación de idioma. La función de pérdida es GE2E softmax (Wan et al. 2018, ecuación 6) con centroides leave-one-out exactos, y la verificación se realiza mediante similitud coseno sobre embeddings de 192 dimensiones. El frontend de audio es un extractor propio de `flaxspeaker.AudioFrontend`: Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD a nivel de frame basado en energía y CMVN, que no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó sobre LibriSpeech exclusivamente (232 hablantes, 5.788 enunciados) con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), 2.400 pasos de gradiente (~13,27 épocas), warmup de 240 pasos y semilla 42, en una estación de trabajo con CPU. Se usaron crops de longitud variable U(90, 180) frames con máscara de validez exacta. El autor documenta una huella de pérdida en el paso 0 de 2,1544 (coincidente con la variante de crops variables), y una desviación estándar entre semillas 0-2 de 0,08-0,41 % absoluto en EER pooled con 1 utterance, frente a un intervalo de confianza bootstrap del 95 % de ~0,8 % con 8.000 ensayos.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio.
- Verificación de hablante (1:1) mediante similitud coseno.
- Identificación de hablante (1:N) mediante comparación de embeddings contra un conjunto de referencia.
- Evaluación multi-dominio con métricas EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap.
- Soporte de evaluación con 1 utterance y con 3 utterances (pooled).
- Frontend de audio integrado con VAD y CMVN.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de feature extraction de audio, no un LLM.
- Capacidades multilingües: no documentadas; entrenado solo con LibriSpeech (inglés).

## Casos de uso

- Verificación biométrica de acceso: el modelo genera un embedding de 192 dimensiones por utterance y compara con similitud coseno contra el embedding de referencia del usuario, permitiendo autenticación por voz en aplicaciones de control de acceso con umbrales de EER calibrados.
- Identificación de hablante en reuniones: dado un audio de reunión, se segmenta por turnos y se extraen embeddings para agrupar intervenciones por hablante (diarización asistida) usando la comparación coseno entre embeddings.
- Benchmark reproducible de investigación: sirve como checkpoint de referencia controlado dentro del benchmark FlaxSpeaker para comparar variantes de arquitectura, pooling o pérdida bajo condiciones idénticas de entrenamiento (232 hablantes, semilla 42).
- Detección de locutor en pipelines de transcripción: integrar el embedding como característica adicional en sistemas de ASR para etiquetar quién habla en cada segmento, aprovechando el frontend Mel+VAD incluido.
- Prototipado en JAX/Flax: al estar implementado en JAX con pesos en safetensors y msgpack, es adecuado para experimentos de investigación que requieran diferenciación automática o aceleración en TPU/GPU dentro del ecosistema Flax.
- Validación de sistemas de reconocimiento de hablante en dominios cruzados: el `eval_results.json` incluye evaluación en VoxCeleb1-O (subconjunto de 10 hablantes) y otros dominios, útil para medir la degradación fuera de dominio de un modelo pequeño entrenado en LibriSpeech.

## Benchmarks y rendimiento

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER LibriSpeech (paso 400) | 22,03 % | 18,20 % |
| EER LibriSpeech (paso 2000, knee) | 14,00 % | 8,50 % |
| EER LibriSpeech (paso 2400, final) | 13,53 % | 8,10 % |
| EER Universal Pooled (final) | 21,35 % | 17,00 % |

El autor indica que el `eval_results.json` contiene además minDCF, ROC-AUC, intervalos de confianza bootstrap del 95 % y resultados en el subconjunto de 10 hablantes de VoxCeleb1-O. Como referencia externa citada en la model card, sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,24M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32 incluyendo buffers de activación para audio corto).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar inferencia en tiempo real.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM; también es viable en CPU (el propio checkpoint se entrenó en CPU).
- Opciones de despliegue: la librería `flaxspeaker >= 0.8.0` (PyPI) para carga desde Hugging Face Hub o directorio local; el formato safetensors permite integración con herramientas estándar; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER (VoxCeleb1-O) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_transformer_small_ge2e` (este) | 1.239.622 | No disponible | No evaluado en lista completa; 13,53 % en LibriSpeech 1-utt | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20M (típico) | No aplica | ~0,9 % | No disponible | Referencia académica |
| EfficientTDNN (Wang et al., 2022) | <1M | No aplica | ~2 % | No disponible | Referencia académica |

La comparación es orientativa: los sistemas ECAPA-TDNN y EfficientTDNN se entrenaron sobre VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances), mientras que este checkpoint se entrenó sobre 232 hablantes de LibriSpeech, por lo que las cifras no son directamente comparables.

## Limitaciones y advertencias

- El modelo se entrenó solo con 232 hablantes de LibriSpeech; la diversidad de hablantes es muy inferior a la de benchmarks industriales, lo que limita su generalización a voces no vistas.
- Los EER absolutos (13,53 % con 1 utterance en dominio) están lejos de sistemas estado del arte; el autor lo describe explícitamente como un checkpoint de benchmark de corpus pequeño, no como un modelo de producción.
- Riesgo de sesgo por el corpus de entrenamiento: LibriSpeech contiene principalmente hablantes de inglés con características demográficas limitadas; el rendimiento en otros idiomas, acentos o condiciones acústicas no está documentado.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`) y no es compatible con `AutoFeatureExtractor` de Hugging Face, lo que requiere usar la librería `flaxspeaker` para la inferencia correcta.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que no es un producto oficial de Google y que los resultados de los papers no se reproducen a escala.
- No se documentan cuantizaciones ni latencias de producción; para despliegues reales habría que validar el rendimiento en el dominio objetivo.
- El modelo no es un LLM: no genera texto, no soporta tool calling ni razonamiento; cualquier uso fuera de la extracción de embeddings de hablante no está soportado.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_transformer_small_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
