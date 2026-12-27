# wq2012/univ_conformer_small_cosface

## Resumen

`univ_conformer_small_cosface` es un modelo de extracción de embeddings de hablante (speaker verification y speaker recognition) desarrollado por wq2012 dentro de la librería FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos clásicos de verificación de locutor publicados en papers (GE2E, Dr-Vectors, ATP y PFAS). El checkpoint combina un backbone Conformer de tamaño "small", pooling temporal atentivo (ATP) y un objetivo de entrenamiento CosFace, y produce vectores de 192 dimensiones comparables mediante similitud coseno.

El modelo cuenta con 2.029.892 parámetros de inferencia (encoder más cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y se entrenó durante 4.600 pasos (unas 31,16 épocas) sobre 9.447 enunciados de 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, en una estación de trabajo con CPU. No es un producto oficial de Google ni una reproducción a gran escala de los resultados de los papers citados: es un checkpoint de referencia convergido sobre un corpus pequeño y controlado.

Su relevancia actual es doble: por un lado, ofrece una implementación abierta y verificable en JAX/Flax (pesos en SafeTensors y Msgpack, configuración completa y resultados de evaluación incluidos); por otro, sirve como línea base reproducible para comparaciones relativas dentro del benchmark de FlaxSpeaker, con métricas publicadas (EER 1-utt y 3-utt, minDCF, ROC-AUC e intervalos de confianza bootstrap) que permiten medir el impacto de cambios de arquitectura o de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atentivo ATP y cabeza de scoring coseno |
| Parametros totales | 2.029.892 (encoder más cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrenado con recortes variables de 90 a 180 frames |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de hablante, no de lenguaje; datos en inglés, chino y multilingüe de VoxCeleb) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

Datos adicionales de la ficha del modelo: dimensión de salida 192; objetivo de entrenamiento CosFace; scorer de verificación por similitud coseno; frontend de audio de 80 dimensiones Mel en escala logarítmica natural a 16.000 Hz, con VAD por energía a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face); librería `flaxspeaker`; pipeline `feature-extraction`.

## Arquitectura y entrenamiento

El encoder es un Conformer de tamaño small, una arquitectura híbrida que combina bloques de atención multi-cabeza con convoluciones (el paper de referencia es el de Conformer, arXiv:2005.08100, citado indirectamente a través de los papers de ATP y PFAS listados en la model card). Sobre la salida del encoder se aplica un pooling temporal atentivo (ATP, tomado del paper de identificación de idioma arXiv:2202.12163) que agrega la secuencia temporal en un único vector de 192 dimensiones. El entrenamiento usa el objetivo CosFace, una variante de pérdida angular con margen, y la verificación en inferencia se realiza por similitud coseno, con cabezas GE2E `w,b`, Dr-Vector o PFAS según la configuración.

El entrenamiento se realizó en JAX/Flax con semilla 42, 4.600 pasos de gradiente y batches de 64 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 31,16 épocas sobre 9.447 enunciados de 381 hablantes (LibriSpeech, CN-Celeb2 y VoxCeleb1). Hubo warmup de 460 pasos y un warmup lineal del margen angular durante los primeros 500 pasos. Se usaron recortes de longitud variable `U(90, 180)` frames con máscara de validez exacta (`variable_length_training: true`). La EER universal agrupada evolucionó de 27,32 % (1-utt) / 24,77 % (3-utt) en el paso 400 a 13,94 % (1-utt) / 9,67 % (3-utt) en el paso 4600, con la rodilla de convergencia en el paso 4000 (13,95 % / 9,57 %). La desviación estándar entre semillas 0-2 de la EER agrupada 1-utt es de 0,08 a 0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de locutor (misma persona / distinta persona) mediante similitud coseno.
- Identificación de locutor en modo cerrado comparando el embedding contra una galería de referencia.
- Scoring con múltiples variantes de cabeza: GE2E (`w,b`), Dr-Vector y PFAS.
- Pooling temporal atentivo ATP para utterance de duración variable.
- Frontend de audio integrado: Mel log de 80 dimensiones, VAD por energía y CMVN.
- Funciona en CPU sin GPU (el checkpoint se entrenó en una estación de trabajo con CPU).
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo de extracción de características de audio.
- Capacidades multilingües no documentadas explícitamente; el corpus de entrenamiento mezcla datos en inglés (LibriSpeech), chino (CN-Celeb2) y multilingüe (VoxCeleb1).

## Casos de uso

