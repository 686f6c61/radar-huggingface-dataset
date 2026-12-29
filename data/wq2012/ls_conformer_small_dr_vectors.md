# wq2012/ls_conformer_small_dr_vectors

## Resumen
`ls_conformer_small_dr_vectors` es un modelo de extracción de características (embeddings de locutor) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Se trata de un backbone Conformer de tamaño "small" con pooling temporal ATP y una variante reducida de Dr-Vectors como cabeza de verificación, implementado desde cero en JAX/Flax a partir de los papers GE2E, Dr-Vectors, ATP y PFAS. Produce representaciones de 192 dimensiones para tareas de verificación e identificación de hablante a partir de audio a 16 kHz.

El modelo resuelve el problema de obtener embeddings de locutor comparables mediante una puntuación de verificación entrenable, sin depender de código propietario. Con 2.088.007 parámetros de inferencia (encoder más cabeza de scoring, excluyendo los pesos de clasificación solo de entrenamiento), está pensado para entornos con recursos limitados y para comparaciones controladas dentro del benchmark FlaxSpeaker.

Es relevante ahora porque el autor lo publica como checkpoint de ablación (Tier 1 Controlled Zoo), entrenado sobre un subconjunto controlado de LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos (~13,27 épocas), con seed 42. No es una reproducción a gran escala de los resultados de los papers ni un modelo de producción: su utilidad principal es la comparación relativa y el estudio reproducible de arquitecturas y funciones de pérdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer "small" con pooling temporal ATP (Attentive Temporal Pooling) y cabeza de scoring Dr-Vector reducida |
| Parametros totales | 2.088.007 (encoder + cabeza de scoring; excluye los pesos de clasificación solo de entrenamiento) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como ventana fija; trabaja con recortes variables de 90 a 180 frames en entrenamiento y audio a 16 kHz con frontend Mel de 80 dimensiones |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | No disponible (etiqueta de idiomas no disponible en el Hub; entrenado con LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (JAX/Flax); repositorio de 0,1 GB |

## Arquitectura y entrenamiento
El modelo usa un backbone Conformer de tamaño pequeño implementado en JAX/Flax, con un frontend de audio de 80 dimensiones Mel en escala logarítmica natural a 16 kHz, VAD por energía a nivel de frame y CMVN. Sobre las salidas del encoder aplica un pooling temporal atento (ATP), tomado de un paper de identificación de idioma, y una variante reducida de Dr-Vector como cabeza de verificación: sin división base/side-info, con capas ocultas de (128, 64), activación ReLU, LayerNorm y peso residual fijo de 0,25. La representación de salida tiene 192 dimensiones.

El objetivo de entrenamiento es un Blended Extended-Set Softmax de FlaxSpeaker (0,50 de row-softmax más 0,50 de extended-set con un desplazamiento de logit de -log N), que no coincide con la ecuación 2 del paper original. El entrenamiento se realizó únicamente con LibriSpeech (232 hablantes, 5.788 enunciados), durante 2.400 pasos con batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 13,27 épocas, con warmup de 240 pasos y seed 42, en una estación de trabajo con CPU. Los recortes son variables entre 90 y 180 frames con máscara de validez exacta; el archivo `config.json` distribuido indica `variable_length_training: true`. No se documenta uso de RLHF ni DPO.

## Capacidades
- Extracción de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de locutor (misma persona o no) mediante la cabeza de scoring Dr-Vector incluida.
- Identificación de locutor mediante comparación de embeddings (clasificación por similitud con registros de referencia).
- Puntuación de decisión con score residual entrenable en lugar de similitud coseno directa.
- Métricas de evaluación soportadas en el proyecto: EER, min-DCF y ROC-AUC.
- No es un modelo generativo: no produce texto, código, matemáticas ni diálogo.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Multilingüismo no disponible: el entrenamiento se limita a LibriSpeech en inglés.

## Casos de uso
- Verificación de identidad en llamadas telefónicas: extraer el embedding del audio entrante y compararlo con el registrado por el usuario usando la cabeza Dr-Vector para decidir si aceptar o rechazar la llamada.
- Autenticación biométrica de voz en aplicaciones internas de baja criticidad: con 2,09 millones de parámetros y frontend Mel a 16 kHz, cabe en dispositivos de borde y permite una primera barrera de verificación.
- Buenas prácticas de investigación en reconocimiento de hablante: el checkpoint permite reproducir las tablas de ablación del zoo FlaxSpeaker y comparar arquitecturas (Conformer small frente a alternatives) con presupuesto controlado.
- Detección de duplicados y agrupación de grabaciones: generar embeddings de un archivo de audios y aplicar clustering para agrupar fragmentos del mismo hablante en corpus de investigación.
- Control de calidad de datasets de voz: comprobar que las etiquetas de hablante de un corpus coinciden con los embeddings extraídos, detectando errores de anotación en conjuntos pequeños.
- Prototipado de diarización ligera: segmentar audio en turnos, extraer un embedding por segmento y agrupar turnos por similitud para construir un diarizador mínimo en entornos con pocos recursos.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a métricas de EER en el dominio de LibriSpeech a lo largo del entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, VoxCeleb1-O completo) en la información disponible.

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 23,73 % | 21,50 % |
| Paso 2000 (rodilla) | 13,87 % | 8,50 % |
| Paso 2400 (final) | 13,20 % | 8,90 % |
| Pooled universal final | 21,40 % | 16,93 % |

