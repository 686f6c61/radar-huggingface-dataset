# wq2012/cn_conformer_small_dr_vectors

## Resumen

`cn_conformer_small_dr_vectors` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en articulos academicos (GE2E, Dr-Vectors, ATP y PFAS). El modelo recibe audio a 16 kHz y produce un vector de 192 dimensiones que representa la identidad del hablante, pensado para tareas de verificacion y reconocimiento de hablante mediante similitud coseno.

El checkpoint concreto es un "Ablation Checkpoint" (Tier 1 Controlled Zoo): se ha entrenado sobre un subconjunto controlado de CN-Celeb2 (119 hablantes, 2.909 enunciados) durante 1.600 pasos, con el objetivo de servir de referencia para tablas de ablacion dentro del benchmark de FlaxSpeaker. No es un modelo de produccion ni una reproduccion a gran escala de los resultados de los papers originales, tal como advierte el propio autor.

Su relevancia actual es metodologica: ofrece una arquitectura Conformer pequeña (2.088.007 parametros de inferencia) con pooling atencional temporal (ATP) y un scorer Dr-Vector reducido, todo en JAX/Flax y con pesos en safetensors, lo que facilita reproducir experimentos controlados y comparar variantes de pooling, funcion de perdida y scorer en igualdad de condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer small + pooling ATP (Attentive Temporal Pooling) + scorer Dr-Vector reducido |
| Parametros totales | 2.088.007 (encoder + cabeza de scoring, sin pesos clasificadores de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; se entrenó con recortes variables U(90, 180) frames y frontend de 80-dim Mel a 16 kHz |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documenta cuantizacion especifica) |
| Idiomas soportados | No disponible en metadatos; datos de entrenamiento en CN-Celeb2 (mandarín) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria flaxspeaker, JAX/Flax) |

Otros datos relevantes: dimension del embedding de salida 192; objetivo de entrenamiento "Blended Extended-Set Softmax" (0,50 row-softmax + 0,50 extended-set con desplazamiento -log N en logits); scorer Dr-Vector sin separacion base/side-info, MLP oculto (128, 64) ReLU + LayerNorm y peso residual fijo 0,25; frontend de audio con Mel log-natural de 80 dimensiones a 16.000 Hz, VAD por energia a nivel de frame y CMVN.

## Arquitectura y entrenamiento

El modelo combina un backbone Conformer de tamano "small" con un cabezal de pooling temporal atencional (ATP), tecnica adaptada de un paper de identificacion de idioma, y un scorer Dr-Vector simplificado para la decision de verificacion. La funcion de perdida es una variante propia de Extended-Set Softmax que mezcla row-softmax clasica con extended-set y aplica un desplazamiento `-log N` en los logits; el autor indica explicitamente que no coincide con la Ecuacion 2 del paper original. Todo el pipeline (encoder, pooling, scorer y frontend de audio) esta implementado en JAX/Flax bajo el paquete `flaxspeaker`.

El entrenamiento se realizo sobre CN-Celeb2 exclusivamente (119 hablantes, 2.909 enunciados), con 1.600 pasos de gradiente, mini-batches de 32 enunciados (8 hablantes x 4 enunciados), aproximadamente 17,60 epocas, warmup de 160 pasos y semilla 42, en una estacion de trabajo con CPU. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta (verificado mediante huella de perdida en el paso 0: 2,1795). No se documenta uso de RLHF ni DPO. Los pesos excluyen las cabezas clasificadoras empleadas solo durante el entrenamiento.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz para verificacion y reconocimiento de hablante.
- Verificacion de hablante (misma/diferente persona) mediante similitud coseno entre embeddings, con scorer Dr-Vector opcional.
- Reconocimiento de hablante por comparacion contra una galeria de embeddings enrolados (identificacion 1:N).
- Soporte de pooling temporal atencional (ATP) para agregar informacion de audio de duracion variable.
- Metricas de evaluacion soportadas segun la model card: EER, minDCF y ROC-AUC.
- Entrada con VAD por energia y CMVN integrados en el frontend de audio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el pipeline declarado es `feature-extraction`.

## Casos de uso

