# wq2012/ls_resnet_small_ge2e

## Resumen

`ls_resnet_small_ge2e` es un modelo de extracción de embeddings de locutor (speaker embeddings) desarrollado por el autor de Hugging Face `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos clásicos de verificación de locutor. El modelo combina un backbone ResNet de tamano pequeno con pooling temporal ASP (Attentive Statistics Pooling) y se entrena con la función de pérdida GE2E softmax, produciendo representaciones de 192 dimensiones que se comparan mediante similitud coseno. Su propósito es generar embeddings que permitan verificar o identificar hablantes a partir de audio.

Es relevante ahora porque forma parte del FlaxSpeaker Ablation Zoo, un conjunto controlado de 55 checkpoints disenado para tablas de ablación reproducibles en investigación, con pesos en formato SafeTensors y código abierto en JAX. No obstante, es un checkpoint de ablación entrenado sobre un subconjunto pequeno y controlado (LibriSpeech, 232 locutores, 5.788 enunciados), no un modelo de producción: el propio autor recomienda usar los seis modelos flagship de datos completos para despliegues reales. Con 2.239.922 parámetros de inferencia y un repo de 0,1 GB, es un modelo muy ligero orientado a experimentación comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (variante small) con pooling temporal ASP; backbone convolucional, no transformer |
| Parametros totales | 2.239.922 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento). Metadatos del Hub: 2.243.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio con recortes variables de 90 a 180 frames (U(90, 180)) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con LibriSpeech, audio en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax nativo (`flax_model.msgpack`) |

Especificaciones adicionales: dimensión de salida del embedding 192, frontend de audio de 80 dimensiones Mel en escala logarítmica natural a 16.000 Hz con VAD por energía a nivel de frame y CMVN, scorer de verificación por similitud coseno, objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos.

## Arquitectura y entrenamiento

El modelo usa un backbone ResNet de variante small como extractor de características sobre espectrogramas Mel de 80 dimensiones calculados a 16 kHz, con VAD por energía y normalización CMVN por utterance. Sobre las características temporales aplica ASP (Attentive Statistics Pooling), un pooling con atención derivado de un paper de identificación de idioma, que agrega estadísticas de primer y segundo orden ponderadas por atención para producir el embedding de 192 dimensiones. La verificación se realiza comparando embeddings mediante similitud coseno.

El entrenamiento emplea la pérdida GE2E softmax (Wan et al., 2018, ecuación 6) con centroides leave-one-out exactos, en mini-lotes de 32 utterances (8 locutores x 4 utterances), durante 2.600 pasos de gradiente con warmup de 260 pasos, lo que equivale a unas 14,37 épocas sobre 5.788 utterances de LibriSpeech (232 locutores, hasta 25 utterances por locutor), con semilla 42 y sobre una estación de trabajo con CPU. Se usaron recortes de longitud variable U(90, 180) frames con máscara de validez exacta. El EER en dominio (LibriSpeech) evolucionó de 13,60% (1-utt) / 11,60% (3-utt) en el paso 400 a 9,53% (1-utt) / 6,00% (3-utt) en el paso 2600; con pooling universal los valores finales son 20,12% (1-utt) y 15,87% (3-utt). La desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 puntos absolutos, y el intervalo de confianza bootstrap al 95% con 8.000 ensayos tiene una semianchura de ~0,8%.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones para verificación e identificación de hablantes.
- Verificación de locutor mediante similitud coseno entre embeddings.
- Identificación de locutor (1:N) comparando el embedding de consulta contra una galería de locutores.
- Pooling con atención (ASP) que permite operar sobre utterances de longitud variable (recortes de 90 a 180 frames).
- Frontend de audio con VAD por energía y CMVN que reduce el impacto de silencios y variaciones de canal.
- Métricas de evaluación publicadas: EER, minDCF y ROC-AUC.
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües: es un modelo exclusivamente de feature extraction de audio.

## Casos de uso

- Investigación en ablaciones comparativas: el checkpoint está disenado como parte del FlaxSpeaker Ablation Zoo para tablas de ablación controladas, donde se compara su EER frente a otras configuraciones de arquitectura, pooling y pérdida bajo el mismo presupuesto de entrenamiento.
- Verificación biométrica de locutor en prototipos: con embeddings de 192 dimensiones y scoring coseno, se puede construir un sistema de verificación 1:1 comparando el embedding de una muestra de audio contra el registro del locutor.
- Identificación de hablante en corpus pequenos: puede usarse para agrupar o etiquetar hablantes en conjuntos de音频 con decenas de locutores, aprovechando el VAD integrado para descartar silencios.
- Aplicaciones de diarización como componente auxiliar: los embeddings por segmento pueden alimentar algoritmos de clustering (por ejemplo, agglomerative clustering) para separar quién habla en cada tramo de una grabación.
- Validación de pipelines en JAX/Flax: al ser una reimplementación desde cero en JAX con pesos SafeTensors y MessagePack, sirve para probar flujos de inferencia en ese ecosistema sin dependencias de frameworks propietarios.
- Referencia de bajo coste para benchmarking: con 2,24M de parámetros y 0,1 GB de repo, permite ejecutar evaluaciones de EER/minDCF en hardware modesto, incluso en CPU, como línea base frente a modelos mayores.
- Reproducción de resultados de papers: facilita comprobar el comportamiento de las pérdidas GE2E y Dr-Vectors en un entorno autocontenido y auditable.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son EER de verificación en dominio (LibriSpeech) a lo largo del entrenamiento, con semilla 42:

| Paso | EER pooled 1-utt | EER pooled 3-utt | Pooling universal 1-utt | Pooling universal 3-utt |
|---|---|---|---|---|
| 400 | 13,60% | 11,60% | no disponible | no disponible |
| 2200 (rodilla) | 9,83% | 6,30% | no disponible | no disponible |
| 2600 (final) | 9,53% | 6,00% | 20,12% | 15,87% |

La model card cita, solo a modo de orientación, que los sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan aproximadamente 0,9% de EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020) y que sistemas de menos de 1M de parámetros alcanzan cerca del 2% (Wang et al., EfficientTDNN, 2022). No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 2,24M de parámetros el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB de pesos en precisión completa). No se publican cifras de cuantización porque no hay formatos cuantizados disponibles.
- GPU recomendadas: no se especifica ninguna; el entrenamiento se realizó en una estación de trabajo con CPU, lo que indica que la inferencia es viable en CPU.
- Compatibilidad con GPU consumer: sí, en modelos como RTX 3060, RTX 4090 o incluso GPUs integradas, aunque no hay datos oficiales de latencia.
- Opciones de despliegue: la librería nativa es `flaxspeaker` (JAX/Flax, disponible en PyPI). Los pesos también están en SafeTensors (`model.safetensors`) y en formato Flax MessagePack (`flax_model.msgpack`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son herramientas orientadas a este tipo de modelo de embeddings de audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible. Como referencias indirectas citadas por el autor:

| Modelo | Parametros | Datos de entrenamiento | EER publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ls_resnet_small_ge2e (este) | 2,24M | LibriSpeech, 232 locutores, 5.788 utterances | 9,53% (1-utt) / 6,00% (3-utt) en dominio | apache-2.0 | Hub, FlaxSpeaker Ablation Zoo |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | VoxCeleb2-dev (5.994 locutores, ~1,1M utterances) | ~0,9% en VoxCeleb1-O | no disponible en la info | paper, no checkpoint |
| EfficientTDNN (Wang et al., 2022) | <1M | no disponible | ~2% en VoxCeleb1-O | no disponible en la info | paper |

La comparación no es homogénea: los dos sistemas de referencia se entrenaron en corpus de miles de locutores, mientras que este checkpoint está entrenado en un subconjunto controlado de 232 locutores, por lo que las cifras no son directamente comparables.

## Limitaciones y advertencias

- Checkpoint de ablación, no de producción: el autor indica explícitamente que es un checkpoint para tablas de ablación del paper y recomienda los seis modelos flagship de datos completos para uso real.
- Diversidad de locutores limitada: entrenado con 232 locutores de LibriSpeech (hasta 25 utterances por locutor), lo que acota los EER absolutos frente a modelos entrenados con miles de locutores. El propio autor advierte que los EER no deben interpretarse como estado del arte.
- Sesgo de dominio: entrenado únicamente con LibriSpeech (inglés, lectura), por lo que el rendimiento fuera de dominio (otras lenguas, audio telefónico, ruido, conversación espontánea) no está caracterizado y puede degradarse notablemente.
- No es producto oficial de Google: descargo de responsabilidad explícito en la model card; la librería es una reimplementación desde cero basada solo en papers publicados.
- Riesgo de verificación errónea: sin datos de minDCF ni ROC-AUC publicados en la información disponible pese a listarse como métricas, no se puede evaluar el comportamiento a umbrales operativos.
- Licencia Apache 2.0: permite uso comercial con atribución, pero dada la naturaleza de ablación y los avisos del autor no se recomienda su despliegue en producción.
- Frontend no estándar: el preprocesado de audio (Mel logarítmico, VAD, CMVN) usa `flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar.
- No dispone de cuantizaciones publicadas ni de formatos para herramientas de despliegue ampliamente extendidas.
- El modelo no genera texto ni razona: cualquier uso que requiera descripción o interpretación de audio necesita un modelo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_resnet_small_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper del modelo (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
