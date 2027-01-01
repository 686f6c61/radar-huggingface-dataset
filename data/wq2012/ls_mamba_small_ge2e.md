# wq2012/ls_mamba_small_ge2e

## Resumen

`ls_mamba_small_ge2e` es un modelo de extraccion de embeddings de voz (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Mamba de tamano "small" con pooling temporal atencional (`asp`) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos, produciendo representaciones de 192 dimensiones que se comparan mediante similitud coseno.

Con 1.028.674 parametros de inferencia (encoder mas cabeza de scoring), es un modelo extremadamente compacto, pensado para ejecutarse en CPU o GPU de gama baja. Su relevancia actual no esta en el rendimiento absoluto, sino en su papel como checkpoint de ablacion controlada dentro del FlaxSpeaker Ablation Zoo: permite comparar de forma reproducible arquitecturas (Mamba frente a otras) y funciones de perdida bajo un presupuesto de entrenamiento identico.

Es importante subrayar que se trata de un checkpoint de convergencia sobre un corpus pequeno (232 locutores, 5.788 enunciados de LibriSpeech, 2.400 pasos, ~13,27 epocas, semilla 42). El propio autor advierte que no es una reproduccion a gran escala de los papers originales y que, para produccion, deben usarse los seis flagships de datos completos de la coleccion principal de FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (backbone de espacio de estados, tamano "small") + pooling temporal atencional (`asp`) + cabeza GE2E softmax |
| Parametros totales | 1.028.674 (inferencia: encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrenado con recortes variables `U(90, 180)` frames con mascara de validez exacta |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de locutor, no de idioma; frontend a 16 kHz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `flax_model.msgpack` nativo de Flax |
| Dimension del embedding de salida | 192 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Funcion de perdida | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scoring de verificacion | Similitud coseno |
| Biblioteca | flaxspeaker (PyPI) |
| Datos de entrenamiento | LibriSpeech (232 locutores, 5.788 enunciados) |
| Pasos / batch | 2.400 pasos x 32 enunciados (~13,27 epocas), semilla 42 |
| Metricas declaradas | EER, min-DCF, ROC-AUC |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 119 descargas, 0 likes (a 31-12-2026) |
| Creado / actualizado | 2026-10-15 / 2026-12-31 |

## Arquitectura y entrenamiento

El modelo usa un backbone Mamba (capas de espacio de estados selectivo) de configuracion "small", sobre el que aplica un pooling temporal atencional (`asp`) que agrega la secuencia de frames en un unico vector. El vector resultante se proyecta a un embedding de 192 dimensiones y se entrena con la perdida GE2E softmax descrita en Wan et al. (2018), que emplea centroides leave-one-out exactos por locutor dentro de cada minibatch.

El entrenamiento se realizo sobre LibriSpeech exclusivamente: 232 locutores y 5.788 enunciados, con 2.400 pasos de gradiente, batch de 32 enunciados (8 locutores x 4 enunciados), warmup de 240 pasos y margen de seguridad `S_safe = X + 2 epocas`, completando unas 13,27 epocas sobre una estacion de trabajo de CPU. Los recortes de audio durante el entrenamiento fueron de longitud variable `U(90, 180)` frames con mascara de validez exacta; la huella de perdida en el paso 0 (2,0742) coincide con la del pipeline actual con recortes variables (frente a 2,0839 con recortes fijos de 180 frames), lo que permite reproducir las metricas archivadas con el codigo actual. La desviacion estandar entre semillas 0-2 del EER agrupado a 1 enunciado es de 0,08-0,41 puntos porcentuales absolutos, y la semianchura del intervalo bootstrap del 95 % con 8.000 ensayos es de ~0,8 puntos porcentuales.

No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa. Las innovaciones tecnicas practicas son la implementacion en JAX/Flax completamente abierta y reproducible del pipeline (frontend de audio, VAD, CMVN, pooling, perdida y scoring), junto con la separacion explicita de pesos de inferencia y pesos del clasificador de entrenamiento.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio de 16 kHz (pipeline `feature-extraction`).
- Verificacion de locutor (speaker verification): comparar un par de audios mediante similitud coseno para decidir si pertenecen al mismo hablante.
- Reconocimiento de locutor (speaker identification): clasificar o agrupar audios segun el hablante mas probable frente a un conjunto de enrolamiento.
- Puntuacion de verificacion con `min-DCF`, EER y ROC-AUC como metricas de evaluacion.
- Manejo de longitudes variables de audio mediante recortes `U(90, 180)` frames y mascara de validez exacta en el pipeline de entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de pensamiento extendido.
- Soporte multilingue: no disponible; el modelo modela caracteristicas acusticas de locutor, no idioma, y no se han publicado evaluaciones por idioma.

## Casos de uso

- Autenticacion biometrica de baja huella: el modelo genera un embedding de 192 dimensiones por muestra que se compara por coseno con un perfil enrolado; con 1 M de parametros es viable ejecutarlo en el propio dispositivo o en un servidor modesto para desbloqueo por voz.
- Deduplicacion de grabaciones de audio en corpus de investigacion: extraer embeddings de cada locutor y agrupar por similitud coseno para detectar hablantes repetidos antes de construir datasets de ASR o de voz.
- Control de calidad en pipelines de grabacion: dado un conjunto de clips etiquetados como un mismo locutor, verificar con EER que las muestras son coherentes y detectar clips mal atribuidos.
- Benchmark reproducible para investigacion en arquitecturas: al ser un checkpoint de ablacion con presupuesto y semilla fijados (2.400 pasos, semilla 42, `S_safe`), permite comparar Mamba frente a otras arquitecturas del zoo de FlaxSpeaker bajo condiciones identicas.
- Prototipado de sistemas de diarizacion simplificada: segmentar audio, extraer un embedding por segmento y agrupar por coseno para obtener clusters de locutores en reuniones o podcasts con poca carga de hablantes.
- Validacion de pipelines JAX/Flax: sirve como referencia pequena y verificable (huella de perdida en paso 0 y `eval_results.json`) para comprobar que una instalacion de `flaxspeaker` reproduce los numeros archivados antes de lanzar experimentos grandes.
- Deteccion de fraude o suplantacion en atencion telefonica con audio de baja calidad: aprovechando el frontend con VAD por energia y la normalizacion CMVN, el modelo produce embeddings robustos a nivel de frame sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

El autor publica la evolucion del EER en el conjunto de evaluacion LibriSpeech in-domain a lo largo del entrenamiento. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones exhaustivas contra modelos de terceros con los mismos datos y presupuesto.

| Punto de entrenamiento | EER 1-utt (in-domain) | EER 3-utt (in-domain) |
|---|---|---|
| Paso 400 | 21,50 % | 18,20 % |
| Paso 2000 (rodilla) | 14,00 % | 10,50 % |
| Paso 2400 (final) | 14,43 % | 10,40 % |
| Pooled final (Universal Pooled) | 21,38 % | 17,63 % |

Notas de contexto publicadas por el autor: el modelo esta en una meseta de convergencia sobre el split pequeno de 232 locutores (<= 25 enunciados por locutor); el EER absoluto esta acotado por la diversidad de locutores del entrenamiento. Como referencia, los sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo, y los sistemas de menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022); esos numeros no son comparables directamente porque este checkpoint se entreno en un corpus de 232 locutores, no en los 5.994 locutores de VoxCeleb2-dev.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB con pesos en fp32 (1.028.674 parametros x 4 bytes = ~4,1 MB, mas overhead de ejecucion); es plenamente holgado incluso en CPU.
- Fue entrenado en una estacion de trabajo de CPU, lo que indica que la inferencia tambien puede ejecutarse exclusivamente en CPU.
- GPU recomendadas: ninguna especifica; sirve cualquier GPU con soporte JAX (A100, H100, RTX 4090, T4), y en la practica no necesita GPU para operar.
- Cabe en cualquier GPU de consumo y en CPU; tambien es viable en entornos embebidos de baja memoria.
- Opciones de despliegue: paquete `flaxspeaker` (PyPI) sobre JAX/Flax; los pesos estan en `safetensors` (portable a otros runtimes) y en `flax_model.msgpack`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de extraccion de caracteristicas.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Datos de entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_mamba_small_ge2e` | 1.028.674 | LibriSpeech, 232 locutores | 10,40 % (3-utt, in-domain); 21,38 % pooled 1-utt | Apache 2.0 | Hugging Face + PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | decenas de millones | VoxCeleb2-dev (~5.994 locutores) | ~0,9 % en VoxCeleb1-O | no disponible en la informacion proporcionada | implementaciones publicas; no verificado en este repo |
| EfficientTDNN (Wang et al., 2022) | <1 M | no disponible en la informacion proporcionada | ~2 % | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Otros checkpoints del FlaxSpeaker Ablation Zoo | ~1 M (varia) | LibriSpeech y corpus de benchmark controlado | metricas publicadas por checkpoint | Apache 2.0 | Coleccion en Hugging Face (55 modelos) |

La comparativa no es homogenea: los numeros de ECAPA-TDNN y EfficientTDNN proceden de corpus y splits distintos (VoxCeleb2-dev / VoxCeleb1-O), por lo que su contraste con este modelo solo es orientativo.

## Limitaciones y advertencias

- Checkpoint de ablacion, no de produccion: entrenado con 2.400 pasos sobre 232 locutores y 5.788 enunciados; el propio autor recomienda usar los flagships de datos completos para uso real.
- EER absoluto elevado (14,43 % a 1 enunciado, 10,40 % a 3 enunciados in-domain) acotado por la diversidad de locutores del entrenamiento; en dominios fuera de LibriSpeech se espera degradacion adicional no cuantificada aqui.
- Sesgos: no se han publicado analisis de sesgo por genero, edad, acento o canal; el corpus LibriSpeech implica audio de lectura en ingles y condiciones relativamente limpias.
- Riesgo de alucinacion: no aplica como generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la verificacion de locutor (ver metricas EER y min-DCF).
- Idioma y contexto: no hay informacion sobre comportamiento en idiomas distintos del ingles ni sobre audios muy largos; el frontend esta fijado a 16 kHz con VAD por energia y CMVN.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero la model card advierte explicitamente que "This is not an officially supported Google product" y que la libreria es una reimplementacion desde cero basada solo en papers publicados.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; hay que usar `flaxspeaker.AudioFrontend` para reproducir las metricas. Un frontend diferente invalida la comparacion con las metricas publicadas.
- La huella de perdida en el paso 0 solo coincide con recortes `U(90, 180)`; usar recortes fijos de 180 frames cambia la reproducibilidad (2,0839 frente a 2,0742).
- Repositorio practicamente vacio en peso (0,0 GB); la trazabilidad de datos y scripts adicionales depende del repositorio GitHub y de los ficheros citados en la model card, no verificados aqui.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/wq2012/ls_mamba_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper citado en los tags (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
