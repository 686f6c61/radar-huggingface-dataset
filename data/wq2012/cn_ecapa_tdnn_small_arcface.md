# wq2012/cn_ecapa_tdnn_small_arcface

## Resumen

`cn_ecapa_tdnn_small_arcface` es un modelo de embeddings de locutor (speaker verification/recognition) implementado en JAX/Flax dentro de la librería FlaxSpeaker, desarrollada por el autor wq2012. Su función es transformar fragmentos de audio de voz en vectores de 192 dimensiones que permiten decidir si dos grabaciones pertenecen al mismo hablante mediante similitud coseno. La arquitectura es una ECAPA-TDNN en variante small con pooling por atención estadística (ASP) y entrenamiento con pérdida ArcFace.

El modelo es relevante como referencia reproducible y ligera: apenas 1.684.416 parámetros de inferencia (encoder más cabecera de scoring), pesos en Safetensors y Msgpack nativo de Flax, y una licencia Apache 2.0 permisiva. No obstante, su rendimiento absoluto está acotado por un presupuesto de entrenamiento reducido: 1.800 pasos (aproximadamente 39,60 épocas) sobre 2.909 utterances de 119 hablantes de CN-Celeb2, alcanzando un EER final de 17,63 % con una utterance y 12,83 % con tres utterances en el conjunto CN-Celeb2. Es, por tanto, un checkpoint de benchmark para comparaciones relativas controladas, no un modelo de producción de vanguardia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante `small`), pooling temporal `asp`, cabecera ArcFace; implementación JAX/Flax |
| Parametros totales | 1.690.176 en metadatos del Hub; 1.684.416 parámetros de inferencia (encoder + cabecera de scoring, excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada por recortes de 90-180 frames en entrenamiento; ventana de análisis de audio) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos de precisión completa en Safetensors y Msgpack) |
| Idiomas soportados | no disponible (idioma del audio de entrenamiento: chino, CN-Celeb2) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

La red es una ECAPA-TDNN de tamaño small que procesa audio mediante un frontend propio de FlaxSpeaker: 80 dimensiones de Mel en escala logarítmica natural a 16.000 Hz, detección de actividad de voz (VAD) a nivel de frame y normalización CMVN. Sobre esa entrada, el encoder ECAPA-TDNN con pooling por atención estadística (ASP) produce un embedding de 192 dimensiones, que se compara con similitud coseno. La pérdida de entrenamiento es ArcFace, con un calentamiento lineal del margen angular durante los primeros 250 pasos (`margin_warmup_steps`). El modelo incluye cabeceras auxiliares de GE2E (`w,b`), Dr-Vector y PFAS.

El entrenamiento se realizó desde cero, sin datos ni código propietario, reimplementando los algoritmos de los papers GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642). Se usaron 1.800 pasos de gradiente con mini-batches de 64 utterances (8 hablantes x 4 utterances), aproximadamente 39,60 épocas sobre 2.909 utterances de CN-Celeb2 (119 hablantes), con semilla 42 y un margen de seguridad de 2 épocas. Los recortes de entrenamiento fueron de longitud variable U(90, 180) frames con máscara de validez exacta. No se menciona uso de RLHF ni DPO, que no aplican a una tarea de extracción de embeddings.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio de voz.
- Verificación de locutor mediante similitud coseno entre embeddings.
- Reconocimiento de locutor (identificación cerrada/abierta) con cabeceras GE2E, Dr-Vector y PFAS.
- Evaluación de métricas de speaker verification: EER, minDCF y ROC-AUC.
- Soporte de audio en escala Mel con VAD y CMVN mediante el frontend de FlaxSpeaker.
- Ejecución en JAX/Flax, con pesos exportados a Safetensors para interoperabilidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Verificación de identidad en aplicaciones de voz: dado un audio de referencia y un audio de consulta, se comparan embeddings con similitud coseno para aceptar o rechazar. Adecuado porque el modelo produce embeddings compactos de 192 dimensiones con scoring coseno documentado.
- Control de acceso en dispositivos domésticos: con las métricas reportadas (12,83 % de EER con 3 utterances en CN-Celeb2) el margen de error es aún alto, por lo que sería apropiado solo en entornos de baja criticidad o como filtro complementario.
- Investigación comparativa de sistemas de speaker recognition: el checkpoint permite reproducir una línea base ligera y reproducible (1.684.416 parámetros, semilla fijada, resultados archivados) frente a otros backbones de FlaxSpeaker.
- Prototipado académico en JAX/Flax: proporciona pesos listos para cargar en Safetensors o Msgpack y un frontend de audio completo, útil para docencia o experimentos de fine-tuning.
- Detección de homogeneidad de locutor en corpus de audio: asignar hablantes a grabaciones no etiquetadas mediante agrupamiento de embeddings, especialmente en audio en chino, dado que CN-Celeb2 es el único conjunto de entrenamiento.
- Monitorización de calidad de locutores en pipelines de datos: descartar utterances atípicas comparando embeddings contra el centroide del hablante.
- Benchmarking de infraestructura y cuantización: al ser un modelo inferior a 2 millones de parámetros, resulta útil para probar servidores de inferencia con carga mínima y medir overhead de frontend, VAD y CMVN.

