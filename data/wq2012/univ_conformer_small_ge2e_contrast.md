# wq2012/univ_conformer_small_ge2e_contrast

## Resumen

`univ_conformer_small_ge2e_contrast` es un modelo de verificación e identificación de hablante (speaker verification/recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante. El modelo no es un LLM ni un modelo generativo: es un extractor de embeddings de hablante que produce representaciones de 192 dimensiones a partir de audio, sobre las que se aplica similitud coseno para decidir si dos fragmentos pertenecen al mismo hablante.

La arquitectura combina un backbone Conformer de tamano "small" con pooling temporal atento (ATP, tomado de un paper de identificación de idioma) y se entrena con una pérdida híbrida GE2E contrastiva. Con 2.029.894 parámetros de inferencia (encoder más cabezas de scoring), es un modelo deliberadamente compacto, orientado a servir como checkpoint de referencia en un benchmark controlado y reproducible, no como sistema de producción a gran escala.

Es relevante ahora porque ofrece una implementación abierta (Apache 2.0), reproducible y verificable de técnicas como GE2E, Dr-Vectors, ATP y PFAS en el ecosistema JAX/Flax, un nicho poco cubierto frente a las implementaciones dominantes en PyTorch (SpeechBrain, WeSpeaker). Su utilidad principal es la comparación relativa dentro del benchmark FlaxSpeaker, no competir con sistemas industriales entrenados sobre VoxCeleb2 completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.894 (encoder + cabezas de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por recortes de 90-180 frames de audio; ventana no expresada en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con corpus multilingue: LibriSpeech en inglés, CN-Celeb2 en chino, VoxCeleb1 multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension de embedding de salida | 192 |
| Funcion de perdida | GE2E hybrid contrast surrogate (`ge2e_contrast`) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel logarítmico natural de 80 dimensiones a 16 kHz + VAD por energía + CMVN (no es un `AutoFeatureExtractor` de Hugging Face) |
| Datos de entrenamiento | LibriSpeech + CN-Celeb2 + VoxCeleb1 (381 hablantes, 9.447 utterances) |
| Pasos de entrenamiento | 4.600 pasos, batch de 32 utterances (8 hablantes x 4), ~15,58 épocas, semilla 42 |
| Libreria | `flaxspeaker` (JAX/Flax) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuracion `small` que procesa características Mel de 80 dimensiones extraídas a 16 kHz, con detección de actividad de voz (VAD) por energía a nivel de frame y normalización CMVN. Sobre la secuencia temporal se aplica un pooling temporal atento (ATP, *Attentive Temporal Pooling*), técnica adaptada de un paper de identificación de idioma en habla larga, que produce un vector de embedding de 192 dimensiones por utterance. La verificación se realiza con similitud coseno entre embeddings, y el modelo incorpora además cabezas Dr-Vector y PFAS para el scoring.

El entrenamiento emplea una pérdida híbrida GE2E contrastiva: el valor de la pérdida corresponde a la ecuación 7 de Wan et al., mientras que el gradiente es una combinación ponderada de 0,25 de esa ecuación 7, 0,25 de BCE y 0,50 de entropía cruzada softmax GE2E, con `ge2e_init_b = -1`. Se entrenó durante 4.600 pasos con batches de 32 utterances (8 hablantes x 4 utterances), lo que supone unas 15,58 épocas sobre un pool controlado de 9.447 utterances y 381 hablantes procedentes de tres dominios (LibriSpeech, CN-Celeb2 y VoxCeleb1), con recortes variables de entre 90 y 180 frames y máscara de validez exacta. El entrenamiento se ejecutó en una estación de trabajo CPU con semilla 42. El autor documenta explícitamente que se trata de un checkpoint convergido sobre un corpus pequeno, no de una reproducción a gran escala de los resultados de los papers originales.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio (tarea `feature-extraction`).
- Verificación de hablante (1:1): decidir si dos fragmentos de audio pertenecen a la misma persona mediante similitud coseno.
- Identificación de hablante (1:N): comparar un embedding contra una galería de referencia.
- Scoring multi-utterance: soporta evaluación con 1 utterance y con 3 utterances agregadas por hablante.
- Funcionamiento multi-dominio: entrenado sobre inglés (LibriSpeech), chino (CN-Celeb2) y datos multilingües (VoxCeleb1).
- Métricas de evaluación publicadas: EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap al 95 %.
- No soporta tool calling, function calling, agentes, generación de texto, visión ni audio generativo: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Verificación biométrica de acceso: el modelo genera un embedding del audio de un usuario y lo compara por similitud coseno contra su plantilla registrada, permitiendo autenticación por voz en aplicaciones de control de acceso con un modelo de solo 2 millones de parámetros.
- Benchmarking de técnicas de speaker recognition: sirve como checkpoint de referencia reproducible (semilla 42, huella de pérdida en paso 0 documentada) para comparar variantes de pooling, pérdida o backbone dentro del ecosistema FlaxSpeaker.
- Investigación en JAX/Flax: permite estudiar e iterar sobre GE2E, Dr-Vectors, ATP y PFAS en un stack JAX nativo, sin depender de implementaciones en PyTorch, con código y pesos abiertos bajo Apache 2.0.
- Diarización de hablantes en pipelines de transcripción: los embeddings por segmento pueden agruparse para atribuir turnos de palabra en reuniones o entrevistas, aprovechando que el modelo funciona sobre recortes cortos de 90-180 frames.
- Detección de reutilización de audio o suplantación en moderación de contenido: comparar embeddings de fragmentos sospechosos contra una base de voces conocidas para identificar coincidencias.
- Validación de frontends de audio: al incluir un frontend Mel + VAD + CMVN propio (no un `AutoFeatureExtractor` estándar), el modelo es útil para probar y depurar pipelines de preprocesado de audio de extremo a extremo en entornos de investigación.
- Docencia y prototipado: su tamano reducido (0,1 GB de repo, ~2 M de parámetros) permite ejecutarlo en CPU y usarlo en cursos o pruebas de concepto de biometría de voz sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el pool de validación multi-dominio (381 hablantes):

| Metrica | Paso 400 | Paso 4000 (knee) | Paso 4600 (final) |
|---|---|---|---|
| EER universal pooled, 1 utterance | 28,52 % | 16,73 % | 16,56 % |
| EER universal pooled, 3 utterances | 23,20 % | 12,73 % | 12,67 % |

Datos adicionales aportados por el autor:

| Dato | Valor |
|---|---|
| Desviación estándar de EER 1-utt entre semillas 0-2 | 0,08-0,41 % absoluto |
| Semiancho del IC bootstrap al 95 % (8.000 ensayos) | ~0,8 % |
| Referencia externa: ECAPA-TDNN en VoxCeleb1-O completo | ~0,9 % EER (Desplanques et al., 2020) |
| Referencia externa: sistemas sub-1M parámetros | ~2 % EER (Wang et al., EfficientTDNN, 2022) |

El autor advierte que estas cifras no son comparables directamente con los sistemas de referencia, ya que estos se entrenan sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances) mientras que este checkpoint se entrena sobre 381 hablantes. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~2 M de parámetros, los pesos en fp32 ocupan aproximadamente 8 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior, A100, H100) sirve, pero el cuello de botella será el frontend de audio, no el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e integrada; también se ejecuta en CPU (el propio entrenamiento se realizó en una estación de trabajo CPU).
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax) como vía principal; los pesos en safetensors pueden cargarse con las utilidades de Flax. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un extractor de embeddings de audio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_ge2e_contrast` | 2.029.894 | recortes de 90-180 frames | 16,56 % (1-utt) / 12,67 % (3-utt) en pool de 381 hablantes | Apache 2.0 | Hugging Face + GitHub + PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (no confirmado en la información) | VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O completo | no disponible | implementaciones en SpeechBrain y otras |
| EfficientTDNN (Wang et al., 2022) | <1 M | VoxCeleb2-dev | ~2 % (según cita del autor) | no disponible | no disponible |

La comparación no es directa: los EER de los sistemas de referencia corresponden a corpus de entrenamiento y evaluación mucho mayores. No se dispone de una comparación controlada sobre el mismo pool de 381 hablantes con otros modelos.

## Limitaciones y advertencias

- Checkpoint de benchmark de corpus pequeno: entrenado sobre 381 hablantes y 9.447 utterances, frente a los miles de hablantes de los sistemas industriales; el EER absoluto está acotado por la diversidad de hablantes de entrenamiento.
- No es una reproducción a gran escala de los papers originales: el autor lo declara explícitamente, y los experimentos de los papers se ejecutaron con infraestructura y datos internos de Google.
- No es un producto oficialmente soportado por Google.
- Riesgo de sesgo por composición del corpus: dominado por inglés (LibriSpeech) y chino (CN-Celeb2), con VoxCeleb1 multilingüe; el rendimiento en otras lenguas o acentos no está caracterizado.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`) y no un `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar y puede producir discrepancias si se usa otro preprocesado.
- No hay datos publicados sobre robustez ante ruido, canal telefónico, reverberación o ataques de suplantación (anti-spoofing); no debe usarse como único factor de autenticación en producción.
- Riesgo de falsos positivos y negativos en verificación biométrica: con EER en el rango del 12-17 % en este pool, la tasa de error es alta para aplicaciones de seguridad reales.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Idiomas soportados no declarados formalmente en la model card.
- No se documentan tipos de cuantizacion ni latencias de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ge2e_contrast
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
