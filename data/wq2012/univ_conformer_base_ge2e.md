# wq2012/univ_conformer_base_ge2e

## Resumen

`univ_conformer_base_ge2e` es un extractor de embeddings de hablante (speaker embeddings) para tareas de verificacion e identificacion de hablante, desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Se implementa en JAX/Flax y emplea un backbone Conformer de tamano base con pooling temporal atencional (ATP) y una cabeza de clasificacion GE2E softmax, exportando representaciones de 256 dimensiones que se comparan mediante similitud coseno.

El modelo es una reimplementacion desde cero, basada exclusivamente en articulos publicados (GE2E, Dr-Vectors, ATP y PFAS), de algoritmos de reconocimiento de hablante. Esta entrenado sobre un corpus controlado de 381 hablantes y 9.447 enunciados procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, durante 4.600 pasos (~15,58 epocas), con 4.551.558 parametros de inferencia.

Su relevancia radica en que proporciona un punto de referencia reproducible y ligero (repo de 0,1 GB, licencia Apache 2.0) para comparaciones relativas dentro del benchmark FlaxSpeaker, no como modelo de proposito general. El autor advierte explicitamente que no es un producto oficial de Google y que sus tasas EER (~17,90 % en 1-utt y 14,40 % en 3-utt) estan acotadas por la diversidad de hablantes del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (base) con pooling temporal atencional (ATP) |
| Parametros totales | 4.551.558 (parametros de inferencia: encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se entrena con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo independiente del idioma para embeddings de hablante) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y Flax msgpack |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer de tamano base que procesa audio a traves de un frontend especifico de `flaxspeaker.AudioFrontend` (80 dimensiones de Mel logaritmico natural a 16.000 Hz, deteccion de actividad vocal por energia a nivel de frame y normalizacion CMVN), no un `AutoFeatureExtractor` de Hugging Face estandar. La salida de embeddings tiene 256 dimensiones y se evalua mediante similitud coseno.

El entrenamiento utilizo el objetivo GE2E softmax (Wan et al. 2018, ecuacion 6, con centroides leave-one-out exactos) sobre un pool de 9.447 enunciados de 381 hablantes, con mini-batches de 32 enunciados (8 hablantes x 4 enunciados). Se completo en 4.600 pasos (~15,58 epocas) con calentamiento de 460 pasos y semilla 42, sobre una estacion de trabajo con CPU. Los recortes de audio emplearon longitudes variables de 90 a 180 frames con mascara de validez exacta. El frontera de convergencia se reporta con una holgura de seguridad de 2 epocas (`S_safe = X + 2 epochs`). No se documenta uso de RLHF ni DPO.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones para verificacion (1:1) e identificacion (1:N).
- Comparacion mediante similitud coseno entre pares de embeddings.
- Funcionamiento multilingue en tanto que el modelo procesa caracteristicas acusticas; no depende de transcripcion ni idioma.
- Soporte de pooling temporal atencional (ATP) para agregar informacion a lo largo de la secuencia.
- Compatibilidad con los modos de verificacion 1-utt y 3-utt documentados por el autor.
- Pipeline `feature-extraction` en Hugging Face.
- No se documentan capacidades de generacion de texto, codigo, matemáticas, razonamiento, vision, tool calling ni agentes: el modelo es un extractor de embeddings de audio.

## Casos de uso

- Verificacion biométrica de locutor en aplicaciones de control de acceso: el modelo genera un embedding de 256 dimensiones por cada muestra de audio y se compara por similitud coseno contra el embedding de referencia del usuario registrado, permitiendo autenticacion 1:1 con audio de 90-180 frames.
- Identificacion de hablante en reuniones o llamadas: se extraen embeddings para cada segmento vocal y se comparan contra una base de embeddings registrados para atribuir turnos de palabra a hablantes conocidos (1:N).
- Deduplicacion y agrupacion de grabaciones: el autor documenta comparaciones multi-utt (3-utt) que reducen el EER del 17,90 % (1-utt) al 14,40 % (3-utt), utiles para agrupar audios del mismo hablante en archivos o corpus.
- Benchmarking interno de sistemas de reconocimiento de hablante: al estar reproducible desde articulos publicados y con licencia Apache 2.0, sirve como referencia controlada en comparativas relativas dentro de FlaxSpeaker.
- Investigacion academica en JAX/Flax: el repo y la libreria `flaxspeaker` permiten experimentar con Conformer, pooling ATP y perdidas GE2E sin dependencias propietarias.
- Prototipado de pipelines de audio en entornos con recursos limitados: los 4,5 millones de parametros y ~0,1 GB de repo permiten desplegar inferencia en estaciones de trabajo con CPU, segun lo documentado por el autor.
- Educacion y reproduccion de resultados: el autor publica fingerprints de paso 0 y resultados de evaluacion (`eval_results.json`) para verificar la reproducibilidad del checkpoint.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| EER universal pooled (1-utt) | 17,90 % | Paso 4.600 (final), semilla 42 |
| EER universal pooled (3-utt) | 14,40 % | Paso 4.600 (final), semilla 42 |
| EER universal pooled (1-utt) | 18,30 % | Paso 4.000 (rodilla) |
| EER universal pooled (3-utt) | 14,63 % | Paso 4.000 (rodilla) |
| EER universal pooled (1-utt) | 25,20 % | Paso 400 |
| EER universal pooled (3-utt) | 22,27 % | Paso 400 |
| Desviacion estandar entre semillas (1-utt) | 0,08-0,41 % absolutos | Semillas 0-2 |
| IC bootstrap 95 % (8.000 ensayos) | ~0,8 % de semiancho | — |
| minDCF | en `eval_results.json` | No detallado en la informacion disponible |
| ROC-AUC | en `eval_results.json` | No detallado en la informacion disponible |
| VoxCeleb1-O subset 10 hablantes | en `eval_results.json` | No detallado en la informacion disponible |

