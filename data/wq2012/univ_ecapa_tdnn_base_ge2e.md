# wq2012/univ_ecapa_tdnn_base_ge2e

## Resumen

`univ_ecapa_tdnn_base_ge2e` es un modelo de extraccion de embeddings de locutor (speaker embeddings) para tareas de verificacion e identificacion de hablante, desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Implementa una arquitectura ECAPA-TDNN de tamano base reimplementada desde cero en JAX/Flax a partir de los articulos publicados de GE2E, Dr-Vectors, ATP y PFAS, sin codigo ni datos propietarios. El checkpoint tiene 3.190.626 parametros de inferencia (encoder mas cabezas de scoring, excluyendo el clasificador de entrenamiento) y produce embeddings de 256 dimensiones.

El modelo resuelve el problema de transformar audio de voz en vectores comparables mediante similitud coseno, lo que permite decidir si dos fragmentos pertenecen al mismo hablante. Se entrena con la funcion de perdida GE2E softmax (con centroides leave-one-out exactos) sobre un corpus multidominio de 381 hablantes y 9.447 enunciados procedente de LibriSpeech, CN-Celeb2 y VoxCeleb1.

Es relevante ahora porque ofrece una alternativa reproducible y abierta (licencia Apache 2.0, pesos en safetensors y msgpack) para construir sistemas de biometria de voz o diarizacion sin depender de modelos cerrados. Conviene subrayar que es un checkpoint de referencia convergido sobre un corpus pequeno (4.600 pasos, ~15,58 epocas), pensado para comparaciones relativas controladas dentro del benchmark de FlaxSpeaker y no como un modelo de estado del arte entrenado sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (backbone `ecapa_tdnn`, variante `base`) con pooling temporal `asp` |
| Parametros totales | 3.190.626 (encoder + cabezas de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; entrenamiento con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (corpus multidominio: LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ECAPA-TDNN de tamano base con pooling de atencion temporal (`asp`), una cabeza de embedding de 256 dimensiones y una funcion objetivo GE2E softmax con centroides leave-one-out exactos. El scoring de verificacion se realiza por similitud coseno. El frontend de audio es propio de la libreria `flaxspeaker`: Mel logaritmico natural de 80 dimensiones a 16.000 Hz, VAD por energia a nivel de frame y CMVN, gestionado por `flaxspeaker.AudioFrontend` y no por un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se ejecuto durante 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 15,58 epocas sobre un conjunto de 9.447 enunciados de 381 hablantes (con un margen de seguridad de 2 epocas y warmup de 460 pasos), en una estacion de trabajo con CPU y semilla 42. Se usaron recortes de longitud variable entre 90 y 180 frames con mascara de validez exacta. La EER agrupada evoluciono de 27,94 % (1 enunciado) y 24,50 % (3 enunciados) en el paso 400 a 17,25 % y 14,00 % en el paso 4.600. El autor declara que las metricas absolutas estan acotadas por la diversidad de hablantes del corpus reducido frente a sistemas entrenados sobre miles de hablantes.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio de voz.
- Verificacion de hablante mediante similitud coseno entre embeddings.
- Identificacion de hablante y tareas de agrupacion (diarizacion basica) comparando vectores.
- Funcionamiento multidominio gracias al entrenamiento conjunto con LibriSpeech, CN-Celeb2 y VoxCeleb1.
- Frontend de audio integrado con VAD por energia y CMVN.
- Compatible con el ecosistema JAX/Flax mediante la libreria `flaxspeaker >= 0.9.0`.
- Multi-step reasoning y tool calling: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles de forma explicita; el corpus incluye datos en ingles y chino.

## Casos de uso

- Autenticacion biomedica de voz en aplicaciones de contacto: se extrae el embedding del audio entrante y se compara por similitud coseno con el vector de referencia del usuario registrado; el modelo compacto de 3,19 millones de parametros permite ejecutar la inferencia en CPU o en dispositivos de borde.
- Control de acceso a call centers: verificacion de que el locutor que llama coincide con el titular registrado antes de exponer datos sensibles, usando comparacion de embeddings por cada fragmento de audio.
- Diarizacion y segmentacion de reuniones: agrupar segmentos de audio por hablante mediante clustering de embeddings coseno para transcripciones etiquetadas por participante.
- Investigacion comparativa de arquitecturas y funciones de perdida: el checkpoint sirve como referencia controlada dentro del benchmark de FlaxSpeaker para medir el efecto de variantes ECAPA-TDNN, pooling o cabezas de scoring bajo condiciones identicas de entrenamiento.
- Deteccion de fraude o suplantacion en grabaciones: comparar el embedding de una muestra sospechosa con el perfil de voz del cliente registrado para marcar discrepancias.
- Indexacion y busqueda de archivos de audio: almacenar embeddings de locutores en una base vectorial y recuperar todos los fragmentos de un mismo hablante en un archivo historico.
- Validacion de pipelines JAX/Flax en produccion: integrar el modelo como componente de extraccion de caracteristicas en servicios escritos en JAX sin salir del ecosistema.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto abierto de 381 hablantes, evaluacion multidominio):

| Metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER en el paso 400 | 27,94 % | 24,50 % |
| EER en el paso 4000 | 17,57 % | 14,50 % |
| EER en el paso 4600 (final) | 17,25 % | 14,00 % |

Otras metricas declaradas: la desviacion estandar entre semillas 0-2 de la EER agrupada con 1 enunciado es de 0,08-0,41 % absoluto; el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. Se incluyen tambien metricas de minDCF, ROC-AUC y un subconjunto de 10 hablantes de VoxCeleb1-O en `eval_results.json`, aunque sus valores no se detallan en la informacion disponible.

Como referencia del autor (no resultados de este modelo): los sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev alcanzan ~0,9 % de EER en la lista completa VoxCeleb1-O, y los sistemas con menos de 1 millon de parametros ~2 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 3,19 millones de parametros en precision completa el peso ronda los 13 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; el modelo se entreno en CPU, lo que indica que la inferencia es viable sin GPU.
- GPU consumer: si, practicamente cualquiera (RTX 3060, RTX 4090, etc.); tambien en CPU.
- Opciones de despliegue: libreria `flaxspeaker >= 0.9.0` (JAX/Flax) desde el Hub o directorio local. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Datos de entrenamiento | EER publicado | Licencia |
|---|---|---|---|---|---|
| `univ_ecapa_tdnn_base_ge2e` (este) | 3,19 M (inferencia) | ECAPA-TDNN base + GE2E softmax | 381 hablantes, 9.447 enunciados (LibriSpeech + CN-Celeb2 + VoxCeleb1) | 17,25 % (1-utt) / 14,00 % (3-utt) en corpus abierto | Apache 2.0 |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | ECAPA-TDNN | VoxCeleb2-dev (5.994 hablantes, ~1,1 M enunciados) | ~0,9 % en VoxCeleb1-O completo | no disponible |
| EfficientTDNN (Wang et al., 2022) | <1 M | TDNN eficiente | no disponible | ~2 % en VoxCeleb1-O | no disponible |

La comparacion no es directa: los modelos de referencia se evaluan sobre VoxCeleb1-O completo y se entrenan sobre corpus dos ordenes de magnitud mayores, mientras que este checkpoint se orienta a comparaciones relativas controladas dentro de FlaxSpeaker.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; se trata de una reimplementacion independiente en JAX/Flax.
- Es un checkpoint de benchmark convergido sobre un corpus reducido (381 hablantes, <=25 enunciados por hablante); la EER absoluta (17,25 % con 1 enunciado) esta muy lejos de los sistemas de estado del arte.
- La diversidad de hablantes es limitada, por lo que el rendimiento fuera de los dominios de entrenamiento puede degradarse.
- Riesgo de confusion entre locutores con voces similares; el scoring coseno sin umbral calibrado puede producir falsos positivos o negativos.
- Idiomas soportados no declarados de forma explicita; el corpus es principalmente ingles y chino.
- El frontend de audio no es un `AutoFeatureExtractor` estandar de Hugging Face: requiere `flaxspeaker >= 0.9.0` para reproducir las metricas.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda no presentar el modelo como estado del arte.
- Los resultados publicados incluyen un intervalo de confianza bootstrap de ~0,8 % absoluto, por lo que diferencias menores entre variantes pueden no ser significativas.

## Enlaces

- [Hugging Face: wq2012/univ_ecapa_tdnn_base_ge2e](https://huggingface.co/wq2012/univ_ecapa_tdnn_base_ge2e)
- [Coleccion FlaxSpeaker en Hugging Face](https://huggingface.co/collections/wq2012/flaxspeaker)
- [Repositorio GitHub de FlaxSpeaker](https://github.com/wq2012/FlaxSpeaker)
- [Paquete PyPI flaxspeaker](https://pypi.org/project/flaxspeaker/)
- [GE2E: Generalized End-to-End Loss for Speaker Verification (arXiv:1710.10467)](https://arxiv.org/abs/1710.10467)
- [Dr-Vectors: Decision Residual Networks and an Improved Loss for Speaker Recognition (arXiv:2104.01989)](https://arxiv.org/abs/2104.01989)
- [Attentive Temporal Pooling for Conformer-based Streaming Language Identification (arXiv:2202.12163)](https://arxiv.org/abs/2202.12163)
- [PFAS: Parameter-Free Attentive Scoring for Speaker Verification (arXiv:2203.05642)](https://arxiv.org/abs/2203.05642)
