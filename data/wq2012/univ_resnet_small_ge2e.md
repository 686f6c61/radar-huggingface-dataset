# wq2012/univ_resnet_small_ge2e

## Resumen
`univ_resnet_small_ge2e` es un modelo de extracción de embeddings de locutor (speaker verification y speaker recognition) implementado en JAX/Flax por el autor wq2012 y publicado dentro de la colección FlaxSpeaker Ablation Zoo. Se trata de un checkpoint de ablación "Tier 1 Controlled Zoo", entrenado sobre un subconjunto controlado de datos para tablas comparativas de artículo, no un modelo de producción.

La arquitectura es un backbone ResNet de tamaño "small" con pooling temporal `asp` (attentive/statistics pooling) y un objetivo GE2E softmax (Wan et al., 2018, Ec. 6) con centroides leave-one-out exactos. El scoring de verificación se realiza por similitud coseno sobre embeddings de 192 dimensiones. Con 2,24 millones de parámetros, es un modelo muy pequeño orientado a comparaciones relativas controladas.

Es relevante por su carácter reproducible y abierto: reimplementa desde cero, solo con los papers publicados, algoritmos de reconocimiento de locutor (GE2E, Dr-Vectors, ATP, PFAS) sobre JAX/Flax y libera los pesos en SafeTensors bajo licencia Apache 2.0. Su utilidad principal es académica: análisis de ablaciones y validación de la librería `flaxspeaker`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet (variante `small`), backbone convolucional con pooling temporal `asp` |
| Parámetros totales | 2.239.922 (inferencia: encoder + cabeza de scoring, excluye el clasificador solo de entrenamiento) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 90-180 frames durante entrenamiento, 16 kHz con 80-dim Mel |
| Tipos de cuantización | no disponible (pesos en SafeTensors; no se documenta GGUF ni cuantización) |
| Idiomas soportados | no disponible (modelo de audio, no de texto; datos multilingües de LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento
El modelo sigue un pipeline de reconocimiento de locutor completamente abierto: frontend de audio con Mel natural-log de 80 dimensiones a 16 kHz, VAD por energía a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face); encoder ResNet `small` con pooling temporal `asp`; salida de embedding de 192 dimensiones; y cabeza de verificación basada en similitud coseno. El objetivo de entrenamiento es GE2E softmax con centroides leave-one-out exactos.

El entrenamiento se realizó sobre un pool controlado de 9.447 utterances y 381 locutores procedente de LibriSpeech, CN-Celeb2 y VoxCeleb1 (universal multi-dominio), durante 4.600 pasos con batches de 32 utterances (8 locutores x 4 utterances), aproximadamente 15,58 épocas, semilla 42 y warmup de 460 pasos, en una estación de trabajo con CPU. Se usaron recortes de longitud variable `U(90, 180)` frames con máscara de validez exacta. No se menciona RLHF ni DPO (es un modelo de audio, no de texto). La curva de EER pooled universal pasó de 29,20% (1-utt) / 24,90% (3-utt) en el paso 400 a 16,79% (1-utt) / 12,57% (3-utt) en el paso 4600, con una meseta de convergencia alcanzada en este corpus pequeño. La desviación estándar entre semillas 0-2 es de 0,08-0,41% absoluto y la semilla de bootstrap del IC 95% (8.000 ensayos) es ~0,8%.

## Capacidades
- Extracción de embeddings de locutor (feature extraction) de 192 dimensiones por utterance.
- Verificación de locutor (speaker verification) mediante similitud coseno entre embeddings.
- Reconocimiento/identificación de locutor sobre conjuntos cerrados o agrupamiento.
- Evaluación con métricas EER, min-DCF y ROC-AUC (definidas en la model card).
- Procesamiento de audio a 16 kHz con cropping variable de 90-180 frames.
- Multilingüismo de datos de entrenamiento (inglés en LibriSpeech y VoxCeleb1, chino en CN-Celeb2).
- No dispone de tool calling, capacidades de agente, generación de texto, visión ni thinking mode (es un modelo de audio, no un LLM).

