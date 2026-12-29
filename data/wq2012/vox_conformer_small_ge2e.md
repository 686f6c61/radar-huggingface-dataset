# wq2012/vox_conformer_small_ge2e

## Resumen
`vox_conformer_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP, PFAS). El modelo resuelve el problema de verificación e identificación de hablante: dada una grabacion de audio, produce un vector de 192 dimensiones que permite comparar identidades mediante similitud coseno.

El modelo combina un backbone Conformer de tamano pequeno con una cabeza de pooling temporal atencional (ATP) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos. Cuenta con 2.029.894 parametros de inferencia y se distribuye en formato safetensors, con una licencia Apache 2.0 permisiva. Su relevancia ahora radica en que forma parte del FlaxSpeaker Ablation Zoo, un conjunto controlado de checkpoints para comparaciones relativas reproducibles en un entorno open source completamente basado en JAX.

Conviene subrayar que se trata de un checkpoint de ablacion entrenado sobre un subconjunto pequeño (30 hablantes, 750 utterances de VoxCeleb1), por lo que sus cifras absolutas de EER no son competitivas con sistemas industriales entrenados sobre VoxCeleb2-dev, sino que sirven para comparaciones controladas dentro del propio benchmark del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal ATP |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio variable; entrenamiento con recortes de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria flaxspeaker, JAX/Flax) |
| Dimensionalidad del embedding | 192 |
| Funcion de perdida | GE2E softmax (centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel natural-log de 80 dimensiones a 16 kHz + VAD por energia + CMVN (flaxspeaker.AudioFrontend, no AutoFeatureExtractor) |
| Dataset de entrenamiento | VoxCeleb1 (30 hablantes, 750 utterances del split de test) |

## Arquitectura y entrenamiento

El backbone es un Conformer de tamano pequeno, una arquitectura híbrida que combina bloques de self-attention con convoluciones, adecuada para modelar tanto dependencias globales como locales en secuencias de audio. Sobre las representaciones del encoder se aplica una cabeza de pooling temporal atencional (ATP), tomada de un paper de identificacion de idioma, que agrega los frames en un unico vector de 192 dimensiones. El entrenamiento utiliza la funcion de perdida GE2E softmax con centroides leave-one-out exactos, evaluada con similitud coseno en la fase de verificacion. Esta combinacion de componentes se inspira en cuatro publicaciones: GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642).

El entrenamiento se llevo a cabo durante 1.000 pasos de gradiente con mini-batches de 32 utterances (8 hablantes x 4 utterances), equivalente a unas 42,67 epocas sobre el pool de 750 utterances de 30 hablantes de VoxCeleb1, con semilla 42 y en una estacion de trabajo con CPU. Se empleo un margen de seguridad `S_safe = X + 2 epocas` y un warmup de 100 pasos. Los recortes de audio durante el entrenamiento fueron variables (`U(90, 180)` frames) con mascara de validez exacta. No se menciona uso de RLHF ni DPO; el objetivo es puramente supervisado mediante GE2E softmax. El modelo alcanzo su meseta de convergencia sobre este corpus pequeno, con un EER in-domain que evoluciono desde el 22,50 % (1 utterance) / 20,20 % (3 utterances) en el paso 400 hasta el 20,50 % / 16,00 % en el paso 1.000; el pooling universal final registra un EER del 23,64 % (1 utterance) / 20,70 % (3 utterances).

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (misma vs. distinta persona) mediante similitud coseno entre embeddings.
- Identificacion de hablante por comparacion contra un conjunto de embeddings de referencia.
- Pipeline de audio integrado: frontend Mel de 80 dimensiones con VAD por energia y CMVN.
- Procesamiento de audio de longitud variable (entrenado con recortes entre 90 y 180 frames).
- Ejecucion en JAX/Flax, compatible con aceleracion por hardware JAX (CPU, GPU, TPU).
- Carga via la libreria `flaxspeaker` (no es un modelo `AutoModel` estandar de Hugging Face).
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: su ambito es exclusivamente la extraccion de caracteristicas de audio para reconocimiento de hablante.

## Casos de uso

- Verificacion de identidad en llamadas telefonicas: el modelo genera el embedding de una utterance corta y lo compara por similitud coseno contra el embedding de referencia del usuario para aceptar o rechazar la identidad en un sistema de autenticacion por voz.
- Agrupacion (diarizacion) de locutores en grabaciones: al extraer embeddings por segmento y aplicar clustering por similitud coseno, el modelo permite agrupar turnos de voz de una misma persona en reuniones o entrevistas.
- Benchmark academico reproducible en JAX: investigadores pueden usarlo como checkpoint de referencia dentro del FlaxSpeaker Ablation Zoo para comparar variantes de arquitectura o pooling en condiciones controladas.
- Prototipado rapido de sistemas de identificacion de hablante: con solo 2 millones de parametros y licencia Apache 2.0, es adecuado para validar pipelines antes de escalar a modelos industriales.
- Experimentacion con perdidas GE2E en investigacion: sirve como implementacion de referencia para estudiar el efecto de la funcion de perdida y el pooling atencional en entornos JAX/Flax.
- Aprendizaje y docencia de reconocimiento de hablante: al ser un proyecto from-scratch con papers de referencia explicitos, es util para ensenar los fundamentos de GE2E y Conformer con codigo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks adicionales fuera de los EER de validacion interna del propio autor sobre el corpus de entrenamiento reducido.

| Metrica | Paso 400 | Paso 900 | Paso 1000 (final) |
|---|---|---|---|
| VoxCeleb1 EER (1 utterance) | 22,50 % | 20,25 % | 20,50 % |
| VoxCeleb1 EER (3 utterances) | 20,20 % | 16,60 % | 16,00 % |
| EER universal pooling (1 utterance) | No disponible | No disponible | 23,64 % |
| EER universal pooling (3 utterances) | No disponible | No disponible | 20,70 % |

Estos resultados se obtienen sobre un split abierto de 30 hablantes con <= 25 utterances por hablante, por lo que no son comparables con las cifras de sistemas industriales entrenados sobre VoxCeleb2-dev (por ejemplo, ECAPA-TDNN ~0,9 % EER o sistemas sub-1M ~2 % EER segun Desplanques et al. 2020 y Wang et al. 2022).

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~2 millones de parametros (~8 MB en fp32), el requisito de memoria para los pesos es minúsculo; la memoria dominante sera la del buffer de audio y las activaciones, del orden de cientos de MB.
- GPU recomendadas: cualquier GPU compatible con JAX (A100, H100, RTX 4090, RTX 3090, etc.); el modelo tambien funciona en CPU, como demuestra su propio entrenamiento en estacion de trabajo con CPU.
- Cabe en cualquier GPU consumer, incluso en las mas modestas, y en CPU sin problema.
- Opciones de despliegue: libreria `flaxspeaker` sobre JAX (entrenamiento y evaluacion); no se documentan exportaciones a ONNX, GGUF ni integracion con vLLM, Ollama o TGI al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vox_conformer_small_ge2e` | 2.029.894 | Variable (90-180 frames en entrenamiento) | VoxCeleb1 (30 hablantes, 750 utterances) | Apache 2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | ~6M tipico | Utterance completa | VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances) | Codigo y pesos dependen de la implementacion | Implementaciones open source (SpeechBrain, etc.) |
| EfficientTDNN (Wang et al., 2022) | < 1M | Utterance completa | VoxCeleb2-dev | Depende de la implementacion | Implementaciones comunitarias |
| Dr-Vectors (Liu et al., 2021) | No disponible | Utterance completa | Datos propiedad de Google (paper) | Solo paper | No disponible en abierto de forma oficial |

