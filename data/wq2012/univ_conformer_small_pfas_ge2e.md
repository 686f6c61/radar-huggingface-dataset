# wq2012/univ_conformer_small_pfas_ge2e

## Resumen

`univ_conformer_small_pfas_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano pequeno con pooling temporal PFAS y se entrena con una funcion de perdida GE2E softmax, produciendo representaciones de 640 dimensiones aptas para tareas de verificacion e identificacion de hablante.

Con 2.162.187 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador de entrenamiento) y un repositorio de 0,1 GB en formato safetensors, es un checkpoint ligero pensado para experimentos controlados. No obstante, el propio autor lo etiqueta explicitamente como un checkpoint de ablacion de "Tier 1 Controlled Zoo": fue entrenado sobre un subconjunto reducido de 9.447 enunciados de 381 hablantes (LibriSpeech, CN-Celeb2 y VoxCeleb1), no sobre corpus completos, por lo que sus cifras de EER no son comparables con sistemas de produccion entrenados en miles de hablantes.

Su relevancia actual es metodologica: sirve como referencia reproducible para comparar variantes de arquitectura, pooling y funcion de perdida dentro del benchmark FlaxSpeaker, y para verificar la implementacion en JAX/Flax de tecnicas de speaker verification. Para uso en produccion, el autor recomienda los seis modelos "flagship" de datos completos de la coleccion principal de FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal PFAS y cabeza de scoring PFAS-SN |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio; se entreno con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo agnostico al idioma; entrenado con datos multilingues: LibriSpeech en ingles, CN-Celeb2 en chino, VoxCeleb1 multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (JAX/Flax) |
| Dimension de salida (embedding) | 640 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |
| Datasets de entrenamiento | LibriSpeech, CN-Celeb2, VoxCeleb1 (381 hablantes, 9.447 enunciados) |
| Pasos de entrenamiento | 4.600 pasos x 32 enunciados (~15,58 epocas), semilla 42 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuracion "small" (atencion mas convolucion, el estandar en reconocimiento de voz y hablante). Sobre las representaciones del encoder se aplica un pooling temporal PFAS (*Parameter-Free Attentive Scoring*, arXiv:2203.05642), y la verificacion se realiza con PFAS-SN, una extension del propio FlaxSpeaker que combina atencion de frames `shared_nonlinear` con un ancla global ATP (4 claves x (32 + 128)). El modelo produce embeddings de 640 dimensiones. El objetivo de entrenamiento es GE2E softmax sobre la matriz de test-vs-enrollment con particion par/impar del batch (en lugar de centroides leave-one-out), porque el scoring no es coseno.

El entrenamiento se llevo a cabo en una estacion de trabajo con CPU, semilla 42, con 4.600 pasos de gradiente y mini-batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 15,58 epocas sobre 9.447 enunciados de 381 hablantes procedentes de tres dominios (LibriSpeech, CN-Celeb2, VoxCeleb1). Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta y un margen de seguridad de 2 epocas sobre el presupuesto. La EER agrupada universal evoluciono de 24,41 % (1 enunciado) / 21,37 % (3 enunciados) en el paso 400, a 19,20 % / 16,00 % en el paso 4.000, y a 18,31 % / 15,53 % en el paso 4.600 final. La desviacion tipica entre semillas (0-2) es de 0,08-0,41 puntos absolutos, y el intervalo de confianza bootstrap al 95 % (8.000 ensayos) tiene una semianchura de ~0,8 puntos. El autor advierte explicitamente que las cifras absolutas estan limitadas por la diversidad de hablantes del corpus de 381 hablantes, frente a sistemas industriales entrenados con miles de hablantes (por ejemplo, ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O).

## Capacidades

- Extraccion de embeddings de hablante de 640 dimensiones a partir de audio a 16.000 Hz.
- Verificacion de hablante (comparacion de pares de audio) mediante el scorer PFAS-SN.
- Identificacion de hablante (comparacion frente a un conjunto de enrollments).
- Reconocimiento de hablante independiente del idioma en la medida en que lo permitan los datos de entrenamiento multilingues (ingles, chino y multilingue de VoxCeleb1).
- Pipeline de `feature-extraction` en Hugging Face.
- Modelo disenado para experimentos de ablacion y comparaciones relativas controladas dentro del benchmark FlaxSpeaker.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo thinking.

## Casos de uso

- Verificacion de hablante en prototipos academicos: dadas dos grabaciones, extraer los embeddings de 640 dimensiones y aplicar el scorer PFAS-SN para obtener una puntuacion de similitud y decidir si pertenecen al mismo hablante. Es adecuado para validar implementaciones en JAX/Flax y reproducir experimentos con resultados documentados.
- Ablaciones controladas de arquitectura: comparar las variantes de la coleccion FlaxSpeaker Ablation Zoo (55 modelos) variando backbone, pooling o funcion de perdida manteniendo fijo el corpus de 381 hablantes, lo que permite aislar el efecto de cada componente.
- Autenticacion por voz en entornos controlados de baja exigencia: en demos, laboratorios o pruebas internas con un numero reducido de hablantes y condiciones acusticas limpias, el modelo puede servir como primera aproximacion a un sistema de identificacion.
- Segmentacion y agrupacion de audio (diarizacion ligera): extraer embeddings por segmento y agruparlos por similitud para diferenciar voces en grabaciones de reuniones o entrevistas con pocos participantes.
- Investigacion reproducible sobre funciones de perdida: el checkpoint permite estudiar el comportamiento de GE2E softmax con scoring no coseno y comparar sus curvas de EER frente a otras variantes del zoo, con semillas y fingerprints documentados.
- Ensenanza y formacion tecnica: sirve como ejemplo autocontenido y ligero (0,1 GB, 2,16 M de parametros) para explicar pipelines de speaker embedding, frontend Mel, VAD y pooling atencional en JAX/Flax.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de EER agrupada universal a lo largo del entrenamiento (metrica propia del benchmark FlaxSpeaker), sin comparacion directa con otros modelos:

| Metrica | Paso 400 | Paso 4.000 | Paso 4.600 (final) |
|---|---|---|---|
| EER agrupada, 1 enunciado | 24,41 % | 19,20 % | 18,31 % |
| EER agrupada, 3 enunciados | 21,37 % | 16,00 % | 15,53 % |

Las metricas declaradas en los tags del modelo son EER, min-DCF y ROC-AUC, pero en la informacion disponible solo se proporcionan valores de EER. Como orientacion, el autor cita ~0,9 % EER para ECAPA-TDNN en VoxCeleb1-O y ~2 % para sistemas de menos de 1 M de parametros, siempre advirtiendo que su corpus de 381 hablantes no es comparable con VoxCeleb2-dev.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2,16 M de parametros (~8,6 MB en float32), el modelo es extremadamente ligero y cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no disponible; el checkpoint se entreno en una estacion de trabajo con CPU, por lo que no requiere GPU para inferencia.
- GPU de consumo: si, cabe en cualquier GPU de consumo e integrada; incluso se ejecuta en CPU.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax) desde PyPI; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de audio de este tipo).
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 0,1 GB.
- Entrada: audio a 16.000 Hz con frontend Mel de 80 dimensiones; recortes de entrenamiento de 90 a 180 frames.

## Comparativa con modelos similares

No hay comparativas de rendimiento publicadas en la informacion disponible entre este checkpoint y modelos externos. Como referencia cualitativa, el autor menciona sistemas de la literatura (no incluidos en esta ficha con datos propios):

| Modelo | Parametros | Datos de entrenamiento | EER en VoxCeleb1-O | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_small_pfas_ge2e | 2,16 M (inferencia) | 381 hablantes, 9.447 enunciados | 18,31 % (1 utt) / 15,53 % (3 utt) en su benchmark propio, no en VoxCeleb1-O | Apache 2.0 | Hugging Face (55 descargas) |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | VoxCeleb2-dev (5.994 hablantes, ~1,1 M enunciados) | ~0,9 % segun el autor | no disponible | no disponible |
| EfficientTDNN (Wang et al., 2022) | < 1 M | no disponible | ~2 % segun el autor | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de ablacion: el autor lo describe como "Tier 1 Controlled Zoo", entrenado con un subconjunto pequeno y controlado para tablas de ablacion; no es un modelo de datos completos ni una reproduccion a gran escala de los papers.
- Diversidad limitada de hablantes: solo 381 hablantes (<= 25 enunciados por hablante), frente a corpus industriales con miles de hablantes; el EER absoluto esta acotado por esta limitacion.
- EER elevada: 18,31 % (1 enunciado) y 15,53 % (3 enunciados) en su propio benchmark, muy lejos de los sistemas de produccion (~0,9 % en VoxCeleb1-O).
- No es un producto oficial de Google; es una reimplementacion independiente en JAX/Flax a partir de papers publicados, sin codigo ni datos propietarios.
- Debe usarse para comparaciones relativas dentro del benchmark FlaxSpeaker, no como modelo de estado del arte.
- No es un modelo generativo: no produce texto ni respuestas; solo embeddings de hablante.
- El frontend es especifico de `flaxspeaker.AudioFrontend` (Mel de 80 dimensiones a 16 kHz, VAD por energia, CMVN) y no es el estandar de Hugging Face; la integracion con otros pipelines requiere adaptar el preprocesado.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja el uso en produccion y remite a los modelos flagship de datos completos.
- Riesgos de alucinacion y sesgos: no aplican en el sentido generativo; no obstante, el rendimiento puede degradarse en idiomas, acentos o condiciones acusticas poco representados en el corpus de entrenamiento.
- Solo 55 descargas y 0 likes en el momento de la consulta, lo que indica adopcion muy baja y escaso soporte de la comunidad.
- No se proporcionan valores de min-DCF ni ROC-AUC, ni requisitos de hardware ni latencias medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_pfas_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP, Attentive Temporal Pooling for Conformer-based Streaming Language Identification: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