## Casos de uso
- Verificación de locutor en aplicaciones de control de acceso: comparar el embedding de una muestra de voz con el enrollado del usuario mediante similitud coseno y aplicar un umbral calibrado con EER/min-DCF del checkpoint.
- Pruebas de ablación académica: usar este checkpoint "Tier 1" como referencia para comparar cambios de arquitectura (ResNet, pooling, objetivo) dentro de la colección FlaxSpeaker bajo condiciones controladas.
- Validación de la librería `flaxspeaker`: ejecutar el pipeline JAX/Flax de frontend + encoder + cabeza y reproducir las métricas del `eval_results.json` para verificar la instalación.
- Agrupación de segmentos de audio por locutor en corpus de investigación pequeños: generar embeddings por utterance y aplicar clustering (por ejemplo k-means con distancia coseno).
- Anonymización/analítica de voz en entornos de investigación: detectar si dos segmentos provienen del mismo hablante sin almacenar el audio en claro.
- Enseñanza y demostración de reconocimiento de locutor en JAX/Flax: ejemplo didáctico self-contained con pesos abiertos, datos libres y métricas reproducible.
- Prototipado de sistemas de diarización ligera: segmentar por locutor y agrupar embeddings en grabaciones cortas, con la advertencia de no usarlo en producción por su bajo rendimiento absoluto.

## Benchmarks y rendimiento
Los resultados publicados en la model card (EER pooled universal) del checkpoint son:

| Métrica | Paso 400 | Paso 4000 (rodilla) | Paso 4600 (final) |
|---|---|---|---|
| EER pooled 1-utt | 29,20% | 17,00% | 16,79% |
| EER pooled 3-utt | 24,90% | 12,83% | 12,57% |

Para orientar (dato de la propia model card, no del modelo): sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev alcanzan ~0,9% EER en VoxCeleb1-O (Desplanques et al., 2020), y sistemas con menos de 1M de parámetros ~2% (Wang et al., EfficientTDNN, 2022). No hay en la información disponible resultados tabulados de MMLU, HumanEval, GSM8K ni benchmarks estándar de speaker recognition más allá de los EER citados.

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente. Con 2,24M de parámetros y pesos en FP32 (~9 MB) o FP16 (~4,5 MB), la inferencia cabe holgadamente en cualquier GPU consumidora.
- GPU recomendadas: no hay restricción; el checkpoint fue entrenado en una estación CPU. Cualquier GPU moderna (RTX 3090, RTX 4090, A100, H100) sirve, aunque el modelo es pequeño y no requiere GPU.
- Cabe en GPU de consumo: sí; en cualquier tarjeta con >= 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax) con `flax_model.msgpack`; carga de pesos SafeTensors mediante el cargador de la propia librería. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (son orientados a LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Datos de entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_resnet_small_ge2e` (este) | 2,24M | 381 locutores / 9.447 utterances (LibriSpeech + CN-Celeb2 + VoxCeleb1) | 16,79% (1-utt) / 12,57% (3-utt) en su benchmark controlado | Apache 2.0 | Hugging Face + GitHub FlaxSpeaker |
| ECAPA-TDNN (referencia publicada) | no disponible en el documento | VoxCeleb2-dev (5.994 locutores, ~1,1M utterances) | ~0,9% en VoxCeleb1-O | no disponible en el documento | no disponible en el documento |
| EfficientTDNN (<1M params, Wang et al.) | < 1M | no disponible en el documento | ~2% | no disponible en el documento | no disponible en el documento |

La comparación no es equivalente en condiciones: los sistemas de referencia entrenan con miles de locutores y el checkpoint aquí descrito con 381, por lo que los números no son directamente comparables. Los checkpoints "flagship" de FlaxSpeaker (6 modelos de datos completos en la colección principal) son alternativas más adecuadas para uso productivo.

## Limitaciones y advertencias
- Checkpoint de ablación: el propio autor indica que no es un modelo de producción; para uso productivo remite a los 6 flagships de la colección FlaxSpeaker.
- No es un producto oficialmente soportado por Google; es una reimplementación desde cero basada en papers públicos.
- EER absoluto alto (≈16,79% 1-utt) por diversidad limitada de locutores en entrenamiento; no debe usarse en aplicaciones reales de seguridad/autenticación sin reentrenamiento o validación extensa.
- No se documentan sesgos específicos. El corpus de entrenamiento mezcla inglés y chino y múltiples dominios, pero la composición exacta por dominio no se detalla.
- Riesgo de falsos positivos/negativos en verificación con audio corto, ruidoso o fuera de dominio; el frontend usa un VAD de energía y CMVN fijos.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor descarta el uso productivo de este checkpoint de ablación.
- Reproducibilidad sensible a recortes de audio (se verificó el fingerprint de paso 0 con recortes `U(90, 180)`; otros recortes cambian la pérdida inicial).
- No se documenta cuantización ni soporte en motores de inferencia de terceros (ONNX, GGUF, TensorRT), lo que complica el despliegue fuera de JAX/Flax.
- Frontend propio (`flaxspeaker.AudioFrontend`), no compatible con `AutoFeatureExtractor` de Hugging Face.
- No ofrece capacidades de texto, agentes, tool calling ni visión; no confundir con un LLM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_resnet_small_ge2e
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
