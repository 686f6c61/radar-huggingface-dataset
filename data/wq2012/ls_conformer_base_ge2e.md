# wq2012/ls_conformer_base_ge2e

## Resumen

`ls_conformer_base_ge2e` es un modelo de extraccion de embeddings de hablante (speaker verification/recognition) implementado en JAX/Flax por el autor wq2012 dentro del proyecto FlaxSpeaker. Combina un backbone Conformer de tamano "base" con pooling temporal atento (ATP) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out, produciendo vectores de 256 dimensiones comparables mediante similitud coseno. Cuenta con 4.551.556 parametros de inferencia (encoder y cabeza de scoring), excluyendo los pesos del clasificador usados solo en entrenamiento.

El checkpoint es un "Ablation Checkpoint" de Tier 1 del FlaxSpeaker Ablation Zoo: se entreno hasta convergencia (2.600 pasos, ~14,37 epocas, seed 42) sobre un subconjunto controlado de LibriSpeech con 232 hablantes y 5.788 utterances, en una estacion de trabajo CPU. No es una reproduccion a gran escala de los articulos originales (GE2E, Dr-Vectors, ATP, PFAS), sino una referencia reproducible para comparaciones relativas dentro del benchmark del proyecto.

Su relevancia radica en que ofrece una implementacion desde cero, limpia y con licencia Apache 2.0 en el ecosistema JAX, util para experimentacion controlada con arquitecturas Conformer y funciones de perdida de verificacion de hablante, aunque sus tasas de error absolutas quedan lejos de sistemas industriales entrenados con corpus de miles de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (backbone "base") con pooling temporal atento ATP y cabeza GE2E softmax; scoring por similitud coseno |
| Parametros totales | 4.551.558 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por recortes variables de 90 a 180 frames en entrenamiento; ventana de inferencia no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, msgpack (Flax) |

## Arquitectura y entrenamiento

El modelo usa un encoder Conformer de configuracion "base" sobre un frontend de audio de 80 dimensiones de log-Mel en escala natural a 16 kHz, con VAD por energia a nivel de frame y CMVN normalizada (implementado en `flaxspeaker.AudioFrontend`, no como `AutoFeatureExtractor` de Hugging Face). El backbone aplica pooling temporal atento ATP (adaptado del articulo de identificacion de idioma arXiv:2202.12163) para colapsar la secuencia temporal en un vector de 256 dimensiones. El entrenamiento usa el objetivo GE2E softmax con centroides exactos leave-one-out, derivado de Wan et al. (arXiv:1710.10467) y Dr-Vectors (arXiv:2104.01989); el scoring de verificacion se hace por similitud coseno, con opcion de scoring atento sin parametros PFAS (arXiv:2203.05642).

El entrenamiento se realizo durante 2.600 pasos con batch de 32 utterances (8 hablantes x 4 utterances), lo que equivale a ~14,37 epocas sobre las 5.788 utterances de LibriSpeech (232 hablantes), con warmup de 260 pasos y margen de seguridad `S_safe = X + 2 epocas`, seed 42, en CPU. Los recortes fueron de longitud variable `U(90, 180)` frames con mascara de validez exacta. El EER in-domain en LibriSpeech paso de 19,77 % (1 utterance) / 16,60 % (3 utterances) en el paso 400 a 12,13 % (1-utt) / 8,90 % (3-utt) al final; el modelo universal pooled termino en 20,32 % (1-utt) / 16,73 % (3-utt). La desviacion tipica seed-a-seed del EER pooled 1-utt es de 0,08-0,41 % absoluto y la semianchura del intervalo bootstrap al 95 % es ~0,8 %. No se empleo RLHF ni DPO: es un modelo discriminativo de embeddings entrenado con perdida GE2E.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones para verificacion e identificacion.
- Verificacion de hablante (mismo/diferente hablante) mediante similitud coseno.
- Identificacion de hablante frente a un catalogo cerrado de voces.
- Scoring atento sin parametros (PFAS) y Dr-Vectors como cabezas de verificacion disponibles en el paquete.
- Backbone Conformer orientado a audio, con pooling temporal atento ATP.
- No soporta generacion de texto, tool calling, agentes, vision ni razonamiento multi-paso.
- Capacidades multilingues no documentadas (entrenado solo con LibriSpeech, en ingles).
- Modo "thinking": no disponible.

## Casos de uso