La comparativa refleja una diferencia clave de escala: `vox_conformer_small_ge2e` esta entrenado sobre un corpus de 30 hablantes frente a los miles de hablantes de VoxCeleb2-dev, por lo que su rendimiento absoluto es inferior por diseno y su proposito es la comparacion relativa dentro del zoo de ablaciones de FlaxSpeaker.

## Limitaciones y advertencias

- El EER absoluto (~16-23 %) es muy superior al de sistemas SOTA entrenados sobre VoxCeleb2-dev, por lo que no debe usarse en produccion sin un reentrenamiento sobre un corpus mayor.
- Sesgos: al entrenarse solo con 30 hablantes de VoxCeleb1, la diversidad de acentos, generos, edades y condiciones acusticas es muy limitada; la generalizacion fuera de dominio no esta garantizada.
- Riesgo de falsos positivos/negativos en verificacion debido al reducido numero de hablantes de entrenamiento.
- Limitaciones de idioma: el modelo card no documenta idiomas soportados; el VAD del frontend esta basado en energia y puede verse afectado por ruido de fondo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica explicitamente que no es un producto oficial de Google.
- El checkpoint es un archivo del FlaxSpeaker Ablation Zoo: para uso en produccion el autor recomienda los 6 flagships de datos completos de la coleccion principal de FlaxSpeaker.
- No es un `AutoFeatureExtractor` ni un modelo `AutoModel` estandar: requiere la libreria `flaxspeaker` para el preprocesado correcto (Mel de 80 dimensiones, VAD y CMVN).
- El intervalo de confianza bootstrap al 95 % (8.000 pruebas) tiene una semiancho de ~0,8 %, y la desviacion estandar entre semillas 0-2 es de 0,08-0,41 %, lo que debe tenerse en cuenta al interpretar diferencias pequeñas.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/vox_conformer_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2202.12163 (referencia citada como arXiv:2104.01989 en la model card; el enlace al abstract oficial es https://arxiv.org/abs/2104.01989)
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