Como referencia orientativa (no comparable en condiciones equivalentes), el autor cita que sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev alcanzan ~0,9 % de EER en VoxCeleb1-O y sistemas con <1 millon de parametros ~2 %. El checkpoint aqui descrito esta entrenado sobre 381 hablantes, no sobre los 5.994 hablantes y ~1,1 millones de enunciados de VoxCeleb2-dev.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; con 4.551.558 parametros y pesos en fp32 el modelo ocupa ~18 MB, aunque no se documentan requisitos de memoria intermedios del frontend ni de activaciones.
- GPU recomendadas: no disponible. El autor documento entrenamiento sobre una estacion de trabajo con CPU, sin especificar GPU.
- Compatibilidad con GPU de consumo: los ~4,5 millones de parametros y el tamano del repo (~0,1 GB) sugieren que es desplegable en GPU de consumo, pero el autor no publica medidas de latencia ni memoria especificas.
- Opciones de despliegue: la libreria oficial es `flaxspeaker >= 0.9.0` (JAX/Flax), con pesos en `safetensors` y `flax_model.msgpack`. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni convertidores a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | EER en su benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_base_ge2e` | 4,55 M (inferencia) | Recortes de 90-180 frames | 17,90 % (1-utt) / 14,40 % (3-utt) en corpus propio de 381 hablantes | Apache 2.0 | Hugging Face y libreria `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | no disponible | ~0,9 % en VoxCeleb1-O completo (entrenado en VoxCeleb2-dev) | no disponible en la informacion | Referencia academica citada |
| EfficientTDNN (Wang et al., 2022) | < 1 M | no disponible | ~2 % (entrenado sobre corpus mayor) | no disponible en la informacion | Referencia academica citada |

La comparativa es orientativa: el checkpoint descrito se entrena sobre un corpus controlado mucho menor (381 hablantes) que las referencias citadas, por lo que las cifras de EER no son directamente comparables.

## Limitaciones y advertencias

- Este checkpoint no es un producto oficial de Google; su autor lo distribuye como reimplementacion desde articulos publicados.
- Es un checkpoint de convergencia para un corpus pequeno (381 hablantes, <=25 enunciados por hablante), no una reproduccion a gran escala de los resultados de los articulos originales; los EER absolutos estan acotados por la diversidad de hablantes.
- El objetivo de uso es la comparativa relativa dentro del benchmark FlaxSpeaker; no se recomienda como modelo de produccion frente a sistemas entrenados sobre miles de hablantes.
- Riesgo de alucinacion o sesgos: no aplica de forma directa por ser un extractor de embeddings, pero no se documentan estudios de sesgo por sexo, edad, acento o idioma.
- Idiomas soportados: no disponibles; el modelo no depende de transcripcion, pero no se documenta su rendimiento por idioma.
- Uso de cuantizaciones: no disponibles; el despliegue con cuantizacion requiere conversion adicional por parte del usuario.
- La inferencia requiere `flaxspeaker >= 0.9.0` y un frontend de audio especifico (`AudioFrontend` con Mel de 80 dimensiones, VAD por energia y CMVN); no es compatible con `AutoFeatureExtractor` de Hugging Face sin adaptacion.
- La evaluacion del checkpoint debe hacerse con la configuracion de recortes variables `U(90, 180)` para reproducir las metricas archivadas; otros recortes producen resultados distintos (el fingerprint de paso 0 difiere entre recortes fijos de 180 frames y recortes variables).
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los datasets de entrenamiento originales (LibriSpeech, CN-Celeb2, VoxCeleb1) no se detallan en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wq2012/univ_conformer_base_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- PFAS (Parameter-Free Attentive Scoring): https://arxiv.org/abs/2203.05642
