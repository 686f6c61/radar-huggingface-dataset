# wq2012/univ_conformer_tiny_ge2e

## Resumen

`univ_conformer_tiny_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el autor independiente wq2012 dentro del proyecto FlaxSpeaker. Implementa en JAX/Flax una arquitectura Conformer de tamano "tiny" con pooling temporal atentivo (ATP) y se entrena con una funcion de perdida GE2E softmax (centroides leave-one-out) para tareas de verificacion e identificacion de hablante. El pipeline declarado en el Hub es `feature-extraction` y la salida es un vector de 128 dimensiones comparado mediante similitud coseno.

Su relevancia radica en que es una reimplementacion desde cero, basada solo en articulos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios, y distribuida bajo licencia Apache 2.0 con pesos en SafeTensors y Flax Msgpack. El checkpoint tiene 693.126 parametros de inferencia y fue entrenado en CPU sobre un corpus controlado de 381 hablantes (9.447 enunciados) de tres dominios: LibriSpeech, CN-Celeb2 y VoxCeleb1. No es una reproduccion a gran escala de los resultados de los articulos originales, sino un checkpoint de referencia de convergencia para comparaciones relativas dentro del benchmark de FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`tiny`) con pooling temporal atentivo (ATP) |
| Parametros totales | 693.126 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; se entrena con recortes variables de 90 a 180 frames y en inferencia se usan segmentos de audio (sin longitud maxima documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension del embedding | 128 |
| Entrada de audio | Mel log natural de 80 dimensiones a 16.000 Hz, VAD por energia por frame y CMVN (`flaxspeaker.AudioFrontend`) |
| Funcion de perdida | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Libreria | flaxspeaker (>= 0.9.0) |

## Arquitectura y entrenamiento

El modelo es un encoder Conformer de configuracion "tiny" con 693.126 parametros de inferencia, seguido de pooling temporal atentivo (ATP, tomado de un articulo de identificacion de idioma) que agrega las representaciones por frame en un unico vector de 128 dimensiones. La cabeza de verificacion emplea GE2E softmax con centroides leave-one-out exactos, y en inferencia la comparacion entre didascalias se realiza mediante similitud coseno. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: lo gestiona `flaxspeaker.AudioFrontend`, con 80 bandas Mel en escala logaritmica natural, VAD a nivel de frame y normalizacion CMVN.

El entrenamiento se realizo durante 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), es decir, unas 15,58 epocas sobre 9.447 enunciados de 381 hablantes, con semilla 42 y un margen de seguridad de 2 epocas. El corpus combina LibriSpeech, CN-Celeb2 y VoxCeleb1, con recortes variables de 90 a 180 frames y mascara de validez exacta. La evolucion del EER universal agregado fue de 25,04 % (1 enunciado) y 21,43 % (3 enunciados) en el paso 400, hasta 16,93 % y 13,03 % en el paso 4.600. La desviacion tipica entre semillas 0-2 es de 0,08-0,41 % absoluto y el intervalo bootstrap del 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de hablante de 128 dimensiones a partir de audio.
- Verificacion de hablante (misma/misma voz) mediante similitud coseno entre embeddings.
- Identificacion de hablante por comparacion contra una galeria de embeddings de referencia.
- Agregacion multiturno o multiutrerancia: la evaluacion incluye EER con 1 y con 3 enunciados por hablante, lo que indica soporte para promediar o combinar embeddings de varias grabaciones.
- Multidominio: entrenado sobre habla en ingles (LibriSpeech), mandarin (CN-Celeb2) y habla salvaje de YouTube (VoxCeleb1).
- Compatibilidad con JAX/Flax y con el ecosistema `flaxspeaker`.
- No dispone de capacidad de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo de caracteristicas de audio.

## Casos de uso

- Verificacion biométrica de voz en aplicaciones internas: comparar el embedding de una grabacion corta con el embedding de referencia del usuario mediante coseno. El modelo es adecuado porque produce vectores de 128 dimensiones con un frontend incluido (Mel + VAD + CMVN), aunque su EER (16,93 % en 1 enunciado) lo limita a pruebas de concepto y entornos controlados, no a autenticacion en produccion.
- Segmentacion y agrupacion de grabaciones por hablante (diarizacion ligera): extraer embeddings por ventana y agrupar por similitud coseno para separar intervenciones de una reunion. Su tamano (menos de 1 millon de parametros) permite procesado rapido en CPU.
- Deteccion de hablante en corpus de investigacion: filtrar o etiquetar conjuntos de audio de forma automatica para construir particiones de entrenamiento o validacion en estudios de reconocimiento de voz.
- Comparativa de arquitecturas en experimentos academicos: actuar como linea base reproducible en JAX/Flax para medir mejoras al cambiar backbone, pooling o funcion de perdida dentro del benchmark de FlaxSpeaker.
- Control de calidad de datos de voz: detectar posibles duplicados de hablante entre particiones de train y test mediante distancias coseno entre embeddings.
- Procesado en entornos con recursos muy limitados (edge o CPU): al tener 693.126 parametros y libreria Flax, puede ejecutarse en portatiles sin GPU para tareas de extraccion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de evaluacion internas del benchmark de FlaxSpeaker, sin tabla comparativa formal:

| Metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER universal agregado (paso 400) | 25,04 % | 21,43 % |
| EER universal agregado (paso 4000) | 17,34 % | 13,07 % |
| EER universal agregado (paso 4600, final) | 16,93 % | 13,03 % |

El archivo `eval_results.json` del repositorio incluye EER, minDCF, ROC-AUC, intervalos bootstrap del 95 % y una submuestra de 10 hablantes de VoxCeleb1-O, pero esos valores concretos no estan transcritos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minimo muy bajo (del orden de megabytes) para 693.126 parametros; no disponible cifra oficial. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no disponible; por el tamano, cualquier GPU (incluso integradas) es suficiente.
- Cabe en GPU consumer: si, en todas las que soporten JAX.
- Opciones de despliegue: libreria `flaxspeaker` (>= 0.9.0) con JAX/Flax; no se documentan exportaciones a ONNX, GGUF, vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; el entrenamiento se realizo en CPU, lo que sugiere inferencia ligera, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_tiny_ge2e` | 693.126 | Recortes de 90-180 frames (audio) | 16,93 % (1-utt) / 13,03 % (3-utt) en su benchmark de 381 hablantes | Apache 2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | no disponible | ~0,9 % en VoxCeleb1-O completo (entrenado en VoxCeleb2-dev, 5.994 hablantes) | no disponible | articulo publicado, implementaciones comunitarias |
| EfficientTDNN (Wang et al., 2022) | sub-1M | no disponible | ~2 % en VoxCeleb1-O (entrenado en corpora grandes) | no disponible | articulo publicado |
| Otros modelos Conformer de speaker ID en el Hub | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa no es equivalente porque los EER de ECAPA-TDNN y EfficientTDNN corresponden a entrenamiento con miles de hablantes, mientras que este modelo se entrena con 381 hablantes. El propio autor advierte de esa diferencia.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementacion independiente desde cero.
- El EER absoluto (16,93 % con 1 enunciado) es muy superior al de sistemas entrenados en corpora industriales; su uso en produccion real (por ejemplo, autenticacion) no esta recomendado sin fine-tuning con datos propios.
- Riesgo de alucinacion no aplica (no genera texto), pero si existe riesgo de falsos positivos o negativos en la verificacion, con una incertidumbre bootstrap del 95 % de aproximadamente 0,8 % absoluto.
- Limitacion de dominio: el conjunto de entrenamiento tiene 381 hablantes y como maximo 25 enunciados por hablante, con tres dominios concretos; la generalizacion a otras lenguas, canales o condiciones acusticas no esta evaluada.
- Idiomas soportados no documentados; el audiolibro y el habla de YouTube pueden no representar acentos o idiomas distintos de los del entrenamiento.
- No hay informacion sobre cuantizacion ni exportacion a formatos fuera de SafeTensors/Msgpack; el despliegue exige el stack JAX/Flax.
- La cabecera de licencia Apache 2.0 permite uso comercial, pero el aviso de "no es un producto oficial de Google" y la falta de garantias de rendimiento son caveats relevantes.
- El frontend no es un `AutoFeatureExtractor` estandar de Hugging Face: integrarlo en pipelines existentes requiere usar `flaxspeaker.AudioFrontend`.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_tiny_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
