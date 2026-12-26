# wq2012/ls_mamba_small_ge2e

## Resumen

`ls_mamba_small_ge2e` es un modelo de extracción de embeddings de voz (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos clásicos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo recibe audio a 16 kHz, aplica un frontend de 80 Mel logarítmicos con VAD por energía y normalización CMVN, y produce un vector de 192 dimensiones que representa la identidad del hablante, utilizable para verificación (misma persona o no) mediante similitud coseno.

La arquitectura es una red neuronal basada en bloques Mamba (`mamba`, variante `small`) con pooling temporal atencional (`asp`) y entrenamiento con la pérdida GE2E softmax (centroides exactos leave-one-out). El checkpoint incluye 1.028.674 parámetros de inferencia (encoder y cabezas de scoring, excluyendo el clasificador usado solo en entrenamiento) y fue entrenado durante 2.400 pasos (~13,27 épocas) sobre 5.788 enunciados de LibriSpeech correspondientes a 232 hablantes, con semilla 42, en una estación de trabajo con CPU.

Es relevante ahora porque demuestra una alternativa ligera (<1,1 M de parámetros) y de código abierto en el ecosistema JAX/Flax para tareas de verificación e identificación de hablante, con licencia Apache 2.0 y pesos en SafeTensors. No obstante, el propio autor advierte de que se trata de un checkpoint de convergencia sobre un corpus pequeño y no de una reproducción a gran escala de los resultados de los papers citados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (`mamba`, variante `small`) con pooling temporal atencional (`asp`) |
| Parametros totales | 1.028.674 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; procesa recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (idioma del modelo no especificado; el corpus de entrenamiento es LibriSpeech en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`) y `config.json` |

## Arquitectura y entrenamiento

El modelo emplea un backbone Mamba de tamaño `small` seguido de un pooling temporal atencional (`asp`) que agrega la secuencia de estados en un único vector de 192 dimensiones. La pérdida de entrenamiento es GE2E softmax (Wan et al. 2018, ecuación 6) con centroides leave-one-out exactos, y la verificación se realiza con similitud coseno entre embeddings. El frontend de audio es propio de `flaxspeaker`: 80 bandas Mel en escala logarítmica natural a 16 kHz, VAD a nivel de frame basado en energía y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó durante 2.400 pasos de gradiente con lotes de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a ~13,27 épocas sobre 5.788 enunciados de LibriSpeech de 232 hablantes, con calentamiento de 240 pasos y semilla 42 en una CPU. Se usaron recortes variables `U(90, 180)` frames con máscara de validez exacta. La EER en dominio LibriSpeech evolucionó desde 21,50 % (1 enunciado) / 18,20 % (3 enunciados) en el paso 400 hasta 14,43 % (1 enunciado) / 10,40 % (3 enunciados) en el paso 2.400. La desviación estándar entre semillas 0-2 de la EER agrupada con 1 enunciado es de 0,08 a 0,41 puntos porcentuales, y el intervalo de confianza bootstrap al 95 % con 8.000 pruebas tiene una semianchura de ~0,8 %.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (comparación uno a uno) mediante similitud coseno.
- Identificación de hablante (comparación 1 a N) mediante búsqueda en un índice de embeddings.
- Métricas de evaluación soportadas: EER, minDCF y ROC-AUC.
- Soporte de audio con recortes de longitud variable (90 a 180 frames) mediante máscara de validez.
- Frontend de audio integrado con VAD por energía y CMVN.
- Uso como `feature-extraction` en la pipeline de Hugging Face.
- No dispone de tool calling, capacidades de agente, generación de texto, visión ni audio de salida.

## Casos de uso

- Verificación de hablante en aplicaciones de acceso: el modelo genera un embedding de 192 dimensiones del audio de entrada que se compara por similitud coseno con el embedding de referencia del usuario; la ventana de 90 a 180 frames permite verificar en fragmentos cortos de pocos segundos.
- Identificación de hablante en grabaciones de reuniones o llamadas: tras acumular embeddings de cada segmento de voz, se busca el más cercano en un índice de hablantes registrados para etiquetar quién habla.
- Investigación y benchmarking de pipelines de reconocimiento de hablante en JAX/Flax: el checkpoint sirve como línea base reproducible con configuración y métricas publicadas (`eval_results.json`) para comparar variantes de arquitectura (Mamba, TDNN, etc.) y de pérdida (GE2E, Dr-Vectors, PFAS).
- Enseñanza y experimentación con modelos Mamba aplicados a audio: al tener menos de 1,1 M de parámetros y entrenar en CPU, es viable reproducir el flujo completo de entrenamiento y evaluación en un entorno educativo.
- Preprocesado de datasets de voz para agrupación por hablante: los embeddings permiten agrupar o filtrar grabaciones no etiquetadas por identidad antes de entrenar otros modelos.
- Integración en prototipos de control de calidad de locutores: detección de locutores no esperados en un conjunto de audios mediante umbrales de similitud coseno ajustados a la tasa de falsos positivos aceptable.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluación en dominios acotados. La información disponible recoge la evolución en dominio LibriSpeech y una evaluación multi-dominio (1 y 3 enunciados, minDCF, ROC-AUC y subconjunto VoxCeleb1-O de 10 hablantes) en `eval_results.json`, aunque no se han detallado los valores numéricos de todos esos campos en la información proporcionada.

| Metrica | Valor |
|---|---|
| EER LibriSpeech, paso 400 (1-utt / 3-utt) | 21,50 % / 18,20 % |
| EER LibriSpeech, paso 2000 (1-utt / 3-utt) | 14,00 % / 10,50 % |
| EER LibriSpeech, paso 2400 final (1-utt / 3-utt) | 14,43 % / 10,40 % |
| EER Universal Pooled final (1-utt / 3-utt) | 21,38 % / 17,63 % |
| minDCF | No disponible en la información proporcionada |
| ROC-AUC | No disponible en la información proporcionada |
| VoxCeleb1-O subconjunto 10 hablantes | No disponible en la información proporcionada |

Como referencia orientativa, el autor cita que sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020) y sistemas con menos de 1 M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022). Estos valores no son comparables directamente con este checkpoint, entrenado sobre 232 hablantes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 dado el tamaño de 1,03 M de parámetros, más el búfer de audio y el frontend Mel.
- GPU recomendadas: cualquier GPU moderna (A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama de entrada) son suficientes; el modelo también se entrenó y evalúa en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, e incluso en CPU sin aceleración dedicada.
- Opciones de despliegue: la librería `flaxspeaker >= 0.9.0` (JAX/Flax) es la vía oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_mamba_small_ge2e` | 1.028.674 | Recortes de 90-180 frames a 16 kHz | 14,43 % (1-utt) / 10,40 % (3-utt) en LibriSpeech | Apache 2.0 | Hugging Face Hub y PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la información proporcionada | Audio a 16 kHz | ~0,9 % en VoxCeleb1-O (VoxCeleb2-dev) | No disponible en la información proporcionada | No disponible en la información proporcionada |
| EfficientTDNN (Wang et al., 2022) | <1 M | Audio a 16 kHz | ~2 % | No disponible en la información proporcionada | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint de convergencia sobre un corpus pequeño (232 hablantes, 5.788 enunciados): los EER absolutos están limitados por la diversidad de hablantes del entrenamiento y no son comparables con sistemas industriales entrenados con miles de hablantes.
- El autor indica explícitamente que no es un producto oficialmente soportado de Google y que la reproducción se hizo únicamente a partir de los papers publicados, sin código ni datos propietarios.
- El frontend de audio es específico de `flaxspeaker` (`AudioFrontend`) y no un `AutoFeatureExtractor` de Hugging Face; usar la pipeline estándar de HF sin la librería puede producir resultados incorrectos.
- Riesgo de degradación fuera de dominio: el entrenamiento es solo en LibriSpeech (inglés), por lo que el rendimiento en otros idiomas, canales o condiciones acústicas no está garantizado.
- La evaluación multi-dominio (incluido el subconjunto VoxCeleb1-O de 10 hablantes) se publica en `eval_results.json`, pero sus valores no se detallan en la información disponible; conviene revisar ese archivo antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se han publicado garantías de precisión ni de robustez en entornos adversos.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí de falsos positivos y falsos negativos en la verificación según el umbral de similitud coseno elegido.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_mamba_small_ge2e
- Colección FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP, Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
