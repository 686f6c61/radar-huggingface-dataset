# wq2012/univ_full_eres2conformer_large_pfas

## Resumen

`univ_full_eres2conformer_large_pfas` es un modelo de extracción de embeddings de voz (speaker verification/recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Implementa la arquitectura ERES2Conformer en su variante `large`, con pooling temporal híbrido PFAS y un objetivo de entrenamiento de Extended-Set Softmax combinado. El modelo transforma audio de 16 kHz en vectores de 1280 dimensiones que representan la identidad del hablante, y se utiliza para tareas de verificación (¿son la misma persona?) y reconocimiento (¿a quién pertenece esta voz?).

Con 42.051.884 parámetros totales en el checkpoint (41.979.244 parámetros de inferencia, excluyendo los clasificadores de entrenamiento) y un tamaño de repositorio de 0,3 GB, es un modelo de escala media que cabe en GPU de consumo con cuantización o en GPU de datacenter sin ella. El entrenamiento se realizó sobre un pool universal de 12.193 hablantes y 1.708.852 utterances limpias (VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h), sin solapamiento de hablantes con los conjuntos de evaluación.

Es relevante porque ofrece una reimplementación desde cero en JAX/Flax basada únicamente en papers publicados, con licencia Apache 2.0 y pesos en SafeTensors, lo que facilita su uso comercial y su integración en pipelines de audio. El autor lo etiqueta como checkpoint legacy de baseline dentro de su Ablation Zoo, pensado para comparaciones de paper y compatibilidad aguas abajo, no como flagship recomendado para nuevos despliegues.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ERES2Conformer (`large`), backbone tipo Conformer con pooling temporal `hybrid_pfas` |
| Parámetros totales | 42.051.884 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrada de audio con crops variables `U(168, 240)` frames durante entrenamiento |
| Tipos de cuantización | No disponible de forma explícita; pesos en SafeTensors y msgpack, admiten conversión a float16/bfloat16 |
| Idiomas soportados | No disponibles en metadatos; entrenado con corpus multilingües (VoxCeleb, CN-Celeb, LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (SafeTensors) y `flax_model.msgpack` (Flax Msgpack) |
| Dimensión de salida (embedding) | 1280 |
| Parámetros de inferencia (encoder + scoring head) | 41.979.244 |
| Frontend de audio | Mel de 80 dimensiones en escala logarítmica natural a 16.000 Hz + VAD por energía a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Scorer de verificación | Híbrido Cosine + PFAS-SN (`(1 - alpha)*cos + alpha*PFAS`, alpha = 0.4018; cosine 256-D + 8 claves x (32 + 96)) |
| Objetivo de entrenamiento | Extended-Set Softmax combinado (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit `-log N`) |
| Pasos / batch de entrenamiento | 24.000 pasos x 512 utterances (aprox. 7,19 épocas), seed 42 |
| Tamaño del repositorio | 0,3 GB |
| Librería | `flaxspeaker` |

## Arquitectura y entrenamiento

El modelo emplea un backbone ERES2Conformer de variante `large`, una arquitectura híbrida que combina bloques de atención y convoluciones dentro de un esquema tipo Conformer, orientada a capturar dependencias locales y globales en la señal de voz. Sobre las representaciones del encoder se aplica un pooling temporal `hybrid_pfas`, que combina una componente de similitud coseno de 256 dimensiones con un scorer PFAS-SN de 8 claves con proyecciones de 32 y 96 dimensiones. La salida final es un embedding de 1280 dimensiones.

El entrenamiento utilizó 24.000 pasos de gradiente con warmup de 400 pasos y batch de 512 utterances, sobre un pool universal de 12.193 hablantes y 1.708.852 utterances limpias procedentes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h. Los datos se expandieron mediante perturbación de velocidad en tres vías y aumentos MUSAN/RIR. El objetivo de pérdida es un Extended-Set Softmax combinado: 0,50 de row-softmax más 0,50 de extended-set con un desplazamiento de logit `-log N`, que no coincide exactamente con la formulación Eq. 2 del paper original. Los crops de entrenamiento fueron de longitud variable `U(168, 240)` frames con máscara de validez exacta, y la reproducibilidad se verificó mediante una huella de pérdida en el paso 0. No se menciona uso de RLHF ni DPO.

## Capacidades

- Extracción de embeddings de hablante de 1280 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (comparación 1:1) mediante scorer híbrido coseno + PFAS-SN.
- Reconocimiento de hablante (identificación 1:N) comparando embeddings contra una base de referencia.
- Detección de actividad de voz (VAD) integrada en el frontend de audio.
- Procesamiento multi-corpus y multilingüe gracias al entrenamiento con VoxCeleb, CN-Celeb y LibriSpeech.
- Compatibilidad con el ecosistema Flax/JAX y con la librería `flaxspeaker`.
- Soporte de tool calling / function calling: no disponible (el modelo no es un LLM).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no dispone de modo thinking, visión ni audio generativo; es un modelo discriminativo de representaciones de voz.

## Casos de uso

- Autenticación biométrica por voz: el modelo genera un embedding de 1280 dimensiones por utterance que se compara contra el perfil registrado del usuario mediante el scorer híbrido coseno + PFAS-SN, adecuado para sistemas de verificación 1:1 con latencia baja.
- Identificación de hablantes en grabaciones de reuniones: los embeddings se almacenan en una base vectorial y se recuperan por similitud coseno para atribuir segmentos a participantes conocidos.
- Diarización como etapa previa: aunque el modelo no diariza por sí solo, sus embeddings sirven de entrada a un paso de clustering que separa voces en una conversación multi-hablante.
- Control de calidad y detección de fraude en call centers: se compara la voz del interlocutor con el locutor esperado para detectar suplantaciones o llamadas no conformes en tiempo casi real.
- Indexación y búsqueda de archivos de audio: se precalculan embeddings de miles de horas de grabaciones y se permite recuperar segmentos de un mismo hablante por consulta vectorial.
- Investigación en reconocimiento de hablante: el checkpoint está etiquetado como baseline para comparaciones de paper, con métricas EER, minDCF y ROC-AUC y CIs bootstrap incluidas en `eval_results.json`, lo que facilita reproducir experimentos.
- Anonimización y análisis forense de audio: los embeddings permiten agrupar o distinguir hablantes en material de investigación sin exponer el contenido del audio.

## Benchmarks y rendimiento

El autor proporciona métricas de evaluación multi-dominio (EER con 1 y 3 utterances, minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O) en `eval_results.json`, así como un dato de variabilidad: la desviación típica de EER pooled con 1 utterance entre semillas 0-2 está entre 0,08 % y 0,41 % absoluto, con una半 anchura del intervalo bootstrap al 95 % (8.000 ensayos) de aproximadamente 0,8 %.

Sin embargo, la información disponible no transcribe los valores numéricos concretos de los benchmarks.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 170 MB (float16) y 340 MB (float32) para los pesos de 42 millones de parámetros activos, más el overhead de JAX/XLA y del frontend de audio (estimación típica de 1-2 GB en GPU con estado de ejecución).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; en datacenter, A100 o H100 para inferencia por lotes a gran escala; en estaciones de trabajo, RTX 4090, RTX 3090 o RTX A6000.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (RTX 3060 en adelante, incluso tarjetas de gama baja con 4-6 GB).
- Opciones de despliegue: el modelo está pensado para la librería `flaxspeaker` sobre JAX/Flax; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que están orientados a LLM. Para producción con Flax, el despliegue habitual sería un servicio Python con JAX compilado (jit) o exportación a ONNX (no documentada en la model card).
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se ejecutó en TPU en bfloat16, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / long. de entrada | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_large_pfas` | 42,05 M (total), 41,98 M (inferencia) | No disponible (crops de 168-240 frames en entrenamiento) | Apache 2.0 | Speaker verification / recognition | Hugging Face (repo propio) |
| `wq2012/univ_full_eres2conformer_base_diar` | No disponible en esta ficha | No disponible | Apache 2.0 | Speaker embeddings / diarización | Hugging Face (familia FlaxSpeaker) |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | No disponible en esta ficha | No disponible | Apache 2.0 | Speaker embeddings / diarización | Hugging Face (familia FlaxSpeaker) |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | No disponible en esta ficha | No disponible | Apache 2.0 | Speaker embeddings / diarización | Hugging Face (familia FlaxSpeaker) |

La comparativa se limita a la propia familia FlaxSpeaker porque la información disponible no incluye especificaciones de modelos de terceros. Según la model card, los tres checkpoints `base_diar`, `xl_diar_adapt` y `xl_vox2_diar` son los recomendados por el autor para nuevos despliegues, mientras que `univ_full_eres2conformer_large_pfas` queda en el Ablation Zoo como baseline.

## Limitaciones y advertencias

- Checkpoint legacy: el autor lo describe como baseline archivado en el Ablation Zoo y recomienda no usarlo en nuevos despliegues de producción, prefiriendo los seis flagships de la colección principal FlaxSpeaker.
- Riesgo de alucinación: en modelos discriminativos de embeddings, el riesgo más cercano es la confusión entre hablantes con voces similares o condiciones acústicas adversas; la métrica EER cuantifica este riesgo, pero los valores concretos no están disponibles en esta ficha.
- Sesgos conocidos: el entrenamiento se realizó sobre corpus públicos (VoxCeleb, CN-Celeb, LibriSpeech) que no representan de forma uniforme la población global; puede haber sesgo por acento, idioma, edad y género no cuantificado en la información disponible.
- Limitaciones de idioma: los idiomas soportados se marcan como "no disponibles"; el modelo se entrenó con corpus en inglés y chino principalmente, por lo que el rendimiento en otras lenguas no está garantizado.
- Restricciones de licencia: la licencia es Apache 2.0, lo que permite uso comercial con las condiciones habituales de atribución y notificación de cambios. No se indican restricciones adicionales en la información disponible.
- Frontend de audio específico: el preprocesado debe ser el `flaxspeaker.AudioFrontend` (Mel de 80 dimensiones en log natural @ 16 kHz, VAD por energía y CMVN), que no es equivalente a un `AutoFeatureExtractor` de Hugging Face; usar otro frontend degrada los resultados.
- Contexto y entrenamiento: el modelo no fue entrenado para más de los crops documentados y no hay soporte de modos conversacionales ni de contexto textual.
- La model card indica explícitamente que este no es un producto oficialmente soportado por Google, aunque el autor es `wq2012` y el proyecto se inspira en papers de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_large_pfas
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Checkpoint flagship recomendado: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Checkpoint flagship recomendado: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Checkpoint flagship recomendado: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper adicional citado en los tags: https://arxiv.org/abs/2612.45261
