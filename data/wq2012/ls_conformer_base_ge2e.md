# wq2012/ls_conformer_base_ge2e

## Resumen

`ls_conformer_base_ge2e` es un modelo de extraccion de embeddings de hablante (speaker verification/recognition) implementado en JAX/Flax por el autor `wq2012` dentro del proyecto FlaxSpeaker. Produce representaciones de 256 dimensiones a partir de audio de 16 kHz, entrenado con la funcion de perdida GE2E softmax sobre un subconjunto controlado de LibriSpeech (232 hablantes, 5.788 enunciados). La extraccion usa una backbone Conformer de tamano `base` con pooling temporal ATP.

Su relevancia es de caracter metodologico: forma parte del "FlaxSpeaker Ablation Zoo", un conjunto de checkpoints disenado para tablas de ablacion comparadas dentro de un marco reproducible en JAX, con 4.551.558 parametros de inferencia y licencia Apache 2.0. No es un modelo de produccion ni reproduce a escala los resultados de los papers originales (GE2E, Dr-Vectors, ATP, PFAS), ya que su EER en dominio ronda el 12 % en condiciones de un solo enunciado, muy lejos de los sistemas industriales entrenados con VoxCeleb2-dev.

Es adecuado para desarrolladores e investigadores que necesiten evaluar rapidamente una implementacion limpia de speaker embeddings en el ecosistema JAX/Flax o realizar comparaciones controladas de arquitectura y pooling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`base`) + pooling temporal ATP |
| Parametros totales | 4.551.558 (encoder + cabeza de scoring; excluye clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio variable; entrenamiento con recortes U(90, 180) frames) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (independiente del idioma, embeddings de hablante) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), Flax msgpack (`flax_model.msgpack`) |
| Dimension del embedding | 256 |
| Frontend de audio | Mel log natural de 80 dimensiones @ 16 kHz + VAD por energia + CMVN |
| Funcion de perdida | GE2E softmax (Wan et al. 2018, Eq. 6) con centroides leave-one-out |
| Scorer de verificacion | Similitud coseno |
| Libreria | flaxspeaker |
| Pipeline HF | feature-extraction |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La backbone es un Conformer (bloques de atencion + convolucion) de configuracion `base` implementada en JAX/Flax, con pooling temporal atentivo ATP (repurposing del paper de language identification de Conformer streaming, arXiv:2202.12163) que produce un vector de 256 dimensiones por audio. El objetivo de entrenamiento es GE2E softmax, segun la formulacion de Wan et al. (2018), con centroides exactos leave-one-out, y la verificacion se resuelve por similitud coseno. El frontend de audio calcula 80 coeficientes Mel log-natural a 16 kHz, aplica VAD por energia a nivel de frame y normalizacion CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo sobre LibriSpeech unicamente (232 hablantes, 5.788 enunciados), durante 2.600 pasos con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), aproximadamente 14,37 epocas, con semilla 42 y warmup de 260 pasos. Se usaron recortes de longitud variable U(90, 180) frames con mascara exacta de validez (`variable_length_training: true`). El entrenamiento se ejecuto en una estacion de trabajo CPU. El autor advierte explicitamente que las cifras absolutas estan acotadas por la diversidad de hablantes en la particion de entrenamiento y que no son comparables con sistemas entrenados sobre corpus de miles de hablantes.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio de 16 kHz.
- Verificacion de hablante (1:1) mediante similitud coseno.
- Reconocimiento/identificacion de hablante (1:N) mediante busqueda en un indice de embeddings.
- Pooling temporal atentivo (ATP) para agregar frames variable-length en un vector unico.
- VAD integrado por energia a nivel de frame y normalizacion CMVN como parte del frontend.
- Sin capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: no es un modelo de lenguaje.
- Sin soporte demostrado de etiquetas think, agentes ni multilingue explicitamente.

## Casos de uso

- Investigacion en speaker verification en JAX/Flax: permite reproducir y comparar ablaciones de backbone (Conformer vs otras variantes) y pooling (ATP vs pooling estadistico) bajo un mismo pipeline, gracias al zoo de 55 checkpoints.
- Benchmark controlado de nuevos modelos: sirve de linea base pequena y reproducible (semilla 42, fingerprint verificado de paso 0) para validar los cambios del pipeline antes de entrenar a escala mayor.
- Prototipado de diarizacion y clustering de hablante: los embeddings de 256 dimensiones se indexan y agrupan con coseno para segmentar conversaciones pequenas en entornos offline.
- Estudio de la relacion entre diversidad de hablantes y EER: el checkpoint esta entrenado sobre una particion de 232 hablantes y permite reproducir curvas de convergencia del autor (pasos 400, 2200, 2600) como referencia.
- Formacion e investigacion academica: una implementacion desde cero de GE2E y Conformer en JAX que puede usarse como material didactico o para estudiar los detalles de las funciones de perdida en un codigo abierto y auditable.
- Validacion de pipeline en CPU: dado que el modelo se entreno en CPU y pesa unos 100 MB, se puede integrar en pruebas unitarias y pipelines de CI para verificar extraccion de embeddings sin dependencias GPU.
- Extraccion de embeddings offline para catalogos pequenos: util en casos donde la precision exigida es baja y el coste de ejecutar un modelo de 4,5 millones de parametros es minimo.

