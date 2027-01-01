# wq2012/ls_conformer_small_pfas_ge2e

## Resumen

`ls_conformer_small_pfas_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) de 2,16 millones de parámetros, desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Combina un backbone Conformer de tamano "small" con pooling temporal PFAS (Parameter-Free Attentive Scoring) y se entrena con una objetivo GE2E softmax sobre la matriz de verificacion enrollment-test. El modelo está implementado desde cero en JAX/Flax, sin código ni datos propietarios, a partir de los papers de GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642).

Su función es producir un vector de 640 dimensiones por segmento de audio que permite tareas de verificacion e identificacion de hablante (speaker verification y speaker recognition). El checkpoint publicado es un ablation checkpoint de la "Tier 1 Controlled Zoo": se ha entrenado hasta convergencia (2.400 pasos, ~13,27 epocas) sobre un subconjunto controlado de LibriSpeech con 232 hablantes y 5.788 utterances, con semilla 42, en una estacion de trabajo CPU.

Es relevante ahora porque permite comparativas relativas reproducibles dentro del banco de pruebas FlaxSpeaker y sirve como referencia ligera (0,1 GB de repositorio) para pipelines de audio en entornos con recursos muy limitados. No está pensado como modelo state-of-the-art: los propios autores advierten que los EER absolutos están acotados por la baja diversidad de hablantes del corpus de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (backbone, variante small) + pooling temporal PFAS (PFAS-SN) + objetivo GE2E softmax |
| Parámetros totales | 2.162.187 (codificador + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con recortes variables de U(90, 180) frames y máscara de validez exacta) |
| Tipos de cuantización | No disponible (pesos en safetensors; el repo no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (entrenado en LibriSpeech, audio en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería flaxspeaker, framework JAX/Flax) |
| Dimensión de salida (embedding) | 640 |
| Pipeline | feature-extraction |
| Datasets de entrenamiento | LibriSpeech (entrenamiento: 232 hablantes, 5.788 utterances); CN-Celeb y VoxCeleb declarados como datasets asociados |
| Métricas | EER, min-DCF, ROC-AUC |
| Tamaño del repositorio | 0,1 GB |
| Descargas / likes | 61 descargas, 0 likes |

## Arquitectura y entrenamiento

El codificador es un Conformer de variante small, seguido de un mecanismo de pooling temporal PFAS-SN (extensión de FlaxSpeaker sobre PFAS: atención de frames `shared_nonlinear` con 4 claves de 32 y 128 dimensiones, más un ancla global ATP, según las ecuaciones 5-7 del paper de PFAS). El objetivo de entrenamiento es GE2E softmax aplicado sobre la matriz de test vs. enrollment con partición par/impar (split-batch), en lugar de centroides leave-one-out, porque el scoring no es coseno. El frontend de audio es Mel en escala logarítmica natural de 80 dimensiones a 16 kHz, con VAD a nivel de frame basado en energía y CMVN.

El entrenamiento consistió en 2.400 pasos de gradiente con mini-batches de 32 utterances (8 hablantes x 4 utterances), es decir, ~13,27 épocas sobre las 5.788 utterances de LibriSpeech (232 hablantes), con warmup de 240 pasos y margen de seguridad de 2 épocas (`S_safe = X + 2 epochs`), semilla 42 y ejecución en CPU. La pérdida de entrenamiento y el EER de validación alcanzaron la meseta de convergencia sobre este split abierto de 232 hablantes (<= 25 utterances por hablante). No se reporta RLHF ni DPO, al no ser un modelo generativo. La huella de pérdida en el paso 0 (2,1126) coincide con recortes variables U(90, 180), que es el pipeline por defecto de la versión publicada (`variable_length_training: true`). La desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % (8.000 pruebas) tiene una semi-amplitud de ~0,8 %.

Las diferencias frente a los papers originales son explícitas: los experimentos de los artículos se ejecutaron en infraestructura y datos internos de Google, no con esta librería, y este checkpoint es una reproducción a pequeña escala sobre un corpus controlado, no una reproducción a gran escala.

## Capacidades

- Extracción de embeddings de hablante de 640 dimensiones por segmento de audio.
- Verificación de hablante (1:1) mediante comparación de embeddings; niveles de EER reportados para el dominio LibriSpeech.
- Identificación de hablante (1:N) agrupando utterances por similitud de embeddings.
- Scoring no coseno con PFAS-SN: atención de frames `shared_nonlinear` de 4 claves (32 + 128) más ancla global ATP.
- Condiciones de comparación 1-utt y 3-utt reportadas en la tarjeta del modelo.
- Frontend de audio con Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD por energía por frame y CMVN.
- Sin capacidades de generación de texto, visión, tool calling ni agentes: la salida es un vector de características.
- Precisión reproducible: el repositorio publica huellas de paso 0 (`step0_fingerprints.json`) y resultados de semilla/control (`r2_seed_and_control_results.json`).

## Casos de uso

- Verificación biométrica de voz en sistemas internos de baja criticidad: el modelo produce un embedding de 640 dimensiones que se compara con el vector de enrollment, con EER in-domain de ~11,6 % (1-utt) y ~9,2 % (3-utt) en el split de 232 hablantes. Es adecuado cuando se requiere un modelo de 2,16 M de parámetros que quepa en CPU.
- Autenticación de llamadas en entornos de contact center: permite añadir una comprobación de voz en paralelo al flujo normal; con 3 utterances de enrollment se reduce el EER al ~9,2 %, un punto de partida útil para marcar casos sospechosos para revisión humana.
- Segmentación y agrupación de diarización ligeras: agrupar segmentos de una reunión por similitud de embeddings en un clúster de 232 hablantes o menos, como paso previo a un modelo de diarización completo.
- Reproducción de tablas de ablación en investigación: el checkpoint forma parte de la FlaxSpeaker Ablation Zoo (55 modelos) y permite comparaciones controladas de backbone (conformer small), pooling (PFAS) y objetivo (GE2E softmax) manteniendo fijos datos, semilla y presupuesto de entrenamiento.
- Pruebas de regresión de pipelines de audio en CI: con 0,1 GB de repositorio y ejecución en CPU, sirve para validar que un cambio en el frontend (Mel, VAD, CMVN) o en el código JAX no altera las métricas de referencia.
- Detección de patrones de reutilización de voz en datasets de investigación: al ser Apache 2.0 y estar entrenado solo con LibriSpeech, se puede desplegar en pipelines de auditoría de corpus de audio con hablantes acotados.
- Benchmark interno de nuevos modelos de speaker recognition: se usa como línea base de baja capacidad (2,16 M parámetros) frente a modelos de decenas de millones de parámetros en el mismo corpus de prueba.

## Benchmarks y rendimiento

Datos extraídos de la tarjeta del modelo (EER in-domain sobre LibriSpeech, evolución de la trayectoria de entrenamiento):

| Checkpoint / paso | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 20,27 % | 18,80 % |
| Paso 2.000 (knee) | 12,10 % | 8,00 % |
| Paso 2.400 (final) | 11,60 % | 9,20 % |
| Universal Pooled final | 20,57 % | 17,70 % |

Referencias de orientación citadas en la tarjeta (no comparables directamente, por diferencias de corpus):

| Sistema | Datos de entrenamiento | EER reportado |
|---|---|---|
| ECAPA-TDNN | VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances) | ~0,9 % en VoxCeleb1-O completo |
| EfficientTDNN (<1 M parámetros) | VoxCeleb2-dev | ~2 % |
| `ls_conformer_small_pfas_ge2e` | LibriSpeech (232 hablantes, 5.788 utterances) | 11,60 % (1-utt) / 9,20 % (3-utt), in-domain |

Incertidumbre publicada: desviación estándar entre semillas 0-2 de 0,08-0,41 % absoluto en el EER pooled 1-utt; CI bootstrap al 95 % (8.000 pruebas) de ~±0,8 %. No hay resultados de MMLU, HumanEval ni GSM8K al no ser un modelo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2.162.187 parámetros y pesos en safetensors (repo de 0,1 GB), el modelo cabe con holgura en cualquier GPU consumer; en fp32 ocupa menos de 10 MB de pesos, por lo que el consumo real vendrá del framework JAX y de los buffers de audio.
- GPU recomendadas: ninguna específica. Al estar implementado en JAX/Flax, se puede ejecutar en CPU (el propio entrenamiento se hizo en CPU) y en cualquier GPU compatible con JAX (por ejemplo, RTX 4090, A100, H100), aunque el modelo no necesita aceleración para ser viable.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, y también en CPU.
- Opciones de despliegue: librería `flaxspeaker` (PyPI) con runtime JAX/Flax, pesos safetensors. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Rendimiento (EER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_pfas_ge2e` | 2,16 M | Recortes U(90, 180) frames; 16 kHz, Mel 80 | 11,60 % (1-utt) / 9,20 % (3-utt) in-domain sobre 232 hablantes | Apache 2.0 | Hugging Face (`wq2012`), PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la información | No disponible | ~0,9 % en VoxCeleb1-O completo | No disponible | No disponible (implementaciones de terceros) |
| EfficientTDNN (Wang et al., 2022) | < 1 M | No disponible | ~2 % | No disponible | No disponible |
| Otros checkpoints de FlaxSpeaker Ablation Zoo | Variables (55 modelos) | Corpus controlado de 381 hablantes | Comparativas relativas publicadas en el zoo | Apache 2.0 (según la colección) | Hugging Face (colección `wq2012`) |

