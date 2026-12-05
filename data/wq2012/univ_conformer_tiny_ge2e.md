# wq2012/univ_conformer_tiny_ge2e

## Resumen

`univ_conformer_tiny_ge2e` es un extractor de embeddings de locutor (speaker embeddings) de tamano muy reducido desarrollado por el autor independiente wq2012 dentro del proyecto FlaxSpeaker. No es un modelo generativo de lenguaje, sino un modelo de audio cuyo unico proposito es transformar fragmentos de voz en vectores de 128 dimensiones que representan la identidad del hablante, permitiendo tareas de verificacion (¿son la misma persona?) y reconocimiento de locutor (¿quien habla?). Esta implementado desde cero en JAX/Flax a partir de los articulos publicados de GE2E, Dr-Vectors, ATP y PFAS, sin codigo ni datos propietarios.

La arquitectura combina un backbone Conformer de configuracion `tiny` con pooling temporal atencional (ATP) y una cabeza de clasificacion entrenada con la perdida GE2E softmax con centroides leave-one-out exactos. La verificacion se realiza por similitud coseno sobre los embeddings de 128 dimensiones. El modelo tiene solo 693.126 parametros de inferencia (encoder mas cabeza de scoring), lo que lo situa en la categoria de modelos sub-1M pensados para ejecucion en CPU.

Es relevante ahora por su caracter reproducible y ligero: el checkpoint esta entrenado hasta convergencia sobre un corpus controlado y abierto de 381 locutores y 9.447 enunciados (LibriSpeech, CN-Celeb2 y VoxCeleb1), con metricas archivadas y verificables. No pretende competir con sistemas industriales como ECAPA-TDNN sobre VoxCeleb2, sino servir como referencia reproducible para comparaciones relativas dentro del benchmark FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `tiny`) con pooling temporal atencional (ATP) |
| Parametros totales | 693.126 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable; crops de entrenamiento de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (multidominio: ingles via LibriSpeech y VoxCeleb1, chino via CN-Celeb2) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y flax_model.msgpack (Flax Msgpack) |
| Dimension del embedding de salida | 128 |
| Funcion de perdida | GE2E softmax con centroides leave-one-out exactos |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame y CMVN |
| Biblioteca | flaxspeaker >= 0.8.0 |
| Dataset de entrenamiento | LibriSpeech + CN-Celeb2 + VoxCeleb1 (381 locutores, 9.447 enunciados) |
| Pasos de entrenamiento | 4.600 pasos x 32 enunciados (~15,58 epocas), semilla 42 |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de tamano `tiny` que procesa caracteristicas Mel de 80 dimensiones extraidas a 16 kHz, precedidas de un detector de actividad vocal (VAD) basado en energia por frame y normalizacion CMVN. Sobre las representaciones del encoder se aplica un pooling temporal atencional (ATP), originalmente propuesto para identificacion de idioma en streaming, que agrega la secuencia temporal en un unico vector de 128 dimensiones. La cabeza de entrenamiento implementa la perdida GE2E softmax con centroides leave-one-out exactos, siguiendo la formulacion de Wan et al. (2018), y la verificacion en inferencia se hace por similitud coseno entre embeddings.

El entrenamiento se realizo hasta convergencia con 4.600 pasos de gradiente y mini-batches de 32 enunciados (8 locutores x 4 enunciados), con warmup de 460 pasos, sobre un pool controlado de tres dominios con 381 locutores y 9.447 enunciados, con semilla 42 en una estacion de trabajo CPU. Los crops de audio son de longitud variable U(90, 180) frames con mascara de validez exacta. El EER pooled universal evoluciono de 25,04% (1-utt) y 21,43% (3-utt) en el paso 400 a 16,93% (1-utt) y 13,03% (3-utt) en el paso 4.600. La desviacion estandar entre semillas 0-2 en EER pooled 1-utt es de 0,08-0,41 puntos absolutos. El modelo incluye cabezas GE2E `w,b`, Dr-Vector y PFAS en los pesos publicados.

## Capacidades

- Extraccion de embeddings de locutor de 128 dimensiones a partir de audio.
- Verificacion de locutor (speaker verification): determinar si dos fragmentos pertenecen a la misma persona mediante similitud coseno.
- Reconocimiento de locutor (speaker recognition): identificar a que locutor registrado corresponde un fragmento.
- Entrenamiento multidominio: cubre ingles (LibriSpeech, VoxCeleb1) y chino (CN-Celeb2).
- Manejo de audio de longitud variable gracias al frontend con VAD y crops de longitud variable.
- Inferencia en CPU viable por su tamano inferior a 1M de parametros.
- No soporta generacion de texto, tool calling, agentes, vision ni audio-a-texto: es exclusivamente un extractor de caracteristicas de audio.

## Casos de uso

