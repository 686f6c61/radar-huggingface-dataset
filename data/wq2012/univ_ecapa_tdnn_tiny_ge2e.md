# wq2012/univ_ecapa_tdnn_tiny_ge2e

## Resumen

`univ_ecapa_tdnn_tiny_ge2e` es un extractor de embeddings de hablante (speaker embeddings) de tamano muy reducido, desarrollado por el usuario wq2012 como parte de la libreria FlaxSpeaker. Se trata de una reimplementacion desde cero en JAX/Flax de los algoritmos de reconocimiento de hablante ECAPA-TDNN, combinando la funcion de perdida GE2E softmax con pooling atencional (ASP) y puntuacion por similitud coseno. El modelo resuelve la tarea de verificacion e identificacion de hablante: dado un fragmento de audio, produce un vector de 128 dimensiones que representa la identidad vocal, permitiendo comparar si dos audios pertenecen a la misma persona.

La relevancia de este checkpoint es fundamentalmente metodologica y educativa: es un banco de pruebas autocontenido y reproducible, no un modelo de produccion. Con solo 626.722 parametros de inferencia (629.600 en safetensors), entrena sobre un corpus controlado de 381 hablantes y 9.447 enunciados procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, alcanzando un EER agrupado de 17,80 % (1 utterance) y 14,20 % (3 utterances) en su conjunto de evaluacion. Su interes radica en la trazabilidad completa del pipeline (frontend de audio, VAD, CMVN, perdida, evaluacion) y en servir de referencia para comparaciones relativas dentro del ecosistema FlaxSpeaker.

Arquitectonicamente es una red ECAPA-TDNN en su variante "tiny", implementada nativamente en Flax con pesos en safetensors y msgpack. No es un modelo de lenguaje: no genera texto ni razona; su unica funcion es la extraccion de caracteristicas de audio (pipeline `feature-extraction`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante `tiny`) con pooling atencional `asp` |
| Parametros totales | 629.600 (safetensors); 626.722 en encoder + cabeza de scoring |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de longitud variable; entrenado con recortes de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (multidominio: ingles via LibriSpeech/VoxCeleb1, chino via CN-Celeb2) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |
| Dimension del embedding | 128 |
| Funcion de perdida | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz + VAD por energia + CMVN |
| Datos de entrenamiento | LibriSpeech + CN-Celeb2 + VoxCeleb1 (381 hablantes, 9.447 enunciados) |
| Pasos de entrenamiento | 4.600 pasos x 32 enunciados (~15,58 epocas), semilla 42 |
| Libreria | flaxspeaker >= 0.8.0 |

## Arquitectura y entrenamiento

El modelo es una ECAPA-TDNN en su configuracion `tiny`, una red neuronal convolucional con bloques de agregacion de estadisticas (SE-Res2Blocks en la formulacion original) que combina convoluciones dilatadas multiescala y pooling atencional temporal. La cabeza de pooling `asp` (Attentive Temporal Pooling, tomada de un trabajo de identificacion de idioma, arXiv:2202.12163) agrega la secuencia temporal en un unico vector de 128 dimensiones. Sobre ese embedding se aplica la perdida GE2E softmax con centroides leave-one-out exactos, y la verificacion se realiza por similitud coseno entre embeddings. La implementacion es una reimplementacion limpia en JAX/Flax basada exclusivamente en papers publicados, sin codigo ni datos propietarios.

El entrenamiento se ejecuto en una estacion de trabajo CPU con semilla 42, durante 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 15,58 epocas sobre 9.447 enunciados de 381 hablantes. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta, y un margen de seguridad de dos epocas sobre el presupuesto de convergencia. La progresion del EER agrupado universal fue de 27,24 % (1 utt) / 23,37 % (3 utt) en el paso 400, a 18,48 % / 14,37 % en el paso 4000 (rodilla de convergencia), y 17,80 % / 14,20 % en el paso final 4600. La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. El autor advierte explicitamente que no es una reproduccion a gran escala de los resultados de los papers, sino un checkpoint de convergencia sobre un corpus pequeno.

## Capacidades

- Extraccion de embeddings de hablante de 128 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (misma persona / distinta persona) mediante similitud coseno.
- Identificacion de hablante por comparacion contra un conjunto de embeddings de referencia.
- Funcionamiento multidominio: entrenado con datos en ingles (LibriSpeech, VoxCeleb1) y chino (CN-Celeb2).
- Robustez a duracion variable de audio gracias al frontend con VAD por energia y CMVN.
- Evaluacion con 1 utterance y 3 utterances (fusion de embeddings por media).
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo.
- No es un modelo de lenguaje: no tiene capacidades de razonamiento ni multilingues en sentido NLP.

## Casos de uso

