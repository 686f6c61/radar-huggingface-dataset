# wq2012/ls_ecapa_tdnn_small_ge2e

## Resumen
`ls_ecapa_tdnn_small_ge2e` es un modelo de extracción de embeddings de hablante desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos clásicos de verificación de hablante (GE2E, Dr-Vectors, ATP y PFAS). Emite vectores de 192 dimensiones a partir de audio a 16 kHz y se utiliza para tareas de verificación e identificación de hablante mediante similitud coseno.

Se trata de un checkpoint pequeño (1.690.176 parámetros totales en el Hub, de los cuales 1.684.418 corresponden al encoder más la cabeza de scoring) entrenado íntegramente con LibriSpeech: 232 hablantes, 230.000 utterances y 2.400 pasos de entrenamiento (~13,27 épocas) en una estación de trabajo con CPU. Es, por tanto, un checkpoint de ablación controlada del FlaxSpeaker Ablation Zoo, no un modelo de producción entrenado a gran escala.

Su relevancia es metodológica: permite reproducir, con código y datos abiertos bajo licencia Apache 2.0, comparativas controladas de arquitecturas y funciones de pérdida en reconocimiento de hablante, con pesos en SafeTensors y despliegue en JAX, Flax o TFLite.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (backbone `ecapa_tdnn`, variante `small`) con pooling temporal ASP |
| Parametros totales | 1.690.176 (metadatos del Hub); 1.684.418 de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada no especificada en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el entrenamiento usa LibriSpeech, que es inglés, pero la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`); se menciona también TFLite en las etiquetas del repo |

## Arquitectura y entrenamiento
El modelo emplea un backbone ECAPA-TDNN de tamaño `small` con pooling temporal ASP, función de pérdida GE2E softmax (Wan et al. 2018, ecuación 6, con centroides leave-one-out exactos) y scoring por similitud coseno. La salida es un embedding de 192 dimensiones. El frontend de audio es propio de la librería FlaxSpeaker: Mel natural logarítmico de 80 dimensiones a 16.000 Hz, VAD por energía a nivel de frame y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó en JAX/Flax con semilla 42, 2.400 pasos de gradiente, batches de 32 utterances (8 hablantes x 4 utterances) y warmup de 240 pasos, sobre 5.788 utterances de LibriSpeech de 232 hablantes (~13,27 épocas). Se usaron recortes de longitud variable `U(90, 180)` frames con máscara de validez exacta. La EER en dominio LibriSpeech evolucionó desde 18,03 % (1 utterance) / 13,40 % (3 utterances) en el paso 400 hasta 11,37 % / 6,10 % en el paso 2.400; con pooling universal los valores finales son 20,05 % y 15,77 %. La desviación estándar entre semillas del EER agrupado a 1 utterance es de 0,08-0,41 puntos absolutos, con un intervalo de confianza bootstrap del 95 % de ~0,8 %.

## Capacidades
- Extracción de embeddings de hablante de 192 dimensiones (`feature-extraction`).
- Verificación de hablante 1:1 mediante similitud coseno.
- Identificación de hablante 1:N por comparación contra una galería de embeddings.
- Funcionamiento con audio a 16 kHz y frontend Mel de 80 dimensiones con VAD por energía.
- Evaluación con métricas EER, min-DCF y ROC-AUC.
- Inferencia en JAX/Flax y, según las etiquetas del repo, exportación a TFLite.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni razonamiento multilingüe.

## Casos de uso
- Verificación biométrica de voz en aplicaciones de acceso: comparar el embedding del audio entrante con el embedding de referencia del usuario mediante similitud coseno y aplicar un umbral calibrado con EER/min-DCF.
- Detección de locutor en grabaciones segmentadas: extraer un embedding por segmento y agrupar por similitud para diarización básica en audio de una sola pista.
- Control de calidad de datasets de voz: detectar inconsistencias de hablante en corpus etiquetados, útil en pipelines de curación de datos de entrenamiento.
- Prototipado académico de reconocimiento de hablante: punto de partida reproducible en JAX/Flax para comparar pérdidas (GE2E frente a PFAS o Dr-Vectors) con presupuesto de entrenamiento contenido.
- Autenticación de segunda factor en dispositivos con recursos limitados: modelos de menos de 2 millones de parámetros y exportación a TFLite facilitan ejecución en móviles y sistemas embebidos.
- Pruebas de regresión de pipelines de biometría de voz: el modelo sirve como referencia fija para validar cambios en el frontend de audio (VAD, CMVN, Mel) comparando embeddings y puntuaciones.
- Análisis forense de audio a pequeña escala: clasificación preliminar de voces entre candidatos conocidos en muestras cortas, siempre como apoyo y no como prueba concluyente.

## Benchmarks y rendimiento

| Modelo | Conjunto | EER 1-utt | EER 3-utt | Notas |
|---|---|---|---|---|
| `ls_ecapa_tdnn_small_ge2e` (final, paso 2400) | LibriSpeech, 232 hablantes | 11,37 % | 6,10 % | Pooling universal: 20,05 % / 15,77 % |
| `ls_ecapa_tdnn_small_ge2e` (paso 2000, codo) | LibriSpeech | 11,47 % | 6,70 % | — |
| `ls_ecapa_tdnn_small_ge2e` (paso 400) | LibriSpeech | 18,03 % | 13,40 % | — |
| ECAPA-TDNN publicado (referencia orientativa) | VoxCeleb1-O | ~0,9 % | — | Entrenado en VoxCeleb2-dev, 5.994 hablantes |
| Sistemas de menos de 1 M de parámetros (referencia) | VoxCeleb1-O | ~2 % | — | Wang et al., EfficientTDNN, 2022 |

Los datos de referencia para VoxCeleb provienen de la propia model card y corresponden a sistemas entrenados con corpus mucho mayores, por lo que no son comparables directamente con este checkpoint. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM: no disponible de forma explícita; por el tamaño del modelo (1,69 M de parámetros, repo de 0,1 GB) la inferencia cabe holgadamente en CPU y en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no disponibles; el autor entrenó y evaluó en una estación de trabajo con CPU, por lo que no se requiere GPU.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier tarjeta consumer con memoria suficiente; no hay datos publicados por el autor.
- Opciones de despliegue: librería `flaxspeaker` (PyPI) sobre JAX/Flax, exportación a TFLite y carga de pesos SafeTensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_ecapa_tdnn_small_ge2e` | 1,69 M | Embedding de 192 dim; audio 16 kHz | EER 11,37 % (1-utt) en LibriSpeech reducido | Apache 2.0 | Hugging Face y FlaxSpeaker (Zoo de ablaciones) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | Embedding de 192 dim | EER ~0,9 % en VoxCeleb1-O | Código original con licencia propia (no verificada) | Implementaciones en SpeechBrain y otros repositorios |
| EfficientTDNN (Wang et al., 2022) | Menos de 1 M | No disponible | EER ~2 % en VoxCeleb1-O | No disponible | No disponible |
| Flagships de FlaxSpeaker (6 modelos full-data) | No disponible | No disponible | No disponible | Apache 2.0 (según la licencia del proyecto) | Colección principal de FlaxSpeaker en Hugging Face |

