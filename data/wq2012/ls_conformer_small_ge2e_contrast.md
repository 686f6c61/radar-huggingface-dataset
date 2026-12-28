# wq2012/ls_conformer_small_ge2e_contrast

## Resumen

FlaxSpeaker `ls_conformer_small_ge2e_contrast` es un modelo de extracción de embeddings de locutor (voiceprints) de 2.029.894 parámetros, desarrollado por wq2012 dentro del proyecto FlaxSpeaker. Implementa una arquitectura Conformer en JAX/Flax que procesa audio a 16 kHz y produce vectores de 192 dimensiones utilizables para verificación e identificación de locutor mediante similitud coseno.

El modelo forma parte del "FlaxSpeaker Ablation Zoo", una colección de checkpoints de ablación entrenados sobre subconjuntos controlados de datos para tablas comparativas de un paper. Este checkpoint concreto se entrenó únicamente con LibriSpeech (232 locutores, 5.788 enunciados) durante 2.400 pasos de gradiente (~13,27 épocas), por lo que su propósito es la comparación relativa controlada y no el rendimiento estado del arte en producción.

Su relevancia radica en ser una reimplementación desde cero, en JAX/Flax y con pesos safetensors, de algoritmos publicados de reconocimiento de locutor (GE2E, Dr-Vectors, pooling ATP y scoring PFAS), con licencia Apache 2.0 y solo 0.1 GB de tamaño de repositorio, lo que facilita la reproducibilidad y el estudio comparativo en entornos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal ATP |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio de 16 kHz con recortes variables de 90-180 frames durante entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dataset de entrenamiento en inglés: LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (JAX/Flax) |

## Arquitectura y entrenamiento

El modelo emplea una red Conformer (bloques de atención + convolución) en versión small como backbone, seguida de una capa de pooling temporal atencional (ATP, recuperada de un paper de identificación de idioma, arXiv:2202.12163) que produce un embedding de 192 dimensiones por locutor. La función de pérdida es un surrogate híbrido de contraste GE2E (`ge2e_contrast`) donde el valor sigue la Eq. 7 de Wan et al. y el gradiente combina 0,25 de esa misma función, 0,25 de BCE y 0,50 de entropía cruzada softmax GE2E, con `ge2e_init_b = -1`. El frontend de audio es un extractor propio de FlaxSpeaker: Mel de 80 dimensiones en escala logarítmica natural a 16.000 Hz, VAD por energía a nivel de frame y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó sobre LibriSpeech únicamente (232 locutores, 5.788 enunciados, hasta 25 enunciados por locutor), con 2.400 pasos de gradiente, batch de 32 enunciados (8 locutores x 4 enunciados), warmup de 240 pasos, ~13,27 épocas, semilla 42 y recortes variables U(90, 180) frames con máscara exacta de validez, en una estación de trabajo CPU. La EER in-domain en LibriSpeech evolucionó desde 19,43 % (1 utt) / 13,50 % (3 utt) en el paso 400 hasta 9,73 % / 5,20 % en el paso 2000 y 9,47 % / 5,60 % en el paso 2400; la variante Universal Pooled cerró en 18,65 % (1 utt) / 14,27 % (3 utt). La desviación estándar entre semillas 0-2 es de 0,08-0,41 % absoluto y el intervalo bootstrap del 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz (pipeline `feature-extraction`).
- Verificación de locutor (1-a-1) mediante similitud coseno entre embeddings.
- Reconocimiento/identificación de locutor (1-a-N) comparando el embedding contra una galería.
- Scoring PFAS (Parameter-Free Attentive Scoring, arXiv:2203.05642) para verificación.
- Pooling temporal atencional ATP sobre secuencias largas de frames.
- VAD por energía integrado en el frontend de audio.
- Entrenado y evaluado con métricas EER, minDCF y ROC-AUC.
- No soporta tool calling, agentes ni generación de texto: es un modelo discriminativo de embeddings, no un LLM.
- No hay capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Verificación biométrica de acceso: comparar el embedding de una muestra de audio con el perfil registrado del usuario mediante similitud coseno; adecuado en entornos controlados con audio limpio a 16 kHz por su tamaño de 2 M parámetros y baja huella de recursos.
- Control de acceso telefónico o de voz en call centers: procesar segmentos cortos con el VAD integrado y scoring PFAS para confirmar la identidad del llamante en un flujo de autenticación por voz.
- Segmentación y diarización de reuniones en investigación: como componente de embeddings alimentando un clustering por similitud coseno, aprovechando el pooling ATP sobre secuencias de frames.
- Estudios comparativos de arquitecturas de speaker recognition: este checkpoint es el punto de referencia "small + ge2e_contrast" dentro del Ablation Zoo, ideal para reproducir tablas de ablación en entornos de investigación.
- Prototipado educativo de pipelines de reconocimiento de locutor en JAX/Flax: por estar escrito desde cero con pesos safetensors y dependencia de la librería `flaxspeaker`, sirve para enseñar el flujo frontend -> Conformer -> ATP -> embedding -> coseno.
- Filtrado de fuentes de audio en corpus de investigación: generar embeddings de 192 dimensiones por enunciado y detectar duplicados o variantes de un mismo locutor en volcados de LibriSpeech o datasets similares de baja diversidad de hablantes.
- Detección de suplantación en datasets internos de pruebas: construir una galería de referencia y medir tasas de EER en grabaciones de los mismos 232 locutores de LibriSpeech.