- Verificacion de identidad en llamadas telefonicas o atencion al cliente: extraer el embedding del audio entrante y compararlo con el vector enrolado del cliente mediante similitud coseno; el modelo es ligero (2,1 M de parametros) y puede ejecutarse en CPU.
- Control de acceso por voz en dispositivos con recursos limitados: el tamano reducido y la salida de 192 dimensiones permiten almacenar galerias compactas y realizar comparaciones rápidas en local, siempre que el dominio de habla sea proximo al chino mandarin.
- Etiquetado de hablantes en grabaciones de reunion o podcast: segmentar el audio, aplicar VAD integrado y agrupar embeddings por similitud para obtener diarizacion basica (clustering), sin necesidad de un modelo separado.
- Validacion de pipelines de reconocimiento de hablante en investigacion: servir como checkpoint de referencia en tablas de ablacion frente a variantes de pooling (ATP frente a otros), funcion de perdida o scorer dentro del zoo de FlaxSpeaker.
- Deteccion de fraude o suplantacion en locucion: comparar el embedding de una locucion sospechosa con el del locutor legítimo para señalar discrepancias, usando el scorer Dr-Vector y umbrales calibrados con EER.
- Pruebas de regresion en CI de sistemas de audio: incluir el modelo en tests automatizados que verifiquen que los cambios en el codigo de `flaxspeaker` no alteran los embeddings de referencia, gracias a la reproducibilidad documentada (semilla 42, huellas de paso 0).
- Prototipado de busqueda por voz en archivos: indexar embeddings de 192 dimensiones en una base vectorial y recuperar fragmentos del mismo hablante por consulta.

## Benchmarks y rendimiento

Resultados de EER en dominio (CN-Celeb2, mismo corpus de entrenamiento) reportados en la model card:

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 24,60 % | 21,90 % |
| Paso 1400 (codo) | 25,10 % | 20,70 % |
| Paso 1600 (final) | 24,53 % | 20,80 % |
| Pooling universal (final) | 28,91 % | 25,57 % |

Notas de estabilidad: la desviacion estandar entre semillas 0-2 del EER agrupado 1-utt es de 0,08-0,41 puntos absolutos, y el intervalo de confianza bootstrap al 95 % con 8.000 pruebas tiene una semiancho de ~0,8 %. El autor cita como orientacion que ECAPA-TDNN sobre VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O y sistemas sub-1M de parametros ~2 %, cifras no comparables directamente al diferir el corpus de entrenamiento (119 hablantes frente a 5.994). No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks de texto por no ser aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el repositorio ocupa 0,1 GB y el modelo tiene 2,09 M de parametros, por lo que cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier NVIDIA moderna (GTX 16xx o superior), y en concreto RTX 4090, A100, H100 o similares son sobredimensionadas para este modelo.
- Consumo apto para GPU consumer: si, incluida CPU y dispositivos embebidos, dado el tamano.
- Opciones de despliegue: el modelo se distribuye para la libreria `flaxspeaker` (JAX/Flax) con pesos safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de audio.
- Latencia y throughput: no disponibles; el entrenamiento se ejecuto en CPU, lo que sugiere que la inferencia por locucion es del orden de milisegundos a decenas de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_conformer_small_dr_vectors` | 2,09 M | Audio 16 kHz, recortes 90-180 frames | EER 24,53 % (1-utt) en CN-Celeb2, corpus de 119 hablantes | Apache-2.0 | Hugging Face |
| ECAPA-TDNN (referencia citada) | No disponible | VoxCeleb2-dev | ~0,9 % EER en VoxCeleb1-O | No disponible | Desplanques et al., 2020 |
| EfficientTDNN (referencia citada) | <1 M | VoxCeleb2-dev | ~2 % EER | No disponible | Wang et al., 2022 |
| Otras variantes del FlaxSpeaker Ablation Zoo | Variable (mismo orden) | Audio 16 kHz | Comparables entre si en el benchmark controlado | Apache-2.0 | Coleccion en Hugging Face |

La comparacion con ECAPA-TDNN y EfficientTDNN no es homogenea: estos se entrenan con miles de hablantes y este checkpoint con 119, por lo que las cifras absolutas no son directamente comparables, tal como advierte el autor. La comparativa valida es entre variantes del propio zoo de ablacion.

## Limitaciones y advertencias

- EERs muy altos para uso real (24,53 % 1-utt / 20,80 % 3-utt) porque el entrenamiento se limito a 119 hablantes y 2.909 enunciados; el autor lo describe como checkpoint de benchmark, no de produccion.
- Sesgo de dominio: entrenado solo con CN-Celeb2 (habla en chino mandarin); no se garantiza comportamiento en castellano, ingles ni otros idiomas o acentos.
- Riesgo de sobreajuste a las condiciones acusticas del corpus (microfonos, ruido, canales); no se documentan pruebas de robustez fuera de dominio.
- No es un producto oficial de Google; la libreria es una reimplementacion desde cero segun papers, no el codigo original.
- La model card advierte que no reproduce los resultados a gran escala de los papers GE2E, Dr-Vectors, ATP y PFAS.
- La funcion de perdida es una variante propia del objetivo Extended-Set Softmax, no la formula original del paper.
- Licencia Apache-2.0: permite uso comercial con atribucion y manteniendo el aviso de licencia; no obstante, la calidad del modelo desaconseja su uso en produccion.
- La cuantizacion y el soporte multi-idioma no estan documentados, por lo que no deben asumirse.
- La model card original queda truncada en la informacion proporcionada; pueden existir advertencias adicionales no listadas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_dr_vectors
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP para language identification (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
