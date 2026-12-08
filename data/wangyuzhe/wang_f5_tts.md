# wangyuzhe/wang_f5_tts

## Resumen

El repositorio `wangyuzhe/wang_f5_tts` no contiene un modelo entrenado, sino el informe técnico de un experimento de compresión y destilación de conocimiento sobre F5-TTS, un sistema de síntesis de voz (TTS) basado en Flow Matching. El autor reduce la red DiT (Diffusion Transformer) del modelo original de 22 bloques a 12, manteniendo la dimensión oculta, las cabezas de atención, el tokenizador y la configuración de mel-espectrograma del profesor. El resultado es un estudiante de aproximadamente 190,2M de parámetros frente a los 335,8M del profesor, una reducción del 43,6%.

La relevancia del trabajo reside en la metodología de destilación: se combina la pérdida original de Flow Matching con una pérdida de destilación del campo de velocidades (velocity field distillation) usando el profesor congelado como referencia, con un peso de 2.0 frente a 1.0. El entrenamiento se realizó en una única NVIDIA RTX 3090 de 24 GB, lo que demuestra que es viable comprimir modelos TTS de este tamaño con hardware de consumo.

Es importante señalar que los pesos finales no están alojados en el repositorio de Hugging Face: la model card indica que residen en un directorio de un servidor interno. El informe reporta métricas internas (CER 3,91% en chino, WER 8,42% en inglés, RTF 0,178/0,162) que no son directamente comparables con las del paper original de F5-TTS por diferencias en test sets, datos de entrenamiento y protocolo de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con Flow Matching, derivada de F5-TTS |
| Parametros totales | Aproximadamente 190,2M (estudiante); profesor original ~335,8M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino e ingles (entrenamiento); no se documentan otros |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`), junto a `config.json`, `config.yaml`, `vocab.txt` y `verification.json` |

Configuración interna del estudiante: 12 bloques DiT, hidden dimension 1024, 16 cabezas de atención, text dimension 512, 100 canales mel, sample rate 24 kHz, hop length 256, FFT size 1024, vocabulario de 2545 tokens compatible con el original.

## Arquitectura y entrenamiento

El estudiante se inicializa copiando uniformemente 12 de los 22 bloques del profesor, concretamente los índices `[0, 2, 4, 6, 8, 10, 11, 13, 15, 17, 19, 21]`, y después sus parámetros se actualizan de forma independiente. El profesor permanece congelado en modo evaluación. La innovación técnica central es la doble pérdida: por un lado, la pérdida estándar de Flow Matching sobre la trayectoria lineal `x_t = (1-t)x0 + t·x1` con velocidad objetivo `v_target = x1 - x0`; por otro, una pérdida de destilación que hace que el estudiante reproduzca el campo de velocidades del profesor sobre la misma `x_t`, timestep y condicionamiento, con `stopgrad` sobre la salida del profesor. La pérdida total es `L = 1.0·L_FM + 2.0·L_KD`.

El entrenamiento usó 79,58 horas de audio paralelo en chino (39,579 h, 39.399 utterances, 131 hablantes, principalmente AISHELL-3) e inglés (40,001 h, 24.553 utterances, 205 hablantes, principalmente LibriTTS train-clean-100), con muestras de 1 a 20 segundos. Se empleó BF16, micro-batch 1, acumulación de gradiente 4, AdamW con learning rate 1e-5 y warm-up de 1.000 pasos en la fase principal, y posteriormente 2e-6 en la fase de continuación. El proceso total alcanzó 70.000 pasos, seleccionándose el checkpoint de 60.000 por criterios de CER y similitud de hablante en el conjunto de desarrollo. No se aplicó RLHF ni SFT adicional (Lombard Speech o Flow-GRPO quedaron fuera del alcance).

## Capacidades

- Síntesis de voz (text-to-speech) en chino e inglés a partir de texto y audio de referencia.
- Clonación de voz zero-shot mediante condicionamiento con audio de referencia (speaker cosine interno de 0,628 en chino y 0,621 en inglés).
- Generación de mel-espectrogramas a 24 kHz con vocoder Vocos para la waveform final.
- Inferencia con classifier-free guidance (CFG) y control de pasos de muestreo (32 pasos en la evaluación reportada).
- Ejecución en hardware de consumo: pico de VRAM de inferencia de 0,861 GiB (chino) y 0,948 GiB (inglés).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Síntesis de voz para asistentes conversacionales en chino e inglés: el modelo genera audio a partir de texto con un RTF de 0,16-0,18, lo que permite respuestas de voz casi en tiempo real en una GPU de consumo.
- Clonación de voz para locuciones personalizadas: con un clip de referencia se obtiene una voz sintética similar al hablante, adecuada para audiolibros o contenido pregrabado donde la similitud de hablante de ~0,62 es aceptable.
- Prototipado de TTS en estaciones de trabajo con RTX 3090: el reducido consumo de VRAM (menos de 1 GiB en inferencia) permite ejecutar el modelo junto a otros procesos en la misma GPU.
- Generación de doblaje o voice-over de bajo coste: el modelo procesa texto en dos idiomas con un único checkpoint, simplificando pipelines de localización.
- Investigación en compresión de modelos TTS: el informe documenta una receta reproducible de destilación de 22 a 12 bloques con pérdida combinada FM + KD, útil como base para experimentos similares.
- Evaluación comparativa de vocoders y protocolos de métricas: el conjunto de test fijo (200 frases por idioma, 20 hablantes) sirve como banco de pruebas interno para medir CER, WER, speaker cosine y RTF.
- Despliegue en entornos con requisitos de latencia moderados: el RTF inferior a 0,2 permite generar varios segundos de audio por segundo de cómputo, suficiente para aplicaciones de narración por lotes.

## Benchmarks y rendimiento

Resultados internos del proyecto (test set propio: 200 frases por idioma, 20 hablantes, seed 42, 32 pasos de muestreo, CFG 2, Sway -1, mismo vocoder Vocos):

| Modelo | CER chino | WER inglés | Speaker cosine (zh/en) | RTF (zh/en) | VRAM pico inferencia (GiB) |
|---|---:|---:|---:|---:|---:|
| F5 Teacher original | 3,06% | 2,96% | 0,6966 / 0,7535 | 0,3119 / 0,2859 | 1,408 / 1,495 |
| Student 60k (final) | 3,91% | 8,42% | 0,6278 / 0,6207 | 0,1778 / 0,1621 | 0,861 / 0,948 |
| Diferencia vs Teacher | +0,85 pp | +5,46 pp | -0,0688 / -0,1328 | ~43% más rápido | Reducción significativa |

Resultados del paper original de F5-TTS (referencia externa, no comparable directamente por diferencias de test set y protocolo):

| F5-TTS original | Métrica | Speaker SIM | RTF |
|---|---:|---:|---:|
| LibriSpeech-PC, 16 NFE | WER 2,53% | 0,66 | 0,15 |
| LibriSpeech-PC, 32 NFE | WER 2,42% | 0,66 | 0,31 |
| Seed-TTS test-en, 32 NFE | WER 1,83% | 0,67 | 0,31 |
| Seed-TTS test-zh, 32 NFE | WER 1,56% | 0,76 | 0,31 |

No se realizaron pruebas de escucha subjetiva (MOS, CMOS), por lo que no hay resultados de naturalidad perceptual.

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 0,86-0,95 GiB de pico según idioma.
- GPU de entrenamiento utilizada: una NVIDIA RTX 3090 de 24 GB (suficiente para el estudiante con BF16, micro-batch 1 y acumulación de gradiente 4).
- Cabe en GPUs de consumo: sí, con amplio margen; cualquier GPU con más de 2 GB de VRAM libre podría ejecutar la inferencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo usa el stack de F5-TTS (PyTorch) con vocoder Vocos.
- Latencia y throughput: RTF de 0,1778 (chino) y 0,1621 (inglés), es decir, aproximadamente 43% más rápido que el profesor en el mismo entorno.
- No se dispone de datos de throughput en batch ni de latencia por petición individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / config | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| F5-TTS original (22 bloques) | ~335,8M | 22 bloques DiT, 24 kHz | WER 1,83-2,53% en test sets del paper | No disponible | Pesos públicos (referencia del paper) |
| Este Student (12 bloques) | ~190,2M | 12 bloques DiT, 24 kHz | CER 3,91% / WER 8,42% en test interno | No disponible | Pesos no alojados en el repo de HF |
| NIL-TTS Step 68000 (mencionado) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con otros sistemas TTS de tamaño similar (por ejemplo, variantes de VITS, StyleTTS 2 o XTTS) dentro de la documentación proporcionada.

## Limitaciones y advertencias

- Los pesos finales no están en el repositorio de Hugging Face; la model card indica que residen en un directorio de un servidor interno, por lo que el modelo no es descargable desde el repo.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución.
- El estudiante no alcanza la calidad del profesor: el WER en inglés empeora 5,46 puntos porcentuales y la similitud de hablante cae 0,13 en inglés.
- El test set es interno y propio del proyecto; no es comparable con los resultados del paper de F5-TTS (distintos datos, ASR evaluador y definición de métricas).
- El entrenamiento usó solo 79,58 horas frente a las ~95K horas de Emilia del paper original, lo que limita la generalización a dominios y hablantes no vistos.
- No se realizaron pruebas de escucha subjetiva, por lo que no hay evidencia de naturalidad perceptual.
- Riesgo de alucinación y artefactos en la síntesis no cuantificado en el informe.
- Posibles sesgos derivados de los corpus de entrenamiento (AISHELL-3 y LibriTTS), con cobertura limitada de acentos, edades y estilos.
- Solo se documentan chino e inglés; no hay soporte multilingüe adicional.
- No se especifican limitaciones de contexto porque el modelo es TTS, no un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wangyuzhe/wang_f5_tts
- Paper de F5-TTS (ACL 2025): https://aclanthology.org/2025.acl-long.313.pdf
- Configuración y experimentos del paper (página 9): https://aclanthology.org/2025.acl-long.313.pdf#page=9
- Tabla de resultados del paper (página 10): https://aclanthology.org/2025.acl-long.313.pdf#page=10
