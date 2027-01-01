# wq2012/univ_conformer_small_ext_softmax

## Resumen
`wq2012/univ_conformer_small_ext_softmax` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS) basada unicamente en articulos publicados. El modelo emplea un backbone Conformer de tamano "small", pooling temporal atentivo (ATP) y una funcion de perdida de Extended-Set Softmax en su variante de FlaxSpeaker, y produce vectores de 192 dimensiones que se comparan mediante similitud coseno.

Con 2.029.894 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento), el checkpoint esta pensado como pieza de una tabla de ablacion controlada ("Tier 1 Controlled Zoo") del paper asociado, no como modelo de produccion. Se entreno hasta convergencia (4.600 pasos, ~15,58 epocas) sobre un conjunto controlado de 9.447 enunciados de 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, con resultados finales de EER universal agrupado de 18,61 % (1 enunciado) y 14,93 % (3 enunciados).

Su relevancia actual es metodologica: permite comparar de forma reproducible variantes de arquitectura, pooling y funcion de perdida en un entorno abierto y autocontenido, con codigo publico en GitHub y paquete en PyPI, aunque sus cifras absolutas estan limitadas por la diversidad de hablantes del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atentivo (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye el clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa fragmentos variables de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria flaxspeaker, framework JAX/Flax) |

## Arquitectura y entrenamiento
El modelo se compone de un backbone Conformer de tamano small seguido de un mecanismo de pooling temporal atentivo (ATP, originalmente propuesto para identificacion de idioma en habla de formato largo en arXiv:2202.12163) y una cabeza de scoring basada en similitud coseno. El objetivo de entrenamiento es un Extended-Set Softmax blendado en la variante de FlaxSpeaker (0,50 row-softmax + 0,50 extended-set con un desplazamiento logit de -log N; se indica explicitamente que no es la Ecuacion 2 del articulo original). El frontend de audio es un Mel de 80 dimensiones en escala logaritmica natural a 16.000 Hz, con VAD a nivel de frame basado en energia y aplicacion de CMVN, implementado en `flaxspeaker.AudioFrontend` y no como `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo en una estacion de trabajo con CPU, con semilla 42, durante 4.600 pasos de gradiente (margen de seguridad de X + 2 epocas y warmup de 460 pasos) con mini-lotes de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a aproximadamente 15,58 epocas sobre 9.447 enunciados de 381 hablantes (maximo 25 enunciados por hablante) de LibriSpeech, CN-Celeb2 y VoxCeleb1. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta, y se documenta una huella de perdida en el paso 0 de 2,2948 coincidente con el checkpoint archivado. La EER universal agrupada evoluciono de 26,10 % (1 enunciado) / 23,00 % (3 enunciados) en el paso 400 a 18,84 % / 15,20 % en el paso 4000 y 18,61 % / 14,93 % en el paso 4600. La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto y el intervalo bootstrap del 95 % (8.000 ensayos) tiene una semianchura de ~0,8 %.

## Capacidades
- Extraccion de embeddings de hablante de 192 dimensiones para tareas de verificacion e identificacion de hablante (pipeline `feature-extraction`).
- Scoring por similitud coseno entre embeddings para verificar si dos segmentos pertenecen al mismo hablante.
- Acepta audio de longitud variable en el rango de 90 a 180 frames mediante recortes variables y mascara de validez.
- Incluye frontend propio: Mel de 80 dimensiones a 16 kHz, VAD por energia y CMVN.
- Capacidad multilingue: no disponible (el corpus de entrenamiento mezcla dominios de habla inglesa y china, pero la model card no declara idiomas soportados).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni modo de pensamiento, al ser un modelo puramente discriminativo de audio.

## Casos de uso
- Verificacion biométrica de locutor en aplicaciones de acceso restringido: extraer el embedding de 192 dimensiones de la frase de acceso y compararlo por coseno con el vector de referencia del usuario, con umbral ajustado a partir de la metrica min_dcf reportada.
- Autenticacion adicional en banca telefonica o soporte automatizado: combinar la verificacion de hablante con el reconocimiento de voz para reducir suplantaciones, aceptando el modelo como capa de scoring y no como unica garantia.
- Diarizacion de reuniones y transcripciones: segmentar audio por hablante y agrupar segmentos mediante clustering de embeddings coseno, aprovechando que el modelo acepta fragmentos variables de 90 a 180 frames.
- Etiquetado y busqueda de archivos de audio en archivos historicos: generar embeddings offline con el frontend incluido (Mel 80, VAD y CMVN) y recuperar fragmentos de un mismo locutor por vecino mas cercano.
- Banco de pruebas para investigacion en reconocimiento de hablante: reproducir las curvas de EER y min_dcf documentadas y usar el checkpoint como referencia fija en ablaciones de backbone, pooling y funcion de perdida.
- Comparacion controlada de tecnicas de perdida dentro de FlaxSpeaker: este checkpoint con Extended-Set Softmax blended permite contrastar frente a otras cabezas (GE2E, PFAS) bajo el mismo corpus de 381 hablantes y el mismo presupuesto de entrenamiento, lo que da una base comun para decisiones de arquitectura.
- Integracion en pipelines de audio en JAX/Flax: al estar implementado en JAX y publicarse en PyPI como `flaxspeaker`, puede servirse junto a otros modelos en entornos con aceleracion acelerador-agnostica, aunque el uso en produccion deberia valorarse frente a los modelos flagship completos del autor.

## Benchmarks y rendimiento
La model card no presenta comparativas frente a modelos externos, pero si resultados internos medidos con las metricas EER, min_dcf y ROC-AUC (esta ultima declarada en los metadatos, sin valor publicado). Los datos numericos disponibles son de EER universal agrupada durante el entrenamiento:

| Metrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER agrupada, 1 enunciado | 26,10 % | 18,84 % | 18,61 % |
| EER agrupada, 3 enunciados | 23,00 % | 15,20 % | 14,93 % |
| Desviacion entre semillas 0-2 (1-utt) | No disponible | No disponible | 0,08-0,41 % absoluto |
| Semianchura IC bootstrap 95 % (8.000 ensayos) | No disponible | No disponible | ~0,8 % |

Para orientacion, la model card cita como referencia sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev con alrededor de 0,9 % de EER en VoxCeleb1-O y sistemas sub-1M con cerca del 2 %, y subraya que estos checkpoints se entrenaron sobre un corpus de 381 hablantes y no son comparables como estado del arte. No se han publicado resultados de benchmarks de MMLU, HumanEval ni GSM8K, ya que el modelo no es de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 2.029.894 parametros, la huella en memoria de pesos en precision completa es de aproximadamente 8 MB, por lo que la demanda dominante sera la de activaciones del encoder Conformer y el buffer de audio (90-180 frames Mel de 80 dimensiones).
- GPU recomendadas: no hay recomendaciones publicadas; el modelo se entreno en una CPU. Cualquier GPU con soporte JAX/Flax es aplicable, aunque la model card no cita modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, dado el tamano del modelo, pero no hay datos oficiales que identifiquen tarjetas concretas.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax) y el repositorio GitHub `wq2012/FlaxSpeaker`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje y los pesos son de solo inferencia de embeddings.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_ext_softmax` | 2.029.894 (inferencia) | Fragmentos de 90-180 frames, 16 kHz | 18,61 % (1-utt) / 14,93 % (3-utt) en su banco de 381 hablantes | apache-2.0 | Hugging Face, code y paquete en PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | Audio completo | ~0,9 % en VoxCeleb1-O, entrenado en VoxCeleb2-dev (~1,1M enunciados, 5.994 hablantes) | No disponible en la informacion | Referencia documental citada en la model card |
| EfficientTDNN sub-1M (Wang et al., 2022) | Menos de 1M | No disponible | ~2 % en VoxCeleb1-O | No disponible en la informacion | Referencia documental citada en la model card |

