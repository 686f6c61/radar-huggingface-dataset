# wq2012/ls_conformer_tiny_ge2e

## Resumen

`ls_conformer_tiny_ge2e` es un modelo de incrustación de locutor (speaker embedding) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de los algoritmos publicados de reconocimiento de locutor (GE2E, Dr-Vectors, ATP y PFAS). Su función es extraer vectores de 128 dimensiones que representan la identidad de un hablante a partir de audio, permitiendo tareas de verificación (¿son la misma persona?) e identificación (¿a quién corresponde esta voz?).

El modelo combina un backbone Conformer de tamaño "tiny" con pooling temporal atento (ATP) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos. La puntuación de verificación se realiza por similitud coseno. El checkpoint cuenta con 693.126 parámetros de inferencia (encoder más cabeza de scoring) y consume audio a 16 kHz con un frontend específico de 80 dimensiones log-Mel, VAD por energía de trama y CMVN, que no es un `AutoFeatureExtractor` estándar de Hugging Face.

Es relevante ahora por su valor metodológico: se trata de un checkpoint de ablación entrenado en un corpus controlado y pequeño (LibriSpeech, 232 locutores, 5.788 enunciados, 2.400 pasos, ~13,27 épocas), pensado para comparaciones relativas controladas dentro del zoo de ablaciones de FlaxSpeaker, no como modelo de producción. Está publicado con licencia Apache 2.0 y formato de pesos SafeTensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante tiny) con pooling temporal ATP |
| Parametros totales | 693.126 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio a 16 kHz; entrenado con recortes variables de 90-180 tramas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (corpus de entrenamiento en inglés, LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |
| Dimension de la representacion de salida | 128 |
| Objetivo de entrenamiento | GE2E softmax (centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | 80-dim log-Mel natural a 16.000 Hz + VAD por energia de trama + CMVN |
| Libreria | flaxspeaker (PyPI) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de talla tiny, una arquitectura que combina capas convolucionales y mecanismos de auto-atención para capturar dependencias locales y globales en secuencias de audio. Sobre la salida del encoder se aplica un pooling temporal atento (ATP, repurposed de un paper de identificación de idioma) que agrega las representaciones a lo largo del tiempo en un vector de 128 dimensiones. La función de pérdida es GE2E softmax con centroides leave-one-out exactos, según la formulación de Wan et al. (2018, Eq. 6).

El entrenamiento se realizó sobre LibriSpeech únicamente: 5.788 enunciados de 232 locutores (hasta 25 enunciados por locutor), con mini-batches de 32 enunciados (8 locutores × 4 enunciados), 2.400 pasos de gradiente (~13,27 épocas), warmup de 240 pasos, semilla 42 y un margen de seguridad de 2 épocas (`S_safe = X + 2`), todo en una estación de trabajo con CPU. Los recortes de audio fueron de longitud variable entre 90 y 180 tramas con máscara de validez exacta. No se mencionan fases de RLHF ni DPO.

## Capacidades

- Extracción de incrustaciones de locutor de 128 dimensiones a partir de audio a 16 kHz.
- Verificación de locutor (speaker verification) mediante similitud coseno entre embeddings.
- Reconocimiento/identificación de locutor (speaker recognition) comparando contra un conjunto de referencia.
- Funciona como modelo de `feature-extraction` en el pipeline de Hugging Face.
- Soporta procesamiento de audio de longitud variable (entrenado con recortes de 90-180 tramas y máscara de validez).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Verificación de identidad en acceso por voz: comparar el embedding de una locución corta con el vector de referencia del usuario mediante similitud coseno; el modelo está entrenado para discriminar entre locutores con centroides GE2E.
- Agrupación y diarización de grabaciones pequeñas: extraer embeddings por segmento y agrupar por distancia coseno para separar voces en reuniones o entrevistas de pocos participantes.
- Validación de calidad de datasets de voz: detectar si dos conjuntos de audios del mismo supuesto locutor son coherentes, útil en pipelines de curación de datos.
- Reproducibilidad de ablaciones metodológicas: servir como checkpoint controlado para comparar frente a otras variantes del zoo (distintos backbones, pooling o losses) entrenados en el mismo corpus reducido.
- Investigación en JAX/Flax: punto de partida ligero (menos de 700.000 parámetros) para experimentar con integración de `flaxspeaker`, modificación de cabezas de scoring o entrenamiento desde cero en corpus propios.
- Pruebas unitarias y de integración: por su tamaño reducido y bajo coste, sirve para validar el frontend de audio (log-Mel + VAD + CMVN) y la tubería de extracción de embeddings en entornos de CI sin GPU.
- Estimación de umbrales de verificación en perfil de idioma inglés: calibrar métricas EER y min-DCF en conjuntos de test ingleses pequeños.

## Benchmarks y rendimiento

La model card reporta métricas de EER en LibriSpeech in-domain a lo largo del entrenamiento. Se presentan los valores citados en la información disponible; no se dispone de resultados de otros benchmarks estándar (VoxCeleb1-O, CN-Celeb, etc.) en la información proporcionada.

| Etapa | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 18,80 % | 14,80 % |
| Paso 2000 (rodilla) | 11,13 % | 5,30 % |
| Paso 2400 (final) | 11,07 % | 6,30 % |
| Pooled final universal | 19,76 % | 15,73 % |

Adicionalmente, la model card indica que la desviación estándar entre semillas (0-2) del EER pooled 1-utt es de 0,08-0,41 puntos absolutos, y que el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. También cita como referencia (no como resultado de este modelo) que sistemas ECAPA-TDNN publicados sobre VoxCeleb2-dev alcanzan ~0,9 % de EER en VoxCeleb1-O completo y que sistemas con menos de 1 M de parámetros rondan el ~2 %, cifras no comparables directamente con este checkpoint por la diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja al tratarse de un modelo de ~0,69 M de parámetros; cabe con holgura en CPU y en cualquier GPU con memoria disponible (no se aporta una cifra de VRAM medida en la información).
- GPU recomendadas: no se especifican en la información; el modelo fue entrenado en una estación de trabajo con CPU, lo que indica que la inferencia puede ejecutarse enteramente en CPU.
- Aptitud para GPU de consumo: sí, prácticamente cualquier GPU de consumo y también sin GPU.
- Opciones de despliegue: la librería de referencia es `flaxspeaker` (JAX/Flax); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de embeddings de audio).
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Longitud de audio | Corpus de entrenamiento | EER VoxCeleb1-O | Licencia | Notas |
|---|---|---|---|---|---|---|
| `wq2012/ls_conformer_tiny_ge2e` | 693.126 | No disponible (recortes 90-180 tramas) | LibriSpeech (232 locutores, 5.788 enunciados) | No disponible | Apache 2.0 | Checkpoint de ablación; inferencia en CPU viable |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible | No disponible | VoxCeleb2-dev (~1,1 M enunciados, 5.994 locutores) | ~0,9 % (referencia citada) | No disponible en la información | Sistema de producción estándar |
| EfficientTDNN (Wang et al., 2022) | < 1 M | No disponible | VoxCeleb2-dev implícito | ~2 % (referencia citada) | No disponible en la información | Sistema sub-1M de parámetros comparable en orden de magnitud al modelo de la ficha |

La comparación directa de rendimiento no es significativa: este checkpoint está entrenado en un corpus mucho más pequeño (232 locutores frente a ~6.000) y está destinado a comparaciones relativas dentro del zoo de ablaciones de FlaxSpeaker.

## Limitaciones y advertencias

- No es un producto oficial soportado de Google; la model card lo declara explícitamente.
- Checkpoint de ablación entrenado sobre un subconjunto controlado (232 locutores, ≤25 enunciados/locutor), no para uso en producción.
- EER in-domain elevado (11,07 % 1-utt, 6,30 % 3-utt) comparado con sistemas entrenados sobre VoxCeleb2-dev; el rendimiento fuera de dominio (otros idiomas, micrófonos, condiciones acústicas) no se ha evaluado en la información disponible.
- El frontend de audio es específico (`flaxspeaker.AudioFrontend`): 80-dim log-Mel natural a 16 kHz, VAD por energía de trama y CMVN. No es un `AutoFeatureExtractor` estándar, por lo que integrar el modelo fuera de la librería `flaxspeaker` requiere replicar exactamente este preprocesado.
- Los pesos `w` y `b` de GE2E y las cabezas de scoring son parte del archivo de pesos; los clasificadores usados solo en entrenamiento están excluidos del recuento de 693.126 parámetros de inferencia.
- Idiomas soportados: no disponibles explícitamente; el corpus de entrenamiento (LibriSpeech) es en inglés, por lo que el comportamiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación: no aplica de forma directa por ser un modelo de embeddings; el riesgo correspondiente es la asignación incorrecta de locutor en condiciones fuera de dominio.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, si bien el propio autor desaconseja producción por las limitaciones de entrenamiento.
- El tamaño del repo se registra como 0,0 GB, coherente con un modelo de menos de 1 M de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_tiny_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
