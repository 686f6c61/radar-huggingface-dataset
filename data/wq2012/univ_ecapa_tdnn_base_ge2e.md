# wq2012/univ_ecapa_tdnn_base_ge2e

## Resumen

`univ_ecapa_tdnn_base_ge2e` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo toma audio a 16 kHz y produce un vector de 256 dimensiones que representa la identidad del hablante, utilizable para tareas de verificacion e identificacion de locutor mediante similitud coseno.

Se trata de un checkpoint de ablacion perteneciente al "Tier 1 Controlled Zoo" del proyecto: fue entrenado sobre un subconjunto controlado de 9.447 enunciados de 381 locutores (LibriSpeech, CN-Celeb2 y VoxCeleb1) durante 4.600 pasos (~15,58 epocas), no sobre el corpus completo de VoxCeleb2-dev que usan los sistemas industriales. Su relevancia radica en la reproducibilidad: es una referencia abierta, self-contained y de codigo abierto (licencia Apache 2.0) para comparaciones relativas de arquitecturas ECAPA-TDNN en un entorno controlado, con solo 3,19 millones de parametros de inferencia.

La arquitectura subyacente es ECAPA-TDNN (`base`), con pooling atencional (`asp`) y funcion objetivo GE2E softmax, en lugar de las funciones objetivo de clasificacion clasicas. El modelo no es un producto de Google ni una reproduccion a gran escala de los resultados de los papers originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`base`), con pooling atencional (`asp`) |
| Parametros totales | 3.199.264 (metadatos Hub); 3.190.626 segun model card (encoder + cabeza de scoring, excluye pesos de clasificacion solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrenado con recortes variables de 90 a 180 frames |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (safetensors) y `flax_model.msgpack` (formato nativo Flax) |

Datos adicionales: dimension de salida del embedding 256; frontend de audio de 80 dimensiones Mel natural-log a 16 kHz con VAD por energia a nivel de frame y CMVN; funcion objetivo GE2E softmax con centroides leave-one-out exactos; scoring por similitud coseno; biblioteca `flaxspeaker` (JAX/Flax).

## Arquitectura y entrenamiento

El backbone es una ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network) en configuracion `base`, con pooling atencional (`asp`) para agregar la representacion temporal en un vector de 256 dimensiones. Sobre ese embedding se aplican cabezas de scoring derivadas de la literatura: GE2E softmax (Wan et al. 2018), Dr-Vectors (decision residual networks), ATP (attentive temporal pooling) y PFAS (parameter-free attentive scoring), todas ellas reimplementadas en JAX/Flax a partir de los papers publicados, sin codigo ni datos propietarios.

El entrenamiento se realizo sobre un pool controlado de tres dominios (LibriSpeech + CN-Celeb2 + VoxCeleb1) con 381 locutores y 9.447 enunciados, hasta convergencia con margen de seguridad: 4.600 pasos de gradiente, mini-batches de 32 enunciados (8 locutores x 4 enunciados), aproximadamente 15,58 epocas, warmup de 460 pasos, semilla 42, en una estacion de trabajo CPU. Los recortes fueron variables de 90 a 180 frames con mascara de validez exacta (`variable_length_training: true`). No se indica uso de RLHF/DPO, al no ser un modelo generativo.

Evolucion del rendimiento reportada: EER universal pooled en 1-utt / 3-utt paso a paso: paso 400: 27,94 % / 24,50 %; paso 4.000 (rodilla): 17,57 % / 14,50 %; paso 4.600 (final): 17,25 % / 14,00 %. La desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08 a 0,41 % absoluto; el intervalo de confianza bootstrap del 95 % (8.000 ensayos) tiene una semianchura de ~0,8 %. Se documenta que sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev completo alcanzan ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020), y sistemas con <<1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022); este checkpoint no compite con ellos por la diferencia de diversidad de locutores en entrenamiento.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio mono a 16 kHz.
- Verificacion de locutor: comparacion de dos embeddings mediante similitud coseno; el scorer oficial es `cosine`.
- Reconocimiento de locutor (identificacion cerrada/abierta mediante busqueda de vecinos sobre embeddings).
- Agregacion temporal atencional (`asp`) que pondera frames informativos dentro de un enunciado.
- Pipeline de tags: `feature-extraction`, `audio`, `speaker-verification`, `speaker-recognition`, `speaker-embeddings`.
- Frontend de audio integrado en la libreria `flaxspeaker.AudioFrontend`: log-Mel de 80 bandas, VAD por energia y CMVN (no es un `AutoFeatureExtractor` de Hugging Face).
- Soporte de tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo o vision: no disponible (modelo exclusivamente de audio de locutor).
- Capacidades multilingues: no disponibles como dato declarado; los datos de entrenamiento cubren ingles (LibriSpeech, VoxCeleb1) y chino (CN-Celeb2), pero no se publica una evaluacion por idioma.

## Casos de uso