- Verificación biométrica de locutor en aplicaciones de acceso: se extrae el embedding del audio de entrada y se compara por similitud coseno con el embedding registrado del usuario; el modelo es ligero (2,03 M de parámetros) y adecuado para inferencia en CPU.
- Identificación de hablante en reuniones y transcripciones: se generan embeddings por segmento de voz y se agrupan por similitud para diarización básica o atribución de intervenciones.
- Filtrado y control de calidad de corpus de audio: se detectan enunciados duplicados o atribuidos a hablantes incorrectos comparando los embeddings contra la anotación.
- Enrutamiento de llamadas por locutor en un centro de atención telefónica: comparación del embedding contra una galería de clientes registrados, con la ventaja de que el modelo cabe en memoria de CPU y no requiere GPU.
- Benchmark y reproducibilidad de investigación: el checkpoint, la configuración completa y `eval_results.json` permiten reproducir las métricas publicadas y usarlo como línea base en comparaciones controladas dentro de FlaxSpeaker.
- Prototipado en JAX/Flax: integración directa en pipelines de entrenamiento o inferencia en JAX sin conversión a PyTorch, útil para investigación sobre pérdidas angulares y pooling temporal.
- Validación de modelos de reconocimiento de voz: los embeddings de hablante sirven para estratificar conjuntos de test por locutor y medir sesgos por hablante.

## Benchmarks y rendimiento

Los resultados publicados en la model card son la trayectoria de EER agrupada universal durante el entrenamiento:

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 27,32 % | 24,77 % |
| 4000 (rodilla) | 13,95 % | 9,57 % |
| 4600 (final) | 13,94 % | 9,67 % |

Otros datos reportados: desviación estándar entre semillas 0-2 de la EER agrupada 1-utt de 0,08 a 0,41 % absoluto; intervalo de confianza bootstrap al 95 % (8.000 ensayos) de semianchura ~0,8 %; evaluación con EER 1-utt y 3-utt, minDCF, ROC-AUC y subconjunto de 10 hablantes de VoxCeleb1-O en `eval_results.json` (valores concretos no incluidos en la información proporcionada). La model card cita como orientación sistemas industriales ECAPA-TDNN entrenados en VoxCeleb2-dev con ~0,9 % EER en VoxCeleb1-O completo y sistemas sub-1M de parámetros con ~2 % EER.

## Requisitos de hardware

- Con 2.029.892 parámetros, el checkpoint ocupa aproximadamente 8 MB en fp32; la VRAM necesaria para inferencia es mínima (muy por debajo de 1 GB), y el modelo cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090), en GPUs de datacenter (A100, H100) y en CPU.
- El entrenamiento del checkpoint se realizó íntegramente en una estación de trabajo con CPU, lo que confirma que no se requiere GPU.
- Opciones de despliegue: librería `flaxspeaker` (Flax/JAX) en Python; los pesos se distribuyen en SafeTensors y Msgpack. No hay pesos GGUF publicados, y no se documenta soporte para vLLM, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_cosface` | 2,03 M | Recortes de 90-180 frames; 9.447 enunciados, 381 hablantes | EER universal agrupada 13,94 % (1-utt) / 9,67 % (3-utt) | Apache 2.0 | Hugging Face + GitHub (`wq2012/FlaxSpeaker`) + PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la información | VoxCeleb2-dev (5.994 hablantes, ~1,1 M enunciados) | ~0,9 % EER en VoxCeleb1-O completo | no disponible | no disponible |
| EfficientTDNN (Wang et al., 2022) | sub-1 M | no disponible | ~2 % EER | no disponible | no disponible |

La comparación con los sistemas citados en la propia model card no es homogénea: los datos de entrenamiento de este checkpoint son dos órdenes de magnitud menores, por lo que las EER absolutas no son comparables; el modelo está pensado para comparaciones relativas dentro del benchmark de FlaxSpeaker.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementación independiente en JAX/Flax.
- Entrenado sobre un corpus pequeño (381 hablantes, 9.447 enunciados), muy inferior a VoxCeleb2-dev (5.994 hablantes, ~1,1 M enunciados); las EER absolutas están acotadas por la diversidad de hablantes del entrenamiento y no representan el estado del arte.
- La trayectoria de entrenamiento terminó en convergencia sobre este corpus (EER agrupada 1-utt 13,94 %), con una variación entre semillas de hasta 0,41 % absoluto y una semianchura bootstrap del 95 % de ~0,8 %; diferencias menores que estos márgenes no son fiables.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: requiere `flaxspeaker.AudioFrontend` (80 Mel log, VAD por energía, CMVN), lo que complica su integración en pipelines estándar.
- El checkpoint se entrenó con recortes de longitud variable `U(90, 180)` frames; la procedencia del crop está documentada en la model card (`variable_length_training: true`), y la huella de pérdida en el paso 0 (9,3033) coincide con la ejecución actual con recortes variables.
- No se documentan sesgos demográficos ni análisis por género, edad, acento o idioma; el riesgo de degradación en dominios no cubiertos por LibriSpeech, CN-Celeb2 y VoxCeleb1 es plausible pero no cuantificado.
- No hay datos sobre calibración de umbrales ni sobre falsos positivos/falsos negativos en producción más allá de minDCF y ROC-AUC en `eval_results.json`.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de una evaluación de sesgos y de robustez recomienda no usarlo en decisiones de alto impacto sin una validación adicional.
- Los datos de audio y el modelo están sujetos a los términos de los datasets de origen (LibriSpeech, CN-Celeb2, VoxCeleb1), no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_cosface
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
