# wq2012/vox_ecapa_tdnn_small_ext_softmax

## Resumen

`vox_ecapa_tdnn_small_ext_softmax` es un extractor de embeddings de locutor (speaker embeddings) implementado en JAX/Flax y publicado por el autor independiente wq2012 dentro del proyecto FlaxSpeaker. Resuelve la tarea de verificación e identificación de locutor: dado un fragmento de audio, produce un vector de 192 dimensiones que representa la identidad vocal, de forma que dos fragmentos del mismo hablante quedan próximos en el espacio de embeddings y dos de hablantes distintos quedan alejados. Es relevante como referencia reproducible y ligera (1,69 M de parámetros) para experimentar con reconocimiento de locutor en JAX sin depender de infraestructura propietaria.

La arquitectura es ECAPA-TDNN en variante `small`, con pooling temporal `asp` (attentive statistical pooling) y una función de pérdida Extended-Set Softmax en versión propia del autor. El modelo se entrenó únicamente sobre VoxCeleb1 (30 locutores, 750 utterances) durante 1.000 pasos, por lo que es un checkpoint de benchmark de corpus pequeño, no un sistema de producción a gran escala. La salida es un embedding de 192 dimensiones y la verificación se realiza por similitud coseno.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y msgpack nativo de Flax, y se integra con la librería `flaxspeaker` (disponible en PyPI). No es un producto oficial de Google; es una reimplementación desde cero basada solo en los papers publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`small`) con pooling temporal `asp` |
| Parametros totales | 1.690.176 (safetensors); 1.684.418 en encoder + cabeza de scoring (excluye clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa crops de audio de 90-180 frames; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma en principio, aunque no se documenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, msgpack (Flax nativo) |
| Dimension del embedding de salida | 192 |
| Funcion de perdida | Extended-Set Softmax (variante FlaxSpeaker: 0.50 row-softmax + 0.50 extended-set con desplazamiento -log N) |
| Scorer de verificacion | similitud coseno |
| Frontend de audio | Mel log-natural de 80 dims a 16 kHz + VAD por energia + CMVN (`flaxspeaker.AudioFrontend`) |
| Datos de entrenamiento | VoxCeleb1 (30 locutores, 750 utterances del split de test) |
| Pasos de entrenamiento | 1.000 pasos x 32 utterances (~42,67 epochs), semilla 42 |
| Libreria | flaxspeaker (JAX/Flax) |

## Arquitectura y entrenamiento

El backbone es ECAPA-TDNN en tamaño `small`, una red convolucional temporal con bloques SE-Res2Net y agregación estadística atenta (ASP). Sobre el embedding agregado se aplican cabezas de scoring: GE2E (`w,b`), Dr-Vector y PFAS, según la nomenclatura del autor. La pérdida es una variante propia de Extended-Set Softmax que combina 0,50 de row-softmax y 0,50 de extended-set con un desplazamiento de logits de -log N; el autor advierte explícitamente que no es la Eq. 2 del paper original. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino un componente propio de `flaxspeaker.AudioFrontend` que calcula Mel de 80 dimensiones a 16 kHz, aplica VAD por energía y normalización CMVN.

El entrenamiento se realizó en una estación de trabajo con CPU, con semilla 42, mini-batches de 32 utterances (8 locutores x 4 utterances) y crops de longitud variable U(90, 180) frames con máscara de validez exacta. El presupuesto es de 1.000 pasos (~42,67 epochs) con warmup de 100 pasos y margen de seguridad de 2 epochs. El autor documenta que la pérdida y el EER de validación alcanzan una meseta de convergencia en este corpus de 30 locutores, y que los EER absolutos están limitados por la diversidad de locutores del entrenamiento, no por el número de pasos. La desviación estándar entre semillas 0-2 del EER agrupado a 1 utterance es de 0,08-0,41 puntos absolutos, con un intervalo de confianza bootstrap del 95 % (8.000 ensayos) de aproximadamente ±0,8 puntos.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificación de locutor (1:1) mediante similitud coseno entre embeddings.
- Identificación de locutor (1:N) por comparación contra un conjunto de embeddings de referencia.
- Agregación multi-utterance: el autor reporta métricas para 1-utt y 3-utt, lo que permite promediar embeddings de varias grabaciones del mismo hablante.
- Scoring con múltiples cabezas: GE2E, Dr-Vector y PFAS, además de similitud coseno.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio generativo: es un modelo de representación, no generativo.
- Capacidades multilingües: no documentadas.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Verificación biométrica de locutor en aplicaciones de control de acceso: se extrae el embedding de una muestra de voz y se compara por similitud coseno con el embedding de referencia del usuario; el modelo es ligero (1,69 M de parámetros) y puede ejecutarse en CPU.
- Identificación de hablante en grabaciones de reuniones: se segmenta el audio por turnos de palabra y se compara cada embedding contra una galería de locutores conocidos para etiquetar quién habla.
- Deduplicación de audios por hablante: en un archivo de podcast o corpus de entrevistas, se agrupan fragmentos por similitud de embeddings para detectar al mismo locutor en distintas grabaciones.
- Preprocesado para pipelines de ASR personalizado: los embeddings de locutor pueden usarse como característica auxiliar para adaptar modelos de reconocimiento de voz a un hablante concreto.
- Investigación y docencia en reconocimiento de locutor: al ser una reimplementación JAX/Flax reproducible con semilla fija y fingerprint de paso 0, sirve para comparar variantes de pérdida (GE2E, Dr-Vector, PFAS, Extended-Set Softmax) en condiciones controladas.
- Benchmark interno de modelos de speaker verification: el autor lo plantea como checkpoint de referencia dentro de la suite FlaxSpeaker para comparaciones relativas controladas, no como modelo de producción.
- Prototipado de diarización de hablantes: combinado con un segmentador temporal, los embeddings permiten agrupar segmentos por locutor en una primera aproximación de bajo coste computacional.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card para el checkpoint final (paso 1000):

| Metrica | 1-utt | 3-utt |
|---|---|---|
| VoxCeleb1 EER (in-domain) | 22,40 % | 16,80 % |
| Universal Pooled EER | 25,10 % | 21,73 % |

Evolución del EER in-domain a lo largo del entrenamiento:

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 23,10 % | 18,80 % |
| 900 (knee) | 22,30 % | 17,20 % |
| 1000 (final) | 22,40 % | 16,80 % |

Referencias citadas por el autor (no resultados de este checkpoint): ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020), y sistemas de menos de 1 M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022). El autor advierte que este checkpoint se entrenó sobre un corpus de 381 locutores con ≤25 utterances por locutor, no sobre VoxCeleb2-dev (5.994 locutores, ~1,1 M utterances), por lo que los EER absolutos no son comparables con el estado del arte. No se han publicado resultados de minDCF ni ROC-AUC en la información disponible, aunque `eval_results.json` los incluye con intervalos bootstrap.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1,69 M de parámetros en fp32 el peso de los pesos es de aproximadamente 6,8 MB, más buffers de activaciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entrenó en CPU, lo que indica que la inferencia es viable sin GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: librería `flaxspeaker` (PyPI) sobre JAX/Flax; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vox_ecapa_tdnn_small_ext_softmax` (este) | 1,69 M | crops de audio 90-180 frames | 22,40 % (1-utt) / 16,80 % (3-utt) en VoxCeleb1 in-domain | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (referencia del paper) | audio de entrada completa | ~0,9 % en VoxCeleb1-O (VoxCeleb2-dev) | no disponible | pesos no publicados en la información |
| EfficientTDNN (Wang et al., 2022) | <1 M | audio | ~2 % (VoxCeleb1-O) | no disponible | no disponible |

La comparación no es directa: los dos modelos de referencia se entrenaron sobre VoxCeleb2-dev con miles de locutores, mientras que este checkpoint usa 30 locutores. El propio autor desaconseja la comparación absoluta y propone el uso dentro de la suite FlaxSpeaker para comparaciones relativas controladas.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementación independiente basada solo en papers publicados.
- Entrenado únicamente con 30 locutores y 750 utterances de VoxCeleb1; la diversidad de locutores es muy limitada y los EER absolutos (22-25 %) están lejos de sistemas de producción (~1-2 %).
- Es un checkpoint de benchmark de corpus pequeño, no un modelo listo para producción ni para despliegues biométricos reales.
- La pérdida Extended-Set Softmax es una variante propia del autor, no la del paper original, lo que limita la comparabilidad directa con resultados publicados.
- El frontend de audio es propio de `flaxspeaker` y no es compatible con `AutoFeatureExtractor` de Hugging Face; requiere usar la librería del autor.
- Riesgo de sesgo por la composición del corpus (VoxCeleb1 tiene una distribución demográfica concreta); no se documentan análisis de sesgo por género, edad o acento.
- No se documentan los idiomas soportados; el modelo es de representación de locutor, no de contenido lingüístico.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de rendimiento ni de robustez en dominios distintos del corpus de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos/negativos en la verificación de locutor, especialmente con audio ruidoso o de corta duración.
- Los intervalos de confianza bootstrap (±0,8 puntos) y la variabilidad entre semillas (0,08-0,41 puntos) deben tenerse en cuenta al interpretar diferencias pequeñas entre variantes.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/vox_ecapa_tdnn_small_ext_softmax
- Colección FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
