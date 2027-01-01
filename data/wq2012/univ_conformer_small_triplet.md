# wq2012/univ_conformer_small_triplet

## Resumen

`univ_conformer_small_triplet` es un extractor de embeddings de locutor (speaker embeddings) implementado en JAX/Flax por el usuario wq2012 dentro del proyecto FlaxSpeaker. Emite vectores de 192 dimensiones a partir de audio de 16 kHz, pensados para tareas de verificación e identificación de locutor mediante similitud coseno. Su arquitectura es un Conformer de tamaño "small" con pooling temporal atento (ATP) y entrenamiento con pérdida triplet.

El modelo es un checkpoint de ablación de un zoo controlado (FlaxSpeaker Ablation Zoo), entrenado sobre un subconjunto pequeño y multi-dominio compuesto por LibriSpeech, CN-Celeb2 y VoxCeleb1: 381 locutores y 9.447 enunciados, durante 4.600 pasos (unas 15,58 épocas). El autor advierte explícitamente que no está destinado a producción, sino a comparaciones relativas controladas dentro del benchmark de FlaxSpeaker.

Con 2.029.892 parámetros de inferencia (encoder más cabeza de scoring), es relevante para desarrolladores e investigadores que quieran reproducir pipelines de verificación de locutor en JAX/Flax sin depender de implementaciones propietarias, o que necesiten un modelo extremadamente ligero para experimentación en CPU o GPUs de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante "small") con pooling temporal atento (ATP) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada en tramas de audio; entrenado con recortes variables U(90, 180) tramas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y Flax msgpack; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible a nivel de idioma; el dominio de audio cubre LibriSpeech, CN-Celeb2 y VoxCeleb1 |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y Flax msgpack (`flax_model.msgpack`) |

Otros datos técnicos: dimensión de salida del embedding de 192, scorer de verificación por similitud coseno, frontend de audio con Mel de 80 dimensiones en escala logarítmica natural a 16.000 Hz, VAD por energía a nivel de trama y CMVN. El pipeline declarado en el Hub es `feature-extraction`, la librería es `flaxspeaker` y el tamaño del repositorio es de 0,0 GB.

## Arquitectura y entrenamiento

El backbone es un Conformer de configuración "small", es decir, un transformer con bloques convolucionales intercalados, adaptado a audio. Sobre las representaciones temporales del encoder se aplica un pooling temporal atento (ATP, repurposed de un paper de identificación de idioma) que colapsa la secuencia en un único vector de 192 dimensiones. La cabeza de verificación se entrena con una pérdida triplet y la comparación entre embeddings se realiza mediante similitud coseno. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino `flaxspeaker.AudioFrontend`, con Mel de 80 dimensiones a 16 kHz, VAD por energía y CMVN.

El entrenamiento se realizó desde cero en JAX/Flax para 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 locutores x 4 enunciados), un warmup de 460 pasos y semilla 42, sobre un pool controlado de 9.447 enunciados y 381 locutores con hasta 25 enunciados por locutor en el split abierto. Los recortes de audio son de longitud variable U(90, 180) tramas con máscara de validez exacta. La evolución del EER universal agrupado fue: paso 400 con 28,89 % (1-utt) y 25,97 % (3-utt); paso 4.000 con 23,79 % y 20,13 %; paso 4.600 final con 23,23 % y 19,57 %. El autor señala que, aunque la pérdida y el EER de validación han alcanzado un plateau de convergencia en este corpus pequeño, los EER absolutos están acotados por la diversidad de locutores del conjunto de entrenamiento.

Las pérdidas y componentes siguen las publicaciones citadas en la model card: GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642). Sin embargo, los experimentos originales de esos papers se ejecutaron en infraestructura y datos internos de Google, no con esta librería, y este checkpoint no constituye una reproducción a gran escala de sus resultados. El autor destaca además que, a título orientativo, sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan alrededor de 0,9 % de EER en VoxCeleb1-O, y sistemas de menos de 1 M de parámetros rondan el 2 %; los checkpoints de este zoo están entrenados en el corpus controlado de 381 locutores, no en VoxCeleb2-dev (5.994 locutores, ~1,1 M de enunciados).

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de locutor mediante similitud coseno entre embeddings.
- Identificación de locutor y clustering de hablantes a partir de los vectores extraídos.
- Soporte de audio multi-dominio en el entrenamiento (LibriSpeech, CN-Celeb2 y VoxCeleb1), aunque no se documenta cobertura lingüística explícita.
- Frontend de audio integrado (`flaxspeaker.AudioFrontend`) con Mel de 80 dimensiones, VAD por energía y CMVN.
- Métricas de evaluación soportadas: EER, minDCF y ROC-AUC.
- No se documenta soporte de tool calling, agentes, visión, audio generativo, modo de razonamiento ni otras capacidades generalistas.

## Casos de uso

