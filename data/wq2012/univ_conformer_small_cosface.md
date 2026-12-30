# wq2012/univ_conformer_small_cosface

## Resumen

`univ_conformer_small_cosface` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el autor de Hugging Face `wq2012` dentro del proyecto FlaxSpeaker. Se trata de un checkpoint de ablación ("Tier 1 Controlled Zoo") pensado para tablas comparativas controladas dentro del benchmark del proyecto, no para uso en producción. El modelo procesa audio a 16 kHz, aplica un frontend de 80 dimensiones Mel en escala logarítmica natural con VAD por energía y CMVN, y produce un vector de 192 dimensiones que se compara mediante similitud coseno para tareas de verificación e identificación de hablante.

La arquitectura es un backbone Conformer de tamaño "small" con pooling temporal atento (ATP) y una función objetivo de entrenamiento CosFace. El total de parámetros de inferencia (encoder y cabeza de scoring) es de 2.029.892, lo que lo sitúa en la gama de modelos muy pequeños. Se entrenó durante 4.600 pasos (~31,16 épocas) sobre un subconjunto controlado de 9.447 enunciados de 381 hablantes combinando LibriSpeech, CN-Celeb2 y VoxCeleb1.

Su relevancia es metodológica: sirve como referencia reproducible para comparar variantes de arquitectura (Conformer vs. otros backbones), funciones de pérdida (CosFace) y pooling en igualdad de condiciones de datos y presupuesto de entrenamiento. Se distribuye bajo licencia Apache 2.0 y en formato safetensors, con la librería `flaxspeaker` (JAX/Flax).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante "small") + pooling temporal atento (ATP) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye el clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; frontend sobre audio de 16 kHz con frames Mel de 80 dimensiones y recortes variables U(90, 180) frames durante el entrenamiento |
| Tipos de cuantizacion | No disponibles (el repositorio solo publica safetensors en precisión original) |
| Idiomas soportados | No disponibles como campo declarado; los datasets de entrenamiento son LibriSpeech (inglés), CN-Celeb2 (chino) y VoxCeleb1 (multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax/JAX) |
| Dimension de embedding de salida | 192 |
| Funcion de perdida de entrenamiento | CosFace |
| Scoring de verificacion | Similitud coseno |
| Biblioteca | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |
| Entrenamiento | 4.600 pasos x 64 enunciados (~31,16 épocas), seed 42, 381 hablantes, 9.447 enunciados |
| Metricas declaradas | EER, minDCF, ROC-AUC |

## Arquitectura y entrenamiento

El modelo combina un backbone Conformer de tamaño pequeño con un método de pooling temporal atento (ATP) inspirado en la literatura de identificación de idioma (`arXiv:2202.12163`). La representación espectral de entrada son 80 coeficientes Mel (escala logarítmica natural) a 16 kHz, con detección de actividad de voz (VAD) por energía a nivel de frame y normalización CMVN. La salida se proyecta a un embedding de 192 dimensiones normalizado, que se evalúa por similitud coseno (scorer "cosine", basado en PFAS, `arXiv:2203.05642`).

El entrenamiento usó la función de pérdida CosFace con warmup lineal del margen angular durante los primeros 500 pasos. Se completaron 4.600 pasos con lotes de 64 enunciados (8 hablantes x 4 enunciados), equivalentes a ~31,16 épocas sobre 9.447 enunciados de 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1. Los recortes de entrenamiento fueron de longitud variable U(90, 180) frames con máscara de validez exacta, y el seed usado fue 42. El autor indica explícitamente que no es una reproducción a gran escala de los resultados publicados (GE2E, Dr-Vectors, ATP o PFAS), sino un checkpoint convergido sobre un corpus controlado pequeño.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (misma persona / distinta persona) mediante similitud coseno.
- Identificación de hablante (comparación 1:N contra una galería de embeddings).
- Scoring en modalidades 1-utterance y 3-utterance (promedio de embeddings por hablante).
- Procesamiento de audio de dominio universal (inglés, chino y corpus multilingüe de VoxCeleb1) gracias al entrenamiento combinado.
- Frontend integrado con VAD por energía y CMVN (no es un `AutoFeatureExtractor` de Hugging Face; requiere la librería `flaxspeaker`).
- No cubre generación de texto, razonamiento, código, tool calling, visión ni audio más allá de la tarea de reconocimiento de hablante.

## Casos de uso

- Benchmark interno de ablaciones: comparar variantes de backbone, pooling o función de pérdida frente a este checkpoint en igualdad de condiciones de datos y pasos, dado que el autor lo publica explícitamente como parte de una "Tier 1 Controlled Zoo".
- Verificación de hablante en aplicaciones de voz de baja carga: al tener solo ~2 M de parámetros, puede ejecutarse en CPU para comprobar si un locutor coincide con uno registrado previamente usando similitud coseno.
- Sistemas de autenticación de voz de baja latencia: el frontend requiere solo 80 bandas Mel a 16 kHz y un vector de 192 dimensiones, adecuado para entornos con recursos reducidos.
- Segmentación y agrupación de grabaciones (diarización aproximada): generar embeddings por segmento y agrupar por similitud coseno para separar intervenciones de distintos locutores.
- Detección de reutilización de voz / anti-fraude en audio: calcular el embedding de una consulta y compararlo contra una galería de voces sospechosas mediante una puntuación coseno.
- Reproducción de experimentos de investigación: referencia para comparar el efecto de CosFace frente a GE2E o Dr-Vectors dentro del propio proyecto FlaxSpeaker bajo un presupuesto fijo de 4.600 pasos.
- Extracción offline de features para entrenar un clasificador aguas abajo (por ejemplo, un pequeño cabezal de identificación o un clasificador de género/idioma sobre los embeddings de 192 dimensiones).

