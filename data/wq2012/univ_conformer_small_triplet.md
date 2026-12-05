# wq2012/univ_conformer_small_triplet

## Resumen

`univ_conformer_small_triplet` es un extractor de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje: es un modelo de audio que convierte fragmentos de voz en vectores de 192 dimensiones que permiten verificar si dos grabaciones pertenecen al mismo hablante. Se implementa en JAX/Flax y es una reimplementacion desde cero, basada unicamente en papers publicados, de los algoritmos GE2E, Dr-Vectors, ATP y PFAS.

La arquitectura combina un backbone Conformer de tamano "small" con pooling temporal atento (ATP), entrenado con una funcion de perdida triplet y evaluado mediante similitud coseno. Con apenas 2.029.892 parametros de inferencia, es un modelo extremadamente ligero pensado para experimentacion controlada y comparaciones relativas dentro del benchmark de FlaxSpeaker, no para competir con sistemas industriales.

Es relevante ahora porque ofrece un checkpoint reproducible y abierto (licencia Apache 2.0) de verificacion de locutor en el ecosistema JAX, un nicho poco cubierto frente al predominio de PyTorch. Ademas, documenta con transparencia sus limites: se entreno solo 4.600 pasos sobre 381 hablantes, por lo que sus tasas de error absolutas no son comparables a las de sistemas entrenados con corpus de miles de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa crops de 90 a 180 frames en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo agnostico al idioma; entrenado con datos multilingues de LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y flax_model.msgpack (Flax Msgpack) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer, una arquitectura que combina convoluciones y mecanismos de atencion, en su variante "small". Sobre las representaciones del encoder aplica un pooling temporal atento (ATP, tomado de un paper de identificacion de idioma) que agrega la informacion a lo largo del tiempo en un unico vector de 192 dimensiones. La verificacion se realiza comparando embeddings mediante similitud coseno. El frontend de audio es propio de la libreria (`flaxspeaker.AudioFrontend`): Mel logaritmico natural de 80 dimensiones a 16 kHz, VAD a nivel de frame y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo con la perdida triplet sobre un pool controlado de tres dominios (LibriSpeech + CN-Celeb2 + VoxCeleb1): 381 hablantes y 9.447 utterances, con mini-batches de 32 utterances (8 hablantes x 4 utterances). Se ejecutaron 4.600 pasos (~15,58 epocas) con warmup de 460 pasos, seed 42 y una estacion de trabajo con CPU. Se usaron crops de longitud variable U(90, 180) frames con mascara de validez exacta. No se menciona RLHF ni DPO, algo esperable en un modelo de embeddings y no generativo.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificacion de locutor (1:1): determinar si dos fragmentos de voz corresponden al mismo hablante mediante similitud coseno.
- Identificacion de locutor (1:N) por comparacion contra una galeria de embeddings.
- Agregacion multi-utterance: soporta evaluacion con 1 utterance y con 3 utterances por hablante.
- Funcionamiento multilingue y multicorpus gracias al entrenamiento en dominios de ingles (LibriSpeech, VoxCeleb1) y chino (CN-Celeb2).
- No soporta tool calling, function calling, agentes ni generacion de texto: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), vision ni audio generativo.

## Casos de uso

- Verificacion biometrica de voz: comparar el embedding de una grabacion de acceso con el template almacenado del usuario y aceptar o rechazar segun un umbral de similitud coseno. Su tamano minimo permite ejecutarlo en dispositivos con recursos limitados.
- Control de acceso y autenticacion en aplicaciones de voz: integrar el extractor en un pipeline de login por voz, usando la distancia coseno como puntuacion de verificacion.
- Diarizacion ligera de reuniones: generar embeddings por segmento de habla y agruparlos por similitud para separar interlocutores en grabaciones cortas.
- Investigacion y docencia en reconocimiento de locutor: servir como referencia reproducible y de bajo coste para comparar perdidas (triplet frente a GE2E o Dr-Vectors) y estrategias de pooling dentro del benchmark de FlaxSpeaker.
- Validacion de pipelines de audio en JAX: usar el modelo como componente de pruebas de extremo a extremo de una infraestructura JAX/Flax, incluido el frontend Mel, VAD y CMVN.
- Deteccion de reutilizacion de locuciones: comparar el embedding de un audio nuevo con una base de voces registradas para detectar si una locucion ya existia en el catalogo.
- Prototipado rapido en CPU: al tener 2 millones de parametros, permite iterar en una estacion sin GPU para experimentos de investigacion sobre datos pequenos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la evaluacion del propio checkpoint en su corpus controlado, no a benchmarks estandar de la comunidad. La EER agrupada universal evoluciono durante el entrenamiento: en el paso 400 era del 28,89 % (1 utterance) y 25,97 % (3 utterances); en el paso 4000 (rodilla de convergencia), del 23,79 % y 20,13 %; y en el paso 4600 final, del 23,23 % y 19,57 %. La desviacion tipica entre semillas 0-2 es de 0,08-0,41 % absoluto y el intervalo de confianza bootstrap del 95 % (8.000 ensayos) tiene una semianchura de ~0,8 %.

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER en paso 400 | 28,89 % | 25,97 % |
| EER en paso 4000 | 23,79 % | 20,13 % |
| EER en paso 4600 (final) | 23,23 % | 19,57 % |

El archivo `eval_results.json` incluye ademas minDCF, ROC-AUC, intervalos bootstrap y un subconjunto de 10 hablantes de VoxCeleb1-O, pero sus valores no se detallan en la informacion disponible. Como referencia externa, la model card cita que sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo y sistemas de menos de 1 millon de parametros ~2 %; estas cifras no son comparables directamente con este checkpoint por la diferencia de corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2 millones de parametros los pesos ocupan unos pocos megabytes en precision completa.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entreno en CPU y no requiere acelerador dedicado.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la libreria oficial `flaxspeaker` (>= 0.8.0) con carga desde Hugging Face Hub o directorio local; al ser JAX/Flax, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_small_triplet | 2.029.892 | no disponible | 19,57 % (3-utt, corpus propio de 381 hablantes) | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al.) | no disponible | no disponible | ~0,9 % en VoxCeleb1-O | no disponible | referencia bibliografica |
| EfficientTDNN (Wang et al.) | < 1 M | no disponible | ~2 % | no disponible | referencia bibliografica |

La comparacion directa no es valida: los sistemas de referencia se entrenaron con miles de hablantes (VoxCeleb2-dev: 5.994 hablantes, ~1,1 millones de utterances), mientras que este checkpoint usa 381 hablantes. Las cifras sirven solo como orientacion.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reimplementacion independiente basada en papers.
- El checkpoint es una referencia de convergencia sobre corpus pequeno (4.600 pasos, 381 hablantes), no una reproduccion a gran escala de los resultados de los papers.
- Las EER absolutas (19-23 %) estan muy por encima de los sistemas industriales; no debe usarse como solucion de produccion para biometria de voz sin un entrenamiento adicional con corpus amplios.
- La diversidad de hablantes del entrenamiento limita la generalizacion a voces y acentos no representados.
- Riesgo de sesgo por la composicion del corpus (predominantemente ingles y chino), con posible degradacion en otros idiomas o condiciones acusticas.
- No se documentan sesgos demograficos especificos (edad, genero, acento) en la informacion disponible.
- El frontend de audio es propio de la libreria y no un `AutoFeatureExtractor` estandar; integrarlo en otros ecosistemas requiere reimplementar el pipeline Mel, VAD y CMVN.
- Requiere `flaxspeaker >= 0.8.0`; la compatibilidad con versiones futuras no esta garantizada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_triplet
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
