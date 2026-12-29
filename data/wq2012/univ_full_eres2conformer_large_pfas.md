# wq2012/univ_full_eres2conformer_large_pfas

## Resumen

`wq2012/univ_full_eres2conformer_large_pfas` es un modelo de verificacion e identificacion de locutor (speaker verification/recognition) implementado en JAX/Flax dentro de la biblioteca FlaxSpeaker. Se trata de un checkpoint de la rama "large" de la arquitectura ERes2Conformer, con cabecera de pooling temporal híbrida PFAS (Parameter-Free Attentive Scoring) y objetivo de entrenamiento Extended-Set Softmax, cuya salida es un embedding de locutor de 1280 dimensiones. El autor es wq2012 y el modelo se publica bajo licencia Apache 2.0.

El checkpoint es un reimplementado desde cero en JAX/Flax a partir de articulos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios, y se entreno sobre un pool universal abierto de 12.193 locutores y 1.708.852 enunciados limpios procedentes de VoxCeleb1-dev, VoxCeleb2-dev, CN-Celeb 1+2 y LibriSpeech 960h, con aumentacion triple por perturbacion de velocidad, MUSAN y RIR. Con 41.979.244 parametros de inferencia (aproximadamente 42 millones) y un repositorio de 0,3 GB, esta pensado para extraccion de caracteristicas de audio en tareas de biometria de voz.

El autor lo etiqueta explicitamente como *legacy/baseline* dentro de un "Ablation Zoo" de 55 modelos, destinado a comparaciones de referencia y compatibilidad aguas abajo; para nuevos despliegues en produccion recomienda checkpoints de diarizacion de la coleccion principal. Es relevante ahora porque demuestra que la familia de modelos de reconocimiento de locutor puede reproducirse de forma abierta y entrenarse en hardware publico (TPU/bfloat16), y porque su evaluacion incluye intervalos de confianza bootstrap de 95 % con 8.000 ensayos y estudios de varianza entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (tamano `large`) con pooling temporal `hybrid_pfas` |
| Parametros totales | 41.979.244 (encoder + cabecera de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio variable; entrenado con recortes de 168 a 240 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de locutor, independiente del idioma de forma empirica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, Flax Msgpack (`flax_model.msgpack`), `config.json` |
| Dimension del embedding de salida | 1280 |
| Funcion de perdida (entrenamiento) | Blended Extended-Set Softmax (0,50 row-softmax + 0,50 extended-set con desplazamiento `-log N` en logits; variante propia, no la Eq. 2 del articulo) |
| Scorer de verificacion | Cosine + PFAS-SN hibrido: `(1 - alpha)*cos + alpha*PFAS`, alpha = 0,4018; coseno 256-D + 8 claves x (32 + 96) |
| Frontend de audio | 80-dim Mel log natural a 16.000 Hz + VAD por energia a nivel de fotograma + CMVN (`flaxspeaker.AudioFrontend`, no es `AutoFeatureExtractor` de Hugging Face) |
| Pasos de entrenamiento | 24.000 steps, batch 512, warmup 400, semilla 42 (~7,19 epocas) |
| Libreria / framework | flaxspeaker (JAX/Flax) |
| Repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea una red de tipo Conformer (convolucion + atencion) llamada ERes2Conformer en su variante `large`, con pooling temporal hibrido PFAS que combina una componente de atencion sin parametros y una puntuacion de tipo clave-valor. La salida es un embedding de locutor de 1280 dimensiones que se compara mediante un scorer hibrido: un coseno de 256 dimensiones y un termino PFAS-SN ponderado con alpha = 0,4018. La cabeza de clasificacion usa Blended Extended-Set Softmax, mezcla al 50 % de softmax por fila y extended-set con desplazamiento `-log N` en los logits, distinta de la formulacion original de la Eq. 2 del articulo de GE2E.

El entrenamiento se realizo en 24.000 steps con batch de 512 enunciados, warmup de 400 steps y semilla 42, sobre el pool universal de 12.193 locutores y 1.708.852 enunciados limpios de VoxCeleb1-dev, VoxCeleb2-dev, CN-Celeb 1+2 y LibriSpeech 960h, ampliado mediante perturbacion de velocidad en tres vias, MUSAN y RIR. Los recortes de audio son variables de `U(168, 240)` fotogramas con mascara de validez exacta (opcion `variable_length_training: true`). El autor documenta la huella de perdida del step 0 (0,4037 en el checkpoint archivado; 0,4045 con recortes variables y 0,4142 con recortes fijos de 240 fotogramas), asi como una desviacion estandar entre semillas 0-2 de 0,08-0,41 % absoluto en EER agrupado de 1 enunciado y un intervalo bootstrap del 95 % de ~0,8 % con 8.000 ensayos.

## Capacidades

- Extraccion de embeddings de locutor de 1280 dimensiones (`pipeline_tag: feature-extraction`).
- Verificacion de locutor 1:1 con scorer hibrido coseno + PFAS-SN.
- Identificacion de locutor 1:N comparando embeddings contra una galeria.
- Scoring con umbral ajustable (minDCF, EER, ROC-AUC como metricas de referencia).
- Funciona con audio de 16.000 Hz y frontend Mel de 80 dimensiones con VAD y CMVN.
- Evaluaciones multi-dominio (1-utt y 3-utt EER, ROC-AUC y CIs bootstrap) recogidas en `eval_results.json`.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades linguisticas: es exclusivamente un extractor de caracteristicas de audio.

## Casos de uso

- Control de acceso por voz: extraccion de un embedding de 1280 dimensiones del audio entrante y comparacion con el perfil enrolado mediante el scorer coseno + PFAS para decidir si se acepta el acceso.
- Verificacion de locutor en banca por telefono: el modelo permite validar que el cliente que llama coincide con el titulo habilitado, con umbral ajustable y metricas EER/minDCF para calibrar el riesgo de falso positivo.
- Diarizacion y segmentacion de reuniones: generar embeddings por segmento de habla y agrupar para identificar quien habla en cada tramo, util en transcripcion automatica con etiquetas de hablante.
- Deteccion de anomalias en llamadas (fraude/antifraude): comparar embeddings contra la voz conocida para detectar suplantacion o reutilizacion de grabaciones.
- Busqueda de hablante en archivo de audio: indexar miles de embeddings y recuperar los fragmentos mas cercanos a una consulta de voz.
- Etiquetado de conjuntos de datos de audio: asignar identidades de hablante de forma automatica en corpus sin anotar, usando el umbral derivado de las metricas de evaluacion.
- Linea base para investigacion reproductible: su inclusion en el Ablation Zoo permite comparar arquitecturas y configuraciones de pooling contra un checkpoint publico con metricas e intervalos de confianza documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo `eval_results.json` con metricas multi-dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap del 95 % y subconjunto de 10 locutores de VoxCeleb1-O), pero los valores numericos concretos no aparecen en la informacion proporcionada.

