# wq2012/ls_conformer_small_cosface

## Resumen

`ls_conformer_small_cosface` es un modelo de extraccion de embeddings de voz (speaker verification) desarrollado por el usuario wq2012 dentro de la biblioteca FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de locutor. Emplea un backbone Conformer de tamano pequeno con pooling temporal atencional (ATP) y un objetivo de entrenamiento CosFace, y produce embeddings de 192 dimensiones que se comparan por similitud coseno. Tiene 2.029.892 parametros de inferencia (encoder mas cabeza de scoring, excluyendo pesos de clasificador solo de entrenamiento).

El modelo es un checkpoint de ablacion del "Tier 1 Controlled Zoo" del proyecto FlaxSpeaker: se entreno hasta convergencia (2.400 pasos, aproximadamente 26,54 epocas) sobre un subconjunto pequeno y controlado de LibriSpeech (232 locutores, 5.788 enunciados) en una estacion de trabajo con CPU. No es una reproduccion a gran escala de los resultados de los papers originales, y el propio autor lo orienta a comparaciones relativas controladas dentro del banco de pruebas de FlaxSpeaker y no a uso en produccion.

Su relevancia actual es metodologica: ofrece un punto de referencia reproducible y con licencia Apache 2.0 en el ecosistema JAX/Flax para tareas de verificacion de locutor, con pesos en safetensors y documentacion detallada del presupuesto de entrenamiento, semillas y procedencia de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (tamano small), con pooling temporal atencional (ATP) y objetivo de entrenamiento CosFace |
| Parametros totales | 2.029.892 (parametros de inferencia: encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en terminos de tokens; procesa audio en tramas con recortes variables de entrenamiento U(90, 180) tramas |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors en precision nativa de Flax; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (modelo de reconocimiento de locutor independiente del idioma; datos de entrenamiento en ingles de LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer (tamano small) con pooling temporal atencional ATP, tomado de la literatura de identificacion de idioma, y un objetivo de perdida CosFace con margen angular. La representacion de salida es un embedding de 192 dimensiones, y la verificacion se realiza por similitud coseno. El frontend de audio usa Mel logaritmico natural de 80 dimensiones a 16.000 Hz, con deteccion de actividad vocal (VAD) por energia a nivel de trama y normalizacion CMVN, implementado en `flaxspeaker.AudioFrontend` y no como un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo en JAX/Flax con 2.400 pasos de gradiente (margen de seguridad de 2 epocas por encima del presupuesto, calentamiento de 240 pasos), lotes de 64 enunciados (8 locutores x 4 enunciados), aproximadamente 26,54 epocas sobre 5.788 enunciados de LibriSpeech correspondientes a 232 locutores, con semilla 42 y en una estacion de trabajo CPU. El calentamiento del margen angular se aplica de forma lineal durante los primeros 300 pasos antes de fijar el margen objetivo. Los recortes de entrenamiento fueron de longitud variable U(90, 180) tramas con mascara de validez exacta. La perdida de entrenamiento y el EER de validacion alcanzaron su meseta de convergencia en este corpus pequeno; el EER en dominio (LibriSpeech) evoluciono de 23,73 % (1 enunciado) / 19,00 % (3 enunciados) en el paso 400 a 8,53 % / 4,50 % en el paso 2000 y a 8,03 % / 4,10 % en el paso 2400 (pooled universal final: 17,62 % / 13,67 %). La desviacion tipica entre semillas del EER pooling 1-utt es de 0,08 a 0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de locutor (speaker embeddings) de 192 dimensiones a partir de audio, con tarea de pipeline `feature-extraction`.
- Verificacion de locutor (mismo locutor / distinto locutor) mediante similitud coseno entre embeddings.
- Reconocimiento e identificacion de locutor (speaker recognition) mediante comparacion contra una base de embeddings de referencia.
- Protocolo de evaluacion con multiples enunciados: el autor reporta metricas con 1 y 3 enunciados por locutor, con mejora sustancial al agregar mas audio.
- Metricas de evaluacion soportadas: EER (equal error rate), minDCF y ROC-AUC.
- Manejo de audio de longitud variable en inferencia, con recortes de tramas y mascara de validez.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes, modo thinking ni audio generativo.

## Casos de uso

- Control de acceso por voz en aplicaciones internas: el modelo genera un embedding del locutor y lo compara por similitud coseno con el embedding de referencia almacenado, lo que permite una verificacion rapida sin modelo de lenguaje asociado.
- Banco de pruebas academico para comparar arquitecturas: al ser un checkpoint de ablacion con presupuesto de entrenamiento, semilla y corpus documentados, sirve para comparar de forma controlada variantes de backbone, pooling y funcion de perdida frente a otros modelos del FlaxSpeaker Ablation Zoo.
- Validacion de reimplementaciones en JAX/Flax: util para comprobar que una implementacion propia de Conformer + CosFace reproduce las metricas archivadas en `eval_results.json` y las huellas de perdida de paso 0 documentadas.
- Etiquetado y agrupacion de conjuntos de datos de audio: se pueden extraer embeddings de todos los enunciados de un corpus pequeno y agruparlos por locutor con metricas de distancia coseno.
- Segmentacion de grabaciones multilingues de hablante unico: con VAD por energia y CMVN integrados en el frontend, el modelo puede filtrar tramas no activas y producir un embedding pooled del segmento.
- Prototipado de sistemas de diarizacion de hablantes en entornos de investigacion: los embeddings de 192 dimensiones se pueden usar como entrada a un clustering para separar locutores en grabaciones cortas, con la advertencia de que la calidad esta limitada por el corpus de entrenamiento.
- Referencia docente: por su tamano reducido (2 millones de parametros) y su entrenamiento en CPU, es adecuado para clases y talleres sobre embeddings de voz y metricas de verificacion.

## Benchmarks y rendimiento

| Metrica | Paso 400 | Paso 2000 | Paso 2400 (final) |
|---|---|---|---|
| EER LibriSpeech 1-utt | 23,73 % | 8,53 % | 8,03 % |
| EER LibriSpeech 3-utt | 19,00 % | 4,50 % | 4,10 % |
| EER pooled universal 1-utt | no disponible | no disponible | 17,62 % |
| EER pooled universal 3-utt | no disponible | no disponible | 13,67 % |
| minDCF | no disponible | no disponible | no disponible |
| ROC-AUC | no disponible | no disponible | no disponible |

Referencias publicadas citadas por el autor para orientacion (no son resultados de este modelo): ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza alrededor del 0,9 % EER en la lista completa VoxCeleb1-O, y sistemas de menos de 1 millon de parametros alrededor del 2 %. La semianchura del intervalo de confianza bootstrap al 95 % con 8.000 ensayos es de aproximadamente 0,8 %, y la desviacion tipica entre semillas 0 a 2 del EER pooling 1-utt es de 0,08 a 0,41 % absoluto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja dado el tamano de 2.029.892 parametros; en precision float32 el peso ocupa unos 8 MB, por lo que la memoria dominante sera la del buffer de audio y el grafo de JAX/XLA.
- GPU recomendadas: no se documentan requisitos especificos; el entrenamiento se realizo en una estacion de trabajo con CPU, lo que indica que la inferencia es viable en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna; no se documentan mediciones.
- Opciones de despliegue: biblioteca `flaxspeaker` (PyPI) sobre JAX/Flax; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_cosface` | 2.029.892 | Recortes de 90 a 180 tramas; 80 Mel @ 16 kHz | 8,03 % EER 1-utt / 4,10 % EER 3-utt en LibriSpeech (232 locutores) | Apache 2.0 | Hugging Face + PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | No disponible | ~0,9 % EER en VoxCeleb1-O completo (VoxCeleb2-dev) | No disponible | Publicado en paper; implementaciones de terceros |
| EfficientTDNN (Wang et al., 2022) | Menos de 1 millon | No disponible | ~2 % EER (referencia citada por el autor) | No disponible | Publicado en paper |
| Modelos del FlaxSpeaker Collection (6 flagships full-data) | No disponible | No disponible | No disponible | No disponible | Hugging Face (coleccion del autor) |

## Limitaciones y advertencias

- Checkpoint de ablacion, no de produccion: el autor indica explicitamente que esta pensado para tablas de ablacion del paper y que debe usarse el flagship de datos completos para produccion.
- Diversidad de locutores muy limitada: 232 locutores y 5.788 enunciados de LibriSpeech, frente a los 5.994 locutores y aproximadamente 1,1 millones de enunciados de VoxCeleb2-dev; los EER absolutos estan acotados por esta limitacion.
- Funcion de perdida de entrenamiento: el modelo usa una perdida CosFace, por lo que el umbral de verificacion por similitud coseno debe calibrarse en el dominio de aplicacion; no se publican umbrales recomendados.
- Las metricas minDCF y ROC-AUC estan declaradas como metricas en los metadatos, pero no se publican sus valores en la informacion disponible.
- Sesgos conocidos: no se documentan analisis de sesgo por genero, edad, acento o canal; el corpus LibriSpeech es en ingles y de dominio de audiolibros, lo que puede degradar el rendimiento en audio de telefonia, ruido o idiomas distintos.
- Riesgo de alucinacion: no aplica como tal, pero si existe riesgo de falsos positivos en verificacion de locutor derivado del EER de 8,03 % con un solo enunciado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor declara que no es un producto oficialmente soportado por Google y que la reimplementacion se hizo solo con papers publicados.
- Dependencia tecnica: el frontend de audio es especifico de `flaxspeaker.AudioFrontend` y no es un `AutoFeatureExtractor` de Hugging Face, lo que complica la integracion directa con pipelines estandar del ecosistema Transformers.
- Reproducibilidad sensible al pipeline: las huellas de perdida de paso 0 difieren entre recortes fijos de 180 tramas (9,0869) y recortes variables U(90, 180) (8,9878), lo que afecta a la reproduccion exacta de las metricas.
- Descargas: el modelo registra 165 descargas y 0 likes en el momento de la consulta, sin comunidad de usuarios ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_cosface
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper citado sobre el modelo (arxiv:2612.45261): https://arxiv.org/abs/2612.45261
- GE2E, arXiv:1710.10467: https://arxiv.org/abs/1710.10467
- Dr-Vectors, arXiv:2104.01989: https://arxiv.org/abs/2104.01989
- ATP, arXiv:2202.12163: https://arxiv.org/abs/2202.12163
- PFAS, arXiv:2203.05642: https://arxiv.org/abs/2203.05642
