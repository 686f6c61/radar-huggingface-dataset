# wq2012/ls_conformer_small_triplet

## Resumen

`wq2012/ls_conformer_small_triplet` es un modelo de extracción de embeddings de locutor (speaker embeddings) de 2.029.892 parámetros de inferencia, implementado en JAX/Flax y publicado por el autor wq2012 dentro del proyecto FlaxSpeaker. Su función es convertir fragmentos de audio en vectores de 192 dimensiones que permiten comparar voces mediante similitud coseno, lo que lo hace apto para verificación e identificación de locutor.

El modelo combina un backbone Conformer de configuración "small" con pooling temporal atento (ATP) y se entrena con una función de pérdida triplet. Se distribuye como checkpoint de ablación de la "Tier 1 Controlled Zoo" de FlaxSpeaker, entrenado sobre un subconjunto controlado de LibriSpeech (232 locutores, 5.788 utterances) durante 2.400 pasos (~13,27 épocas), no como un modelo de producción entrenado a gran escala.

Es relevante porque ejemplifica una reimplementación desde cero en JAX/Flax de algoritmos clásicos de reconocimiento de locutor (GE2E, Dr-Vectors, ATP, PFAS) utilizando únicamente artículos publicados, sin código ni datos propietarios, y sirve como referencia reproducible para comparaciones controladas dentro del benchmark de FlaxSpeaker. No está pensado como modelo de referencia frente a sistemas industriales entrenados con miles de locutores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parámetros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el entrenamiento usó recortes variables de 90 a 180 frames |
| Tipos de cuantización | No disponible (se distribuyen pesos en safetensors y msgpack; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (tarea independiente del idioma sobre audio; datos de entrenamiento solo en inglés, LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`), más `config.json` |
| Dimensión de salida del embedding | 192 |
| Objetivo de entrenamiento | Triplet |
| Scorer de verificación | Similitud coseno |
| Frontend de audio | Mel natural-log de 80 dimensiones a 16.000 Hz + VAD por energía a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face) |
| Librería | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de tamaño small seguido de un cabezal de pooling temporal atento (ATP), técnica adaptada de un artículo de identificación de idioma. La salida es un embedding de 192 dimensiones por utterance, que se compara con similitud coseno en tareas de verificación (scorer cosine). El diseño sigue las ideas de GE2E, Dr-Vectors, ATP y PFAS, reimplementadas desde cero en JAX/Flax a partir de los artículos publicados.

El entrenamiento se realizó con pérdida triplet, mini-batches de 32 utterances (8 locutores x 4 utterances), 2.400 pasos de gradiente (~13,27 épocas), warmup de 240 pasos, semilla 42 y margen de seguridad de 2 épocas sobre el conjunto de LibriSpeech de 232 locutores y 5.788 utterances. Se usaron recortes variables de 90 a 180 frames con máscara de validez exacta. No se documenta uso de RLHF ni DPO; el pipeline es supervisado con pérdida métrica.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de locutor (misma persona / persona distinta) mediante similitud coseno.
- Identificación de locutor comparando el embedding contra una galería de referencias.
- Evaluación con métricas EER, min-DCF y ROC-AUC.
- Soporte de procesado por utterances de longitud variable mediante recortes de 90 a 180 frames.
- No soporta tool calling, agentes, visión, audio-generativo ni razonamiento multi-paso: es un modelo de extracción de características.
- Capacidades multilingües no documentadas; el entrenamiento se limita a inglés (LibriSpeech).

## Casos de uso

- Verificación biométrica de voz en aplicaciones de control de acceso: el modelo genera un embedding de 192 dimensiones por muestra y se compara con similitud coseno frente al embedding de referencia del usuario, con umbrales ajustados a partir de los EER reportados.
- Identificación de hablante en grabaciones cortas: dado un audio de consulta, se extrae su embedding y se busca la coincidencia más cercana en una galería de locutores conocidos, útil en tareas de anonimización o transcripción diarizada.
- Diarización y agrupamiento de hablantes: los embeddings por segmento permiten agrupar turnos de conversación por locutor mediante clustering (por ejemplo, k-means sobre similitud coseno).
- Investigación reproducible en JAX/Flax: sirve como punto de partida para replicar experimentos de comparación controlada dentro del benchmark FlaxSpeaker, al estar entrenado con presupuesto y datos documentados.
- Evaluación comparativa de arquitecturas: al compartir configuración con otros checkpoints del Ablation Zoo, permite medir el efecto de cambiar pooling, función de pérdida o tamaño del backbone en un entorno controlado.
- Detección de fraude o suplantación en call centers: comparar el embedding de la llamada entrante con la plantilla del cliente registrado para señalar coincidencias anómalas.
- Docencia y prototipado de sistemas de reconocimiento de locutor: ilustra el flujo completo (frontend Mel + VAD + CMVN, Conformer, pooling ATP, pérdida triplet) con código abierto en JAX.

## Benchmarks y rendimiento

Datos reportados en la model card para LibriSpeech en dominio (el propio autor advierte que el modelo está entrenado sobre 232 locutores y no es comparable a sistemas entrenados en VoxCeleb2-dev):

| Etapa de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 23,47 % | 20,70 % |
| Paso 2000 | 18,93 % | 14,80 % |
| Paso 2400 (final) | 17,87 % | 14,20 % |
| Universal Pooled (final) | 24,15 % | 20,50 % |

El autor reporta además una desviación estándar entre semillas 0-2 de 0,08-0,41 % absoluto en EER pooled 1-utt, y un intervalo de confianza bootstrap del 95 % (8.000 ensayos) de ~0,8 %. Como referencia externa orientativa, el autor cita ~0,9 % EER de ECAPA-TDNN en VoxCeleb1-O (Desplanques et al., 2020) y ~2 % en sistemas sub-1M de EfficientTDNN (Wang et al., 2022), entrenados en corpus mucho mayores.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta de forma explícita; con 2.029.892 parámetros en precisión de 32 bits el tamaño de pesos es inferior a 10 MB, por lo que cabe holgadamente en cualquier GPU y también en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna (A100, H100, RTX 4090, RTX 3060) es sobrada. El propio autor indica que el entrenamiento se realizó en una estación de trabajo con CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en Raspberry Pi o entornos sin GPU mediante JAX/CPU.
- Opciones de despliegue: la librería flaxspeaker en JAX/Flax; los pesos en safetensors son portables a otros entornos, pero la model card indica que el frontend de audio (Mel + VAD + CMVN) forma parte de `flaxspeaker.AudioFrontend` y no es un `AutoFeatureExtractor` estándar de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo.
- Latencia y throughput estimados: no disponibles. La inferencia depende del backend JAX/CPU y del número y duración de los utterances.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_conformer_small_triplet` | 2.029.892 inferencia | Recortes de 90-180 frames, 16 kHz | LibriSpeech (232 locutores, 5.788 utterances) | Apache 2.0 | Hugging Face (41 descargas, 0 likes) |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20-22 M típicos | Utterance completo a 16 kHz | VoxCeleb2-dev | Código abierto según el artículo | Implementaciones en SpeechBrain y otros |
| EfficientTDNN (Wang et al., 2022) | <1 M | Utterance completo a 16 kHz | VoxCeleb2-dev | Según artículo | Repositorios de terceros |
| Otros checkpoints del FlaxSpeaker Ablation Zoo | Variable por modelo | 90-180 frames | Corpus controlado | Apache 2.0 | Hugging Face (colección de 55 modelos) |

Las cifras de parámetros de ECAPA-TDNN y EfficientTDNN proceden de la información citada en la model card y de las referencias bibliográficas indicadas; no se dispone de comparativas directas de los checkpoints de FlaxSpeaker con dichos sistemas en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- El checkpoint es una ablación de paper entrenada sobre un subconjunto controlado (232 locutores, 5.788 utterances); no es un modelo de producción ni un sistema de referencia a gran escala.
- Los EER en dominio (17,87 % 1-utt y 14,20 % 3-utt) son muy superiores a los de sistemas industriales entrenados en miles de locutores (~0,9-2 % en VoxCeleb1-O); no debe usarse como sustituto de un modelo comercial en tareas sensibles.
- No se documentan datos de sesgo ni evaluación de equidad por edad, género, acento o etnia.
- Riesgo de alucinación no aplica en sentido generativo, pero el modelo puede producir embeddings poco discriminativos fuera de la distribución de LibriSpeech (ruido, árabe, otros idiomas, canales telefónicos).
- El frontend de audio no es un `AutoFeatureExtractor` estándar de Hugging Face; para reproducir las métricas hay que usar `flaxspeaker.AudioFrontend` con Mel logarítmico de 80 dimensiones, VAD y CMVN.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara explícitamente que no es un producto oficialmente soportado por Google.
- La reproducibilidad depende de la semilla 42 y de los recortes variables U(90, 180); el propio autor documenta una huella de pérdida del paso 0 (0,0828) para verificar la coincidencia con el pipeline actual.
- Los resultados de EER y bootstrap CI proceden del autor y no se ha replicado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_triplet
- Colección FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal de FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete en PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP, Attentive Temporal Pooling for Conformer-based Streaming Language Identification: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
