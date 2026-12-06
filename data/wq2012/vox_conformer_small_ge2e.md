# wq2012/vox_conformer_small_ge2e

## Resumen

`vox_conformer_small_ge2e` es un modelo de verificación e identificación de hablante (speaker verification/recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante. El modelo no es un modelo de lenguaje: es un extractor de embeddings de hablante que convierte una señal de audio en un vector de 192 dimensiones que representa la identidad vocal, de modo que dos fragmentos del mismo hablante quedan próximos en ese espacio y dos de hablantes distintos quedan alejados.

La arquitectura combina un backbone Conformer de tamano "small" con pooling temporal atento (ATP), entrenado con la función de pérdida GE2E softmax y evaluado mediante similitud coseno. Con 2.029.894 parámetros de inferencia (encoder más cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento), es un modelo deliberadamente compacto, pensado como checkpoint de referencia dentro de un benchmark controlado y no como sistema de producción a gran escala.

Es relevante ahora porque ofrece una implementación limpia y reproducible en el ecosistema JAX/Flax de técnicas clásicas de speaker recognition (GE2E, Dr-Vectors, ATP, PFAS), con pesos en safetensors y msgpack, licencia Apache 2.0 y métricas de evaluación publicadas con intervalos de confianza bootstrap. Su utilidad principal es la comparación relativa controlada, la docencia y la experimentación, no el estado del arte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parámetros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa recortes de audio de 90 a 180 frames en entrenamiento; ventana de inferencia no especificada) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors y msgpack en precisión nativa) |
| Idiomas soportados | no disponible (el modelo es agnóstico al idioma en la medida en que modela identidad vocal, pero no se documenta cobertura) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |
| Dimensión del embedding de salida | 192 |
| Función de pérdida | GE2E softmax (centroides leave-one-out exactos) |
| Scorer de verificación | Similitud coseno |
| Frontend de audio | Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD por energía a nivel de frame y CMVN (no es un `AutoFeatureExtractor` de Hugging Face) |
| Biblioteca | flaxspeaker >= 0.8 (JAX/Flax) |
| Pipeline | feature-extraction |
| Tarea | speaker-verification, speaker-recognition, speaker-embeddings |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuación "small" que procesa características Mel de 80 dimensiones extraídas a 16 kHz, con VAD por energía a nivel de frame y normalización CMVN. Sobre las representaciones del encoder se aplica un pooling temporal atento (ATP), una cabeza de agregación tomada de un trabajo de identificación de idioma y reutilizada aquí para colapsar la secuencia temporal en un único vector de 192 dimensiones. La verificación se realiza por similitud coseno entre embeddings.

El entrenamiento emplea la pérdida GE2E softmax con centroides leave-one-out exactos, junto con las cabezas Dr-Vector y PFAS mencionadas en la model card. Se entrenó durante 1.000 pasos de gradiente (con warmup de 100 pasos y un margen de seguridad de dos épocas), con minibatches de 32 utterances (8 hablantes x 4 utterances), lo que equivale a unas 42,67 épocas sobre un conjunto de 750 utterances de 30 hablantes extraídos de la partición de test de VoxCeleb1. El entrenamiento se ejecutó en una estación de trabajo con CPU y semilla 42. Los recortes de audio fueron de longitud variable U(90, 180) frames con máscara de validez exacta. Es importante subrayar que se trata de un checkpoint de convergencia sobre un corpus pequeno, no de una reproducción a gran escala de los resultados de los papers originales.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) por comparación contra un conjunto de embeddings de referencia.
- Agrupación y diarización básica de segmentos de audio por similitud de embedding.
- Funcionamiento independiente del idioma en tanto que modela características vocales, aunque no se documenta cobertura lingüística.
- Soporte de audio a 16 kHz con frontend Mel propio integrado en la librería flaxspeaker.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- No dispone de modo thinking, visión ni audio más allá del frontend de características.

## Casos de uso

