# wq2012/ls_ecapa_tdnn_small_ge2e

## Resumen

`ls_ecapa_tdnn_small_ge2e` es un modelo de extraccion de embeddings de locutor (speaker verification/recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion en JAX/Flax de algoritmos publicados de reconocimiento de locutor (GE2E, Dr-Vectors, ATP y PFAS). Genera representaciones vectoriales de 192 dimensiones a partir de audio a 16 kHz, pensadas para compararse por similitud coseno.

El modelo es una variante `small` de la arquitectura ECAPA-TDNN, con 1.690.176 parametros totales y 1.684.418 parametros de inferencia (encoder y cabeza de puntuacion, excluyendo pesos de clasificacion solo de entrenamiento). Su proposito es servir de punto de control de ablacion controlada (Tier 1 Controlled Zoo) para las tablas experimentales de un articulo, entrenado sobre un subconjunto reducido de LibriSpeech (232 locutores, 5.788 enunciados) durante 2.400 pasos.

Es relevante porque ofrece un punto de partida ligero (repo de 0,1 GB) y reproducible en licencia Apache 2.0 para experimentar con reconocimiento de locutor, pero su autora advierte explicitamente de que no es un modelo de produccion ni pretende alcanzar resultados de estado del arte. Para uso real, recomienda los seis modelos insignia de datos completos de la coleccion principal de FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`small`) con pooling temporal atencional (`asp`) |
| Parametros totales | 1.690.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable; entrenamiento con recortes de 90 a 180 tramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dato del Hub indica "no disponibles") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, flax_model.msgpack, tflite |
| Dimension de salida del embedding | 192 |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6; centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno (`cosine`) |
| Frontend de audio | Mel log natural de 80 dimensiones a 16000 Hz + VAD de energia por trama + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline en el Hub | feature-extraction |
| Tamano del repositorio | 0,1 GB |
| Datos de entrenamiento | LibriSpeech (232 locutores, 5.788 enunciados) |
| Pasos / batch | 2.400 pasos x 32 enunciados en mini-batch (8 locutores x 4 enunciados), semilla 42 |
| Metricas declaradas | EER, min-DCF, ROC-AUC |
| Descargas en el Hub | 159 |
| Likes en el Hub | 0 |
| Fecha de creacion | 2026-10-15 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es un ECAPA-TDNN en su configuracion `small` con pooling temporal atencional (`asp`). Es una reimplementacion desde cero en JAX/Flax escrita a partir de articulos publicados, sin codigo ni datos propietarios, de las siguientes tecnicas: GE2E (*Generalized End-to-End Loss for Speaker Verification*, arXiv:1710.10467), Dr-Vectors (*Decision Residual Networks and an Improved Loss for Speaker Recognition*, arXiv:2104.01989), ATP (*Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech*, arXiv:2202.12163) y PFAS (*Parameter-Free Attentive Scoring for Speaker Verification*, arXiv:2203.05642).

El entrenamiento se realizo en una estacion de trabajo con CPU y semilla 42, con 2.400 pasos de gradiente, calentamiento de 240 pasos y un margen de seguridad `S_safe = X + 2 epocas`, lo que equivale a aproximadamente 13,27 epocas sobre el conjunto de 5.788 enunciados de librispeech_asr (232 locutores). El pipeline usa recortes de longitud variable `U(90, 180)` tramas con mascara de validez exacta; el `config.json`/YAML distribuido (`variable_length_training: true`) describe los pesos liberados. La huella de perdida en el paso 0 a la semilla liberada es 2.1113 (coincide con recortes `U(90, 180)`). La desviacion estandar entre semillas 0-2 del EER agrupado con 1 enunciado a 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %.

La trayectoria de EER en dominio (LibriSpeech) fue: paso 400, 18,03 % (1 enunciado) / 13,40 % (3 enunciados); paso 2000 (codo), 11,47 % / 6,70 %; paso 2400 (final), 11,37 % / 6,10 %. Con Universal Pooled el resultado final es 20,05 % (1 enunciado) / 15,77 % (3 enunciados).

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor mediante similitud coseno entre embeddings.
- Reconocimiento de locutor (identificacion y comparacion 1:1 y 1:N).
- Extraccion de caracteristicas de audio (`feature-extraction`) con frontend Mel de 80 dimensiones, VAD de energia y CMVN.
- Inferencia en JAX/Flax, con artefactos en safetensors, msgpack y TFLite.
- Conformidad con metricas EER, min-DCF y ROC-AUC.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision; no es un modelo de lenguaje.
- No hay soporte documentado de tool calling, agentes ni capacidades multilingues.
- Etiquetas think: no aplican a este modelo.

## Casos de uso

- Verificacion de identidad por voz en demos y pruebas academicas: el modelo compara dos embeddings con similitud coseno y permite experimentar con umbrales EER/min-DCF en conjuntos pequeños controlados.
- Ablaciones de investigacion: punto de control Tier 1 del FlaxSpeaker Ablation Zoo, disenado para tablas comparativas relativas dentro del benchmark del proyecto.
- Validacion de pipelines propios en JAX/Flax: sirve como referencia funcional ligera para comprobar el preprocesado de audio (Mel 80, VAD, CMVN) y la extraccion de embeddings.
- Despliegue embebido o en dispositivos con pocos recursos: con 1,69 M de parametros y artefacto TFLite, es viable en escenarios con restricciones de memoria y sin GPU, aunque no esta indicado para produccion.
- Prototipado de sistemas 1:N de agrupacion de locutores: los embeddings de 192 dimensiones permiten clustering y segmentacion en notas de investigacion con audio de LibriSpeech.
- Pruebas de integracion del paquete `flaxspeaker`: permite verificar la instalacion de la libreria y el pipeline de evaluacion (`eval_results.json`) antes de pasar a los modelos de datos completos.
- Evaluacion comparativa de recortes variables: gracias a `variable_length_training`, sirve para estudiar el efecto de recortes de 90 a 180 tramas frente a recortes fijos.

