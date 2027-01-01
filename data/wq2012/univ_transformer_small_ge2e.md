# wq2012/univ_transformer_small_ge2e

## Resumen
`univ_transformer_small_ge2e` es un modelo de extracción de embeddings de hablante desarrollado por `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS) basada únicamente en los papers publicados. El modelo resuelve el problema de generar representaciones vectoriales discriminativas de 192 dimensiones a partir de audio para tareas de verificación e identificación de hablante, empleando una arquitectura transformer de tamaño `small` con pooling temporal atento (ATP) y una cabeza de clasificación GE2E softmax con centroides leave-one-out.

Se trata de un checkpoint de ablación controlada ("Tier 1 Controlled Zoo") entrenado sobre un subconjunto reducido de 381 hablantes y 9.447 utterances procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, durante 4.600 pasos (~15,58 épocas) hasta convergencia. Con 1.239.622 parámetros de inferencia y solo 82 descargas, es relevante ahora como referencia reproducible para comparaciones relativas dentro del benchmark de FlaxSpeaker, no como un modelo de estado del arte para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`small`) con pooling temporal atento (ATP) |
| Parametros totales | 1.239.620 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con recortes variables de 90 a 180 frames; frontend a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax) |

## Arquitectura y entrenamiento
El modelo combina un backbone transformer de tamaño `small` con pooling temporal atento (ATP, técnica originalmente propuesta para identificación de idioma en arXiv:2202.12163) que produce embeddings de dimensión 192. La función de pérdida es GE2E softmax (Wan et al. 2018, ecuación 6) con centroides leave-one-out exactos, y la verificación se realiza mediante similitud coseno. El frontend de audio es un extractor de 80 dimensiones Mel en escala logarítmica natural a 16 kHz con VAD por energía a nivel de frame y CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face).

El entrenamiento se realizó en una estación de trabajo CPU con semilla 42, durante 4.600 pasos de gradiente con warmup de 460 pasos y mini-batches de 32 utterances (8 hablantes x 4 utterances), equivalentes a ~15,58 épocas sobre las 9.447 utterances de 381 hablantes (máximo 25 utterances por hablante) de LibriSpeech + CN-Celeb2 + VoxCeleb1. Se usaron recortes de longitud variable U(90, 180) frames con máscara de validez exacta. No se menciona RLHF ni DPO.

## Capacidades
- Extracción de embeddings de hablante de 192 dimensiones para verificación e identificación de hablante (pipeline `feature-extraction`).
- Scoring de verificación mediante similitud coseno.
- Métricas evaluadas: EER, min-DCF y ROC-AUC.
- Soporte de audio en formato multilingüe: no disponible (se entrenó con datos de inglés y chino, pero no se documentan idiomas soportados).
- Tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no aplica.
- Capacidad especial: ponderación atenta temporal (ATP) sobre frames de audio.

## Casos de uso
- Verificación de hablante en aplicaciones de autenticación biométrica: el modelo genera embeddings de 192 dimensiones y compara mediante coseno, sirviendo como base reproducible para evaluar umbrales en entornos controlados.
- Investigación comparativa en reconocimiento de hablante: su condición de checkpoint de ablación con presupuesto fijo (4.600 pasos, 381 hablantes) permite comparaciones relativas estables entre arquitecturas y funciones de pérdida dentro del zoo de FlaxSpeaker.
- Diarización de hablantes en grabaciones de laboratorio: la extracción de embeddings permite agrupar segmentos de habla por locutor mediante clustering, aunque la baja diversidad de hablantes limita la generalización.
- Prototipos de control de acceso por voz en entornos cerrados: el tamaño de 1,24 M parámetros permite ejecución en CPU y despliegue embebido para pruebas de concepto.
- Evaluación de técnicas de pooling temporal (ATP frente a alternativas) en pipelines de audio con JAX/Flax.
- Reproducción académica de la ecuación GE2E softmax con centroides leave-one-out en un marco open source.

## Benchmarks y rendimiento

| Metrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER con 1 utterance | 27,14 % | 19,15 % | 18,73 % |
| EER con 3 utterances | 23,57 % | 14,93 % | 14,87 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K al no aplicar a este tipo de modelo. La desviación estándar entre semillas 0-2 para EER pooled de 1 utterance es de 0,08-0,41 % absoluto; el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. Como referencia externa, sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O, y sistemas de menos de 1 M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022), pero estos modelos usan corpus de miles de hablantes.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en los metadatos; con 1,24 M de parámetros en fp32, los pesos ocupan ~5 MB, por lo que la memoria dominante será la del frontend de audio y los activaciones.
- GPU recomendadas: no disponible; el modelo se entrenó en CPU.
- Cabe en cualquier GPU consumer y en CPU; los 1,24 M de parámetros lo hacen apto para dispositivos embebidos.
- Opciones de despliegue: la librería `flaxspeaker` (JAX/Flax) es el soporte principal; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_transformer_small_ge2e` | 1.239.622 | no disponible | 18,73 % (1-utt) / 14,87 % (3-utt) en corpus de 381 hablantes | Apache 2.0 | Hugging Face + GitHub + PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | no disponible | ~0,9 % en VoxCeleb1-O | no disponible | no disponible |
| EfficientTDNN (<1M parámetros, Wang et al., 2022) | <1.000.000 | no disponible | ~2 % | no disponible | no disponible |

La comparación directa no es homogénea: los modelos de referencia se entrenaron en VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances), mientras que este checkpoint se entrenó en un corpus de 381 hablantes.

## Limitaciones y advertencias
- Checkpoint de ablación: entrenado sobre un subconjunto controlado de 381 hablantes y 9.447 utterances, no sobre el corpus completo; los EER absolutos están limitados por la diversidad de hablantes y no son comparables con sistemas industriales.
- El autor declara explícitamente que no es un producto oficialmente soportado por Google y que es una reimplementación desde cero de los papers, no una reproducción a gran escala.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir falsos positivos y falsos negativos en verificación, con EER ~18,73 % en 1 utterance.
- Sesgos conocidos: dependencia de la distribución de hablantes, idiomas y dominios de LibriSpeech, CN-Celeb2 y VoxCeleb1; no se documentan evaluaciones fuera de ese dominio.
- Idiomas soportados no documentados; el frontend asume 16 kHz y 80 Mel.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no está pensado para producción según la model card; para ese fin el autor recomienda los 6 flagships de la colección principal de FlaxSpeaker.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, lo que impide usar pipelines estándar sin la librería `flaxspeaker`.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_transformer_small_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper citado en tags: https://arxiv.org/abs/2612.45261
