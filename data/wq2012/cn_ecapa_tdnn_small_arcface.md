# wq2012/cn_ecapa_tdnn_small_arcface

## Resumen

`cn_ecapa_tdnn_small_arcface` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone ECAPA-TDNN en su variante pequena con pooling atencional temporal (ASP) y un objetivo de entrenamiento ArcFace, y produce representaciones de 192 dimensiones que se comparan mediante similitud coseno para tareas de verificacion e identificacion de locutor.

Con 1.684.416 parametros de inferencia (1.690.176 pesos totales segun los metadatos del Hub), es un checkpoint de ablacion experimental: se entreno hasta convergencia en 1.800 pasos sobre un subconjunto controlado de CN-Celeb2 con 119 locutores y 2.909 enunciados, no sobre un corpus a gran escala. Su relevancia es metodologica: forma parte del FlaxSpeaker Ablation Zoo, un conjunto de 55 checkpoints disenado para comparaciones relativas controladas, y permite reproducir y auditar experimentalmente arquitecturas de speaker verification en un stack puramente JAX sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante small) con pooling atencional temporal (ASP) |
| Parametros totales | 1.690.176 (pesos totales en metadatos; 1.684.416 de inferencia, encoder + cabeza de scoring, excluyendo el clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; entrada de audio con recortes variables de 90 a 180 frames y mascara de validez exacta |
| Tipos de cuantizacion | No disponible (pesos en FP32/float; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (el modelo opera sobre audio; el dato de idiomas no se declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (JAX/Flax) |

## Arquitectura y entrenamiento

El modelo sigue la familia ECAPA-TDNN: extractor de caracteristicas convolucionales con agregacion estadistica, seguido de pooling atencional temporal (`asp`) que colapsa la secuencia en un vector de embedding de 192 dimensiones. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino el componente `flaxspeaker.AudioFrontend`, que calcula Mel de 80 dimensiones en escala logaritmica natural a 16 kHz, aplica VAD a nivel de frame por energia y normalizacion CMVN. El objetivo de entrenamiento es ArcFace, con un warmup lineal del margen angular durante los primeros 250 pasos, y la verificacion se realiza por similitud coseno sobre los embeddings.

El entrenamiento se ejecuto con 1.800 pasos de gradiente y lotes de 64 enunciados (8 locutores x 4 enunciados), aproximadamente 39,60 epocas sobre las 2.909 entradas de 119 locutores del split de entrenamiento de CN-Celeb2, con semilla 42 y un margen de seguridad de dos epocas (`S_safe`). Los recortes de audio fueron de longitud variable U(90, 180) frames con mascara de validez exacta. El autor documenta que la perdida y el EER de validacion alcanzaron su meseta de convergencia en este corpus pequeno, y que la diversidad de locutores limita los valores absolutos de EER frente a sistemas industriales entrenados con miles de locutores.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones para verificacion (misma persona / distinta persona) y reconocimiento (identificacion entre un conjunto de locutores).
- Scoring por similitud coseno entre embeddings, con metricas EER, minDCF y ROC-AUC declaradas en la model card.
- Procesamiento de audio a 16 kHz con VAD por energia y normalizacion CMVN integrados en el frontend.
- Robustez frente a duraciones variables del audio de entrada mediante recortes de 90 a 180 frames con mascara de validez.
- Ejecucion en JAX/Flax con pesos en safetensors, compatible con el ecosistema `flaxspeaker`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio-a-texto: es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Verificacion de locutor en control de acceso: el modelo compara el embedding de una muestra de audio con el embedding de referencia del usuario mediante similitud coseno; es adecuado como baseline reproducible de baja huella de memoria (1,7 M de parametros).
- Identificacion en conjuntos pequenos de locutores: para un conjunto de referencia de decenas de locutores, se calculan los embeddings una vez y se clasifica por vecino mas cercano en distancia coseno.
- Ablaciones academicas y reproducibilidad: su proposito principal es servir de punto de comparacion controlado dentro del FlaxSpeaker Ablation Zoo para medir el efecto de arquitectura, pooling y funcion de perdida.
- Prototipado de pipelines JAX de audio: al estar implementado integramente en Flax, sirve para validar el frontend (Mel log, VAD, CMVN) y el flujo de despliegue en entornos JAX.
- Pruebas de regresion de software: el autor registra huellas de perdida en el paso 0 (8,6025 con recortes U(90,180)) que permiten detectar cambios no intencionados en la implementacion.
- Segmentacion y etiquetado asistido de audios de pocos locutores: los embeddings por segmento permiten agrupar turnos de habla por similitud coseno en corpus pequenos.
- Educacion y estudio de metricas biométricas: calculo de EER, minDCF y ROC-AUC con un modelo ligero que se ejecuta en CPU.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluacion en dominio sobre CN-Celeb2, en tres puntos de la trayectoria de entrenamiento:

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 20,60 % | 15,20 % |
| 1600 | 17,87 % | 13,60 % |
| 1800 (final) | 17,63 % | 13,00 % |
| 1800 (Universal Pooled) | 17,32 % | 12,83 % |

Datos adicionales declarados: desviacion estandar entre semillas 0-2 de 0,08-0,41 % absoluto en EER pooled 1-utt, e intervalo de confianza bootstrap del 95 % (8.000 ensayos) con semiancho de aproximadamente 0,8 %. Como referencia externa citada en la model card, los sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan en torno al 0,9 % de EER en VoxCeleb1-O, y los sistemas de menos de 1 M de parametros alrededor del 2 %; estas cifras no son comparables directamente con las de este checkpoint por la diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los pesos (1.690.176 parametros), mas el buffer de activaciones y el frontend Mel; cabe holgadamente en cualquier GPU consumer.
- El autor indica que el entrenamiento se realizo en una estacion de trabajo con CPU, lo que da una idea del perfil de recursos.
- GPU recomendadas: cualquiera con soporte JAX; para produccion concurrente se puede usar cualquier GPU consumer (RTX 3060 o superior) o incluso CPU para cargas por lotes pequenas.
- Despliegue: la libreria `flaxspeaker` (PyPI) es el camino soportado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el tamano del repositorio en el Hub aparece como 0.0 GB (redondeado), coherente con un checkpoint de pocos megabytes.

## Comparativa con modelos similares

| Modelo | Parametros | Corpus de entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cn_ecapa_tdnn_small_arcface (este) | 1,69 M | CN-Celeb2, 119 locutores, 2.909 enunciados | 17,32 % (1-utt) / 12,83 % (3-utt) en CN-Celeb2 | Apache-2.0 | Hub, via `flaxspeaker` |
| ECAPA-TDNN de Desplanques et al. (2020) | Variante grande, orden de 20 M | VoxCeleb2-dev (5.994 locutores, ~1,1 M enunciados) | ~0,9 % en VoxCeleb1-O | Codigo y pesos de terceros, no aplicable a este paquete | Publicaciones y repositorios externos |
| EfficientTDNN de Wang et al. (2022) | Menos de 1 M | VoxCeleb2-dev | ~2 % en VoxCeleb1-O | No disponible | Publicacion externa |

La comparacion directa no es valida en terminos absolutos por la diferencia de corpus; la model card lo advierte explicitamente.

## Limitaciones y advertencias

- Es un checkpoint de ablacion entrenado sobre un subconjunto pequeno (119 locutores), no un modelo de produccion; el autor recomienda usar los seis modelos insignia de la coleccion principal de FlaxSpeaker para uso real.
- Los EER absolutos (12,83-17,63 %) son muy superiores a los de sistemas entrenados en VoxCeleb2-dev; no debe presentarse como estado del arte.
- No es un producto oficialmente soportado por Google, pese a reimplementar articulos de autores de Google con datos e infraestructura distintos.
- Riesgo de sesgo por diversidad limitada de locutores y por el dominio del corpus (CN-Celeb2, chino); el comportamiento fuera de dominio no esta documentado.
- La identificacion de locutores es una tecnologia biometrica: su uso en produccion requiere evaluacion de falsos positivos, consentimiento y cumplimiento normativo aplicable.
- No hay cuantizaciones publicadas; el despliegue en entornos no-JAX requeriria conversion manual de pesos.
- El frontend de audio no es intercambiable con `AutoFeatureExtractor`, por lo que no funciona directamente con pipelines estandar de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/cn_ecapa_tdnn_small_arcface
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Referencia citada del checkpoint (arxiv:2612.45261): https://arxiv.org/abs/2612.45261