## Benchmarks y rendimiento

Resultados in-domain en CN-Celeb2 recogidos en la model card (progresión del entrenamiento, semilla 42):

| Punto | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 20,60 % | 15,20 % |
| Paso 1600 | 17,87 % | 13,60 % |
| Paso 1800 (final) | 17,63 % | 13,00 % |
| Universal Pooled final | 17,32 % | 12,83 % |

Otros datos reportados:

- Desviación estándar entre semillas 0-2 del EER pooled 1-utt: 0,08-0,41 % absoluto.
- Ancho de media del intervalo de confianza bootstrap al 95 % con 8.000 ensayos: aproximadamente 0,8 %.
- Referencia de orientación citada en la model card: sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan aproximadamente 0,9 % de EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y sistemas por debajo de 1 millón de parámetros aproximadamente 2 % (Wang et al., EfficientTDNN, 2022). Dichos resultados no son comparables directamente por la diferencia de corpus de entrenamiento.
- El archivo `eval_results.json` incluye métricas multi-dominio con EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap al 95 % y un subconjunto de 10 hablantes de VoxCeleb1-O; los valores concretos no se detallan en la información disponible.

No se han publicado en la información disponible cifras de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB con pesos en precisión completa (1.690.176 parámetros); el consumo real vendrá dominado por el frontend de audio, el VAD y el propio runtime de JAX.
- GPU recomendadas: cualquier GPU con soporte JAX, incluidas consumer. El entrenamiento documentado se ejecutó en una estación de trabajo con CPU, lo que indica que la inferencia es viable sin GPU dedicada.
- Cabe en consumer GDP en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: JAX/Flax con la librería FlaxSpeaker (PyPI `flaxspeaker`), más carga de pesos desde Safetensors. vLLM, llama.cpp, Ollama y TGI no son aplicables a este tipo de modelo de audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/cn_ecapa_tdnn_small_arcface` | 1.690.176 (1.684.416 de inferencia) | Recortes de 90-180 frames en entrenamiento; frontend Mel 80-dim a 16 kHz, VAD y CMVN | EER CN-Celeb2 17,63 % (1-utt) / 12,83 % (3-utt), pooled final | Apache 2.0 | Hugging Face Hub, FlaxSpeaker en PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible (arquitectura de referencia, mayor que la variante small) | no disponible en la información proporcionada | ~0,9 % EER en VoxCeleb1-O completo | no disponible | Publicado como referencia académica |
| EfficientTDNN (Wang et al., 2022) | por debajo de 1 millón (según model card) | no disponible en la información proporcionada | ~2 % EER (referencia citada en la model card) | no disponible | Publicado como referencia académica |

La comparación directa con los sistemas de referencia no es homogénea: este checkpoint se entrena sobre 119 hablantes de CN-Celeb2, mientras que las referencias citadas usan VoxCeleb2-dev (5.994 hablantes, aproximadamente 1,1 millones de utterances).

## Limitaciones y advertencias

- Sesgos: el entrenamiento se limita a CN-Celeb2 (119 hablantes, audio en chino), por lo que su generalización a otros idiomas, acentos y dominios acústicos no está demostrada.
- Riesgo de alucinación: no aplica de forma directa, pero sí existe riesgo de falsos positivos y falsos negativos en verificación de locutor dado el EER elevado (17,63 % con 1-utt).
- Limitaciones de contexto e idioma: la model card no documenta idiomas soportados; el único corpus de entrenamiento es CN-Celeb2. No debe asumirse equidad en idiomas distintos del chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara explícitamente que no es un producto oficialmente soportado por Google; la librería es una reimplementación desde cero.
- El rendimiento absoluto está acotado por la diversidad de hablantes de entrenamiento; el checkpoint se presenta como referencia de benchmark de corpus pequeño, no como modelo de estado del arte.
- No es un `AutoFeatureExtractor` de Hugging Face: el frontend propio de FlaxSpeaker (Mel 80-dim, VAD, CMVN) debe reproducirse exactamente para obtener embeddings consistentes.
- El modelo no es un generador de texto ni un asistente multimodal; su uso fuera de tareas de audio de voz es inadecuado.
- La model card advierte de posibles usos sensibles de la biometría de voz; en producción conviene aplicar umbrales calibrados y consideraciones regulatorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/cn_ecapa_tdnn_small_arcface
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP: https://arxiv.org/abs/2202.12163
- PFAS: https://arxiv.org/abs/2203.05642
- Datasets referenciados: LibriSpeech ASR, CN-Celeb y VoxCeleb (referenciados por tags de la model card)