- Verificacion biométrica de voz en aplicaciones de acceso: el modelo genera embeddings de 128 dimensiones y compara con similitud coseno contra el vector de referencia del usuario registrado, con una huella de 693K parametros que permite ejecucion en el dispositivo.
- Diarizacion de reuniones y transcripciones: extraer embeddings por segmento de hablante y agrupar por similitud para etiquetar quien habla en cada turno, usando el VAD integrado para descartar silencios.
- Autenticacion antifraude en call centers: comparar la voz del interlocutor con la voz registrada del cliente para detectar suplantaciones, con la ventaja de que el modelo es pequeno y desplegable en infraestructura CPU.
- Investigacion reproducible en reconocimiento de locutor: servir como linea base ligera y verificable (metricas archivadas en `eval_results.json`) para comparar tecnicas de pooling, perdidas o frontends dentro del benchmark FlaxSpeaker.
- Indexado y busqueda por voz en archivos de audio: generar embeddings de todos los fragmentos de una coleccion y construir un indice vectorial para recuperar fragmentos de un locutor concreto.
- Preprocesado en pipelines de datos de audio: generar embeddings de locutor como caracteristica auxiliar para tareas posteriores (clasificacion de llamadas, control de calidad de grabaciones, segmentacion por hablante).
- Prototipado rapido en JAX/Flax: integrar el modelo como modulo de extraccion de caracteristicas en un pipeline JAX existente sin dependencias de PyTorch.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion en `eval_results.json` sobre el corpus multidominio controlado. Los datos disponibles en la informacion proporcionada son:

| Metrica | Valor |
|---|---|
| EER pooled universal, 1-utt (paso 4.600, final) | 16,93% |
| EER pooled universal, 3-utt (paso 4.600, final) | 13,03% |
| EER pooled universal, 1-utt (paso 4.000, knee) | 17,34% |
| EER pooled universal, 3-utt (paso 4.000, knee) | 13,07% |
| EER pooled universal, 1-utt (paso 400) | 25,04% |
| EER pooled universal, 3-utt (paso 400) | 21,43% |
| Desviacion estandar entre semillas (1-utt EER) | 0,08-0,41 puntos absolutos |
| Media anchura del IC bootstrap 95% (8.000 ensayos) | ~0,8 puntos |

No se han publicado en la informacion disponible resultados detallados de minDCF, ROC-AUC ni del subconjunto de 10 locutores de VoxCeleb1-O, aunque el autor indica que estan archivados en `eval_results.json`. Como referencia externa, el autor cita ECAPA-TDNN sobre VoxCeleb2-dev (~0,9% EER en VoxCeleb1-O completo) y sistemas sub-1M de EfficientTDNN (~2%), pero advierte que no son comparables por la diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos en precision completa (693K parametros); practicamente despreciable.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en CPU: el autor lo entreno en una estacion de trabajo CPU.
- Opciones de despliegue: biblioteca `flaxspeaker` (JAX/Flax) via PyPI; los pesos estan en safetensors y Msgpack, por lo que se puede cargar en entornos JAX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no aplicables aqui).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_tiny_ge2e` | 693.126 | Audio variable, embeddings de 128 dim | 16,93% (1-utt) / 13,03% (3-utt) en corpus propio de 381 locutores | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20M (tipico) | Audio variable, embeddings de 192 dim | ~0,9% en VoxCeleb1-O completo (VoxCeleb2-dev) | Codigo de referencia disponible | Repositorios de investigacion |
| EfficientTDNN (Wang et al., 2022) | <1M | Audio variable | ~2% en VoxCeleb1-O (VoxCeleb2-dev) | No disponible en la informacion | Repositorios de investigacion |

La comparacion directa no es valida en terminos absolutos: los sistemas de referencia se entrenan sobre VoxCeleb2-dev (5.994 locutores, ~1,1M enunciados), mientras que este checkpoint se entrena sobre 381 locutores y 9.447 enunciados. El propio autor lo posiciona como referencia para comparaciones relativas dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- El EER absoluto (16,93% en 1-utt) esta muy lejos de sistemas industriales; la diversidad de locutores del corpus de entrenamiento (381) limita el rendimiento.
- No es una reproduccion a gran escala de los articulos originales: el autor lo declara explicitamente como checkpoint de benchmark de corpus pequeno.
- No es un producto oficialmente soportado por Google, pese a reimplementar metodos publicados por investigadores de Google.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; requiere la clase `AudioFrontend` de `flaxspeaker`, lo que complica la integracion con pipelines estandar de Transformers.
- No hay informacion sobre sesgos por idioma, acento o genero; el entrenamiento multidominio (ingles y chino) no garantiza cobertura equitativa.
- Riesgo de degradacion en condiciones acusticas no representadas en el corpus (ruido, canales telefonicos, audio lejano).
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que no debe presentarse como modelo de produccion para verificacion biometrica sin validacion adicional.
- No se documentan tipos de cuantizacion ni latencias, lo que limita la planificacion de despliegues con requisitos estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_tiny_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