La comparacion directa no es homogenea: los sistemas de referencia se evaluan en VoxCeleb1-O y se entrenan con mas de un orden de magnitud de datos, mientras que este checkpoint se evalua en su propio banco controlado. Sus resultados absolutos son superiores en EER pero su valor reside en la comparabilidad interna del banco FlaxSpeaker.

## Limitaciones y advertencias
- No es un producto oficialmente soportado por Google; es una reimplementacion independiente basada unicamente en articulos publicados.
- Es un checkpoint de ablacion de Tier 1, entrenado sobre un subconjunto controlado (381 hablantes, 9.447 enunciados, maximo 25 enunciados por hablante) con 4.600 pasos, no una reproduccion a gran escala de los articulos citados.
- La EER absoluta (18,61 % con 1 enunciado) esta limitada por la diversidad de hablantes del corpus; el autor recomienda usar los 6 modelos flagship de datos completos para produccion.
- La funcion de perdida implementada (blend 0,50 row-softmax + 0,50 extended-set con desplazamiento -log N) difiere de la Ecuacion 2 del articulo original.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`) y no un `AutoFeatureExtractor` de Hugging Face, por lo que los pipelines estandar de transformers con audio no funcionan sin adaptacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en verificacion de locutor; debe calibrarse el umbral con las metricas min_dcf/ROC-AUC en datos propios.
- Sesgos conocidos: no disponibles; el corpus combina dominios en ingles y chino, por lo que el rendimiento fuera de esas condiciones no esta documentado.
- Tipo de cuantizacion e idiomas soportados: no disponibles; en produccion habria que decidir y validar el formato de despliegue.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias de soporte ni de aptitud para usos biometricos regulados.
- Las pruebas entre semillas indican variacion de 0,08-0,41 % absoluto y el IC bootstrap del 95 % es de ~0,8 %, es decir, diferencias por debajo del 1 % en EER no son significativas.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ext_softmax
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper del modelo (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
