# wq2012/ls_conformer_small_dr_vectors

## Resumen

`ls_conformer_small_dr_vectors` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Se trata de una reimplementación desde cero en JAX/Flax de algoritmos clásicos de verificación de hablante (GE2E, Dr-Vectors, ATP y PFAS), pensada como checkpoint de ablación para tablas comparativas de un artículo académico. Genera un vector de 192 dimensiones por utterance de audio que permite comparar si dos grabaciones pertenecen al mismo hablante mediante similitud coseno.

El modelo emplea un backbone Conformer de tamaño "small" con pooling temporal atento (ATP), entrenado con una variante de Extended-Set Softmax y puntuación Dr-Vector. Con 2.088.007 parámetros de inferencia y un repositorio de apenas 0,1 GB, es un modelo muy ligero, adecuado para experimentación rápida incluso en CPU. Su relevancia es metodológica: ofrece una referencia reproducible y abierta para estudiar ablaciones de arquitectura de speaker recognition, aunque no está destinado a producción ni a compararse con sistemas entrenados a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small, encoder) + pooling temporal ATP + cabeza de scoring Dr-Vector |
| Parametros totales | 2.088.007 (encoder + cabeza de scoring; excluye pesos del clasificador usados solo en entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: audio a 16 kHz con recortes variables de 90-180 frames durante entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (entrenamiento únicamente con LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (JAX/Flax, librería `flaxspeaker`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Conformer (convolución + self-attention) en configuración "small", diseñada como encoder de características de audio. Sobre las representaciones del encoder se aplica un pooling temporal atento (ATP, *Attentive Temporal Pooling*), inspirado en un paper de identificación de idioma, que resume las activaciones en un vector único de 192 dimensiones. La puntuación de verificación usa una variante reducida de Dr-Vectors: sin partición base/side-info, con capas ocultas (128, 64) ReLU + LayerNorm y un peso residual fijo de 0,25.

El entrenamiento empleó exclusivamente LibriSpeech (232 hablantes, 5.788 utterances), con recortes variables de audio de 90-180 frames, VAD por energía a nivel de frame y CMVN, y una función de pérdida de tipo Extended-Set Softmax blendada (50 % row-softmax + 50 % extended-set con desplazamiento -log N). Se realizaron 2.400 pasos de gradiente con mini-batches de 32 utterances (8 hablantes × 4 utterances), equivalentes a ~13,27 épocas, con semilla 42 y sobre estación de trabajo CPU. El EER in-domain evolucionó de 23,73 % / 21,50 % (1-utt / 3-utt, paso 400) a 13,20 % / 8,90 % (paso 2400). El modelo es un checkpoint de ablación convergido sobre un corpus pequeño, no una reproducción a gran escala de los papers de referencia.

## Capacidades

- Extracción de embeddings de hablante (192 dimensiones) a partir de audio mono a 16 kHz.
- Verificación y reconocimiento de hablante mediante similitud entre embeddings.
- Scoring comparativo de pares de grabaciones con la cabeza Dr-Vector.
- Procesamiento de audio con VAD por energía y CMVN integradas en el frontend (80-dim log-Mel).
- Soporte multiturno por petición: el modelo es de una sola pasada por utterance, no es generativo.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingües no disponibles: entrenado solo con LibriSpeech (inglés).

## Casos de uso

- Validación reproduccible de ablaciones de arquitectura: comparar esta configuración Conformer small frente a otras variantes del zoo de ablación (55 modelos) bajo el mismo pipeline y datos LibriSpeech, para aislar el efecto de cada componente.
- Prototipado académico de speaker verification: servir como línea base ligera para experimentos de tesis donde no se requiere state-of-the-art, sino un baseline honesto y bien documentado.
- Benchmark de librería `flaxspeaker`: emitir embeddings de referencia y verificar que cambios de código del framework no alteran resultados (test de regresión mediante huellas de step-0 y métricas archivadas).
- Pipeline de diarización preliminar: segmentos de audio agrupados por similitud de embeddings para separar hablantes en grabaciones cortas, en entornos de laboratorio.
- Verificación biométrica experimental: integrar el modelo en demos de autenticación por voz con umbral ajustable, asumiendo que la precisión es limitada por el reducido número de hablantes de entrenamiento.
- Educación y transferencia de aprendizaje: usar los 2 M parámetros como base preentrenada y ajustar en corpus pequeños propios para estudiar *fine-tuning* en JAX/Flax.

## Benchmarks y rendimiento

Resultados in-domain sobre LibriSpeech (según la model card):

| Métrica | 1-utt (paso 2400) | 3-utt (paso 2400) | Universal Pooled (1-utt / 3-utt) |
|---|---|---|---|
| EER in-domain | 13,20 % | 8,90 % | 21,40 % / 16,93 % |

Evolución durante entrenamiento: paso 400 → 23,73 % / 21,50 %; paso 2000 (rodilla) → 13,87 % / 8,50 %; paso 2400 → 13,20 % / 8,90 %. La desviación estándar entre semillas 0-2 en 1-utt EER es de 0,08-0,41 % absoluto, con un intervalo de confianza bootstrap del 95 % de ~0,8 % (8.000 ensayos).

Referencia externa citada en la model card: sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas sub-1M alcanzan ~2 % (Wang et al., 2022). Los checkpoints aquí publicados no son comparables a estos sistemas por la diferencia en corpus de entrenamiento (232 vs ~6.000 hablantes).

## Requisitos de hardware

- VRAM estimada para inferencia: <1 GB incluso en FP32; en CPU la huella es mínima (~8 MB de pesos en FP32).
- GPU recomendadas: no requiere GPU; una RTX 4090 o A100 es innecesaria salvo para procesar lotes masivos.
- Cabe en consumer GPU: sí, en cualquier GPU con más de 1 GB de VRAM; también en CPU sin aceleración.
- Opciones de despliegue: `flaxspeaker` (PyPI), inferencia directa en JAX/Flax; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI por no ser un modelo generativo.
- Latencia y throughput: no disponibles explícitamente; con 2 M de parámetros la latencia por utterance es del orden de milisegundos en CPU y microsegundos por lote en GPU, aunque esto no está medido en la documentación del modelo.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Corpus de entrenamiento | EER (LibriSpeech in-domain) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Este modelo** (`ls_conformer_small_dr_vectors`) | Conformer small + ATP + Dr-Vector | 2.088.007 | LibriSpeech (232 hablantes, 5.788 utts) | 13,20 % 1-utt / 8,90 % 3-utt | Apache 2.0 | Hugging Face + GitHub + PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | TDNN + SE + attentive stat pooling | ~20-80 M (típico) | VoxCeleb2-dev (5.994 hablantes, ~1,1M utts) | No comparable (corpus distinto) | Varía | Implementaciones en varias librerías (speechbrain, etc.) |
| EfficientTDNN sub-1M (Wang et al., 2022) | TDNN eficiente | <1 M | VoxCeleb2-dev | ~2 % (VoxCeleb1-O) | No disponible | No disponible |
| Otras variantes del FlaxSpeaker Ablation Zoo | Conformer/otras configuraciones | ~2 M | Mismo conjunto controlado | Varias, ver zoo | Apache 2.0 | Colección HF (55 modelos) |

## Limitaciones y advertencias

- Modelo de ablación, no de producción: entrenado sobre 232 hablantes y 5.788 utterances, no comparable a sistemas industriales.
- Alto EER in-domain (13,20 % en 1-utt) y aún mayor en escenarios pooled (21,40 %): insuficiente para uso real en verificación biométrica.
- Sesgos de corpus: solo LibriSpeech (inglés, condiciones acústicas homogéneas); el rendimiento fuera de dominio o en otros idiomas no está caracterizado.
- Riesgo de sobreajuste a las condiciones del corpus; validación externa recomendada antes de cualquier uso.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor advierte que no es un producto oficial de Google.
- No es un modelo generativo ni soporta agentes, tool calling ni APIs conversacionales.
- El checkpoint se distribuye en JAX/Flax; integraciones con ecosistemas PyTorch/ONNX no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_dr_vectors
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper del modelo (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
