# wokler/Muse-Glimmer-1.5-30B-Wokeler-Audio-V1.0

## Resumen

Muse-Glimmer-1.5-30B-Wokeler-Audio-V1.0 es un adaptador de audio publicado por el usuario wokler en Hugging Face, diseñado específicamente para acoplarse al espacio de embeddings de 6.656 dimensiones del LLM OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. No es un modelo de lenguaje completo, sino un proyector de audio de triple codificador junto con cabezas de clasificación multitarea y un cabezal de embeddings para identificación de hablantes no vistos.

El componente principal ocupa 288,7 MiB y combina tres codificadores congelados (Whisper-large-v3, AST-AudioSet y WavLM-base-plus) que producen representaciones de audio a 50 Hz; el proyector las reduce a 12,5 Hz y las mapea a 6.656 dimensiones mediante una pila de capas lineales con GELU y RMSNorm. El modelo se ejecuta de forma independiente con aproximadamente 2,3 GB de VRAM (sin cargar el LLM) y clasifica efectos de sonido, géneros musicales, género del hablante, emociones vocales, etiquetas vocales y realiza identificación de hablantes en modo few-shot.

Su relevancia radica en que propone una alternativa al ajuste LoRA del LLM para tareas de audio: según el autor, la inyección directa del proyector en el LLM degradaba las métricas de clasificación (55% en GTZAN, 30% en ESC-50), mientras que el checkpoint independiente de proyector y cabezas alcanza mejores resultados sin afectar al comportamiento del LLM. El proyecto es experimental, con V1.1 anunciada pero no publicada, y no cuenta con descargas ni interacciones registradas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de audio de triple codificador (Whisper-large-v3 + AST-AudioSet + WavLM-base-plus congelados) con cabezas de clasificación multitarea y embedding de hablante |
| Parametros totales | No disponible (el proyector pesa 280,13 MiB y las cabezas 8,59 MiB en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin límite de 30 s: procesa audio de duración arbitraria en fragmentos de ≤30 s concatenados en CPU con VRAM constante |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt: projector_pretrain.pt, aux_pretrain.pt) |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, openai/whisper-large-v3, MIT/ast-finetuned-audioset-10-10-0.4593, microsoft/wavlm-base-plus |
| Pipeline | audio-classification |
| Frecuencia de representación | 50 Hz en codificadores; 12,5 Hz tras frame stacking k=4 |
| Dimensión de salida | 6.656 dimensiones (espacio del LLM objetivo) + embedding de hablante de 256 dimensiones L2-normalizado |

## Arquitectura y entrenamiento

El sistema combina tres codificadores congelados que se descargan automáticamente de Hugging Face (~3,88 GB en total): Whisper-large-v3 (1280 dimensiones a 50 Hz, Apache-2.0) para habla, prosodia y acentos; AST-AudioSet (768 dimensiones a 50 Hz, BSD-3-Clause) para música, efectos de sonido e instrumentos; y WavLM-base-plus (768 dimensiones a 50 Hz) para identidad del hablante y timbre. La salida concatenada de 2816 dimensiones pasa por un proceso de estandarización, un frame stack de k=4 (que reduce la tasa a 12,5 Hz), RMSNorm, una capa Linear(11264, 4096) con GELU, otra Linear(4096, 6656), y una RMSNorm multiplicada por exp(log_scale). Las cabezas auxiliares AuxHeadsV3 aplican LayerNorm(6656) y generan las predicciones de clasificación más un embedding de hablante de 256 dimensiones.

No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. El autor menciona que V1.1 incluirá más datos de entrenamiento. El checkpoint publicado corresponde a `stage1_pretrain`. No se menciona el uso de RLHF o DPO, dado que no es un modelo generativo.

## Capacidades

- Clasificación de 50 clases de efectos de sonido (ESC-50)
- Clasificación de 10 géneros musicales (GTZAN)
- Identificación del género del hablante (2 clases)
- Reconocimiento de 8 emociones vocales, incluyendo datos de MELD TV
- Etiquetado multi-etiqueta de 10 etiquetas vocales adultas consentidas
- Identificación few-shot de hablantes no vistos (2-way y 3-way) mediante comparación de embeddings
- Verificación de hablantes en modo open-set con umbral de coseno
- Procesamiento de audio de duración arbitraria sin límite de 30 s
- No incluye ASR: el autor recomienda emparejarlo con Whisper-large-v3 para transcripción literal
- No incluye tool calling ni razonamiento multi-paso (no es un LLM)

## Casos de uso

- Moderación de contenido de audio en plataformas: el modelo puede clasificar fragmentos de audio en 50 categorías de efectos de sonido y 10 etiquetas vocales adultas para detectar contenido sensible, procesando archivos de cualquier duración en fragmentos de 30 s con VRAM constante.
- Indexado y búsqueda de archivos de audio: mediante los embeddings de hablante de 256 dimensiones y las clasificaciones de género y emoción, se pueden construir índices de búsqueda por similitud para bibliotecas de podcast o grabaciones.
- Identificación de hablantes en reuniones o entrevistas: con clips de referencia de cada participante, el modelo puede asignar fragmentos de audio a hablantes conocidos (few-shot) sin necesidad de reentrenamiento.
- Análisis de emociones en centros de llamadas: la clasificación de 8 emociones vocales permite generar métricas de satisfacción o estrés en grabaciones de atención al cliente, emparejando el resultado con transcripciones de Whisper.
- Clasificación musical para sistemas de recomendación: la predicción de 10 géneros sobre fragmentos de audio permite etiquetar automáticamente catálogos musicales antes de alimentar un motor de recomendación.
- Detección de eventos sonoros en vigilancia o monitorización ambiental: la clasificación de 50 clases de ESC-50 puede usarse para detectar sonidos de alarma, roturas, tráfico u otros eventos en streams de audio continuos.
- Investigación en procesamiento de audio: el proyector puede servir como extractor de características de 6.656 dimensiones para experimentos que requieran representaciones ricas de audio en el espacio de un LLM.

