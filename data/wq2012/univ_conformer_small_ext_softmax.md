# wq2012/univ_conformer_small_ext_softmax

## Resumen

`univ_conformer_small_ext_softmax` es un checkpoint de reconocimiento y verificacion de locutor (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Se trata de una reimplementacion desde cero en JAX/Flax de algoritmos publicados de speaker recognition (GE2E, Dr-Vectors, ATP y PFAS), entrenada sobre un corpus controlado de tres dominios (LibriSpeech, CN-Celeb2 y VoxCeleb1) con 381 locutores y 9.447 enunciados. No es un producto oficial de Google ni una reproduccion a gran escala de los resultados de los papers.

El modelo usa un backbone Conformer de tamano "small" con pooling temporal atencional (ATP), un objetivo de entrenamiento blended Extended-Set Softmax y similitud coseno para la verificacion. Produce embeddings de 192 dimensiones y cuenta con 2.029.894 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador usado solo en entrenamiento). Se distribuye bajo licencia Apache 2.0 en formato SafeTensors y Msgpack nativo de Flax.

Su relevancia es acotada pero concreta: sirve como checkpoint de referencia convergido y reproducible en CPU para comparaciones controladas dentro del benchmark FlaxSpeaker, con pipeline de audio completamente especificado (Mel de 80 dimensiones a 16 kHz, VAD por energia por trama y CMVN). No esta pensado como modelo de estado del arte para produccion, sino como linea base reproducible con metricas publicadas (EER, minDCF, ROC-AUC e intervalos bootstrap).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling temporal atencional (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable; entrenado con recortes de 90 a 180 tramas) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors y Msgpack en precision nativa de Flax) |
| Idiomas soportados | no disponible (corpus multilingue: LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Msgpack nativo de Flax (`flax_model.msgpack`) |

Datos adicionales del checkpoint: dimension de salida del embedding 192, scorer de verificacion por similitud coseno, frontend de audio con Mel log-natural de 80 dimensiones a 16000 Hz con VAD por energia a nivel de trama y CMVN, libreria `flaxspeaker`, tarea `feature-extraction`, 84 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El backbone es un Conformer de configuracion `small` que procesa caracteristicas Mel de 80 dimensiones a 16 kHz. Sobre la representacion del encoder se aplica un pooling temporal atencional (ATP), mecanismo tomado de un paper de identificacion de idioma y reutilizado aqui como cabeza de pooling para speaker recognition. La cabeza de verificacion emplea similitud coseno sobre embeddings de 192 dimensiones. El objetivo de entrenamiento es un Blended Extended-Set Softmax variante de FlaxSpeaker: 0,50 de row-softmax mas 0,50 de extended-set con un desplazamiento de logit de -log N, que no coincide con la ecuacion 2 del paper original.

El entrenamiento se realizo durante 4.600 pasos con mini-batches de 32 enunciados (8 locutores x 4 enunciados), lo que equivale a unas 15,58 epocas sobre 9.447 enunciados de 381 locutores, con warmup de 460 pasos, semilla 42, margen de seguridad `S_safe = X + 2 epocas` y recortes de longitud variable `U(90, 180)` tramas con mascara de validez exacta, todo sobre una estacion de trabajo CPU. La progresion del EER universal agrupado fue de 26,10 % (1 enunciado) y 23,00 % (3 enunciados) en el paso 400, a 18,84 % / 15,20 % en el paso 4000 (rodilla de convergencia) y 18,61 % / 14,93 % en el paso 4600 final. La desviacion estandar entre semillas 0-2 del EER agrupado a 1 enunciado es de 0,08-0,41 % absoluto, y el semi-ancho del intervalo bootstrap al 95 % con 8.000 ensayos es de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificacion de locutor mediante similitud coseno (comparacion de dos embeddings).
- Reconocimiento e identificacion de locutor dentro de un conjunto cerrado de referencia.
- Funciona en modo de extraccion de caracteristicas (`feature-extraction`) con la libreria `flaxspeaker`.
- Entrada de audio de longitud variable con VAD por energia y normalizacion CMVN integrados en el frontend.
- Evaluacion con metricas EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap y subconjunto VoxCeleb1-O de 10 locutores.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo de pensamiento: es un modelo puramente discriminativo de audio.

## Casos de uso

- Verificacion de locutor en sistemas de control de acceso: se compara el embedding de una frase nueva con el embedding de referencia del usuario mediante similitud coseno; el modelo es adecuado porque su entrenamiento incluye tres dominios y su tamano minimo permite ejecucion en CPU.
- Autenticacion por voz en aplicaciones de banca telefonica o atencion al cliente: el checkpoint puede actuar como filtro de primera linea antes de una verificacion mas costosa, con umbrales calibrados a partir de EER y minDCF publicados en `eval_results.json`.
- Segmentacion y agrupacion de grabaciones (diarizacion ligera): extrayendo embeddings por ventanas y agrupandolos por similitud coseno se pueden separar interlocutores en reuniones o entrevistas.
- Filtrado de contenido en plataformas de podcasting: detectar si una misma voz aparece en varios episodios, usando el embedding como huella por locutor de tamano reducido (192 dimensiones).
- Linea base reproducible para investigacion en JAX/Flax: el checkpoint sirve para validar comparativas relativas dentro del benchmark FlaxSpeaker, ya que el pipeline completo de frontend, VAD, recortes y semillas esta documentado y produce metricas reproducibles.
- Prototipado en entornos sin GPU: al entrenarse en CPU y tener 2 millones de parametros, permite iterar sobre pipelines de audio y metricas antes de escalar a corpus de miles de locutores.
- Pruebas de regresion en CI: verificar que cambios en el codigo de la libreria `flaxspeaker` no degradan el EER ni rompen la huella de perdida del paso 0 (documentada en `step0_fingerprints.json`).

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden al propio proceso de entrenamiento y evaluacion en el corpus controlado de 381 locutores:

| Metrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER universal agrupado, 1 enunciado | 26,10 % | 18,84 % | 18,61 % |
| EER universal agrupado, 3 enunciados | 23,00 % | 15,20 % | 14,93 % |

Datos de reproducibilidad: huella de perdida en el paso 0 de 2,2948 con recortes `U(90, 180)`; desviacion estandar entre semillas 0-2 de 0,08-0,41 % absoluto en EER agrupado a 1 enunciado; semi-ancho del intervalo bootstrap al 95 % de aproximadamente 0,8 %.

Referencia de contexto citada por el autor (no comparable directamente con este checkpoint): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan alrededor de 0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas de menos de 1 millon de parametros cerca del 2 % (Wang et al., EfficientTDNN, 2022). El autor advierte que su corpus tiene 381 locutores frente a los 5.994 de VoxCeleb2-dev.

Detalle de metricas adicionales: el archivo `eval_results.json` incluye EER a 1 y 3 enunciados, minDCF, ROC-AUC, intervalos bootstrap al 95 % y un subconjunto VoxCeleb1-O de 10 locutores; los valores numericos de minDCF y ROC-AUC no aparecen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no cuantificable de forma estricta por el tamano indicado en el Hub (2.029.894 parametros en SafeTensors), pero el autor documenta entrenamiento en estacion de trabajo CPU, lo que indica despliegue viable en CPU y en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con la pila JAX instalada; no se especifican modelos concretos como A100, H100 o RTX 4090 en la documentacion disponible.
- Compatibilidad con GPU consumer: si, dado el tamano de 2 millones de parametros; el propio entrenamiento se realizo en CPU.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax) via PyPI, con carga directa de `model.safetensors` o `flax_model.msgpack`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_ext_softmax` (este) | 2.029.894 (inferencia) | Recortes de audio de 90-180 tramas en entrenamiento | 18,61 % / 14,93 % EER agrupado (1 / 3 enunciados), corpus de 381 locutores | Apache 2.0 | Hugging Face y PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | no disponible | ~0,9 % EER en VoxCeleb1-O completo | no disponible en la informacion | resultados publicados, no checkpoint en este material |
| EfficientTDNN (Wang et al., 2022) | < 1 millon | no disponible | ~2 % EER | no disponible en la informacion | resultados publicados, no checkpoint en este material |
| GE2E (arXiv:1710.10467) | no disponible | no disponible | no disponible | no disponible en la informacion | referencia metodologica del entrenamiento |

La comparativa debe leerse con cautela: los porcentajes de ECAPA-TDNN y EfficientTDNN corresponden a corpus de miles de locutores (VoxCeleb2-dev) y no son directamente comparables con el EER de este checkpoint, evaluado sobre un corpus controlado de 381 locutores construido por el propio autor.

## Limitaciones y advertencias

- No es un modelo de estado del arte: el autor indica explicitamente que es un checkpoint de benchmark convergido en corpus pequeno, no una reproduccion a gran escala de los papers originales.
- La diversidad de locutores de entrenamiento (381) limita el EER absoluto en comparacion con sistemas entrenados en miles de locutores; el EER de referencia supera ampliamente el 14-18 % frente a valores por debajo del 2 % en sistemas industriales.
- La variante de funcion de perdida implementada (0,50 row-softmax + 0,50 extended-set con desplazamiento de -log N) no coincide con la ecuacion 2 del paper original de Extended-Set Softmax.
- El frontend de audio es especifico de `flaxspeaker` (Mel de 80 dimensiones a 16 kHz, VAD por energia, CMVN) y no es un `AutoFeatureExtractor` de Hugging Face, por lo que no se puede usar de forma directa con la API estandar de `transformers`.
- No hay informacion publicada sobre sesgos por acento, edad o genero, ni sobre robustez ante ruido y canales fuera de los tres dominios de entrenamiento.
- Riesgo de falsos positivos y negativos en verificacion: los umbrales deben calibrarse por caso de uso a partir de EER y minDCF, cuyo detalle numerico no esta disponible en la documentacion consultada.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una reimplementacion no oficial de Google y no ser un producto soportado, no existe garantia ni soporte de los autores originales de los papers.
- El despliegue debe realizarse en JAX/Flax mediante `flaxspeaker`; no hay conversiones documentadas a GGUF ni integracion con servidores de inferencia de texto.
- Los datos de idiomas soportados no estan disponibles; el corpus mezcla LibriSpeech (ingles), CN-Celeb2 (chino) y VoxCeleb1 (multilingue), sin que el autor publique evaluaciones por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ext_softmax
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- Paper ATP, Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech: https://arxiv.org/abs/2202.12163
- Paper PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
- Datasets citados: LibriSpeech ASR, CN-Celeb y VoxCeleb (sin enlaces directos en la informacion disponible)
