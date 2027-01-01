# wq2012/ls_conformer_small_sphereface

## Resumen

`ls_conformer_small_sphereface` es un checkpoint de extracción de embeddings de hablante (speaker embeddings) implementado en JAX/Flax por el autor `wq2012` dentro del proyecto FlaxSpeaker. Combina un backbone Conformer de tamaño `small` con pooling temporal atento (ATP) y un objetivo de entrenamiento SphereFace, produciendo vectores de 192 dimensiones comparables mediante similitud coseno. El modelo resuelve tareas de verificación e identificación de hablante a partir de audio a 16 kHz.

El checkpoint no es un modelo de producción: forma parte del "FlaxSpeaker Ablation Zoo", un conjunto de 55 checkpoints entrenados sobre subconjuntos reducidos para tablas de ablación de un artículo. En concreto, este modelo se entrenó únicamente con LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos (~26,54 épocas) en una estación de trabajo con CPU, con semilla 42.

Es relevante ahora porque el autor publica la librería `flaxspeaker` como reimplementación desde cero en JAX/Flax de algoritmos publicados (GE2E, Dr-Vectors, ATP, PFAS), sin código ni datos propietarios. Su utilidad principal es la comparación controlada de arquitecturas y funciones de pérdida dentro del benchmark propio, no la sustitución de sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada variable por recortes de 90-180 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el idioma no es una dimensión del modelo; los datos de entrenamiento son LibriSpeech, en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

Datos adicionales relevantes: dimensión de salida del embedding 192; scorer de verificación por similitud coseno; frontend de audio de 80 dimensiones Mel en escala logarítmica natural a 16.000 Hz, con VAD a nivel de frame basado en energía y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face); pipeline declarado `feature-extraction`; librería `flaxspeaker`.

## Arquitectura y entrenamiento

El backbone es un Conformer de configuración `small` (bloques de atención y convolución), seguido de un pooling temporal atento (ATP, tomado del artículo de identificación de idioma arXiv:2202.12163) que agrega la secuencia temporal en un vector fijo. La cabeza de entrenamiento aplica el objetivo SphereFace y en inferencia la verificación se realiza por similitud coseno entre embeddings de 192 dimensiones, siguiendo el esquema de GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989) y PFAS (arXiv:2203.05642).

El entrenamiento se realizó sobre LibriSpeech exclusivamente: 232 hablantes y 5.788 enunciados, con lotes de 64 enunciados (8 hablantes x 4 enunciados), 2.400 pasos de gradiente (~26,54 épocas), calentamiento de 240 pasos y margen de seguridad de 2 épocas sobre el presupuesto calculado, semilla 42. Los recortes de audio durante el entrenamiento fueron de longitud variable `U(90, 180)` frames con máscara de validez exacta; el `config.json` publicado (`variable_length_training: true`) describe los pesos liberados. La trayectoria documentada muestra EER en LibriSpeech de 25,03 % (1 enunciado) / 19,80 % (3 enunciados) en el paso 400, 8,93 % / 4,30 % en el paso 2000 y 8,40 % / 4,10 % en el paso 2400; con pooling universal los valores finales son 16,60 % (1 enunciado) y 12,13 % (3 enunciados).

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (misma persona / distinta persona) mediante similitud coseno.
- Identificación de hablante por comparación contra un conjunto de embeddings de referencia.
- Agregación temporal variable (pooling atento) sobre recortes de 90-180 frames.
- Frontend integrado con VAD por energía y CMVN.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- Capacidad multilingüe: no disponible; los datos de entrenamiento son en inglés.
- Capacidades especiales: ninguna declarada aparte del esquema de scoring coseno.

## Casos de uso

