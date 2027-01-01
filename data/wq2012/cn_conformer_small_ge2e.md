# wq2012/cn_conformer_small_ge2e

## Resumen

`cn_conformer_small_ge2e` es un modelo de extraccion de embeddings de hablante (feature-extraction) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). Emite vectores de 192 dimensiones que se comparan mediante similitud coseno para tareas de verificacion e identificacion de hablante.

El modelo emplea un backbone Conformer de tamano "small" con pooling temporal atencional (ATP) y una funcion de perdida GE2E softmax con centroides leave-one-out exactos. Cuenta con 2.029.894 parametros de inferencia (encoder mas cabeza de scoring, excluyendo pesos de clasificador solo de entrenamiento) y se distribuye en formato SafeTensors bajo licencia Apache 2.0.

Es relevante como checkpoint de ablacion controlada: se entreno hasta convergencia (1.600 pasos, aproximadamente 17,60 epocas, semilla 42) sobre un subconjunto reducido de CN-Celeb2 con solo 119 hablantes y 2.909 utterances. No es un modelo de produccion sino una pieza del FlaxSpeaker Ablation Zoo (55 modelos) destinada a comparativas relativas controladas; su EER absoluto esta limitado por la diversidad reducida de hablantes en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atencional (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye clasificador solo de entrenamiento) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (entrada variable por recorte de audio; ventana de inferencia no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (archivo `model.safetensors`, encoder + cabezas GE2E `w,b` / Dr-Vector / PFAS) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de tamano small con pooling temporal atencional (ATP), tecnica adaptada de un articulo de identificacion de idioma (arXiv:2202.12163). La funcion de perdida de entrenamiento es GE2E softmax (Wan et al. 2018, ecuacion 6) con centroides leave-one-out exactos, y la verificacion en inferencia se realiza mediante similitud coseno. La representacion de salida tiene 192 dimensiones. El frontend de audio es un extractor especifico de `flaxspeaker.AudioFrontend`: 80 dims de log-mel natural a 16.000 Hz, VAD a nivel de trama por energia y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo sobre CN-Celeb2 unicamente, con 119 hablantes y 2.909 utterances, durante 1.600 pasos de gradiente con mini-batches de 32 utterances (8 hablantes x 4 utterances), lo que equivale a aproximadamente 17,60 epocas, con calentamiento de 160 pasos y semilla 42, en una estacion de trabajo con CPU. Se usaron recortes de longitud variable U(90, 180) tramas con mascara de validez exacta. La EER in-domain en CN-Celeb2 evoluciono desde 23,50 % (1 utterance) / 19,50 % (3 utterances) en el paso 400 hasta 21,93 % (1 utterance) / 17,50 % (3 utterances) en el paso 1.600, con una EER universal pooled final de 25,68 % (1 utterance) / 21,23 % (3 utterances). La desviacion estandar entre semillas 0-2 es de 0,08 a 0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % (8.000 ensayos) tiene una semianchura de aproximadamente 0,8 %. El protocolo de recorte de entrenamiento que reproduce los pesos liberados es el de longitud variable `U(90, 180)` con mascara de validez (huella de perdida en paso 0: 2,1592).

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones para verificacion (1:1) e identificacion (1:N).
- Scoring de verificacion por similitud coseno, con cabezas GE2E `w,b`, Dr-Vector y PFAS incluidas en los pesos.
- Procesamiento de audio a 16.000 Hz con extraccion log-mel de 80 dims, VAD por energia y CMVN integrados en `flaxspeaker.AudioFrontend`.
- Funciona con recortes de audio de longitud variable (entrenado con recortes de 90 a 180 tramas).
- Soporte de pooling temporal atencional (ATP) para agregar informacion a lo largo del tiempo.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling ni modo de razonamiento; es estrictamente un modelo de extraccion de caracteristicas de audio.
- Soporte multilingue no documentado en la informacion disponible.

## Casos de uso

- Verificacion biometrica de voz en control de acceso: el modelo genera un embedding de 192 dimensiones del fragmento hablado y lo compara con el de referencia mediante coseno; es adecuado para prototipos y evaluaciones controladas por su bajo coste computacional.
- Identificacion de hablante en un conjunto cerrado de pocos hablantes: util para entornos experimentales con hasta alrededor de 100 hablantes, condicion acorde con su entrenamiento.
- Segmentacion y diarizacion en pipelines de investigacion: los embeddings sirven para agrupar tramas o segmentos de una grabacion por similitud coseno en estudios de reconocimiento de hablante.
- Benchmark y reproduccion cientifica: pensado como checkpoint de ablacion dentro del FlaxSpeaker Ablation Zoo para comparar arquitecturas, pooling y funciones de perdida bajo condiciones controladas.
- Evaluacion comparativa de frontends de audio: permite medir el efecto de VAD y CMVN sobre la EER con un modelo minimo de 2,03 M de parametros entrenable en CPU.
- Prototipado rapido en JAX/Flax: integrable en flujos donde se requiera inferencia simple en CPU o GPU pequena, sin dependencias de frameworks propietarios.
- Filtrado de calidad de datos de audio: verificar que locuciones nuevas pertenecen a un hablante de referencia antes de incorporarlas a un corpus.

## Benchmarks y rendimiento

Resultados de evaluacion in-domain en CN-Celeb2 recogidos de la model card:

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER paso 400 | 23,50 % | 19,50 % |
| EER paso 1.400 (rodilla) | 22,77 % | 19,00 % |
| EER paso 1.600 (final) | 21,93 % | 17,50 % |
| EER pooled final (universal) | 25,68 % | 21,23 % |

Metricas declaradas en metadatos del repositorio: EER, minDCF y ROC-AUC, aunque en la informacion disponible solo se aportan cifras de EER. Como referencia del autor, sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan aproximadamente 0,9 % de EER en VoxCeleb1-O, y sistemas por debajo de 1 M de parametros aproximadamente un 2 % (Wang et al., EfficientTDNN, 2022); el checkpoint no es comparable en escala de entrenamiento.

## Requisitos de hardware

- VRAM estimada: muy reducida por el tamano del modelo (2,03 M parametros); en FP32 los pesos ocupan aproximadamente 8 MB, por lo que cabe sobradamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es mas que suficiente; no se requieren A100, H100 ni RTX 4090. La model card indica que el entrenamiento se hizo en una estacion de trabajo con CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas y modelos de gama baja; tambien funciona en CPU.
- Opciones de despliegue: la libreria oficial es `flaxspeaker` (PyPI, JAX/Flax). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cn_conformer_small_ge2e | 2,03 M | Audio variable, recortes 90-180 tramas | 21,93 % / 17,50 % (1/3 utts, CN-Celeb2) | Apache 2.0 | Hugging Face, PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | No disponible | ~0,9 % (VoxCeleb1-O, VoxCeleb2-dev) | No disponible | Referencia en paper |
| EfficientTDNN (Wang et al., 2022) | <1 M | No disponible | ~2 % | No disponible | Referencia en paper |
| Otros modelos del FlaxSpeaker Ablation Zoo | Variable (55 modelos en la coleccion) | Variable | Variable | Apache 2.0 | Hugging Face Collection |

La comparativa no es homogenea: el checkpoint de wq2012 se entrenó sobre 119 hablantes y 2.909 utterances, mientras que las referencias de la literatura usan VoxCeleb2-dev (5.994 hablantes, aproximadamente 1,1 M utterances).

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementacion desde cero en JAX/Flax basada solo en papers publicados, sin codigo ni datos propietarios.
- Es un checkpoint de ablacion controlada, no un modelo de produccion: el autor recomienda usar los 6 flagships del FlaxSpeaker Collection para produccion.
- El EER absoluto esta limitado por la baja diversidad de hablantes (119) en el conjunto de entrenamiento; no debe esperarse rendimiento de estado del arte.
- Posibles sesgos derivados del corpus CN-Celeb2 (predominantemente chino); los idiomas soportados no estan documentados.
- Riesgo de generalizacion deficiente fuera del dominio: no se reportan evaluaciones en VoxCeleb1-O ni LibriSpeech.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, lo que exige usar `flaxspeaker.AudioFrontend` para reproducir los embeddings.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta destinado a aplicaciones productivas sin evaluacion previa y validacion en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper referenciado (2642.45261): https://arxiv.org/abs/2612.45261