La comparación no es directa: los sistemas published se evalúan sobre VoxCeleb1-O con corpus de entrenamiento de miles de hablantes, mientras que este checkpoint se entrena con 232 hablantes de LibriSpeech.

## Limitaciones y advertencias
- Entrenamiento con solo 232 hablantes y 5.788 utterances; la EER absoluta está acotada por la diversidad de hablantes en los datos.
- Es un checkpoint de ablación para tablas comparativas del paper, no un modelo de producción; el autor recomienda usar los seis modelos full-data de FlaxSpeaker para producción.
- Sesgo lingüístico: los datos de entrenamiento son LibriSpeech (inglés); no hay datos sobre rendimiento en otros idiomas.
- Riesgo de degradación con dominios de audio distintos (teléfono, ruido, canal de micrófono) no evaluados en la model card.
- No es un producto oficial de Google; la librería es una reimplementación desde cero basada en papers publicados.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`) y no un `AutoFeatureExtractor` de Hugging Face, por lo que no basta con cargar el modelo con APIs genéricas.
- Las métricas del frontend y del VAD forman parte del pipeline: cambios en el preprocesamiento alteran la similitud coseno y los umbrales de decisión.
- Licencia Apache 2.0, sin restricciones documentadas para uso comercial, pero sin garantías del autor y con la advertencia de no ser un producto soportado.
- No se documentan calibraciones de umbral para uso biométrico ni datos sobre falsos positivos por族群 de hablantes.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_small_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
- Referencia citada en la model card: https://arxiv.org/abs/2612.45261 (según las etiquetas del repositorio)