- Verificación biométrica de voz en aplicaciones de control de acceso: se compara el embedding de una locución entrante con el embedding de referencia del usuario mediante similitud coseno, con un umbral calibrado sobre el conjunto de validación.
- Detección de suplantación en call centers: se verifica que la voz del interlocutor coincide con la del titular registrado antes de autorizar operaciones sensibles.
- Etiquetado de hablantes en archivos de audio: se extraen embeddings por segmento y se agrupan por similitud para separar intervenciones en grabaciones de reuniones o entrevistas.
- Investigación y docencia en reconocimiento de hablante: el modelo sirve como referencia reproducible en JAX/Flax para comparar pérdidas, cabezas de pooling y arquitecturas dentro del benchmark FlaxSpeaker.
- Pruebas de regresión de pipelines de audio: al ser un modelo pequeno y determinista, se puede usar para validar que cambios en el frontend o en el preprocesado no degradan los embeddings.
- Prototipado de sistemas de autenticación en dispositivos con recursos limitados: sus 2 millones de parámetros permiten ejecución en CPU, lo que facilita pruebas de concepto sin infraestructura GPU.
- Comparación controlada de técnicas de scoring: permite evaluar variantes de scoring (coseno, PFAS, Dr-Vector) sobre un mismo backbone en condiciones reproducibles.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a EER sobre VoxCeleb1 en el propio conjunto de evaluación del benchmark, no a la lista completa VoxCeleb1-O.

| Métrica | Paso 400 | Paso 900 | Paso 1000 (final) |
|---|---|---|---|
| EER VoxCeleb1, 1 utterance | 22,50 % | 20,25 % | 20,50 % |
| EER VoxCeleb1, 3 utterances | 20,20 % | 16,60 % | 16,00 % |
| EER Universal Pooled, 1 utterance | no disponible | no disponible | 23,64 % |
| EER Universal Pooled, 3 utterances | no disponible | no disponible | 20,70 % |

La model card indica además que la desviación estándar entre semillas 0-2 del EER pooled con 1 utterance es de 0,08-0,41 % absoluto, y que el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %. Como referencia externa, los sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev alcanzan alrededor del 0,9 % de EER en VoxCeleb1-O completo (Desplanques et al., 2020), y los sistemas de menos de un millón de parámetros alrededor del 2 % (Wang et al., EfficientTDNN, 2022). Estas cifras no son comparables directamente con las de este checkpoint, que se entrena sobre 30 hablantes y evalúa sobre un subconjunto de 10 hablantes de VoxCeleb1-O.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2 millones de parámetros, los pesos ocupan unos pocos megabytes en precisión nativa.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1-2 GB de memoria es suficiente. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares, así como en Raspberry Pi y dispositivos embebidos para inferencia por lotes pequenos.
- Opciones de despliegue: la vía nativa es la librería `flaxspeaker` (JAX/Flax) sobre los pesos safetensors o msgpack. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Al ejecutarse en CPU y con un encoder de 2 millones de parámetros, se espera que el cuello de botella sea la extracción del frontend Mel y el VAD más que el propio encoder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vox_conformer_small_ge2e (este) | 2.029.894 | recortes de 90-180 frames, 16 kHz | 20,50 % (1-utt) / 16,00 % (3-utt) en benchmark propio de 30 hablantes | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (típico) | utterance completa, 16 kHz | ~0,9 % en VoxCeleb1-O completo | implementaciones varias | repositorios de investigación |
| EfficientTDNN (Wang et al., 2022) | < 1 M | utterance completa, 16 kHz | ~2 % en VoxCeleb1-O completo | según implementación | repositorios de investigación |

La comparación no es directa: los sistemas ECAPA-TDNN y EfficientTDNN se entrenan sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances) y se evalúan sobre la lista completa VoxCeleb1-O, mientras que este checkpoint se entrena sobre 30 hablantes y se evalúa sobre un subconjunto reducido. Las cifras de EER no son, por tanto, intercambiables.

## Limitaciones y advertencias

- El modelo se entrenó sobre solo 30 hablantes y 750 utterances, por lo que su diversidad de hablantes es muy limitada y su generalización a voces no vistas está acotada por ese corpus.
- Los EER absolutos (20,50 % con 1 utterance) están muy lejos de los sistemas de producción; la model card lo describe explícitamente como un checkpoint de benchmark, no como un modelo de estado del arte.
- No es un producto oficialmente soportado por Google; es una reimplementación independiente basada solo en papers publicados.
- El frontend de audio es propio de `flaxspeaker` y no es un `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar de Transformers.
- No se documentan sesgos específicos por género, edad o acento, pero la composición del corpus de entrenamiento (VoxCeleb1, celebridades) implica un sesgo hacia ese dominio y hacia condiciones de grabación de entrevistas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la verificación, especialmente con audio ruidoso, canales distintos o locuciones cortas.
- No se documenta cobertura lingüística; el rendimiento puede degradarse en idiomas poco representados en VoxCeleb1.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte que el modelo no está pensado para producción y que las métricas publicadas son de un benchmark controlado.
- Requiere `flaxspeaker >= 0.8` y JAX/Flax, lo que limita su uso a entornos Python con ese stack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/vox_conformer_small_ge2e
- Colección FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