- Verificacion biomedica de voz en prototipos academicos: el modelo produce embeddings de 256 D que se comparan por coseno, adecuado como punto de partida reproducible en entornos de investigacion con licencia Apache 2.0.
- Experimentos de ablacion controlados: disenado explicitamente para tablas de ablacion del FlaxSpeaker Ablation Zoo, permite comparar variantes de arquitectura y funcion de perdida bajo condiciones fijas.
- Identificacion de hablante en catalogos cerrados pequenos: util en demos y ejercicios docentes donde el conjunto de voces es limitado, con EER in-domain de 12,13 % (1-utt) y 8,90 % (3-utt).
- Segmentacion y diarizacion en pipelines de investigacion: al emitir un embedding por segmento de audio, puede integrarse en un pipeline JAX junto a clustering para explorar diarizacion.
- Linea base (baseline) para comparativas en articulos: sirve como referencia pública y reproducible para contrastar nuevos modelos de reconocimiento de hablante en igualdad de condiciones.
- Pruebas de robustez/longitud de recorte: permite evaluar como afectan recortes U(90, 180) frames a la calidad del embedding en experimentos academicos.
- Fine-tuning exploratorio en JAX/Flax: su implementacion completa en flaxspeaker facilita adaptar el checkpoint a conjuntos locales propios pese a la baja diversidad de hablantes del preentrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| EER in-domain LibriSpeech, 1 utterance (paso 400) | 19,77 % |
| EER in-domain LibriSpeech, 3 utterances (paso 400) | 16,60 % |
| EER in-domain LibriSpeech, 1 utterance (paso 2200, codo) | 12,60 % |
| EER in-domain LibriSpeech, 3 utterances (paso 2200, codo) | 8,80 % |
| EER in-domain LibriSpeech, 1 utterance (paso 2600, final) | 12,13 % |
| EER in-domain LibriSpeech, 3 utterances (paso 2600, final) | 8,90 % |
| Universal Pooled final, 1 utterance | 20,32 % |
| Universal Pooled final, 3 utterances | 16,73 % |
| Desviacion seed-a-seed EER pooled 1-utt (seeds 0-2) | 0,08-0,41 % absoluto |
| Semianchura CI bootstrap 95 % (8.000 ensayos) | ~0,8 % |

No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K ni sobre VoxCeleb1-O completo; los valores de referencia citados en la model card son de modelos externos (ECAPA-TDNN con ~0,9 % EER y EfficientTDNN sub-1M con ~2 % EER), no de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o centenares de MB, dado el tamano de 4,55 M de parametros y el peso del repo (0,1 GB).
- GPU recomendadas: cualquier GPU con soporte de JAX/Flax (A100, H100, RTX 4090, L4, T4); tambien ejecuta en CPU, de hecho se entreno en una estacion de trabajo CPU.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060, GTX 1650, integradas modernas), y en CPU.
- Opciones de despliegue: inferencia nativa via JAX/Flax con el paquete `flaxspeaker` (PyPI) y carga de `model.safetensors`; no se documentan exportaciones GGUF, ONNX ni soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_base_ge2e` (este) | 4.551.558 (inferencia) | Recortes U(90,180) frames; frontend 16 kHz, 80-dim log-Mel | EER 12,13 % (1-utt) / 8,90 % (3-utt) in-domain LibreSpeech | Apache 2.0 | Hugging Face wq2012, Flax/FlaxSpeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible aqui | no disponible | ~0,9 % EER VoxCeleb1-O completo | no disponible | sistemas publicados, no es este modelo |
| EfficientTDNN (<1M param, Wang et al., 2022) | <1 M | no disponible | ~2 % EER VoxCeleb1 | no disponible | sistemas publicados, no es este modelo |
| Dr-Vectors (arXiv:2104.01989) | no disponible | no disponible | no disponible | no disponible | referencia de la funcion de perdida, sin pesos aquí |

La comparacion directa no es equivalente: este checkpoint se entrena sobre 232 hablantes y los modelos de referencia sobre miles de hablantes (VoxCeleb2-dev, 5.994 hablantes, ~1,1 M utterances). Las cifras absolutas no son comparables fuera del propio benchmark de FlaxSpeaker.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado solo con LibriSpeech, una coleccion de audiolibros en ingles con 232 hablantes; no se documenta diversidad linguistica, de acento ni de canal. La model card no reporta analisis de sesgos.
- Alta tasa de error absoluta (12,13 % EER a 1-utt in-domain) frente a sistemas industriales; no apto para produccion en verificacion biomedica.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si hay riesgo de falsos positivos/negativos en verificacion por la limitada diversidad de entrenamiento.
- Limitaciones de contexto/idioma: instalado solo sobre ingles (LibriSpeech) y sin datos de idiomas soportados en metadatos; el comportamiento en otros idiomas no esta verificado.
- Licencia Apache 2.0 permite uso comercial y modificacion; no obstante la model card avisa de que "no es un producto oficialmente soportado por Google" y de que no reproduce los resultados de los articulos originales.
- Caveat de produccion: es un Ablation Checkpoint (Tier 1) del FlaxSpeaker Ablation Zoo, entrenado en CPU con 2.600 pasos y seed 42; para uso serio se sugiere la coleccion principal de los 6 checkpoints full-data de FlaxSpeaker.
- El checkpoint fue entrenado con recortes variables `U(90, 180)` frames; evaluar con recortes fijos puede alterar las metricas (la model card senala que la huella de perdida en paso 0 es 2,143 para variable frente a 2,1324 para 180 fijo).
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; requiere usar `flaxspeaker.AudioFrontend` para evitar discrepancias de preprocesado.
- El repositorio incluye un segundo archivo Flax (`flax_model.msgpa...`, truncado en la info); conviene verificar la integridad antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_base_ge2e
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- arXiv:1710.10467 (GE2E): https://arxiv.org/abs/1710.10467
- arXiv:2104.01989 (Dr-Vectors): https://arxiv.org/abs/2104.01989
- arXiv:2202.12163 (ATP): https://arxiv.org/abs/2202.12163
- arXiv:2203.05642 (PFAS): https://arxiv.org/abs/2203.05642
- arXiv:2612.45261 (referenciado en tags): https://arxiv.org/abs/2612.45261
