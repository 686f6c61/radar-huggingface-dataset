# wq2012/cn_conformer_small_dr_vectors

## Resumen
`cn_conformer_small_dr_vectors` es un checkpoint de extraccion de embeddings de hablante (speaker embeddings) implementado en JAX/Flax mediante la libreria `flaxspeaker`, del autor wq2012. Se trata de un modelo de arquitectura Conformer de tamano "small" que produce vectores de 192 dimensiones, pensado para tareas de verificacion e identificacion de hablante. Emplea pooling temporal atencional (ATP) y un objetivo de entrenamiento de Extended-Set Softmax, con una cabeza de scoring variante reducida de Dr-Vector (PFAS-like) para la verificacion.

Es relevante no tanto por su rendimiento absoluto como por ser un checkpoint de ablacion: pertenece al FlaxSpeaker Ablation Zoo, una familia de 55 modelos entrenados de forma controlada para tablas comparativas de un paper. El propio autor advierte que fue entrenado con un presupuesto muy reducido (1.600 pasos, ~17,60 epocas sobre 2.909 utterances de 119 hablantes de CN-Celeb2) en una estacion de trabajo con CPU, por lo que sus EER (en torno al 20-25% en CN-Celeb2) son propios de un benchmark de corpus pequeno y no de un sistema listo para produccion. Con 2,08 millones de parametros de inferencia y pesos en safetensors, es un modelo ligero y facil de reproducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (tamano small) con pooling temporal ATP (Attentive Temporal Pooling) |
| Parametros totales | 2.088.007 (metadatos Hub; incluye encoder + cabeza de scoring, excluye el clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable, crops U(90, 180) frames en entrenamiento; ventana completa Mel de 80 dimensiones a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/quantizadas publicadas) |
| Idiomas soportados | no disponibles (pero entrenado solo con CN-Celeb2, corpus chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `flaxspeaker`, JAX/Flax) |

## Arquitectura y entrenamiento
El modelo usa un backbone Conformer de tamano small que procesa caracteristicas Mel de 80 dimensiones en logaritmo natural a 16 kHz, con VAD a nivel de frame basado en energia y CMVN. Sobre la secuencia del encoder aplica un pooling temporal atencional (ATP, originalmente propuesto para identificacion de idioma) que agrega los frames en un vector de hablante de 192 dimensiones. El entrenamiento usa Extended-Set Softmax en una variante de FlaxSpeaker (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit -log N, distinta a la Eq. 2 del paper), y para verificacion una cabeza Dr-Vector reducida (sin reparto base/side-info, MLP oculta de (128, 64) con ReLU + LayerNorm y peso residual fijo de 0,25).

El presupuesto de entrenamiento es minimo: 1.600 pasos de gradiente con batch de 32 utterances (8 hablantes x 4 utterances), equivaliendo a ~17,60 epocas sobre 2.909 utterances de 119 hablantes de CN-Celeb2, con semilla 42. Se uso un margen de seguridad de S_safe = X + 2 epocas y warmup de 160 pasos, todo sobre una estacion de trabajo con CPU. Los crops de entrenamiento fueron variables U(90, 180) frames con mascara de validez exacta. No se reporta RLHF, DPO ni ajuste posterior. El autor indico que la curva de EER en CN-Celeb2 llego a una meseta (rodilla en el paso 1400); la desviacion estandar entre semillas 0-2 para EER pooled 1-utt es de 0,08-0,41 puntos porcentuales y el intervalo de confianza bootstrap del 95% con 8.000 ensayos tiene semiancho ~0,8%. Este modelo es una reimplementacion desde cero de algoritmos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP, PFAS) a partir de solo los papers publicados, sin codigo ni datos propietarios.

## Capacidades
- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio (pipeline `feature-extraction`).
- Verificacion de hablante (comparacion de embeddings via scoring Dr-Vector / coseno) y reconocimiento de hablante (identificacion en diccionario abierto).
- Metricas soportadas: EER, minDCF y ROC-AUC.
- Soporte de audio a 16 kHz con frontend Mel de 80 dimensiones y VAD internos.
- Capacidad multilingue: no disponible (entrenado solo con CN-Celeb2, corpus de habla china).
- Capacidades de texto, codigo, vision o tool calling: no aplica (modelo de audio).

