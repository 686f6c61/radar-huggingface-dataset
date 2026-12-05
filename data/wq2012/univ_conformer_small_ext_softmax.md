# wq2012/univ_conformer_small_ext_softmax

## Resumen

`univ_conformer_small_ext_softmax` es un modelo de extracción de embeddings de locutor (speaker verification y speaker recognition) desarrollado por wq2012 dentro del proyecto FlaxSpeaker. Se trata de una reimplementación desde cero en JAX/Flax, basada únicamente en papers publicados, de los algoritmos GE2E, Dr-Vectors, ATP y PFAS descritos en la literatura de reconocimiento de locutor. El modelo no es un producto oficial de Google y no reproduce los resultados a gran escala de los papers originales.

La arquitectura combina un backbone Conformer de tamano "small" con pooling temporal atento (ATP, repurposed de un paper de identificación de idioma) y una cabeza de clasificación con objetivo Blended Extended-Set Softmax. El modelo produce embeddings de 192 dimensiones que se comparan mediante similitud coseno para verificar o identificar locutores. Con 2.029.894 parámetros de inferencia, es un modelo muy compacto orientado a benchmarks controlados.

Su relevancia es acotada: se trata de un checkpoint de benchmark convergido sobre un corpus pequeno (381 locutores, 9.447 utterances de LibriSpeech, CN-Celeb2 y VoxCeleb1), pensado para comparaciones relativas dentro del ecosistema FlaxSpeaker y no como modelo de estado del arte. Los EER absolutos (18,61 % a 1 utterance y 14,93 % a 3 utterances) están lejos de los sistemas industriales entrenados con miles de locutores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer small con pooling temporal ATP |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (crops variables de 90 a 180 frames durante entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo procesa audio, no texto; entrenado con LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax_model.msgpack |

## Arquitectura y entrenamiento

El backbone es un Conformer de tamano "small" que procesa representaciones Mel de 80 dimensiones en escala logarítmica natural a 16 kHz, con VAD a nivel de frame y CMVN mediante el frontend `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face). Sobre las representaciones del encoder se aplica pooling temporal atento (ATP) para producir un embedding de 192 dimensiones, y la verificación se realiza por similitud coseno. La cabeza de entrenamiento usa un objetivo Blended Extended-Set Softmax: 0,50 de row-softmax más 0,50 de extended-set con un desplazamiento de logit de -log N, que no coincide con la ecuación 2 del paper original.

El entrenamiento se realizó con 4.600 pasos de gradiente y mini-batches de 32 utterances (8 locutores x 4 utterances), aproximadamente 15,58 épocas sobre 9.447 utterances de 381 locutores procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, con semilla 42 y una workstation de CPU. Se usaron crops variables de U(90, 180) frames con máscara de validez exacta. El EER pooled universal evolucionó de 26,10 % (1 utterance) y 23,00 % (3 utterances) en el paso 400 a 18,61 % y 14,93 % en el paso 4600. La desviación estándar entre semillas 0-2 es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semi-anchura de aproximadamente 0,8 %.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificación de locutor (1:1) mediante similitud coseno.
- Reconocimiento e identificación de locutor (1:N) por comparación de embeddings contra una galería.
- Procesamiento multi-dominio: entrenado con datos de LibriSpeech (inglés leído), CN-Celeb2 (chino) y VoxCeleb1 (multilingüe en condiciones variadas).
- Manejo de audio de longitud variable mediante crops de 90 a 180 frames y máscara de validez.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües de texto: no disponible.
- Capacidades especiales: no dispone de modo thinking, visión ni audio generativo; es un extractor de características puro.

## Casos de uso

- Verificación biométrica de locutor en aplicaciones de control de acceso: el modelo genera un embedding de 192 dimensiones y se compara por coseno contra la plantilla registrada del usuario, con la ventaja de su reducido tamano (2 M de parámetros) para despliegue en dispositivos con recursos limitados.
- Identificación de hablantes en transcripciones de reuniones: segmentar el audio por turnos y comparar cada embedding contra una galería de participantes para atribuir intervenciones, aprovechando el entrenamiento multi-dominio del modelo.
- Diarización ligera de audio: agrupar segmentos de una grabación por similitud de embeddings para separar voces en entrevistas o podcasts, usando el modelo como extractor de características y un clustering posterior.
- Detección de locutor en pipelines de datos de entrenamiento: filtrar o etiquetar corpus de audio por identidad de hablante antes de alimentar otros sistemas de reconocimiento de voz.
- Benchmark y evaluación comparativa de sistemas de speaker verification: el checkpoint sirve como referencia controlada dentro del benchmark FlaxSpeaker para comparar variantes de arquitectura, pooling u objetivo de entrenamiento bajo condiciones idénticas.
- Investigación educativa y reproducción de papers: al ser una reimplementación JAX/Flax abierta de GE2E, Dr-Vectors, ATP y PFAS, permite estudiar e inspeccionar el comportamiento de estos algoritmos en un entorno reproducible con semilla fija.
- Prototipado rápido en CPU: con solo 2 M de parámetros y entrenamiento realizado en CPU, es viable ejecutar inferencia en entornos sin GPU para pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Paso 400 | Paso 4000 (knee) | Paso 4600 (final) |
|---|---|---|---|
| EER pooled 1-utt | 26,10 % | 18,84 % | 18,61 % |
| EER pooled 3-utt | 23,00 % | 15,20 % | 14,93 % |

Datos adicionales reportados en la model card: desviación estándar entre semillas 0-2 de 0,08-0,41 % absoluto en EER pooled 1-utt; intervalo de confianza bootstrap del 95 % (8.000 ensayos) con semi-anchura de ~0,8 %. El archivo `eval_results.json` contiene métricas multi-dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap y subconjunto de 10 locutores de VoxCeleb1-O), pero sus valores concretos no se detallan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB; el modelo tiene 2.029.894 parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entrenó en CPU, por lo que la inferencia en CPU es viable.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: la librería nativa es `flaxspeaker` (JAX/Flax); no se dispone de variantes GGUF para llama.cpp ni Ollama, ni integración documentada con vLLM o TGI, dado que es un modelo de audio y no de generación de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos de entrenamiento | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_small_ext_softmax | 2.029.894 | 381 locutores, 9.447 utterances (LibriSpeech + CN-Celeb2 + VoxCeleb1) | 18,61 % (1-utt) / 14,93 % (3-utt) en benchmark propio | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | VoxCeleb2-dev (5.994 locutores, ~1,1 M utterances) | ~0,9 % en VoxCeleb1-O completo | no disponible | Referencia publicada |
| EfficientTDNN (Wang et al., 2022) | <1 M | VoxCeleb2-dev | ~2 % | no disponible | Referencia publicada |

La comparación debe interpretarse con cautela: los EER de ECAPA-TDNN y EfficientTDNN corresponden a VoxCeleb1-O completo con entrenamiento a gran escala, mientras que el modelo de esta ficha se evalúa en un benchmark propio de 381 locutores. La model card advierte explícitamente que estos checkpoints no son estado del arte y están pensados para comparaciones relativas controladas.

## Limitaciones y advertencias

- EER absoluto elevado (18,61 % a 1 utterance) debido a la baja diversidad de locutores en entrenamiento (381 frente a miles en corpus industriales); no apto para producción de verificación biométrica real.
- Entrenado sobre un corpus pequeño y controlado; el rendimiento puede degradarse en dominios acústicos no representados.
- No es un producto oficial de Google y no reproduce los resultados a gran escala de los papers originales.
- El frontend de audio (`flaxspeaker.AudioFrontend`) no es un `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar.
- No hay variantes cuantizadas publicadas (GGUF, ONNX) ni integración con servidores de inferencia comunes.
- Idiomas soportados no documentados explícitamente; el entrenamiento incluye inglés, chino y datos multilingües de VoxCeleb1, pero sin garantías por idioma.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí existe riesgo de falsos positivos y falsos negativos en la verificación, con intervalos de confianza de ~0,8 % en las métricas reportadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para aplicaciones de seguridad o identificación legal.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgos derivados de la composición del corpus (predominio de audio leído y de celebridades).

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ext_softmax
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