- Verificacion de identidad en aplicaciones de autenticacion vocal: el modelo genera un embedding de 128 dimensiones del audio entrante y lo compara por coseno con el embedding de referencia del usuario; su tamano minimo (626 K parametros) permite ejecutarlo en el dispositivo o en servidores de baja capacidad.
- Diarizacion de reuniones y transcripciones: segmentar un audio largo en turnos de habla y agrupar los segmentos por similitud de embedding para atribuir cada intervencion a un hablante, usando el VAD por energia del frontend para delimitar segmentos.
- Indexacion y busqueda de archivos de audio: construir un indice de embeddings de voz para localizar apariciones de un hablante concreto en un archivo de gran tamano o en un archivo historico de grabaciones.
- Control de acceso en dispositivos embebidos: al ser un modelo `tiny` con pesos safetensors de menos de 1 MB, cabe en microcontroladores o SoCs con poca memoria y puede ejecutarse con el runtime de JAX/Flax en modo inferencia.
- Banco de pruebas y docencia: servir como referencia reproducible para comparar variantes de arquitectura, funciones de perdida y frontends dentro del ecosistema FlaxSpeaker, con metricas EER, minDCF y ROC-AUC ya calculadas en `eval_results.json`.
- Filtrado de datos en pipelines de ASR: descartar o etiquetar segmentos de audio por hablante antes de alimentar un sistema de reconocimiento de voz, aprovechando la capacidad multidominio (ingles y chino) del checkpoint.
- Deteccion de suplantacion en conjuntos pequenos: combinar el scorer coseno con umbrales calibrados sobre el conjunto de evaluacion para tareas de verificacion de bajo riesgo donde no se requiera estado del arte.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del propio conjunto de evaluacion del autor (EER agrupado universal, 1 y 3 utterances, con intervalos bootstrap). No se han publicado resultados de benchmarks estandar (VoxCeleb1-O completo, CN-Celeb EER, etc.) en la informacion disponible.

| Metrica | Paso 400 | Paso 4000 (rodilla) | Paso 4600 (final) |
|---|---|---|---|
| EER agrupado, 1 utterance | 27,24 % | 18,48 % | 17,80 % |
| EER agrupado, 3 utterances | 23,37 % | 14,37 % | 14,20 % |

Datos de referencia citados por el autor (no medidos con este checkpoint): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). El autor advierte que estas cifras no son comparables directamente porque su corpus de entrenamiento tiene 381 hablantes frente a los 5.994 de VoxCeleb2-dev. La desviacion estandar entre semillas 0-2 del EER agrupado a 1 utterance es de 0,08-0,41 % absoluto; la semianchura del IC bootstrap del 95 % es de ~0,8 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32; el checkpoint completo ocupa menos de 1 MB en disco (repo de 0,0 GB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo se entreno en CPU, por lo que la inferencia en CPU es perfectamente viable.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en dispositivos embebidos.
- Opciones de despliegue: `flaxspeaker >= 0.8.0` (API Python nativa, carga desde Hugging Face Hub o directorio local); al ser JAX/Flax, puede ejecutarse con XLA en CPU, GPU o TPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un extractor de embeddings de audio).
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano (626 K parametros) y la entrada de 80 dimensiones Mel, se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_ecapa_tdnn_tiny_ge2e` (este) | 626.722 | Audio 16 kHz, recortes 90-180 frames | 17,80 % (1 utt) / 14,20 % (3 utt) en su corpus de 381 hablantes | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN original (Desplanques et al., 2020) | ~20 M (estimado, no confirmado en la informacion) | VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O | no disponible en la informacion | Repositorios de investigacion |
| EfficientTDNN (<1 M parametros, Wang et al., 2022) | <1 M | VoxCeleb2-dev | ~2 % en VoxCeleb1-O | no disponible en la informacion | Repositorios de investigacion |

La comparacion no es directa: los sistemas de referencia se entrenan con miles de hablantes y este checkpoint con 381. El autor lo presenta como banco de pruebas controlado, no como alternativa de estado del arte. No se dispone de otros modelos comparables dentro del ecosistema FlaxSpeaker en la informacion proporcionada.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementacion independiente y el autor lo declara explicitamente.
- EER absoluto elevado (17,80 % a 1 utterance) por la baja diversidad de hablantes del corpus de entrenamiento (381), muy lejos de los sistemas industriales entrenados con miles de hablantes.
- No es una reproduccion a gran escala de los resultados de los papers citados; el propio autor lo califica de checkpoint de convergencia sobre corpus pequeno.
- Riesgo de sesgo por composicion del corpus: predominio de ingles y chino, con posibles sesgos de genero, edad, acento y canal de grabacion no cuantificados en la informacion disponible.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; requiere la implementacion propia de `flaxspeaker.AudioFrontend` (Mel log-natural de 80 dimensiones, VAD por energia, CMVN), lo que limita la portabilidad a otros pipelines.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No se documentan cuantizaciones (GGUF, INT8, etc.) ni despliegue en runtimes fuera de JAX/Flax.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias de rendimiento en produccion; el autor recomienda emplearlo solo para comparaciones relativas dentro de su benchmark.
- La variabilidad entre semillas (0,08-0,41 % absoluto) y la incertidumbre bootstrap (~0,8 %) implican que diferencias menores entre configuraciones no son significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_tiny_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS (Parameter-Free Attentive Scoring): https://arxiv.org/abs/2203.05642