- Evaluación comparativa de arquitecturas en investigación: el checkpoint sirve como punto de referencia controlado frente a otras variantes del Ablation Zoo (distintos backbones, pooling y funciones de pérdida) entrenadas con el mismo presupuesto y datos, permitiendo aislar el efecto de cada componente.
- Reproducción de tablas de ablación: el autor documenta huellas de pérdida en el paso 0 (9,0034 con recortes `U(90, 180)`) y resultados en `eval_results.json`, de modo que un investigador puede verificar la reproducibilidad de sus propias ejecuciones antes de escalar a corpus mayores.
- Prototipado de sistemas de verificación de locutor en JAX: al ser una implementación completa en JAX/Flax con pesos en SafeTensors y Msgpack, permite integrar la extracción de embeddings en pipelines que ya usen JAX y compilar con `jit` sobre CPU o aceleradores.
- Pruebas de pipeline de audio de extremo a extremo: el frontend incluido (80 Mel, VAD, CMVN) permite validar la cadena de preprocesado completa antes de sustituir el modelo por uno entrenado en miles de hablantes.
- Benchmark de métricas de verificación: el modelo está pensado para medir EER, minDCF y ROC-AUC con intervalos de confianza documentados (desviación típica entre semillas 0-2 de 0,08-0,41 % absoluto en EER agrupado de 1 enunciado; semiancho del IC bootstrap al 95 % de ~0,8 % con 8.000 ensayos), útil para diseñar protocolos de evaluación.
- Docencia y formación interna: un modelo de 2,03 M de parámetros que converge en 2.400 pasos sobre CPU permite demostrar de forma práctica el funcionamiento de pérdidas de tipo GE2E/SphereFace y del pooling atento sin requerir infraestructura de GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| EER (LibriSpeech, dominio de entrenamiento) | 8,40 % | 1 enunciado, paso 2400 |
| EER (LibriSpeech, dominio de entrenamiento) | 4,10 % | 3 enunciados, paso 2400 |
| EER con pooling universal | 16,60 % (1 enunciado) / 12,13 % (3 enunciados) | Paso 2400 |
| EER en paso 2000 ("knee") | 8,93 % (1 enunciado) / 4,30 % (3 enunciados) | Paso 2000 |
| EER en paso 400 | 25,03 % (1 enunciado) / 19,80 % (3 enunciados) | Paso 400 |
| EER EficienteTDNN sub-1M | ~2 % | VoxCeleb1-O, Wang et al. 2022 (referencia externa citada por el autor) |
| EER ECAPA-TDNN | ~0,9 % | VoxCeleb2-dev -> VoxCeleb1-O completo, Desplanques et al. 2020 (referencia externa) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de verificación sobre VoxCeleb1-O o CN-Celeb para este checkpoint en la información disponible. Las métricas declaradas en los metadatos de la model card son EER, minDCF y ROC-AUC, pero solo se proporcionan valores de EER en la información suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el informe del autor indica que el entrenamiento completo se ejecutó en una estación de trabajo con CPU, lo que da una cota superior conservadora de recursos para inferencia. Con 2.029.892 parámetros, en FP32 los pesos ocupan unos 8,1 MB; no se proporcionan cifras de VRAM medidas.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo cabe en cualquier GPU de consumo actual; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, dado el tamaño de los pesos (unos 8 MB en FP32) y la ausencia de requisitos de memoria elevados documentados.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax) en Python, instalable desde PyPI; pesos en `model.safetensors` y `flax_model.msgpack`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son aplicables a un modelo de extracción de features de audio. El frontend no es un `AutoFeatureExtractor` de Hugging Face, por lo que el pipeline de Hugging Face requiere la librería del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos de entrenamiento | EER (VoxCeleb1-O) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_conformer_small_sphereface` | 2.029.892 (encoder + scoring) | Recortes 90-180 frames; LibriSpeech, 232 hablantes, 5.788 enunciados | No evaluado en la información; 8,40 % / 4,10 % en LibriSpeech (1 / 3 enunciados) | Apache 2.0 | Hugging Face, 66 descargas |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la información | VoxCeleb2-dev, 5.994 hablantes, ~1,1 M enunciados | ~0,9 % | No disponible en la información | No disponible en la información |
| EfficientTDNN sub-1M (Wang et al., 2022) | Menos de 1 M | No disponible en la información | ~2 % | No disponible en la información | No disponible en la información |

La comparación directa de EER no es homogénea: los valores del modelo de `wq2012` proceden de LibriSpeech con 232 hablantes, mientras que las referencias externas proceden de VoxCeleb1-O y se citan en la propia model card solo como orientación.

## Limitaciones y advertencias

- Checkpoint de ablación, no de producción: el autor indica explícitamente que para uso en producción se consulten los 6 flagships de la colección principal de FlaxSpeaker.
- Diversidad de hablantes muy limitada: 232 hablantes y 5.788 enunciados con <= 25 enunciados por hablante; el EER absoluto está acotado por esta diversidad y no es comparable con sistemas entrenados sobre miles de hablantes.
- No es un producto oficial de Google: la librería y el checkpoint son una reimplementación desde cero basada únicamente en artículos publicados, sin código ni datos propietarios.
- Las métricas de los artículos de referencia no se reproducen: los experimentos originales se ejecutaron en infraestructura y datos internos de Google, no con esta librería.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar sesgo hacia las condiciones acústicas de LibriSpeech (lectura de libros en inglés).
- Riesgo de alucinación: no aplica en sentido generativo (es un modelo de extracción de features), pero sí existe riesgo de falsos aceptados y falsos rechazados en verificación, cuantificado por las tasas EER y minDCF.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial según los términos de la licencia; el autor no añade restricciones adicionales en la model card.
- El frontend de audio no es el estándar de Hugging Face: requiere `flaxspeaker.AudioFrontend` (80 Mel logarítmico natural, 16 kHz, VAD por energía, CMVN); usar otro extractor puede degradar las métricas.
- Detalles de inferencia no disponibles: no se documentan tipos de cuantización ni latencias medidas.
- Dependencia de variante de recorte: la huella de pérdida en el paso 0 solo coincide (9,0034) con recortes de longitud variable `U(90, 180)`; con recortes fijos de 180 frames el valor es 9,1025, por lo que es necesario respetar la configuración publicada para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_sphereface
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper del checkpoint (referenciado en tags): https://arxiv.org/abs/2612.45261