## Casos de uso
- Extraccion de embeddings para un sistema de identificacion de hablante en investigacion: se usaria para generar vectores de 192 dims y alimentar un clasificador o comparador en experiments controlados; es adecuado como baseline reproducer de la familia FlaxSpeaker.
- Verificacion de hablante en aplicaciones de control de acceso interno en un entorno acotado: comparando embeddings de dos grabaciones mediante la cabeza Dr-Vector (no apto para produccion abierta por el limitado EER de corpus pequeno).
- Reproduccion de tablas de ablacion: sirve como checkpoint de Tier 1 para comparar arquitecturas (Conformer small vs otras) dentro del mismo zoo, ya que el entrenamiento es reproducible (semilla 42).
- Prototipos de agrupacion de hablantes (diarizacion) sobre audio corto: los embeddings permiten clustering en investigacion de segmentacion de reuniones o podcasts, si bien el modelo no esta entrenado para ello.
- Evaluacion comparativa de metodos de scoring: al incluir la cabeza Dr-Vector, se puede estudiar el efecto de distintas funciones de scoring sobre un mismo embedding.
- Investigacion en modelos ligeros de speaker recognition (<2,1M parametros): util para estudiar el impacto de arquitecturas pequeñas en tareas de audio con recursos limitados, como se documenta en la model card.

## Benchmarks y rendimiento
En la informacion disponible se reportan resultados solo dentro del propio benchmark (CN-Celeb2), a lo largo de la trayectoria de entrenamiento:

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 24,60% | 21,90% |
| Paso 1400 (rodilla) | 25,10% | 20,70% |
| Paso 1600 (final) | 24,53% | 20,80% |
| Pooled final | 28,91% | 25,57% |

No se han publicado resultados de benchmarks externos (VoxCeleb1-O, CN-Celeb1, etc.) en la informacion disponible. La model card proporciona referencias orientativas de la literatura: sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9% EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas sub-1M de parametros ~2% (Wang et al., EfficientTDNN, 2022); el modelo aqui descrito no es comparable por el reducido corpus de entrenamiento.

## Requisitos de hardware
- VRAM estimada: tienen muy poco peso en memoria (repo de 0,1 GB, 2,08M parametros); inferencia en CPU factible sin problema.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090, A100, H100); en la practica la arquitectura no necesita GPU dedicada.
- Cabe en GPU consumer: si, en practicamente todas las consumer GPU actuales e incluso en CPU.
- Opciones de despliegue: libreria `flaxspeaker` (PyPI) sobre JAX/Flax; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no es un LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una estacion de trabajo con CPU, lo que sugiere coste bajo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_conformer_small_dr_vectors` (este) | 2,09M (encoder + scorer) | Crop variable U(90, 180) frames | ~20,8% (3-utt) / 24,5% (1-utt) en CN-Celeb2 | apache-2.0 | HF, repo FlaxSpeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | ~6-14M | no disponible | ~0,9% en VoxCeleb1-O (VoxCeleb2-dev) | no disponible | implementaciones publicas |
| EfficientTDNN (Wang et al., 2022) | <1M | no disponible | ~2% en VoxCeleb1-O | no disponible | paper |
| Checkpoints del resto del FlaxSpeaker Ablation Zoo | variable | variable | variable (benchmark controlado) | apache-2.0 | HF |

Cualquier comparacion directa esta limitada por la diferencia de corpus de entrenamiento: los modelos citados se entrenan en VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances) mientras este se entrena en un pool de 119 hablantes.

## Limitaciones y advertencias
- EER elevado (en torno al 20-25% en 1/3-utt) y limitado por la diversidad de hablantes del set de entrenamiento (119); no usar como sistema de produccion ni como comparacion con SOTA.
- Sesgos: entrenado solo con CN-Celeb2 (habla china), por lo que el rendimiento en otros idiomas o acentos no esta caracterizado.
- Riesgo de sobreajuste al dominio CN-Celeb2 y degradacion fuera del dominio; no se ofrecen resultados cross-domain.
- Licencia apache-2.0 permite uso comercial, pero el autor declara que "no es un producto soportado oficialmente por Google" y que es una reimplementacion basada solo en papers.
- No es una reproduccion a gran escala de los resultados de los papers citados; se diseñó para comparaciones relativas dentro del propio benchmark.
- No hay versiones cuantizadas publicadas ni soporte documentado en motores de inferencia de proposito general.
- El repo es de 0,1 GB, con pesos safetensors; la ausencia de datos de latencia/throughput impide garantias de produccion.
- Advertencia importante: puede haber derivas entre los pesos liberados y el pipeline actual (la model card documenta que la configuracion usa crops variables U(90,180) y mascara de validez exacta; el fingerprint step-0 se verifico pero conviene confirmar la coherencia de la config al evaluar).

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_dr_vectors
- FlaxSpeaker Ablation Zoo (coleccion): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- FlaxSpeaker Collection principal: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper principal (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
