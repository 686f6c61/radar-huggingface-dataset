# wq2012/univ_full_eres2conformer_xl_pfas

## Resumen

`univ_full_eres2conformer_xl_pfas` es un checkpoint de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion en JAX/Flax de algoritmos de verificacion de hablante publicados en articulos academicos (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone ERes2Conformer en variante `xl`, pooling temporal hibrido basado en PFAS y una cabeza de scoring que mezcla similitud coseno con Parameter-Free Attentive Scoring.

El problema que resuelve es la verificacion e identificacion de hablante sobre audio: dada una grabacion, produce un vector de 1280 dimensiones que permite comparar identidades de voz mediante similitud coseno o metodos derivados. Con 77 millones de parametros de inferencia y entrenado sobre 12.193 hablantes y 1.708.852 enunciados procedentes de VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h, esta pensado como linea base universal multi-corpus.

El autor lo clasifica explicitamente como checkpoint legacy o de linea base archivado en el conjunto "FlaxSpeaker Ablation Zoo", destinado a comparaciones de articulos y compatibilidad con codigo descendente, y recomienda para nuevos despliegues los seis modelos "flagship" de la coleccion principal de FlaxSpeaker. Su relevancia actual es limitada para produccion, pero es de utilidad para reproducir ablaciones y como referencia de arquitectura y scoring.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (variante `xl`) con pooling temporal hibrido PFAS |
| Parametros totales | 77.159.512 (metadatos del Hub); 77.049.960 de inferencia (encoder + cabeza de scoring, excluye el clasificador de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (audio de longitud variable; entrenado con recortes variables de 168 a 240 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los idiomas del Hub no estan declarados; el conjunto de entrenamiento incluye audio en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |

Datos adicionales de configuracion relevantes: dimension de salida de 1280, frontal de audio de 80 dimensiones Mel de logaritmo natural a 16.000 Hz con VAD a nivel de frame y CMVN, y pipeline `feature-extraction`.

## Arquitectura y entrenamiento

El modelo usa un backbone ERes2Conformer `xl` con pooling temporal hibrido PFAS. El objetivo de entrenamiento es un Extended-Set Softmax combinado en la variante de FlaxSpeaker (0,50 de row-softmax mas 0,50 de extended-set con un desplazamiento de logit de `-log N`), que el autor advierte explicitamente que no es la ecuacion 2 del articulo original. El scorer de verificacion hibrida combina coseno (256 dimensiones) con PFAS-SN, con `alpha=0.4066` y 8 claves de (32 + 96) dimensiones.

El entrenamiento se realizo en 24.000 pasos de gradiente con warmup de 400 pasos, batch de 512 y semilla 42, lo que equivale a unas 7,19 epocas sobre el conjunto universal de entrenamiento. Este conjunto contiene 12.193 hablantes base y 1.708.852 enunciados limpios provenientes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, expandidos mediante perturbacion de velocidad en tres vias y aumentacion con MUSAN/RIR. No se menciona uso de RLHF ni de DPO. El autor detalla la procedencia de los recortes de entrenamiento y muestra que la perdida en el paso 0 del checkpoint publicado (`0.1884`) coincide con la prueba con recortes variables `U(168, 240)` en CPU float32 dentro de `0.0004`, mientras que el brazo con recortes fijos de 240 frames queda a mas de cinco veces de distancia. El ancho de medio intervalo del bootstrapping al 95 % con 8.000 pruebas es de aproximadamente 0,8 %, y la desviacion tipica entre semillas del EER agrupado de una sola emision es de 0,08 a 0,41 % absoluto.

## Capacidades

- Extraccion de embeddings de hablante con pipeline `feature-extraction` y salida de 1280 dimensiones.
- Verificacion de hablante (comparacion 1:1 entre dos grabaciones) mediante cosine o scoring hibrido PFAS-SN.
- Identificacion de hablante contra un conjunto de referencia de embeddings.
- Funcion de pooling temporal robusta a longitud de audio mediante pooling hibrido PFAS.
- Frontend de audio propio (Mel de 80 dimensiones, VAD y CMVN), que no es un `AutoFeatureExtractor` de Hugging Face.
- Compatibilidad con la libreria FlaxSpeaker en JAX/Flax, con pesos en safetensors y Flax msgpack.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo, razonamiento multilingue ni modo de razonamiento. Se trata exclusivamente de un modelo de embeddings de hablante.

## Casos de uso

- Verificacion de identidad por voz en telefonos y banca: comparar el embedding de 1280 dimensiones de una grabacion entrante con el de una referencia registrada, usando coseno o el scorer hibrido PFAS-SN, y aplicando un umbral de EER calibrado.
- Control de acceso y asistencia por voz en edificios: enrolar al usuario una vez y comparar embeddings en cada peticion; el pooling PFAS ayuda con grabaciones de duracion variable.
- Deteccion de locutor en transcripciones reunidas: agrupar segmentos de audio por hablante comparando embeddings entre segmentos para etiquetar una reunion no diarizada.
- Analisis de contenido de archivo y radio: identificar a locutores recurrentes contra una galeria de referencias, aprovechando el entrenamiento multi-corpus (VoxCeleb, CN-Celeb, LibriSpeech).
- Antifraude por suplantacion: detectar si dos grabaciones de una llamada pertenecen al mismo hablante para marcar cuentas que dicen ser otra persona y verificar pasos adicionales.
- Linea base y reproducibilidad en investigacion: usar el checkpoint como referencia en ablaciones de arquitectura, scoring y aumentacion, dado que el autor lo archiva precisamente en el conjunto de ablacion.
- Filtrado y deduplicacion de datos de voz en corpus propios: sacar embeddings de cada clip y agrupar para detectar hablantes repetidos o duplicados entre particiones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor indica que las metricas evaluadas son EER, minDCF y ROC-AUC y que existe un archivo `eval_results.json` con resultados de EER de 1 y 3 emisiones, minDCF, ROC-AUC y conjuntos de confianza bootstrap al 95 %, pero los valores concretos no aparecen en la informacion proporcionada. Tampoco se publican resultados de MMLU, HumanEval o GSM8K, que no son aplicables a esta clase de modelo.

## Requisitos de hardware

- El modelo tiene 77.159.512 parametros y un tamano de repositorio de 0,6 GB; en float32 la inferencia requiere aproximadamente 0,3 GB de pesos y en bfloat16 alrededor de 0,15 GB. Con datos de activacion y procesado de audio, una GPU de 4 GB o menos es suficiente.
- Cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; tambien en GPUs de portatil con al menos 4 GB.
- GPUs de centro de datos (A100, H100, H200) sobran en memoria y permiten procesar lotes grandes de segmentos de audio en paralelo.
- Tambien es ejecutable en CPU, dado el tamano reducido; el autor documenta una prueba con recortes variables en CPU float32 usada para comparar perdidas.
- Librerias de despliegue: la libreria nativa es FlaxSpeaker (JAX/Flax) y los pesos se publican en safetensors y msgpack. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son directamente aplicables a modelos de embeddings de hablante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_xl_pfas` | 77,1 M | Audio de longitud variable, embeddings de 1280 dim | Apache 2.0 | Hub de Hugging Face, linea base en Ablation Zoo | Entrenado en 12.193 hablantes, 1,7 M de enunciados |
| `univ_full_eres2conformer_xl_diar_adapt` | no disponible | no disponible | no disponible | Hub de Hugging Face, coleccion principal | Variante recomendada por el autor para despliegues nuevos |
| `univ_full_eres2conformer_xl_vox2_diar` | no disponible | no disponible | no disponible | Hub de Hugging Face, coleccion principal | Variante orientada a VoxCeleb2 recomendada para produccion |
| `univ_full_eres2conformer_base_diar` | no disponible | no disponible | no disponible | Hub de Hugging Face, coleccion principal | Variante de tamano base recomendada para despliegues con menos recursos |

No se dispone en la informacion proporcionada de comparativas con modelos externos de la misma categoria (por ejemplo, ECAPA-TDNN o WavLM de otros autores) ni de cifras de EER para comparar.

## Limitaciones y advertencias

- El autor lo declara explicitamente como checkpoint legacy o de linea base; para despliegues nuevos recomienda los seis modelos "flagship" de la coleccion principal de FlaxSpeaker.
- El modelo es una reimplementacion desde cero en JAX/Flax a partir de articulos publicados, no un producto oficialmente soportado por Google.
- Sesgos conocidos: no se documentan sesgos; el entrenamiento sobre VoxCeleb, CN-Celeb y LibriSpeech puede no representar acentos, edades o idiomas fuera de esas fuentes.
- Riesgo de alucinacion: no es aplicable al modelo, que solo produce embeddings; el riesgo se traslada al sistema que interpreta similitudes, donde umbrales mal calibrados generan falsos positivos y falsos negativos.
- Los idiomas soportados no estan declarados en el Hub, por lo que no debe asumirse cobertura multilingue fuera de los corpus de entrenamiento.
- El frontal de audio es propio de FlaxSpeaker (Mel de 80 dimensiones, VAD y CMVN) y no un `AutoFeatureExtractor` de Hugging Face; hay que replicar el preprocesado para obtener embeddings comparables.
- El objetivo de entrenamiento es una variante de FlaxSpeaker y no coincide con la ecuacion 2 del articulo de extended-set, por lo que las cifras no son directamente comparables con las del articulo original.
- La incertidumbre estadistica de las metricas es apreciable: el intervalo bootstrap al 95 % con 8.000 pruebas tiene un ancho de medio ~0,8 %, y la variacion entre semillas del EER agrupado con una emision es de 0,08 a 0,41 % absoluto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los conjuntos de datos de entrenamiento (VoxCeleb, CN-Celeb, LibriSpeech) y evaluar su compatibilidad con el caso de uso.
- No se documentan cuantizaciones ni herramientas de despliegue estandar de LLM; para produccion habria que integrar el modelo en un servicio de embeddings propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_pfas
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio de GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete en PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Articulo de FlaxSpeaker (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
