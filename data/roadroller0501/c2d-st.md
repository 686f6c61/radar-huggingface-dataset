# roadroller0501/C2D-ST

## Resumen

C2D-ST (Continuous 2D Spectral-Temporal Transformer) es un modelo de verificacion e identificacion de locutor publicado en el articulo de Interspeech 2026 de Seongwook Ham y Thien-Phuc Doan, y distribuido por el usuario roadroller0501 con pesos en PyTorch y ONNX. Su funcion es convertir una locucion de voz de 16 kHz en un embedding de locutor de 192 dimensiones que permite decidir si dos audios pertenecen a la misma persona mediante similitud coseno.

El modelo parte de un transformer espacio-temporal continuo de 6,9 millones de parametros, entrenado sobre VoxCeleb2 dev (5.994 locutores) y ajustado despues con un objetivo de margen grande (LMFT). Con solo 6,9 M de parametros y un grafo ONNX autocontenido que incluye el frontend log-Mel, resulta relevante para despliegues de biometria de voz ligeros, sistemas de control de acceso y pipelines de diarizacion donde el coste computacional y el tamano del artefacto son criticos.

El repositorio tiene un tamano de 0,1 GB, no registra descargas ni likes en el momento de la consulta y fue publicado el 25 de diciembre de 2026. Los resultados reportados en el modelo card alcanzan 0,293 % de EER en Vox1-O con AS-Norm y QMF, y 0,3563 % con puntuacion coseno pura sin normalizacion de cohorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 2D espectral-temporal continuo (C2D-ST) |
| Parametros totales | 6.913.172 (version LMFT de inferencia, `c2dst_lmft.pth`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; el modelo procesa locuciones de longitud variable (al menos 480 muestras). Se han probado entradas de 60 s y 120 s en CPU |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en fp32 de PyTorch y ONNX; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (no se especifican idiomas; el modelo es independiente del contenido linguistico porque modela la voz) |
| Licencia | Apache 2.0 para los pesos; las listas en `lists/` derivan de metadatos de VoxCeleb2 (CC BY 4.0) y no estan cubiertas por Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pth`, con nombres de clave de ESPnet) y ONNX opset 17 |

Dimension del embedding: 192 dimensiones, sin normalizacion L2 en la salida del projector. Entrada: waveform float32 a 16 kHz mono, escala -1 a 1. Salida ONNX: tensor `(batch, 192)`.

## Arquitectura y entrenamiento

El modelo es un transformer 2D que opera de forma continua sobre las dimensiones espectral y temporal, precedido por un frontend log-Mel incluido dentro del grafo ONNX exportado. La salida del backbone pasa por un projector que produce un embedding de 192 dimensiones, sin normalizacion L2, por lo que la similitud coseno debe calcularse externamente. Con 6,9 millones de parametros, esta en la misma liga que los modelos de embedding de locutor clasicos tipo ECAPA-TDNN, pero con un backbone de atencion.

El entrenamiento se realizo sobre VoxCeleb2 dev (5.994 locutores) y posteriormente se aplico un ajuste con marginal loss a gran margen (LMFT), que segun la model card corresponde al archivo `c2dst_lmft.pth`. La version con cabeza de perdida SphereFace2 (`c2dst_lmft_with_loss.pth`) permite continuar el fine-tuning. La evaluacion de los resultados publicados emplea AS-Norm con una cohorte propia y tecnicas de QMF (quality-aware score normalisation/multi-fusion, segun la nomenclatura de los listados `lists/qmf_train_*`). No se detallan en la informacion disponible el numero total de tokens, la composicion exacta del dataset de audio ni si hubo etapas adicionales de RLHF o DPO, algo por otra parte poco habitual en tareas de verificacion de locutor.

## Capacidades

- Extraccion de embedding de locutor de 192 dimensiones a partir de audio de 16 kHz mono en formato waveform.
- Verificacion de locutor (comparacion 1:1): puntuacion por similitud coseno entre dos embeddings.
- Identificacion y agrupacion de locutores (comparacion 1:N) mediante busqueda de vecino mas cercano sobre la base de embeddings.
- Soporte nativo de inferencia en PyTorch y en ONNX Runtime (CPU y CUDA 12.8 con `onnxruntime-gpu==1.26.0`).
- Composicion con AS-Norm (normalizacion por cohorte) y QMF para reducir EER y minDCF.
- Grafo ONNX autocontenido con el frontend log-Mel integrado, lo que permite ejecutar solo con ONNX Runtime y NumPy.
- No es un modelo generativo: no tiene modo `think`, no soporta tool calling, no genera texto ni responde instrucciones.
- Compatible con los ecosistemas ESPnet (nombres de clave `state_dict`) y WeSpeaker para recipes de evaluacion y fine-tuning.

## Casos de uso

- Control de acceso biometrico por voz en aplicaciones de un solo locutor registrado: se enrolla un audio de referencia de al menos 480 muestras, se calcula el embedding y en cada intento se compara con similitud coseno. El modelo es adecuado por su tamano reducido (6,9 M de parametros) y porque el grafo ONNX corre en CPU sin GPU.
- Autenticacion por voz en banca telefonica o atencion al cliente: el modelo permite construir un verificador 1:1 con AS-Norm y QMF, y la model card aporta cifras de 0,293 % EER en Vox1-O que sirven como referencia de calidad para audios cortos de campo.
- Deteccion de fraude y suplantacion en grabaciones de voz: comparar el embedding de la locucion sospechosa con el de referencia del titular para flaggar discrepancias; el bajo coste permite ejecutar la verificacion en tiempo real en el servidor de esta de entrada.
- Diarizacion y separacion de interlocutores en transcripciones: agrupar segmentos por similitud coseno entre embeddings de 192 dimensiones para etiquetar quien habla en reuniones o call center.
- Indexado y busqueda de archivos de audio por locutor: extraer un embedding por segmento y construir un indice vectorial para recuperar todas las intervenciones de un mismo hablante en un corpus de podcasts, entrevistas o radiodifusion.
- Verificacion de calidad de datasets de voz: usar el embedding y la puntuacion coseno para detectar duplicados, locutores mal etiquetados o sesiones de grabacion inconsistentes antes de entrenar modelos de ASR o TTS.
- Integracion en pipelines ligeros de edge computing: el export ONNX autocontenido con frontend log-Mel incluido permite ejecutar la extraccion en dispositivos sin framework profundo, usando unicamente ONNX Runtime y NumPy.

## Benchmarks y rendimiento

Resultados reportados en la model card (VoxCeleb1, EER % / minDCF con P_target = 0.01, obtenidos con los pesos PyTorch y el codigo publicado):

| Scoring | Cohort y listas QMF | Vox1-O | Vox1-E | Vox1-H |
|---|---|---|---|---|
| AS-Norm | Generados por el codigo (cohorte igual a la del paper) | 0.308 / 0.0338 | 0.438 / 0.0452 | 0.798 / 0.0769 |
| AS-Norm + QMF | Las del paper (`lists/`) | 0.293 / 0.0339 | 0.440 / 0.0440 | 0.793 / 0.0762 |
| AS-Norm + QMF | Generados por el codigo | 0.293 / 0.0346 | 0.441 / 0.0442 | 0.797 / 0.0766 |

Con puntuacion coseno pura, sin AS-Norm ni QMF, el modelo reporta 0.3563 % EER y 0.0451 minDCF (P_target = 0.01) sobre los 37.611 trials de Vox1-O, tanto en ONNX Runtime sobre CUDA como en PyTorch sobre GPU. La diferencia de puntuaciones entre ambos backends es inferior a 3.6e-7, y en CPU Linux las puntuaciones coseno difieren como maximo en 3.4e-7 entre ONNX Runtime 1.32.0 y PyTorch sobre los 202 audios de Vox1-O.

No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- Inferencia en CPU: consumo de memoria reportado en sesiones frescas de ONNX Runtime CPU de aproximadamente 4,4 GiB para entradas de 60 s y 13,4 GiB para entradas de 120 s. Los audios cortos (del orden de segundos) caben con mucha holgura y el repositorio completo ocupa 0,1 GB.
- GPU: no se especifica un minimo, pero el modelo es compatible con `onnxruntime-gpu==1.26.0` sobre CUDA 12.8 y con PyTorch en GPU. Cabe en cualquier GPU consumer con unos pocos GB de VRAM por la pequena huella de 6,9 M de parametros.
- Advertencia de memoria en GPU: al procesar muchas longitudes distintas en una misma sesion ONNX, el patron de memoria por defecto agoto la GPU en las pruebas del autor; se debe poner `SessionOptions.enable_mem_pattern` a `False` (documentado en el ejemplo CUDA).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch, y via recipes de ESPnet y WeSpeaker. No se mencionan soportes especificos de vLLM, llama.cpp o Ollama porque no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput; se recomienda consultar `docs/code.md` del repositorio del autor para tiempos y memoria detallados, y se avisa de que el numero de hilos puede alterar ligeramente las constantes del grafo ONNX exportado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos de verificacion de locutor como ECAPA-TDNN, WavLM-based, ResNet34/WeSpeaker o x-vector. Se indica por tanto "no disponible" en los campos de comparativa:

| Modelo | Parametros | Contexto | EER Vox1-O | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C2D-ST (este modelo) | 6,91 M | Locucion de longitud variable (probado hasta 120 s) | 0,293 % con AS-Norm+QMF; 0,3563 % solo coseno | Apache 2.0 (listas aparte, CC BY 4.0) | Pesos en HF PyTorch + ONNX |
| ECAPA-TDNN | no disponible | no disponible | no disponible | no disponible | no disponible |
| WeSpeaker ResNet | no disponible | no disponible | no disponible | no disponible | no disponible |
| WavLM-based speaker | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo devuelve embeddings sin normalizacion L2; es responsabilidad del usuario aplicar la similitud coseno adecuadamente.
- Entradas inferiores a 480 muestras pueden provocar errores o NaN; una senal constante (por ejemplo, todo ceros) no produce un embedding util.
- En lotes ONNX deben agruparse unicamente locuciones de igual longitud, sin padding.
- El frontend log-Mel esta integrado en el grafo ONNX; el audio debe entregarse ya a 16 kHz mono y en escala -1 a 1. Si la frecuencia de muestreo es distinta, hay que remuestrear previamente.
- En GPU con `onnxruntime-gpu==1.26.0`, el patron de memoria por defecto puede agotar la VRAM al procesar longitudes variables; es necesario desactivar `enable_mem_pattern`.
- El autor solo ha probado Linux; no se ha validado en Windows.
- Las listas de cohorte y QMF en `lists/` derivan de VoxCeleb2 (CC BY 4.0) y no estan cubiertas por la licencia Apache 2.0 de los pesos; hay que respetar la atribucion correspondiente si se redistribuyen.
- No hay informe de sesgos por genero, edad o acento en la informacion disponible; como cualquier sistema biometrico de voz, el rendimiento puede degradarse en condiciones de ruido, canales telefonicos, cambios de microfono o patologias del habla, aunque la model card no publica cifras al respecto.
- Riesgo de falsos positivos en escenarios de verificacion 1:N con cohortes grandes, no cuantificado en la informacion disponible.
- El modelo no es generativo: no se debe esperar transcripcion, respuesta a instrucciones ni comprension semantica; es exclusivamente un extractor de embeddings de locutor.
- Los pesos se publicaron el 25 de diciembre de 2026 y cuentan con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.
- La version `c2dst_lmft_with_loss.pth` incluye la cabeza SphereFace2 y esta pensada para fine-tuning, no para inferencia directa de embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roadroller0501/C2D-ST
- Codigo, documentacion y recipes: https://github.com/roadroller0501/C2D-ST
- Documentacion de inferencia, ONNX y CUDA: https://github.com/roadroller0501/C2D-ST/blob/main/docs/code.md
- Ejemplo CUDA: https://github.com/roadroller0501/C2D-ST/blob/main/docs/code.md#cuda-inference
- Documentacion ONNX: https://github.com/roadroller0501/C2D-ST/blob/main/docs/code.md#onnx
- VoxCeleb2 (dataset y licencia de las listas): https://www.robots.ox.ac.uk/~vgg/data/voxceleb/
- Articulo: Ham, Seongwook y Doan, Thien-Phuc, "Continuous 2D Spectral–Temporal Transformer for Speaker Verification", Proc. Interspeech 2026 (sin enlace DOI disponible en la informacion proporcionada)
