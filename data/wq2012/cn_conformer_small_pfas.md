# wq2012/cn_conformer_small_pfas

## Resumen
`cn_conformer_small_pfas` es un checkpoint de extraccion de embeddings de locutor desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor descritos en la literatura publica. El modelo combina un backbone Conformer pequeno con pooling temporal PFAS (Parameter-Free Attentive Scoring) y un objetivo de entrenamiento de Extended-Set Softmax, produciendo representaciones de 640 dimensiones orientadas a tareas de verificacion e identificacion de hablante.

El checkpoint pesa 2.162.184 parametros de inferencia (encoder mas cabeza de scoring) y se distribuye en safetensors y en formato nativo Flax Msgpack. Su relevancia es metodologica mas que de rendimiento: es un punto de referencia convergido sobre un corpus pequeno (119 locutores de CN-Celeb2, 2.909 enunciados) que permite comparaciones relativas controladas y reproducibles dentro del benchmark de FlaxSpeaker, no un sistema de nivel industrial.

Conviene tenerlo claro antes de desplegarlo: el propio autor advierte que no es un producto oficial de Google y que los resultados absolutos estan acotados por la diversidad de locutores del conjunto de entrenamiento, muy lejos de los sistemas entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling temporal PFAS y cabeza de scoring PFAS-SN |
| Parametros totales | 2.162.184 (encoder + cabeza de scoring, excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas variables de 90 a 180 frames en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo procesa audio; no se documenta cobertura linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento
El backbone es un Conformer de tamano `small` implementado en JAX/Flax. Sobre la salida del encoder se aplica un pooling temporal `pfas` y una cabeza de scoring PFAS-SN, una extension propia de FlaxSpeaker del articulo PFAS: atencion por frames `shared_nonlinear` con 4 claves de dimension (32 + 128) y un ancla ATP global, siguiendo las ecuaciones 5-7 del paper. El objetivo de entrenamiento es un Blended Extended-Set Softmax (variante de FlaxSpeaker: 0,50 row-softmax + 0,50 extended-set con desplazamiento de logit `-log N`, que no coincide con la Ec. 2 del articulo original).

El frontend de audio es un Mel log-natural de 80 dimensiones a 16.000 Hz con VAD por energia a nivel de frame y CMVN, gestionado por `flaxspeaker.AudioFrontend` y no por un `AutoFeatureExtractor` de Hugging Face. El entrenamiento se realizo unicamente con CN-Celeb2 (119 locutores, 2.909 enunciados), durante 1.600 pasos de gradiente con mini-batches de 32 enunciados (8 locutores x 4 enunciados), lo que equivale a unas 17,60 epocas, con warmup de 160 pasos, semilla 42 y margen de seguridad de 2 epocas, en una estacion de trabajo con CPU. La trayectoria de EER en dominio CN-Celeb2 paso de 25,10 % (1-utt) / 23,50 % (3-utt) en el paso 400 a 22,20 % / 20,70 % en el paso 1.600; con Universal Pooled el resultado final fue 27,65 % (1-utt) y 25,47 % (3-utt).

## Capacidades
- Extraccion de embeddings de locutor de 640 dimensiones (`pipeline_tag: feature-extraction`).
- Verificacion de locutor (misma persona / distinta persona) mediante scoring PFAS.
- Identificacion de locutor por comparacion contra un conjunto de referencias.
- Procesamiento de audio con VAD por energia y normalizacion CMVN integrada en el frontend.
- Entrenamiento con recortes de longitud variable U(90, 180) frames y mascara de validez exacta.
- Metricas reportadas: EER, min-DCF y ROC-AUC.
- Soporte de tool calling, agentes, vision, audio generativo o modo de razonamiento: no disponible (es un modelo de embeddings de audio, no generativo).

## Casos de uso
- Verificacion de locutor en control de acceso: comparar el embedding de una locucion contra la referencia registrada de un usuario y aceptar o rechazar segun el umbral de EER elegido; el modelo es ligero (2,16 M de parametros) y apto para entornos con pocos recursos.
- Diarizacion de reuniones: extraer embeddings por segmento y agruparlos por similitud para separar intervenciones de distintos participantes en grabaciones cortas.
- Autenticacion por voz en dispositivos embebidos: el reducido tamano del checkpoint y su ejecucion en JAX permiten integrarlo en flujos locales sin depender de servicios externos.
- Investigacion reproducible en biometria de voz: sirve como linea base controlada frente a variantes de arquitectura y de pooling dentro del benchmark FlaxSpeaker, con configuracion, semilla y presupuesto de entrenamiento documentados.
- Filtrado de calidad de conjuntos de datos de audio: detectar registros etiquetados con un locutor que en realidad corresponden a otro, calculando similitud entre embeddings.
- Prototipado de sistemas de identificacion multilingue en CN-Celeb: validar el pipeline completo (frontend, encoder, pooling y scoring) antes de escalar a corpus mayores como VoxCeleb2-dev.
- Seleccion de umbrales de operacion: usar las metricas de EER, min-DCF y ROC-AUC junto con los intervalos de confianza bootstrap (ancho de ~0,8 % para 8.000 ensayos al 95 %) para calibrar decisiones en produccion.

## Benchmarks y rendimiento
Resultados reportados por el autor en el dominio de entrenamiento (CN-Celeb2):

| Metrica | 1-utt | 3-utt |
|---|---|---|
| EER paso 400 | 25,10 % | 23,50 % |
| EER paso 1400 | 23,43 % | 22,40 % |
| EER paso 1600 (final) | 22,20 % | 20,70 % |
| Universal Pooled final | 27,65 % | 25,47 % |

Otros datos de control publicados: la desviacion tipica entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto; el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. El autor cita como orientacion que sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % de EER en VoxCeleb1-O completo y los sistemas por debajo de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). No se han publicado resultados de benchmarks fuera del dominio CN-Celeb2 en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint ocupa 0,1 GB en el repositorio y tiene 2,16 M de parametros; la inferencia cabe holgadamente en menos de 1 GB de VRAM, aunque no se publican mediciones exactas.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: si, entre ellas RTX 3060, RTX 4060 o superiores.
- Tambien funciona en CPU: el propio autor indica que el entrenamiento completo se ejecuto en una estacion de trabajo con CPU.
- Opciones de despliegue: la libreria `flaxspeaker` (PyPI) con JAX/Flax; el frontend `flaxspeaker.AudioFrontend` es obligatorio y no se sustituye por un feature extractor estandar. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible, al no ser un modelo generativo de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos de entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_conformer_small_pfas` | 2,16 M | Ventanas de 90-180 frames; CN-Celeb2, 119 locutores | 22,20 % (1-utt) / 20,70 % (3-utt) en CN-Celeb2 | Apache-2.0 | Hugging Face, PyPI, GitHub |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion proporcionada | VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O completo | No disponible | Referencia bibliografica |
| EfficientTDNN (Wang et al., 2022) | < 1 M | VoxCeleb2-dev | ~2 % | No disponible | Referencia bibliografica |

La comparacion no es homogenea: los modelos de referencia se entrenaron sobre miles de locutores y se evaluan en VoxCeleb1-O, mientras que este checkpoint se ajusta a un corpus de 119 locutores.

## Limitaciones y advertencias
- No es un producto oficial de Google y no reproduce a gran escala los resultados de los articulos citados.
- El entrenamiento cubre solo 119 locutores y 2.909 enunciados; el propio autor senala que el EER absoluto esta acotado por esa diversidad de locutores.
- El checkpoint esta pensado para comparaciones relativas controladas dentro del benchmark FlaxSpeaker, no como modelo de estado del arte.
- Riesgo de sobreajuste al dominio CN-Celeb y degradacion fuera del mismo (Universal Pooled final sube a 27,65 % / 25,47 %).
- La distribucion de idiomas y acentos soportados no esta documentada, por lo que no hay garantia de comportamiento multilingue.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de falsas aceptaciones o rechazos en verificacion dada la tasa de error del ~20 %.
- La licencia Apache-2.0 permite uso comercial, pero no existe soporte oficial ni garantia del autor.
- El frontend de audio es propio de FlaxSpeaker; usar otro extractor de caracteristicas invalida los pesos.
- Los resultados dependen del recorte variable U(90, 180) frames usado en entrenamiento; el autor documenta que el pipeline actual coincide con el fingerprint de perdida archivado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_pfas
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP, Attentive Temporal Pooling para Conformer en identificacion de idioma: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