- Verificacion de identidad en acceso a sistemas: el modelo genera un embedding del audio entrante y se compara (similitud coseno) contra el embedding de referencia del usuario, con umbrales ajustables segun EER/DCF. Adecuado para pruebas controladas y prototipos por su licencia Apache 2.0 y pesos abiertos.
- Deteccion de voces no autorizadas en repositorios de audio: indexacion de embeddings de hablantes conocidos y busqueda de vecinos para identificar coincidencias en grabaciones nuevas, util para compliance y auditoria de contenido.
- Diarizacion ligera de hablantes en grabaciones cortas: agrupamiento de segmentos por embedding para separar intervenciones de usuarios en reuniones o llamadas, siempre con un speaker model previo.
- Benchmarking de arquitecturas ECAPA-TDNN: reproduccion local del protocolo del FlaxSpeaker Ablation Zoo (mismas particiones, mismo frontend, mismo scorer) para comparar variantes `base`, `large` o cambios de funcion objetivo en farmacias de ablacion controlada.
- Investigacion academica sobre funciones objetivo: el checkpoint permite aislar el efecto de GE2E softmax frente a Dr-Vectors, PFAS u otras cabezas sobre el mismo corpus de 381 locutores, sin depender de VoxCeleb2-dev.
- Integracion en pipelines de analisis de audio: extraccion por lotes de embeddings a 16 kHz en JAX/Flax en CPU, con recortes variables de 90 a 180 frames, factible sin GPU dedicada en entornos de desarrollo.
- Pruebas de deteccion de replay o fraude telefonico en entornos de investigacion: uso del embedding como caracteristica de un clasificador descendente entrenado sobre los embeddings extraidos por el modelo.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a evaluaciones internas del benchmark FlaxSpeaker (metrica EER universal pooled), sin comparativa directa contra otros modelos externos en la informacion disponible.

| Evaluacion | 1-utt EER | 3-utt EER | Fase |
|---|---|---|---|
| Paso 400 | 27,94 % | 24,50 % | Inicio |
| Paso 4.000 (rodilla) | 17,57 % | 14,50 % | Convergencia |
| Paso 4.600 (final) | 17,25 % | 14,00 % | Checkpoint publicado |

Datos de variabilidad publicados: desviacion estandar entre semillas 0-2 del EER pooled 1-utt: 0,08 a 0,41 % absoluto; semianchura del IC bootstrap 95 % (8.000 ensayos): ~0,8 %.

No se han publicado resultados adicionales de MMLU, HumanEval, GSM8K ni otros benchmarks estandar; las metricas declaradas por el autor son EER, min-DCF y ROC-AUC, pero solo se reportan cifras de EER en la model card. Referencias de orientacion externas citadas por el autor (no evaluaciones de este modelo): ECAPA-TDNN publicado en VoxCeleb2-dev ~0,9 % EER en VoxCeleb1-O; EfficientTDNN con <1 M de parametros ~2 % EER.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas a cientos de MB para 3,19 M de parametros (el model card no reporta cifra concreta); el modelo se entreno en una estacion de trabajo CPU, lo que sugiere que la inferencia es viable en CPU.
- GPU recomendadas: no se publican recomendaciones; por tamano, cualquier GPU consumer con >= 2 GB de VRAM (RTX 3060, RTX 4060, etc.) o incluso CPU es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: si, y tambien en CPU. El repositorio pesa 0,1 GB.
- Opciones de despliegue: `flaxspeaker` (JAX/Flax) es la libreria nativa; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (son frameworks para modelos generativos, no aplicables directamente). Existen pesos en `safetensors` y `flax_model.msgpack`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 3,19 M de parametros y recortes de 90-180 frames (5,6 a 11,25 s de audio a 16 kHz), la latencia esperada por utterance es muy baja en CPU moderna.

## Comparativa con modelos similares

La model card cita dos sistemas de referencia externos pero no proporciona comparativas cuantitativas detalladas con checkpoints concretos del mismo ecosistema.

| Modelo | Parametros | Entrenamiento | EER VoxCeleb1-O | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_ecapa_tdnn_base_ge2e | 3,19 M | 9.447 utts, 381 hablantes (LibriSpeech+CN-Celeb2+VoxCeleb1) | 17,25 % (1-utt, split de 381 hablantes) | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | VoxCeleb2-dev (5.994 hablantes, ~1,1 M utts) | ~0,9 % | no disponible | no disponible como checkpoint publico equivalente |
| EfficientTDNN (Wang et al., 2022) | <1 M | VoxCeleb | ~2 % | no disponible | no disponible |
| Otros 6 flagships FlaxSpeaker | no disponible (no se detalla) | conjunto completo | no disponible | Apache 2.0 | coleccion FlaxSpeaker en Hugging Face |

Nota: las cifras de ECAPA-TDNN y EfficientTDNN proceden de la orientacion citada por el autor y no son comparables directamente con el EER de 17,25 % del checkpoint, que se mide en un split controlado de 381 locutores con <=25 utterances por hablante, no en VoxCeleb1-O.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reimplementacion independiente.
- Checkpoint de ablacion entrenado sobre un subconjunto pequeno (9.447 enunciados, 381 locutores), no replicacion a gran escala de los papers originales.
- EER absoluto de 17,25 % (1-utt) muy alejado de sistemas estado del arte (~0,9 %), por la baja diversidad de locutores en entrenamiento; no apto para produccion directa como verificador.
- El autor recomienda los 6 flagships full-data para uso en produccion.
- Riesgo de sobreajuste a los dominios y acentos presentes en LibriSpeech, CN-Celeb2 y VoxCeleb1; no hay evaluacion por idioma o dominio publicada.
- Sensibilidad al frontend: requiere usar el frontend `flaxspeaker.AudioFrontend` (log-Mel 80, VAD, CMVN); no es un `AutoFeatureExtractor` de Hugging Face, lo que puede dificultar la interoperabilidad con pipelines estandar.
- Incertidumbre estadistica: semianchura bootstrap 95 % de ~0,8 %; diferencias por debajo de esa magnitud entre variantes no son significativas.
- No hay datos de sesgos demograficos ni evaluaciones de equidad publicadas.
- No hay datos de cuantizacion publicados, por lo que la cuantizacion int8/fp16 no esta validada por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor explícitamente desaconseja usar este checkpoint de ablacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_base_ge2e
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Referencia ECAPA-TDNN (Desplanques et al., 2020): no disponible en la informacion proporcionada.