## Benchmarks y rendimiento

Resultados publicados en la model card para LibriSpeech in-domain (EER, porcentaje):

| Condicion | 1-utt | 3-utt |
|---|---|---|
| Paso 400 | 19,43 | 13,50 |
| Paso 2000 (rodilla) | 9,73 | 5,20 |
| Paso 2400 (final) | 9,47 | 5,60 |
| Universal Pooled final | 18,65 | 14,27 |

Referencias orientativas citadas por el autor (no son resultados de este modelo): ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de sub-1M parámetros ~2 % (Wang et al., EfficientTDNN, 2022). No se han publicado resultados de este checkpoint en VoxCeleb, CN-Celeb ni ROC-AUC/minDCF en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; el repositorio completo ocupa 0,1 GB y el modelo tiene 2,03 M parámetros.
- GPU recomendadas: no es necesario GPU; el autor entrenó en CPU. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) ejecuta inferencia sobrada.
- Consumer GPU: cabe sin problema en GPUs de 4 GB o incluso en CPU; el cuello de botella será el porcentaje de audio a procesar, no la memoria.
- Opciones de despliegue: `flaxspeaker` (librería oficial), JAX/Flax en Python; no se documentan exportaciones a GGUF, ONNX ni compatibilidad con vLLM, TGI, llama.cpp u Ollama, ya que es un modelo de embeddings de audio, no un LLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlaxSpeaker `ls_conformer_small_ge2e_contrast` (este) | 2,03 M | No disponible | 9,47 % 1-utt / 5,60 % 3-utt en LibriSpeech in-domain | Apache 2.0 | Hugging Face + PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la ficha | No aplica | ~0,9 % EER en VoxCeleb1-O | No disponible en la ficha | Publicado en paper |
| EfficientTDNN sub-1M (Wang et al., 2022) | < 1 M | No aplica | ~2 % EER (referencia citada) | No disponible en la ficha | Publicado en paper |

La comparación directa no es homogénea: los modelos de referencia se entrenaron con VoxCeleb2-dev (5.994 locutores, ~1,1 M enunciados) y este checkpoint con 232 locutores de LibriSpeech, por lo que las cifras no son comparables en igualdad de condiciones.

## Limitaciones y advertencias

- No es un producto oficialmente soportado de Google; es una reimplementación desde cero en JAX/Flax a partir de papers publicados.
- Entrenado con solo 232 locutores y 5.788 enunciados (LibriSpeech), por lo que la diversidad de hablantes es muy baja frente a estándares industriales (miles de locutores); no debe usarse como sistema biométrico de producción.
- EER in-domain de ~9,47 % (1-utt) es muy superior a los sistemas estado del arte (~0,9 %), por lo que no es apto para despliegues de seguridad sin reentrenamiento.
- La card indica explícitamente que es un "Ablation Checkpoint (Tier 1 Controlled Zoo)"; para uso en producción remite a los 6 modelos "full-data flagships" de la colección principal de FlaxSpeaker.
- Idiomas soportados no disponibles; los datos de entrenamiento son en inglés, y no hay evidencia de generalización a otros idiomas.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`) con VAD por energía; no se integra con `AutoFeatureExtractor` de Hugging Face, lo que añade fricción al uso fuera de la librería.
- La longitud máxima de audio procesable y el comportamiento con audio ruidoso no están documentados.
- Riesgo de evaluación optimista si se usa el mismo dominio LibriSpeech para validar; las cifras fuera de dominio no están publicadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que las métricas no son estado del arte.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_ge2e_contrast
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (pooling temporal atencional): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