## Benchmarks y rendimiento

Evaluado sobre clips held-out y 18 hablantes no vistos con múltiples clips (100 ensayos deterministas de hablante):

| Tarea / Capacidad | Wokeler Audio V1.0 (stage1_pretrain) | Referencia |
|---|---:|---|
| Género de voz (2 clases) | 17/17 (100,0%) | — |
| Identificación 2-way de hablante no visto | 97/100 (97,0%) | cos similitud 0,879 vs -0,051 |
| Identificación 3-way de hablante no visto | 92/100 (92,0%) | azar = 33,3% |
| Verificación de hablante open-set | 90,5% @ coseno 0,68 | — |
| Efectos de sonido ESC-50 (50 clases) | 31/35 (88,6%) | AST-AudioSet solo: 95,6% |
| Género musical GTZAN (10 clases) | 27/35 (77,1%) | azar = 10,0% |
| Emoción vocal (8 clases, incl. MELD TV) | 24/40 (60,0%) | CREMA-D 6 clases ~62% |
| Etiquetas vocales adultas (10 etiquetas) | 16/20 (80,0%) any-hit · micro-F1 0,636 | — |
| ASR (WER) | No incluido | Whisper-large-v3: ~2,0-2,7% WER |

El autor reporta que la inyección directa del proyector en el LLM mediante LoRA producía 55% en GTZAN, 30% en ESC-50, 32% en emoción, 67% en identificación 3-way y un WER alucinado de 1,33, frente a los resultados del checkpoint independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,3 GB en modo independiente (sin LLM cargado), más ~3,88 GB de los tres codificadores congelados si se cargan en memoria simultáneamente.
- GPU recomendadas: el autor midió en una NVIDIA RTX 5090 (32 GB VRAM); no se especifican requisitos mínimos, pero 2,3 GB de VRAM permite ejecución en GPUs consumer de gama media.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM (no confirmado por el autor).
- Opciones de despliegue: el repositorio incluye `classify_audio.py` y `requirements.txt` para ejecución directa con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92×–239× tiempo real en RTX 5090, Windows 11, PyTorch 2.9.0+cu128, con los tres codificadores congelados, proyector float32 y AuxHeads, sin LLM cargado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/duración | Rendimiento destacado | Licencia |
|---|---|---|---|---|---|
| Wokeler Audio V1.0 | Proyector + cabezas de clasificación | ~289 MiB (proyector + cabezas) | Audio arbitrario (fragmentos ≤30 s) | ESC-50 88,6%, GTZAN 77,1%, 2-way speaker 97% | No disponible |
| AST-AudioSet (MIT) | Clasificador de audio | No disponible | 10 s típico | ESC-50 95,6% | BSD-3-Clause |
| Whisper-large-v3 | ASR | No disponible | 30 s por ventana | WER ~2,0-2,7% | Apache-2.0 |
| WavLM-base-plus | Representación de habla | No disponible | No disponible | No disponible | No disponible |

La comparativa directa es limitada porque Wokeler Audio V1.0 no es un clasificador puro ni un ASR, sino un adaptador multimodal para un LLM concreto. Frente a AST-AudioSet, su rendimiento en ESC-50 es inferior (88,6% vs 95,6%), pero añade identificación de hablantes, emociones y géneros musicales en un único componente. Frente a Whisper-large-v3, no compite en transcripción: el autor recomienda usarlos juntos.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos de uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- Modelo experimental: el autor indica que V1.1 está pendiente y que V1.0 es "bastante decente" pero mejorable; no hay descargas ni validación comunitaria.
- Dependencia de un LLM concreto: el proyector está entrenado para el espacio de 6.656 dimensiones de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored; su uso con otros LLM no está garantizado.
- Sesgos: no se documentan sesgos conocidos, pero el modelo base del LLM es una versión "uncensored" y el adaptador incluye etiquetas vocales adultas, lo que puede introducir sesgos en la clasificación de contenido sensible.
- Riesgo de alucinación: al ser un clasificador, el riesgo se manifiesta como falsos positivos en las etiquetas; el autor reporta un WER alucinado de 1,33 en la variante LoRA, aunque no en el checkpoint publicado.
- Limitaciones de idioma: solo inglés; el rendimiento en otros idiomas no está evaluado.
- Dependencia de pesos privados: los archivos de pesos se alojan en un repositorio privado de Hugging Face (`wokler`), por lo que es necesario autenticarse con `huggingface-cli login` y tener acceso concedido.
- Sin ASR integrado: para transcripción literal hay que emparejar con Whisper-large-v3.
- El rendimiento en ESC-50 (88,6%) es inferior al de AST-AudioSet solo (95,6%), por lo que para clasificación pura de efectos de sonido puede ser preferible el modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/wokler/Muse-Glimmer-1.5-30B-Wokeler-Audio-V1.0
- LLM objetivo: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base del LLM: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Whisper-large-v3: https://huggingface.co/openai/whisper-large-v3
- AST-AudioSet: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- WavLM-base-plus: https://huggingface.co/microsoft/wavlm-base-plus
- Documentación AST (referencia ESC-50): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/audio-spectrogram-transformer.md
- Referencia WER Whisper-large-v3: https://localaimaster.com/models/whisper-large-v3
- Referencia WER Qwen2-Audio: https://app.cochat.ai/papers/10.48550/arxiv.2407.10759
- Referencia emociones CREMA-D: https://oruk.ai/benchmarks