La comparación directa con ECAPA-TDNN o EfficientTDNN no es válida en términos absolutos: esos modelos se entrenan con VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances), mientras que este checkpoint usa 232 hablantes y 5.788 utterances.

## Limitaciones y advertencias

- Es un checkpoint de ablación de la "Tier 1 Controlled Zoo", no un modelo de producción: la propia tarjeta remite a los 6 modelos full-data de la colección principal de FlaxSpeaker para uso productivo.
- El EER absoluto está acotado por la diversidad de hablantes del entrenamiento (232 hablantes, <= 25 utterances por hablante); el Universal Pooled final es de 20,57 % (1-utt) y 17,70 % (3-utt).
- Sesgo de dominio e idioma: entrenado exclusivamente con LibriSpeech en inglés; el rendimiento fuera de ese dominio (otros idiomas, canales telefónicos, ruido real) no se ha evaluado. CN-Celeb y VoxCeleb aparecen como datasets asociados, pero el entrenamiento declarado es solo LibriSpeech.
- No es un producto oficial de Google; la librería y los pesos son una reimplementación desde cero basada solo en papers publicados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución y aviso habituales; no se listan restricciones adicionales de uso.
- Caveat de reproducibilidad: el checkpoint se entrenó con recortes variables U(90, 180); usar recortes fijos de 180 frames produce una huella de pérdida distinta en el paso 0 (2,02 frente a 2,1126).
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento de múltiples pasos; su salida es siempre un embedding de 640 dimensiones.
- La cuantización y los formatos alternativos de pesos no están documentados, lo que limita el despliegue en runtimes ajenos a JAX/Flax.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_pfas_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper del modelo (tag de la tarjeta): https://arxiv.org/abs/2612.45261