- Verificación de locutor en aplicaciones de control de acceso: se extrae un embedding de la locución registrada y otro de la locución entrante, y se compara por similitud coseno. El modelo es مناسب para prototipos muy ligeros, con 2 M de parámetros.
- Investigación y benchmarking controlado de arquitecturas de speaker recognition: al ser un checkpoint de ablación del zoo FlaxSpeaker, permite comparaciones relativas entre backbones (Conformer, etc.), funciones de pooling y objetivos de entrenamiento bajo condiciones fijas.
- Clustering de grabaciones no etiquetadas: agrupar segmentos de voz de una misma persona en conjuntos de audio mediante embeddings de 192 dimensiones y métricas de distancia coseno.
- Diarización ligera en pipelines de transcripción: servir como componente de un sistema de separación de hablantes en entornos de recursos limitados.
- Reproducción de pipelines en JAX/Flax: integrar el modelo en infraestructura existente de JAX sin dependencias de implementaciones propietarias de speaker recognition.
- Experimentación en CPU o GPUs de gama baja: el tamaño reducido (2,03 M de parámetros, repo de 0,0 GB) permite entrenar, evaluar y hacer inferencia en hardware modesto, como se refleja en el entrenamiento realizado por el autor en una estación de trabajo con CPU.
- Educación y formación: entender la pipeline completa de verificación de locutor (frontend, encoder Conformer, pooling ATP, triplet loss, similitud coseno) con código abierto y licencia Apache 2.0.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de terceros (MMLU, HumanEval, GSM8K u otros), ya que no aplican a un modelo de speaker embeddings. Los únicos datos disponibles son las métricas internas del autor durante el entrenamiento, que se muestran a continuación.

| Metrica interna | Valor |
|---|---|
| EER universal agrupado, paso 400, 1-utt | 28,89 % |
| EER universal agrupado, paso 400, 3-utt | 25,97 % |
| EER universal agrupado, paso 4.000 (knee), 1-utt | 23,79 % |
| EER universal agrupado, paso 4.000 (knee), 3-utt | 20,13 % |
| EER universal agrupado, paso 4.600 (final), 1-utt | 23,23 % |
| EER universal agrupado, paso 4.600 (final), 3-utt | 19,57 % |
| Desviación estándar entre semillas 0-2, EER pool 1-utt | 0,08-0,41 % absoluto |
| Intervalo de confianza bootstrap al 95 % (8.000 pruebas) | ~0,8 % (mitad de anchura) |

El autor ofrece como orientación resultados de la literatura no obtenidos con este modelo: ECAPA-TDNN entrenado en VoxCeleb2-dev ronda 0,9 % de EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas de menos de 1 M de parámetros cerca del 2 % (Wang et al., EfficientTDNN, 2022). La comparación directa no es válida porque este checkpoint se entrenó sobre 381 locutores, no sobre VoxCeleb2-dev.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,03 M de parámetros en precisión de 32 bits, los pesos ocupan del orden de 8 MB.
- GPU recomendadas: no se especifican; el modelo se entrenó en una estación de trabajo con CPU.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y también en CPU, por su tamaño reducido.
- Opciones de despliegue: la librería oficial es `flaxspeaker` (JAX/Flax) con pesos en safetensors y Flax msgpack; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entorno de entrenamiento | EER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_triplet` | Conformer small + ATP, pérdida triplet | 2,03 M | 381 locutores, 9.447 enunciados (LibriSpeech, CN-Celeb2, VoxCeleb1) | 23,23 % (1-utt) y 19,57 % (3-utt) internos | Apache 2.0 | Hugging Face (64 descargas) y PyPI `flaxspeaker` |
| ECAPA-TDNN (referencia de literatura) | TDNN + atención | no disponible en la información | VoxCeleb2-dev (5.994 locutores, ~1,1 M enunciados) | ~0,9 % en VoxCeleb1-O | no disponible | no disponible |
| EfficientTDNN (<1 M parámetros, Wang et al., 2022) | TDNN eficiente | <1 M | no disponible | ~2 % | no disponible | no disponible |

La comparación es solo orientativa: las referencias de literatura se entrenaron sobre un corpus de locutores dos órdenes de magnitud mayor, por lo que no son directamente comparables con este checkpoint de ablación.

## Limitaciones y advertencias

- Checkpoint de ablación, no de producción: el autor indica explícitamente que es un "Paper Ablation Checkpoint (Tier 1 Controlled Zoo)" para tablas de ablación y que, para producción, se consulten los seis modelos insignia de datos completos de la colección principal de FlaxSpeaker.
- Diferencia de datos: el entrenamiento se hizo sobre 381 locutores con hasta 25 enunciados por locutor, frente a los miles de locutores de benchmarks industriales; los EER absolutos están acotados por esa diversidad.
- No es un producto oficial de Google: el autor aclara que ni el checkpoint ni la librería FlaxSpeaker son un producto oficialmente soportado por Google.
- Alucinación: conceptos de razonamiento generativo no aplican, pero el modelo puede producir embeddings poco fiables para locutores fuera de la distribución de entrenamiento.
- Sesgos: no se documentan análisis de sesgo por idioma, género, edad o acento; los corpus de entrenamiento (LibriSpeech, CN-Celeb2, VoxCeleb1) son mayoritariamente en inglés, chino y multilingüe de internet, pero no hay caracterización detallada.
- Longitud de audio: el entrenamiento usa recortes de 90 a 180 tramas; el comportamiento con segmentos mucho más cortos o más largos no está documentado.
- Compatibilidad: el frontend no es un `AutoFeatureExtractor` de Hugging Face, por lo que no se puede usar con la pipeline genérica de transformers sin la librería `flaxspeaker`.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución habituales; sin embargo, el tamaño del corpus de entrenamiento y las advertencias sobre su orientación a ablación desaconsejan su uso directo en producción sin validación adicional.
- Fecha futura de creación (2026-10-15) y referencia a arXiv:2612.45261: se recogen tal como aparecen en los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_triplet
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper citado en metadatos (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