## Benchmarks y rendimiento

Métricas reportadas por el autor en la model card (EER *pooled* universal, medidas durante el entrenamiento):

| Checkpoint | EER 1-utterance | EER 3-utterance |
|---|---|---|
| Paso 400 | 27,32 % | 24,77 % |
| Paso 4.000 (rodilla) | 13,95 % | 9,57 % |
| Paso 4.600 (final) | 13,94 % | 9,67 % |

Notas del autor sobre estabilidad: la desviación estándar seed-a-seed del EER pooled 1-utt es de 0,08–0,41 % absoluto entre seeds 0–2; la mitad del intervalo de confianza bootstrap al 95 % con 8.000 pruebas es ~0,8 %. Comparativas publicadas (orientativas, no comparables directamente): sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O y sistemas de menos de 1 M de parámetros alcanzan ~2 %. Este checkpoint no entrena sobre VoxCeleb2-dev sino sobre 381 hablantes (≤25 enunciados/hablante), por lo que sus valores de EER no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~2 M de parámetros; en float32 ocupa aproximadamente 8 MB de pesos, más overhead de runtime. No requiere GPU.
- GPU recomendadas: cualquiera con soporte JAX funcional, incluyendo CPU pura. No es necesario hardware específico.
- Cabe en cualquier GPU consumer (y en Raspberry Pi o portátil) si se desea acelerar la extracción.
- Opciones de despliegue: la librería `flaxspeaker` (JAX/Flax) en CPU o GPU; el checkpoint se publica en `safetensors` y se carga desde el entorno JAX. No se documenta soporte oficial con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de generación de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada; depende del tamaño de los audios y de la longitud de la ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_cosface` | ~2,03 M | Audio 16 kHz, frames Mel 80-dim, embedding 192-dim | CosFace + coseno | Apache 2.0 | Hugging Face (FlaxSpeaker) |
| ECAPA-TDNN (Desplanques et al., 2020) | Referenciado como sistema publicado; parámetros exactos no disponibles en la información | VoxCeleb2-dev, ~1,1 M enunciados | Clasificación / AAM-softmax | No disponible en la información | Referenciado en papers |
| EfficientTDNN (<1 M par., Wang et al., 2022) | ~1 M | Referenciado como sistema publicado; detalles no disponibles | No disponible en la información | No disponible en la información | Referenciado en papers |
| Otros checkpoints del FlaxSpeaker Ablation Zoo | No disponibles en la información | Mismo protocolo de 381 hablantes | Múltiples (GE2E, Dr-Vectors, CosFace, ATP/PFAS) | Apache 2.0 | Colección de Hugging Face |

La comparación directa con sistemas tipo ECAPA-TDNN debe tomarse con cautela: dichos sistemas se entrenan sobre corpus de miles de hablantes y no son equiparables a un checkpoint de 381 hablantes.

## Limitaciones y advertencias

- **No es un modelo de producción**: el autor lo etiqueta explícitamente como "Paper Ablation Checkpoint" destinado a tablas de ablación, y remite a los 6 checkpoints de datos completos de la colección principal de FlaxSpeaker para uso real.
- **No es un producto oficial de Google**: aunque reproduce algoritmos publicados por autores de Google, la implementación y los pesos son independientes.
- **No reproduce los resultados de los papers**: se entrenó sobre un corpus pequeño (9.447 enunciados, 381 hablantes) y el EER absoluto (~13,9 % 1-utt / ~9,7 % 3-utt) está lejos de sistemas de referencia.
- **Diversidad de hablantes limitada**: 381 hablantes es muy inferior a los miles de VoxCeleb2-dev, por lo que la generalización a hablantes nuevos y dominios acústicos distintos no está garantizada.
- **Idiomas**: el campo de idiomas no está declarado; la cobertura se limita a los corpus usados (inglés, chino y multilingüe de VoxCeleb1). No se garantiza rendimiento en castellano ni en otros idiomas.
- **Riesgo de sesgo**: el modelo hereda los sesgos de los datasets (probablemente desequilibrio de género, edad y acento), aunque no se documentan análisis específicos.
- **Sin frontend estándar**: el pipeline no es un `AutoFeatureExtractor` de Hugging Face; la integración requiere usar la librería `flaxspeaker` y su `AudioFrontend`.
- **Licencia Apache 2.0**: permite uso comercial con atribución, pero no hay garantías ni soporte del autor.
- **Riesgo de alucinación / falsos positivos en verificación**: con EER alrededor del 10–14 %, la tasa de errores iguales es alta para aplicaciones de seguridad; conviene usar como una señal más en un sistema multi-factor.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_cosface
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
