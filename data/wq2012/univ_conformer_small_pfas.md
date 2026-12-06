# wq2012/univ_conformer_small_pfas

## Resumen

`univ_conformer_small_pfas` es un modelo de extracción de embeddings de hablante (speaker embeddings) implementado en JAX/Flax por el desarrollador wq2012 dentro del proyecto FlaxSpeaker. Resuelve la tarea de verificación e identificación de hablante: dado un fragmento de audio, produce una representación vectorial de 640 dimensiones que permite determinar si dos grabaciones corresponden a la misma persona. El modelo combina un backbone Conformer de tamano "small" con una cabeza de pooling temporal PFAS (Parameter-Free Attentive Scoring) y se entrena con una variante de Extended-Set Softmax.

Con solo 2.162.187 parámetros de inferencia (encoder más cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento), es un modelo extremadamente ligero, adecuado para despliegues con recursos limitados o para experimentación controlada. El checkpoint se entrenó hasta convergencia sobre un corpus controlado de 381 hablantes y 9.447 utterances (LibriSpeech + CN-Celeb2 + VoxCeleb1), con 4.600 pasos de gradiente (~15,58 épocas) en una estación de trabajo CPU con semilla 42.

Es relevante ahora como referencia reproducible y de código abierto (Apache 2.0) para investigación en verificación de hablante: reimplementa desde cero, usando solo los papers publicados, algoritmos como GE2E, Dr-Vectors, ATP y PFAS, sin código ni datos propietarios. No obstante, sus cifras absolutas de EER están acotadas por la diversidad de hablantes del corpus de entrenamiento y no deben interpretarse como estado del arte a escala industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante "small") con pooling temporal PFAS y cabeza de scoring PFAS-SN |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa recortes de 90 a 180 frames en entrenamiento; no se especifica ventana máxima de inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre características acústicas, no texto; el corpus incluye inglés, chino y multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El backbone es un Conformer de tamano "small" que procesa características Mel de 80 dimensiones en escala logarítmica natural a 16 kHz, con VAD a nivel de frame y CMVN mediante `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face). Sobre las representaciones del encoder se aplica un pooling temporal PFAS y una cabeza de scoring PFAS-SN, una extensión de FlaxSpeaker del PFAS original que combina atención por frame `shared_nonlinear` con un ancla ATP global, usando 4 claves de (32 + 128) dimensiones y las ecuaciones 5-7 del paper. La salida es un embedding de 640 dimensiones.

El objetivo de entrenamiento es un Extended-Set Softmax mezclado (variante FlaxSpeaker: 0,50 de row-softmax más 0,50 de extended-set con un desplazamiento de logit de -log N; no es la ecuación 2 del paper). El entrenamiento usó recortes de longitud variable U(90, 180) frames con máscara de validez exacta, mini-batches de 32 utterances (8 hablantes x 4 utterances), 4.600 pasos (~15,58 épocas) y calentamiento de 460 pasos. El corpus de entrenamiento es un pool controlado de tres dominios: LibriSpeech, CN-Celeb2 y VoxCeleb1, con 381 hablantes y 9.447 utterances. La huella de pérdida en el paso 0 con semilla publicada es 2,1066, coherente con recortes variables.

## Capacidades

- Extracción de embeddings de hablante de 640 dimensiones a partir de audio.
- Verificación de hablante (1:1): determinar si dos fragmentos pertenecen al mismo hablante mediante scoring PFAS-SN.
- Identificación de hablante (1:N): comparar embeddings contra una galería de referencia.
- Evaluación con métricas EER, minDCF y ROC-AUC sobre múltiples dominios (LibriSpeech, CN-Celeb2, VoxCeleb1).
- Pooling temporal atencional que agrega información a lo largo de la secuencia de frames.
- Soporte de recortes de longitud variable con máscara de validez.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de extracción de características de audio, no un modelo de lenguaje.
- Capacidades multilingües: el modelo procesa acústica y no texto; el corpus de entrenamiento incluye material en inglés y chino, pero no se documenta cobertura idiomática formal.

## Casos de uso

- Verificación biométrica de voz en aplicaciones de acceso: comparar el embedding de una utterance de entrada con el del usuario registrado y decidir con un umbral calibrado sobre EER; el tamano de 2,16 M parámetros permite ejecución en CPU o dispositivos embebidos.
- Identificación de hablante en grabaciones de reuniones: extraer embeddings por segmento diarizado y agrupar por similitud coseno para atribuir intervenciones a participantes conocidos.
- Investigación reproducible en verificación de hablante: servir de baseline controlado dentro del benchmark FlaxSpeaker para comparar arquitecturas (Conformer vs. otras) y cabezas de pooling bajo el mismo protocolo y corpus de 381 hablantes.
- Filtrado y organización de archivos de audio: indexar un archivo de grabaciones generando embeddings y agrupando por hablante para búsqueda o deduplicación.
- Detección de locutor en pipelines de transcripción: enriquecer la salida de ASR con etiquetas de hablante usando los embeddings como paso previo a la agrupación.
- Prototipado en entornos con recursos escasos: desplegar el modelo en una estación de trabajo CPU (fue entrenado y evaluado en CPU) para validar flujos de verificación antes de invertir en modelos de mayor escala.
- Evaluación comparativa de pérdidas y pooling: usar las métricas publicadas (EER 1-utt 17,60 %, 3-utt 14,70 % en el conjunto universal) como referencia para medir el impacto de cambios en la cabeza de scoring.

## Benchmarks y rendimiento

Los datos disponibles son métricas de evaluación del propio checkpoint sobre el conjunto universal multi-dominio, no comparaciones directas con otros modelos en la información proporcionada.

| Metrica | Paso 400 | Paso 4000 (rodilla) | Paso 4600 (final) |
|---|---|---|---|
| EER 1-utt | 25,40 % | 17,85 % | 17,60 % |
| EER 3-utt | 22,33 % | 14,87 % | 14,70 % |

Contexto adicional de la model card: la desviación estándar entre semillas 0-2 del EER 1-utt agrupado es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semi-anchura de ~0,8 %. Como referencia orientativa citada por el autor, sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo, y sistemas de menos de 1 M de parámetros ~2 %; estas cifras no son comparables directamente porque el corpus de entrenamiento aquí es mucho menor (381 hablantes frente a 5.994).

## Requisitos de hardware

- VRAM estimada: muy baja; con 2,16 M parámetros, los pesos en precisión nativa ocupan del orden de decenas de MB. No se publican cifras de VRAM específicas.
- GPU recomendadas: no se especifican; el modelo fue entrenado en una estación de trabajo CPU, por lo que la inferencia en CPU es viable.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere GPU dedicada.
- Opciones de despliegue: la librería `flaxspeaker` (JAX/Flax) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_small_pfas | 2,16 M | No disponible | 17,60 % (1-utt) / 14,70 % (3-utt) en corpus propio de 381 hablantes | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | No disponible | ~0,9 % en VoxCeleb1-O (VoxCeleb2-dev) | No disponible | Referencia bibliográfica |
| EfficientTDNN (Wang et al., 2022) | <1 M | No disponible | ~2 % (citado por el autor) | No disponible | Referencia bibliográfica |

La comparación no es directa: los EER de los sistemas de referencia se miden sobre VoxCeleb1-O con entrenamiento en VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances), mientras que este checkpoint se entrena sobre 381 hablantes. El autor advierte explícitamente que estos checkpoints están pensados para comparaciones relativas controladas dentro del benchmark FlaxSpeaker, no como modelos de estado del arte.

## Limitaciones y advertencias

- EER absoluto elevado (17,60 % en 1-utt) por la baja diversidad de hablantes del corpus de entrenamiento; no apto como sistema de producción de alta seguridad sin reentrenamiento o fine-tuning.
- No es un producto oficialmente soportado por Google; es una reimplementación independiente basada solo en papers publicados.
- No reproduce los resultados a gran escala de los papers originales: el propio autor lo califica como checkpoint de benchmark de corpus pequeno.
- Riesgo de sesgo por composición del corpus (LibriSpeech, CN-Celeb2, VoxCeleb1): el rendimiento puede degradarse en hablantes, acentos, idiomas o condiciones acústicas poco representadas.
- No se documentan evaluaciones de equidad ni sesgos demográficos.
- El frontend de audio es propio de `flaxspeaker` y no es un `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y el EER limitado desaconsejan su uso directo en sistemas biométricos críticos.
- No se especifican tipos de cuantización ni soporte de formatos optimizados para inferencia.
- La ventana máxima de audio en inferencia no está documentada; el entrenamiento usó recortes de 90-180 frames.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_pfas
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
