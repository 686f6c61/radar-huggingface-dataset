# wq2012/univ_conformer_small_sphereface

## Resumen

`univ_conformer_small_sphereface` es un modelo de extracción de embeddings de hablante (speaker verification / speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje: recibe audio y produce un vector de 192 dimensiones que representa la identidad del hablante, de modo que dos fragmentos del mismo hablante quedan próximos en el espacio de embeddings y dos de hablantes distintos quedan alejados. Resuelve tareas de verificación (¿son la misma persona?) e identificación (¿quién habla?) mediante similitud coseno.

Técnicamente es una arquitectura Conformer de tamaño "small" con pooling temporal atento (ATP) y objetivo de entrenamiento SphereFace, implementada desde cero en JAX/Flax a partir de los artículos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin código ni datos propietarios. El checkpoint tiene solo 2.029.892 parámetros de inferencia (encoder más cabeza de scoring), lo que lo sitúa en la categoría de modelos ultra-ligeros.

Es relevante ahora porque ofrece una implementación reproducible y abierta (licencia Apache 2.0) de algoritmos de reconocimiento de hablante, entrenada hasta convergencia sobre un corpus controlado de 381 hablantes y 9.447 enunciados. El autor advierte explícitamente de que es un checkpoint de benchmark sobre corpus pequeño, no una reproducción a gran escala de los resultados de los artículos, y que sirve para comparaciones relativas controladas dentro del ecosistema FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (trabaja con recortes variables de 90-180 frames de audio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo agnóstico al idioma; entrenado con LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax_model.msgpack (params nativos Flax) |
| Dimension del embedding de salida | 192 |
| Objetivo de entrenamiento | SphereFace |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz + VAD por energia a nivel de frame + CMVN |
| Libreria | `flaxspeaker` >= 0.8.0 (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un Conformer (transformer con convoluciones integradas) de configuración `small`, seguido de una cabeza de pooling temporal atento (ATP, tomada de un artículo de identificación de idioma) que agrega la secuencia de frames en un único vector de 192 dimensiones. Sobre ese embedding se aplica un objetivo SphereFace (variante angular de las pérdidas de margen) y la verificación se realiza por similitud coseno. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino un componente propio de `flaxspeaker` que calcula Mel de 80 dimensiones en escala logarítmica natural a 16 kHz, aplica VAD por energía y normalización CMVN.

El entrenamiento se realizó sobre un pool multi-dominio de 381 hablantes y 9.447 enunciados, combinando LibriSpeech, CN-Celeb2 y VoxCeleb1, con recortes de longitud variable U(90, 180) frames y máscara de validez exacta. Se ejecutaron 4.600 pasos de gradiente (warmup de 460, semilla 42) con mini-batches de 64 enunciados (8 hablantes x 4 enunciados), equivalentes a unas 31,16 épocas, sobre una estación de trabajo con CPU. El EER universal agrupado evolucionó de 26,93 % (1 enunciado) / 24,17 % (3 enunciados) en el paso 400 a 14,20 % / 11,07 % en el paso 4.600. La desviación típica entre semillas 0-2 es de 0,08-0,41 % absoluto, mientras que el intervalo de confianza bootstrap del 95 % (8.000 ensayos) tiene una semianchura de ~0,8 %. El autor subraya que estos resultados están acotados por la diversidad de hablantes del corpus y no son comparables a sistemas industriales entrenados con miles de hablantes.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (1:1): decidir si dos fragmentos de audio corresponden a la misma persona mediante similitud coseno.
- Identificación de hablante (1:N): asignar un audio a un hablante registrado comparando embeddings.
- Agregación multi-utterance (1-utt y 3-utt): combinar varios enunciados de un mismo hablante para mejorar el EER.
- Funcionamiento multi-dominio: entrenado conjuntamente con datos de lectura (LibriSpeech), chino (CN-Celeb2) e inglés espontáneo (VoxCeleb1).
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas formalmente, pero el corpus de entrenamiento es multilingüe (inglés y chino).
- Capacidades especiales: VAD por energía integrado en el frontend y máscara de validez para recortes de longitud variable.

## Casos de uso

- Verificación biométrica de acceso por voz: el modelo genera un embedding de 192 dimensiones del audio entrante y lo compara por similitud coseno con el embedding de referencia del usuario, con un umbral calibrado sobre el EER objetivo. Su tamaño de 2 M de parámetros permite ejecutarlo en el propio dispositivo.
- Diarización de reuniones: segmentar una grabación y agrupar los segmentos por hablante usando los embeddings y clustering (por ejemplo, k-means o agglomerative), aprovechando la capacidad de combinar varios enunciados por hablante.
- Detección de locutor en centros de llamadas: comprobar que quien habla coincide con el titular de la cuenta antes de realizar operaciones sensibles, integrando el modelo como microservicio de feature extraction.
- Filtrado y curación de datasets de audio: calcular embeddings para todo un corpus y detectar duplicados o hablantes sobrerrepresentados antes de entrenar otros modelos, gracias a la salida compacta y determinista.
- Autenticación continua en asistentes de voz: verificar periódicamente al hablante durante una sesión larga combinando múltiples fragmentos (3-utt) para reducir el EER.
- Investigación y benchmarking reproducible: usar el checkpoint como línea base controlada dentro del benchmark FlaxSpeaker para comparar variantes de arquitectura (conformer vs. ECAPA-TDNN), pooling (ATP vs. otros) y pérdidas (SphereFace vs. GE2E/Dr-Vectors) bajo el mismo protocolo de evaluación.
- Prototipado educativo en JAX/Flax: servir de ejemplo ejecutable de un pipeline completo de reconocimiento de hablante (frontend, VAD, encoder, pooling y scoring) sin dependencias propietarias.

## Benchmarks y rendimiento

Datos publicados en la model card (EER universal agrupado sobre el pool multi-dominio de 381 hablantes):

| Metrica | Paso 400 | Paso 4000 (knee) | Paso 4600 (final) |
|---|---|---|---|
| EER 1-utt | 26,93 % | 14,59 % | 14,20 % |
| EER 3-utt | 24,17 % | 10,90 % | 11,07 % |

| Metrica adicional | Valor |
|---|---|
| Desviacion tipica entre semillas 0-2 (EER 1-utt) | 0,08-0,41 % absoluto |
| Semianchura IC 95 % bootstrap (8.000 ensayos) | ~0,8 % |
| Fingerprint de perdida en paso 0 (semilla publicada) | 9,3188 |

Referencias externas citadas por el autor (no resultados de este modelo): ECAPA-TDNN sobre VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O, y sistemas de menos de 1 M de parámetros ~2 % (EfficientTDNN, 2022). El autor advierte que estas cifras no son comparables directamente porque el corpus de entrenamiento es mucho menor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2 M de parámetros los pesos en fp32 ocupan ~8 MB, por lo que el cuello de botella es el buffer de audio y el runtime de JAX, no el modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA/ROCm moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son sobradas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1-2 GB de memoria libre; también funciona en CPU (el propio checkpoint se entrenó en CPU).
- Opciones de despliegue: `flaxspeaker` (JAX/Flax) como vía oficial; exportación a safetensors para servir con un runtime propio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de embeddings de audio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_sphereface` | 2,03 M | Recortes de 90-180 frames, 16 kHz | 14,20 % (1-utt) / 11,07 % (3-utt) en corpus propio de 381 hablantes | Apache 2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (referencia habitual) | VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O | Varía según implementación | Múltiples implementaciones (SpeechBrain, etc.) |
| EfficientTDNN (Wang et al., 2022) | <1 M | VoxCeleb2-dev | ~2 % en VoxCeleb1-O | Varía según implementación | Repositorios académicos |

La comparación no es directa: los dos modelos de referencia se entrenaron con 5.994 hablantes y ~1,1 M de enunciados, mientras que este checkpoint usa 381 hablantes y 9.447 enunciados. La comparación válida es dentro del benchmark FlaxSpeaker, bajo el mismo protocolo.

## Limitaciones y advertencias

- No es un producto oficial de Google; el autor lo declara explícitamente.
- Es un checkpoint de benchmark sobre corpus pequeño (381 hablantes, 9.447 enunciados), no una reproducción a gran escala de los resultados de los artículos citados.
- El EER absoluto (14,20 % en 1-utt) está muy lejos de sistemas industriales entrenados con miles de hablantes; no es apto como sistema de producción de verificación biométrica sin un reentrenamiento con datos propios.
- Sesgos conocidos: el corpus mezcla dominios de lectura, chino e inglés espontáneo; el rendimiento puede degradarse en acentos, idiomas o condiciones acústicas no representadas.
- Riesgo de alucinación: no aplica (no es un modelo generativo), pero sí puede producir falsos positivos o falsos negativos en la verificación.
- Limitaciones de contexto: el frontend espera audio a 16 kHz con recortes de 90-180 frames; no se documenta el comportamiento con audios muy cortos o muy ruidosos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda no usarlo como sistema de seguridad crítico sin validación propia.
- Para producción: requiere calibración de umbral sobre el dominio objetivo, gestión del VAD y verificación de la versión de `flaxspeaker` (>= 0.8.0).

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_sphereface
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
