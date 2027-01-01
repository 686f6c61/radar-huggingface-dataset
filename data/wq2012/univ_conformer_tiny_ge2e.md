# wq2012/univ_conformer_tiny_ge2e

## Resumen
`univ_conformer_tiny_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Su función es convertir un fragmento de audio de voz en un vector de 128 dimensiones que representa la identidad del hablante, lo que permite tareas de verificación e identificación de hablante mediante similitud coseno. Está implementado desde cero en JAX/Flax, sin código ni datos propietarios, a partir de los algoritmos publicados en los papers GE2E, Dr-Vectors, ATP y PFAS.

El modelo combina un backbone Conformer de tamaño "tiny" con pooling temporal atencional (ATP) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos. Con 693.126 parámetros de inferencia (encoder más cabeza de scoring), es un checkpoint muy pequeño pensado para comparativas controladas de ablación dentro del zoo de FlaxSpeaker, no para producción a gran escala.

Es relevante ahora como referencia reproducible y ligera para experimentos de reconocimiento de hablante en entornos con recursos limitados (incluso CPU), y como ejemplo de reimplementación abierta en JAX de algoritmos clásicos de speaker verification bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante tiny) con pooling temporal atencional (ATP) |
| Parametros totales | 693.126 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable; entrenado con recortes de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo agnóstico al idioma, orientado a identidad de hablante) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (y `flax_model.msgpack`) |
| Dimension de salida (embedding) | 128 |
| Objetivo de entrenamiento | GE2E softmax (centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN (no es un `AutoFeatureExtractor` de Hugging Face) |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento
El modelo usa un backbone Conformer de tamaño tiny con pooling temporal atencional (ATP, adaptado del paper de identificación de idioma arXiv:2202.12163) y una cabeza de scoring con objetivo GE2E softmax (Wan et al., 2018, Eq. 6), que calcula centroides leave-one-out exactos por hablante. La verificación se realiza por similitud coseno sobre embeddings de 128 dimensiones. El frontend de audio aplica Mel log-natural de 80 dimensiones a 16 kHz, VAD por energía a nivel de frame y normalización CMVN.

El entrenamiento se realizó sobre un pool controlado de tres dominios (LibriSpeech + CN-Celeb2 + VoxCeleb1) con 381 hablantes y 9.447 enunciados, durante 4.600 pasos de gradiente con batches de 32 enunciados (8 hablantes x 4 enunciados), equivalentes a ~15,58 épocas, con semilla 42 y warmup de 460 pasos. Se usaron recortes de longitud variable U(90, 180) frames con máscara de validez exacta. El EER pooled universal evolucionó de 25,04% (1-utt) / 21,43% (3-utt) en el paso 400 a 16,93% / 13,03% en el paso 4600 (convergencia). La desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41% absoluto, y el intervalo de confianza bootstrap del 95% con 8.000 ensayos tiene una semianchura de ~0,8%.

## Capacidades
- Extracción de embeddings de hablante de 128 dimensiones a partir de audio de voz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) por comparación de embeddings contra una galería.
- Procesamiento de audio de longitud variable (entrenado con recortes de 90 a 180 frames).
- Agrupación y diarización básica de hablantes (clustering sobre embeddings).
- Funciona sobre audio de múltiples dominios (inglés y chino, según los datasets de entrenamiento).
- Capacidad de ejecución en CPU (entrenado en una estación de trabajo CPU).
- No dispone de tool calling, generación de texto, visión ni modos de razonamiento.

## Casos de uso
- Verificación biométrica de voz en aplicaciones de acceso: comparar el embedding de una locución de prueba contra el embedding de referencia del usuario mediante similitud coseno, adecuado por el tamaño reducido del modelo (693.126 parámetros) y la salida compacta de 128 dimensiones.
- Detección de suplantación en centros de atención telefónica: extraer embeddings de cada llamada y comprobar la coherencia con el cliente registrado, aprovechando el bajo coste de inferencia en CPU.
- Agrupación de grabaciones por hablante en corpus de investigación: generar embeddings de cada segmento y aplicar clustering para separar voces sin etiquetar.
- Diarización ligera en entornos embebidos: segmentar audio con VAD y asignar cada segmento al hablante más cercano en espacio coseno, viable en dispositivos sin GPU.
- Benchmarking reproducible de arquitecturas de hablante: usar el checkpoint como referencia controlada en tablas de ablación dentro del zoo de FlaxSpeaker, con métricas EER, minDCF y ROC-AUC.
- Prototipado de sistemas de autenticación de voz en investigación: validar pipelines completos (frontend Mel + VAD + CMVN + Conformer + GE2E) antes de escalar a modelos de mayor tamaño.
- Filtrado de datos de audio multilingüe: identificar y eliminar duplicados de un mismo hablante en datasets de entrenamiento de ASR o TTS.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden al propio entrenamiento del checkpoint (no comparativas externas):

| Metrica | 1-utt EER | 3-utt EER |
|---|---|---|
| Paso 400 | 25,04% | 21,43% |
| Paso 4000 | 17,34% | 13,07% |
| Paso 4600 (final) | 16,93% | 13,03% |

Referencias orientativas citadas por el autor: sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9% EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas con menos de 1M de parámetros ~2% (Wang et al., EfficientTDNN, 2022). El checkpoint aquí descrito se entrenó sobre 381 hablantes (<=25 enunciados/hablante), no sobre VoxCeleb2-dev (5.994 hablantes, ~1,1M enunciados), por lo que los EER absolutos no son comparables con modelos industriales.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB; con 693.126 parámetros el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier RTX (por ejemplo RTX 4090) o GPU de datacenter (A100, H100) ejecuta la inferencia sin cuello de botella por memoria.
- Cabe en GPU consumer: sí, en todas las GPU actuales; también en CPU (el checkpoint se entrenó en una estación de trabajo CPU).
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax) desde PyPI; pesos en safetensors y msgpack; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_tiny_ge2e | 693.126 | audio de longitud variable (recortes 90-180 frames) | 16,93% (1-utt) / 13,03% (3-utt) en split controlado de 381 hablantes | Apache 2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | no disponible | ~0,9% en VoxCeleb1-O completo | no disponible | referencia de paper |
| EfficientTDNN (Wang et al., 2022) | <1M | no disponible | ~2% | no disponible | referencia de paper |

Nota: los EER no son directamente comparables porque los conjuntos de evaluación y entrenamiento difieren (381 hablantes frente a VoxCeleb2-dev con 5.994 hablantes).

## Limitaciones y advertencias
- Checkpoint de ablación: entrenado sobre un subconjunto controlado de 381 hablantes y 9.447 enunciados; no es una reproducción a gran escala de los resultados de los papers citados.
- EER absolutos elevados (16,93% en 1-utt) en comparación con sistemas industriales entrenados con miles de hablantes; no debe usarse como modelo de producción para verificación de hablante.
- Sesgos potenciales derivados de la composición del dataset de entrenamiento (LibriSpeech, CN-Celeb2, VoxCeleb1), que puede no representar la diversidad de acentos, edades o condiciones acústicas reales.
- No es un producto oficialmente soportado por Google; es una reimplementación desde cero en JAX/Flax.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, por lo que la integración requiere usar `flaxspeaker.AudioFrontend` con la configuración exacta (80 Mel log-natural a 16 kHz, VAD por energía, CMVN).
- El modelo está orientado a identidad de hablante, no a transcripción ni a generación de texto; no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos/negativos en la verificación cuando las condiciones acústicas difieren de las de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte explícitamente de que este checkpoint no está pensado para producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_tiny_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (pooling temporal atencional): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper de referencia adicional citado en tags: https://arxiv.org/abs/2612.45261