Para orientación, la model card cita que sistemas ECAPA-TDNN publicados y entrenados con VoxCeleb2-dev alcanzan aproximadamente 0,9 % EER en VoxCeleb1-O completo, y sistemas de menos de un millón de parámetros alrededor del 2 %; el autor aclara que este checkpoint no es equiparable a esos sistemas porque se entrenó sobre 232 hablantes frente a los 5.994 de VoxCeleb2-dev. La desviación estándar entre seeds 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo bootstrap del 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 2.088.007 parámetros en fp32 el peso ocupa aproximadamente 8 MB, por lo que la memoria dominante será la de las activaciones y el pipeline de audio.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU de consumo es suficiente. El autor indica que el entrenamiento se hizo en una estación de trabajo con CPU.
- Cabe en GPU de consumo: sí, con amplio margen, incluyendo GPUs integradas o inferencia en CPU.
- Opciones de despliegue: la librería oficial es `flaxspeaker` (JAX/Flax); los pesos están en safetensors. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_dr_vectors` | 2.088.007 | Audio 16 kHz Mel 80, recortes variables 90-180 frames | 13,20 % 1-utt / 8,90 % 3-utt (LibriSpeech, 232 hablantes) | Apache 2.0 | Hugging Face, repo de 0,1 GB |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la información | Embeddings de locutor, VoxCeleb | ~0,9 % en VoxCeleb1-O | No disponible | Publicado en paper |
| EfficientTDNN (Wang et al., 2022) | < 1 M | Embeddings de locutor | ~2 % | No disponible | Publicado en paper |

La comparación no es directa: los sistemas de referencia se entrenaron con corpus de miles de hablantes, mientras que este checkpoint se entrenó sobre 232 hablantes de LibriSpeech. Para comparaciones técnicas, el autor remite a los 55 modelos del FlaxSpeaker Ablation Zoo, entrenados bajo el mismo protocolo.

## Limitaciones y advertencias
- No es un producto oficialmente soportado por Google; es una reimplementación desde cero en JAX/Flax basada en papers publicados.
- Es un checkpoint de ablación (Tier 1 Controlled Zoo) entrenado sobre un subconjunto pequeño: no debe usarse como modelo de producción. Para producción, el autor remite a los seis modelos full-data de la colección principal de FlaxSpeaker.
- El EER absoluto está limitado por la diversidad de hablantes del entrenamiento (232 hablantes con hasta 25 enunciados cada uno); no es comparable con sistemas entrenados en VoxCeleb2-dev.
- El objetivo de pérdida es una variante de FlaxSpeaker (0,50 row-softmax + 0,50 extended-set con desplazamiento -log N) que no coincide con la ecuación 2 del paper original de Extended-Set Softmax.
- Los experimentos de los papers de origen se ejecutaron en infraestructura y datos internos de Google, no con esta librería.
- La cabeza Dr-Vector es una variante reducida: sin división base/side-info y con peso residual fijo de 0,25, por lo que no reproduce el diseño completo del paper.
- Riesgo de alucinación no aplica en sentido literal al no ser generativo, pero el modelo puede producir embeddings poco discriminativos fuera del dominio de entrenamiento (inglés de lectura de LibriSpeech), lo que aumenta falsos positivos y falsos negativos en otros acentos, idiomas o condiciones de ruido.
- El idioma de entrenamiento es inglés; no se documenta soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor advierte que el checkpoint no está pensado para producción por su presupuesto de entrenamiento reducido.
- Los recortes de entrenamiento son de 90 a 180 frames con máscara de validez exacta; evaluaciones con longitudes fuera de ese rango pueden degradar las métricas.
- La variabilidad entre seeds (0,08-0,41 % absoluto en EER pooled 1-utt) y el intervalo bootstrap (±0,8 % a 95 %) deben considerarse al interpretar diferencias pequeñas entre modelos del zoo.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_dr_vectors
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