## Benchmarks y rendimiento

Los datos disponibles son los EER de entrenamiento y evaluacion reportados en la model card para el propio modelo, no una comparativa con sistemas externos:

| Conjunto / metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER en dominio (LibriSpeech), paso 400 | 18,03 % | 13,40 % |
| EER en dominio (LibriSpeech), paso 2000 (codo) | 11,47 % | 6,70 % |
| EER en dominio (LibriSpeech), paso 2400 (final) | 11,37 % | 6,10 % |
| Universal Pooled, final | 20,05 % | 15,77 % |

La model card cita como orientacion que los sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan aproximadamente 0,9 % EER sobre VoxCeleb1-O completo (Desplanques et al., 2020), y que sistemas de menos de 1 M de parametros rondan el 2 % (Wang et al., EfficientTDNN, 2022). El propio autor aclara que este punto de control no es un modelo de estado del arte y que sus EER absolutos estan limitados por la diversidad de locutores del entrenamiento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, porque no aplica.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el modelo tiene 1,69 M de parametros (unos pocos MB en punto flotante de 32 bits), por lo que cabe en CPU y en GPU NVIDIA. No se reportan cifras oficiales de VRAM ni de cuantizacion.
- GPU recomendadas: no se especifican; por tamano es funcional en cualquier GPU consumer, pero tambien en CPU, que es precisamente donde se entreno.
- Cabe en GPU consumer: si, en cualquiera con soporte de JAX/TFLite (el dato de prueba concreta no esta disponible).
- Opciones de despliegue: `flaxspeaker` (JAX/Flax) como libreria nativa; TFLite; msgpack para la exportacion de Flax. No consta soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- El repositorio ocupa 0,1 GB, incluidos pesos y artefactos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_ecapa_tdnn_small_ge2e` | 1.690.176 (1.684.418 de inferencia) | Audio variable; recortes de entrenamiento 90-180 tramas | EER en dominio 11,37 % (1 utt) / 6,10 % (3 utt) | Apache 2.0 | Hugging Face (159 descargas) |
| ECAPA-TDNN publicado (Desplanques et al., 2020) | no disponible | VoxCeleb1-O | ~0,9 % EER | no disponible | referencia en articulo |
| EfficientTDNN, <1 M de parametros (Wang et al., 2022) | < 1 M | VoxCeleb1-O | ~2 % EER | no disponible | referencia en articulo |
| Modelos insignia de datos completos de FlaxSpeaker | no disponible | seis insignias, datos completos | no disponible | no disponible | coleccion principal de FlaxSpeaker |

La comparativa directa no es de igual a igual: los sistemas publicados se entrenaron en VoxCeleb2-dev (5.994 locutores, aproximadamente 1,1 M de enunciados) mientras que este modelo usa 232 locutores de LibriSpeech.

## Limitaciones y advertencias

- Entrenado con datos muy limitados (232 locutores, 5.788 enunciados) durante 2.400 pasos: el autor advierte que los EER absolutos estan acotados por la diversidad de locutores y no representan resultados a gran escala.
- Es un punto de control de ablacion para tablas de articulo, no un modelo de produccion; para uso real se recomiendan las insignias de datos completos de FlaxSpeaker.
- No es un producto soportado oficialmente por Google, segun la propia model card.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: requiere el componente `flaxspeaker.AudioFrontend` (Mel log natural de 80 dimensiones a 16 kHz, VAD de energia y CMVN). Integrarlo en pipelines estandar del Hub puede fallar.
- Riesgo de falsa aceptacion/rechazo en identidad de voz: con EER del 6,10 % (3 enunciados) en dominio, no es adecuado para ver cambiantes de seguridad o/biometricos sin una validacion exhaustiva.
- No se dispone de informacion sobre sesgos por genero, edad, acento o idioma; el entrenamiento en LibriSpeech (ingles) limita la generalizacion a otros idiomas.
- No se dispone de informacion sobre cuantizaciones soportadas ni sobre el idioma; el Hub indica idiomas "no disponibles".
- El repo no documenta un limite de contexto (ventana) del modelo; la entrada es audio de longitud variable y el comportamiento con audios muy largos no esta especificado.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental del punto de control desaconseja su uso en produccion sin evaluacion previa.
- Las metricas varian entre semillas (desviacion estandar de 0,08-0,41 % absoluto para EER con 1 enunciado) y el intervalo bootstrap del 95 % tiene una semianchura de alrededor de 0,8 %, por lo que diferencias pequenas en comparaciones no son significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Articulo GE2E: https://arxiv.org/abs/1710.10467
- Articulo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Articulo ATP: https://arxiv.org/abs/2202.12163
- Articulo PFAS: https://arxiv.org/abs/2203.05642