## Benchmarks y rendimiento

Resultados reportados por el autor en LibriSpeech en dominio durante la trayectoria de entrenamiento:

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 19,77 % | 16,60 % |
| Paso 2200 (knee) | 12,60 % | 8,80 % |
| Paso 2600 (final) | 12,13 % | 8,90 % |
| Universal Pooled final | 20,32 % | 16,73 % |

Metricas adicionales referenciadas en los metadatos: EER, min-DCF y ROC-AUC. El autor indica que la desviacion estandar entre semillas 0-2 es de 0,08-0,41 puntos absolutos en EER pooled 1-utt, y que el intervalo bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 puntos. Como referencia orientativa menciona ECAPA-TDNN con ~0,9 % EER en VoxCeleb1-O y sistemas sub-1M con ~2 %, subrayando que estos resultados no son comparables al estar entrenados sobre corpus muy distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en fp32 por el tamano del modelo (~4,55M parametros, repo de 0,1 GB); no se han publicado cifras oficiales.
- GPU recomendadas: ninguna especifica; el checkpoint se entreno en CPU. Cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Compatibilidad con GPU consumer: si, cabe en practicamente cualquier GPU consumer (RTX 3050 o superior, tambien integradas con soporte adecuado).
- Opciones de despliegue: biblioteca `flaxspeaker` (JAX/Flax). No se documentan exportaciones GGUF, ONNX ni integracion con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Corpus de entrenamiento | EER de referencia | Licencia | Formato |
|---|---|---|---|---|---|
| `wq2012/ls_conformer_base_ge2e` | 4,55M | LibriSpeech, 232 hablantes | 12,13 % 1-utt / 8,90 % 3-utt (in-domain) | Apache 2.0 | safetensors, Flax msgpack |
| ECAPA-TDNN (Desplanques et al., 2020) | ~14-20M | VoxCeleb2-dev (5.994 hablantes) | ~0,9 % (VoxCeleb1-O) | variable segun implementacion | no disponible |
| EfficientTDNN (Wang et al., 2022) | <1M | VoxCeleb2-dev | ~2 % | no disponible | no disponible |
| Otros checkpoints FlaxSpeaker Ablation Zoo | variable, ~4,5M | particiones controladas (<=381 hablantes) | variables segun ablacion | Apache 2.0 | safetensors, Flax msgpack |

La comparativa no es equitativa en condiciones de entrenamiento: los modelos industriales se entrenan con corpus cientos de veces mayores. Los demas checkpoints del zoo FlaxSpeaker son la referencia natural para evaluaciones relativas.

## Limitaciones y advertencias

- Es un checkpoint de ablacion por diseno: el autor lo clasifica como "Tier 1 Controlled Zoo" y recomienda usar los flagships de datos completos de la coleccion principal para produccion.
- EER absoluto muy alto en terminos de speech verification real: ~12 % 1-utt y ~20 % pooled en dominio, derivado de la baja diversidad de hablantes (232).
- Riesgo de sobreajuste a la particion de LibriSpeech: el rendimiento en dominios con ruido, canales distintos o hablantes demograficamente distintos puede degradarse de manera no evaluada.
- Sin benchmarks publicados fuera de dominio ni con conjuntos estandar como VoxCeleb1-O.
- Sesgos conocidos: no se han documentado sesgos por genero, edad o acento; la particion LibriSpeech esta sesgada hacia locutores de lectura en ingles, por lo que su generalizacion linguistica es reducida.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face, por lo que integrarlo en flujos HF estandar requiere adaptar el preprocesado con `flaxspeaker.AudioFrontend`.
- Licencia Apache 2.0: uso comercial permitido sin restricciones, pero el autor recuerda que "no es un producto oficialmente soportado de Google".
- El propio autor se desentiende de la reproducibilidad a escala de los papers originales; los experimentos de esos papers usaron datos e infraestructura internos de Google.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_base_ge2e
- Coleccion FlaxSpeaker (flagships): https://huggingface.co/collections/wq2012/flaxspeaker
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