| Metrica | Valor |
|---|---|
| EER 1-utt | no disponible |
| EER 3-utt | no disponible |
| minDCF | no disponible |
| ROC-AUC | no disponible |
| VoxCeleb1-O (subconjunto 10 locutores) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 41,98 millones de parametros, en float32 son ~168 MB de pesos; en bfloat16/float16 ~84 MB; en int8 ~42 MB. No se publican cifras de cuantizacion especificas.
- GPU recomendadas: el modelo original se entrenó en TPU con bfloat16; para inferencia cabe con holgura en cualquier GPU moderna de 8 GB o mas (RTX 3060, RTX 4070, RTX 4090) y cabe en CPU con JAX/Flax.
- Consumer GPU: cabe comodamente en cualquier GPU de consumo actual, incluidos iGPU con memoria suficiente.
- Opciones de despliegue: la libreria `flaxspeaker` (JAX/Flax) desde PyPI; el repo incluye `safetensors` y `flax_model.msgpack` para carga con Flax. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_large_pfas` | 41,98 M (inferencia) | audio variable | apache-2.0 | Hugging Face (`wq2012`) | Checkpoint legacy/baseline del Ablation Zoo; JAX/Flax |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | no disponible | no disponible | apache-2.0 | Hugging Face (`wq2012`) | Flagship recomendado para produccion y diarizacion |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | no disponible | no disponible | apache-2.0 | Hugging Face (`wq2012`) | Flagship recomendado, orientado a VoxCeleb2 y diarizacion |
| `wq2012/univ_full_eres2conformer_base_diar` | no disponible | no disponible | apache-2.0 | Hugging Face (`wq2012`) | Flagship recomendado de tamano base para diarizacion |

## Limitaciones y advertencias

- Es un checkpoint "legacy/baseline" dentro del FlaxSpeaker Ablation Zoo; el propio autor recomienda no usarlo para nuevos despliegues en produccion y elegir uno de los seis flagship de la coleccion principal.
- No es un producto oficialmente soportado por Google.
- No se publican datos de sesgo, robustez frente a ruido real fuera de MUSAN/RIR ni rendimiento por idioma.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`), no un `AutoFeatureExtractor` de Hugging Face, lo que complica la sustitucion directa por pipelines estandar.
- Riesgo de falso positivo/negativo en tareas de verificacion: las metricas de EER y minDCF aperecen en `eval_results.json` pero no en la informacion disponible; el umbral debe calibrarse.
- La licencia Apache 2.0 permite uso comercial; no obstante, conviene revisar las condiciones de las fuentes de datos de entrenamiento (VoxCeleb, CN-Celeb, LibriSpeech) segun el caso de uso.
- El checkpoint asume recortes variables `U(168, 240)` fotogramas con mascara de validez; cambios en longitud de entrada pueden alterar la reproducibilidad de las metricas archivadas.
- No dispone de cuantizacion documentada ni de formatos de inferencia alternativos como ONNX o TFLite.
- Su uso es exclusivamente de extraccion de features de audio; no debe emplearse para generacion de texto ni tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_large_pfas
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Flagship recomendado XL diar adapt: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Flagship recomendado XL vox2 diar: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Flagship recomendado base diar: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Articulo GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Articulo Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Articulo ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Articulo PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
