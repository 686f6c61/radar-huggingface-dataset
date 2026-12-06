# wq2012/univ_conformer_small_cosface

## Resumen

`univ_conformer_small_cosface` es un modelo de extracción de embeddings de hablante (speaker verification) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Se trata de una reimplementación desde cero en JAX/Flax de algoritmos clásicos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS), escrita exclusivamente a partir de los papers publicados y sin acceso a código ni datos propietarios de Google. El checkpoint se distribuye con licencia Apache 2.0 y está pensado como referencia de benchmark controlado, no como sistema de producción a gran escala.

El modelo combina un backbone Conformer de tamaño "small" con pooling temporal atento (ATP) y una cabeza de clasificación CosFace, produciendo embeddings de 192 dimensiones que se comparan mediante similitud coseno. Con 2.029.892 parámetros de inferencia (encoder más cabeza de scoring), es un modelo muy compacto, adecuado para experimentación reproducible y para escenarios con recursos limitados. El frontend de audio es un Mel logarítmico de 80 dimensiones a 16 kHz con VAD por energía y CMVN, implementado en la propia librería `flaxspeaker` y no como `AutoFeatureExtractor` de Hugging Face.

Su relevancia actual es doble: por un lado, ofrece una implementación abierta y verificable de técnicas de speaker recognition en el ecosistema JAX/Flax, poco poblado en comparación con PyTorch; por otro, documenta con transparencia sus límites (entrenamiento sobre solo 381 hablantes y 9.447 utterances) y sus métricas con intervalos de confianza bootstrap, algo poco habitual en checkpoints de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (small) con pooling temporal ATP y cabeza CosFace |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa crops de 90 a 180 frames de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo agnóstico al idioma; entrenado con LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension del embedding | 192 |
| Frontend de audio | Mel logarítmico de 80 dimensiones a 16 kHz, VAD por energía y CMVN |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuración "small", una arquitectura híbrida que combina bloques de auto-atención con convoluciones, adecuada para modelar secuencias de audio. Sobre la salida del encoder se aplica un pooling temporal atento (ATP, tomado de un paper de identificación de idioma) que agrega la información temporal en un único vector de 192 dimensiones. La función de pérdida es CosFace, una variante de margen angular sobre la pérdida softmax, y la verificación en inferencia se realiza por similitud coseno entre embeddings. La cabeza de scoring incluye los mecanismos GE2E `w,b`, Dr-Vector y PFAS descritos en los papers de referencia.

El entrenamiento se realizó sobre un pool controlado de tres dominios (LibriSpeech, CN-Celeb2 y VoxCeleb1) con 381 hablantes y 9.447 utterances, durante 4.600 pasos de gradiente con batches de 64 utterances (8 hablantes x 4 utterances), lo que equivale a unas 31,16 épocas, con semilla 42 y sobre una estación de trabajo con CPU. Se usaron crops de longitud variable `U(90, 180)` frames con máscara de validez exacta, y un calentamiento lineal del margen angular durante los primeros 500 pasos. El EER agrupado de validación evolucionó del 27,32 % (1 utterance) y 24,77 % (3 utterances) en el paso 400 al 13,94 % y 9,67 % respectivamente en el paso final. La desviación estándar entre semillas del EER agrupado a 1 utterance es de 0,08 a 0,41 puntos absolutos, con un intervalo de confianza bootstrap del 95 % de aproximadamente 0,8 puntos a 8.000 ensayos.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (speaker verification) mediante similitud coseno entre embeddings.
- Reconocimiento de hablante (speaker recognition) en escenarios controlados de pocos hablantes.
- Agregación temporal atenta mediante pooling ATP, que pondera las regiones informativas de la señal.
- Funcionamiento multilingüe por naturaleza (el embedding representa características de voz, no contenido lingüístico), aunque no se han publicado evaluaciones por idioma.
- Inferencia en JAX/Flax con pesos en safetensors y Msgpack.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Verificación biométrica de locutor en aplicaciones de acceso controlado: el modelo genera un embedding de 192 dimensiones a partir del audio de entrada y se compara por similitud coseno con el embedding de referencia del usuario, con un umbral calibrado sobre el conjunto de validación.
- Benchmark reproducible de técnicas de speaker recognition: sirve como punto de partida controlado para comparar variantes de pooling, pérdidas angulares o arquitecturas dentro del ecosistema FlaxSpeaker, gracias a su presupuesto de entrenamiento documentado y a sus métricas con intervalos de confianza.
- Detección de cambios de hablante en transcripciones: al extraer embeddings por segmentos y medir la distancia coseno entre segmentos consecutivos, puede señalizar posibles cambios de locutor en un pipeline de diarización ligera.
- Filtrado de audio por locutor en conjuntos de datos: permite agrupar o descartar utterances según la similitud con un embedding de referencia, útil para limpieza de corpus pequeños.
- Prototipado en entornos sin GPU: con 2 millones de parámetros y ejecución en CPU, es viable para pruebas de concepto, docencia y experimentos en portátiles o servidores modestos.
- Investigación en representaciones de voz: al ser una reimplementación abierta de GE2E, Dr-Vectors, ATP y PFAS, facilita estudiar el efecto de cada componente sobre el EER en un entorno JAX/Flax reproducible.
- Autenticación de voz en dispositivos embebidos: su tamaño reducido permite integrarlo en flujos donde el cómputo es limitado, siempre que se acepte su menor precisión frente a sistemas entrenados con miles de hablantes.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a la progresión del entrenamiento sobre el pool de validación de 381 hablantes, no a benchmarks estándar de la literatura.

| Metrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER agrupado 1 utterance | 27,32 % | 13,95 % | 13,94 % |
| EER agrupado 3 utterances | 24,77 % | 9,57 % | 9,67 % |

No se han publicado resultados de benchmarks estándar (VoxCeleb1-O completo, CN-Celeb EER, etc.) en la información disponible. La model card menciona únicamente una evaluación sobre un subconjunto de 10 hablantes de VoxCeleb1-O en `eval_results.json`, sin cifras concretas en el texto proporcionado. Como referencia externa citada por el autor, sistemas ECAPA-TDNN entrenados con VoxCeleb2-dev alcanzan en torno al 0,9 % de EER en VoxCeleb1-O completo, y sistemas de menos de un millón de parámetros alrededor del 2 %, pero esas cifras no son comparables directamente con este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo tiene 2,03 millones de parámetros, por lo que los pesos ocupan unos 8 MB en fp32 y unos 4 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente; no requiere A100 ni H100. Una RTX 4090 o una T4 están sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo e incluso en CPU: el entrenamiento del checkpoint se realizó en una estación de trabajo con CPU.
- Opciones de despliegue: la librería `flaxspeaker` (JAX/Flax) es la vía oficial; los pesos en safetensors pueden cargarse con herramientas compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño, se espera latencia muy baja por utterance, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_cosface` | 2,03 M | crops de 90-180 frames, 16 kHz | 13,94 % (1 utt) en pool propio de 381 hablantes | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (tipico) | audio variable, 16 kHz | ~0,9 % en VoxCeleb1-O completo | varía según implementación | implementaciones multiples |
| EfficientTDNN (Wang et al., 2022) | < 1 M | audio variable, 16 kHz | ~2 % en VoxCeleb1-O completo | varía según implementación | implementaciones multiples |

La comparación no es directa: los EER de ECAPA-TDNN y EfficientTDNN corresponden a VoxCeleb1-O completo con entrenamiento sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances), mientras que este checkpoint se entrena con 381 hablantes y se evalúa en su propio pool. El autor advierte explícitamente que no debe interpretarse como state-of-the-art.

## Limitaciones y advertencias

- El entrenamiento usa solo 381 hablantes y 9.447 utterances, muy por debajo de los corpus industriales; el EER absoluto está acotado por la diversidad de hablantes del conjunto de entrenamiento.
- No es una reproducción a gran escala de los papers: es un checkpoint de benchmark de corpus pequeño, convergido en 4.600 pasos.
- Riesgo de sesgo demográfico y de dominio: al provenir de LibriSpeech, CN-Celeb2 y VoxCeleb1, la distribución de acentos, edades, géneros y condiciones de grabación es limitada.
- El EER de validación (13,94 % a 1 utterance) es alto para aplicaciones biométricas reales; no se recomienda su uso en producción sin un ajuste fino sobre datos propios.
- No hay evaluación publicada por idioma ni sobre VoxCeleb1-O completo, por lo que el rendimiento multilingüe y en dominios no vistos es incierto.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; requiere usar `flaxspeaker.AudioFrontend`, lo que complica la integración con pipelines estándar.
- No es un producto oficialmente soportado por Google, pese a reimplementar papers de esa casa.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No dispone de cuantizaciones publicadas ni de soporte documentado en runtimes de inferencia habituales fuera de JAX/Flax.

## Enlaces

- [Hugging Face: wq2012/univ_conformer_small_cosface](https://huggingface.co/wq2012/univ_conformer_small_cosface)
- [Colección FlaxSpeaker en Hugging Face](https://huggingface.co/collections/wq2012/flaxspeaker)
- [Repositorio GitHub: wq2012/FlaxSpeaker](https://github.com/wq2012/FlaxSpeaker)
- [Paquete PyPI: flaxspeaker](https://pypi.org/project/flaxspeaker/)
- [GE2E: Generalized End-to-End Loss for Speaker Verification (arXiv:1710.10467)](https://arxiv.org/abs/1710.10467)
- [Dr-Vectors: Decision Residual Networks and an Improved Loss for Speaker Recognition (arXiv:2104.01989)](https://arxiv.org/abs/2104.01989)
- [ATP: Attentive Temporal Pooling for Conformer-based Streaming Language Identification (arXiv:2202.12163)](https://arxiv.org/abs/2202.12163)
- [PFAS: Parameter-Free Attentive Scoring for Speaker Verification (arXiv:2203.05642)](https://arxiv.org/abs/2203.05642)
