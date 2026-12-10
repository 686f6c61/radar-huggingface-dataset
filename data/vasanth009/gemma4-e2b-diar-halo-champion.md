# vasanth009/gemma4-e2b-diar-halo-champion

## Resumen

Gemma 4 E2B Diar Halo Champion es un ajuste fino del modelo multimodal `google/gemma-4-E2B-it` desarrollado por el usuario vasanth009 en el contexto de la competición White Circle Halo (track `ft-gemma`). Resuelve una tarea concreta y difícil: la diarización de hablantes con solapamiento de voces y la transcripción con marcas de tiempo en una sola pasada de inferencia, sin necesidad de VAD externo, diarizador separado ni separador de forma de onda. El modelo recibe un clip de audio mezclado con varios hablantes y emite líneas del tipo `[MM.m-MM.m] <spkN> transcripción`, atribuyendo cada intervención a un hablante y respetando el orden cronológico.

El modelo parte de la arquitectura Gemma 4 con 5.104.297.539 parámetros totales en pesos safetensors (la model card indica 2,3B parámetros activos, lo que sugiere una arquitectura con cómputo condicional o mezcla de expertos, aunque la información disponible no detalla el mecanismo exacto). Se ha post-entrenado con SFT nativo de audio, RLVR con GRPO verificable (MCAR v4 y Dr.GRPO anclado), adaptación de embeddings por capa con máscara de vocabulario activo (Engram PLE) e interpolación lineal de pesos entre dos versiones previas (`0.35·v7 + 0.65·v9`).

Es relevante porque demuestra que un modelo de tamaño medio, ajustado con RL verificable, puede superar a pipelines especializados (Cohere Transcribe 2.0 + Pyannote, NVIDIA Nemotron 3.5 + Diar) en cpWER y recuento exacto de hablantes en escenarios de 2 a 5 hablantes solapados, manteniendo además capacidad de razonamiento general (GSM8K). La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con adaptación de embeddings por capa (Engram PLE); detalles de atención no disponibles |
| Parametros totales | 5.104.297.539 (safetensors) |
| Parametros activos | 2,3B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (repo de 10,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-4-E2B-it`, un modelo multimodal de la familia Gemma 4 que procesa audio e imagen junto con texto (pipeline `audio-text-to-text`, tags `image-text-to-text`). El post-entrenamiento combina cuatro técnicas: SFT nativo de audio (White Circle Halo), RLVR con recompensas verificables (MCAR v4 y Anchored Greedy Dr.GRPO), adaptación de Engram PLE con máscara de vocabulario activo (que protege las filas de embeddings no usadas para evitar olvido catastrófico) e interpolación lineal de pesos en el mismo basin entre las versiones v7 y v9 con coeficientes 0,35 y 0,65.

La innovación principal es el enfoque de una sola pasada: el modelo aprende a emitir diarización y transcripción conjuntamente sin componentes acústicos externos. La model card reporta que la adaptación PLE deja intactas 258.046 filas de embeddings en inglés, lo que explica la retención de razonamiento general (GSM8K sube de 24,0% a 56,0% respecto al base zero-shot). No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de las fuentes de evaluación (AMI SDM, NOTSOFAR, LibriMix, LibriSpeech).

## Capacidades

- Diarización de hablantes con solapamiento de voces en una sola pasada, con etiquetas `<spk1>`, `<spk2>`, etc. asignadas por orden de aparición.
- Transcripción con marcas de tiempo en formato `[MM.m-MM.m]` por intervención.
- Reconocimiento de voz (ASR) en inglés con WER de 3,96% en LibriSpeech test-clean.
- Recuento exacto de hablantes (98,0% en clips de un solo hablante; 86,7%–90,7% en clips de 2 y 5 hablantes).
- Procesamiento de audio de reuniones reales de campo lejano (NOTSOFAR) y de estudio limpio (LibriSpeech).
- Razonamiento general y matemáticas retenidos (GSM8K 56,0%), gracias a la protección de embeddings en inglés.
- Capacidad multimodal imagen-texto heredada del modelo base (tag `image-text-to-text`), aunque no se documenta su rendimiento tras el ajuste.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de reuniones con actas por hablante: el modelo genera directamente líneas con marca temporal y etiqueta de hablante, lo que permite construir actas automáticas sin pipeline de VAD ni diarizador separado, reduciendo latencia y puntos de fallo.
- Análisis de crosstalk en call centers: al manejar solapamiento de voces, es adecuado para audios donde cliente y agente hablan a la vez, un escenario donde los diarizadores tradicionales fallan.
- Generación de subtítulos con atribución de hablante para vídeo y pódcast: la salida cronológica con timestamps se puede convertir directamente en formato SRT o WebVTT.
- Investigación en diarización end-to-end: sirve como baseline reproducible para comparar enfoques de una sola pasada frente a pipelines modulares (Pyannote, NeMo).
- Evaluación de calidad de audio en reuniones remotas: el recuento exacto de hablantes y el DER permiten medir si una grabación captura correctamente a todos los participantes.
- Prototipado rápido en entornos con GPU consumer: al ser un modelo de 2,3B parámetros activos, se puede desplegar en una sola GPU para pruebas de concepto sin infraestructura de diarización dedicada.
- Fine-tuning sobre dominios específicos (médico, legal): la receta de RLVR con recompensas verificables y PLE es reutilizable para adaptar el modelo a jerga y acentos concretos.

## Benchmarks y rendimiento

Resultados oficiales de 3 semillas (42, 43, 44) sobre 300 clips no vistos, con `T=0.2, top_p=0.95, repetition_penalty=1.08, max_new_tokens=384`:

| Modelo | cpWER ↓ | tcpWER ↓ | DER ↓ | Recuento exacto ↑ | notsofar_sc ↓ | libri_2spk ↓ | libri_5spk ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base zero-shot (gemma-4-E2B-it) | 99,25% | — | 78,21% | 4,44% | — | — | — |
| Cohere Transcribe 2.0 + Pyannote | 70,40% | 71,01% | 56,21% | 12,67% | 69,47% | 47,28% | 107,28% |
| NVIDIA Nemotron 3.5 + Diar | 59,05% | 59,22% | 63,14% | 47,67% | 68,67% | 18,21% | 28,54% |
| Pyannote Community-1 (solo diarización) | — | — | 40,10% | 18,33% | — | — | — |
| Gemma 4 E2B v10 Champion | 53,90% ± 0,60 | 54,43% | 37,46% ± 0,21 | 50,67% | 63,90% | 18,93% | 23,52% |

Evaluaciones adicionales verificadas:

| Prueba | Resultado |
|---|---|
| LibriSpeech test-clean (100 clips) | WER 3,96%, cpWER 5,16%, DER 6,40%, 98,0% recuento exacto de 1 hablante |
| Invariancia a cambio de tono (300 clips) | ΔcpWER muestreado -0,87%; greedy +0,36% |
| GSM8K test (n=50) | 56,0% (+32,0 pts sobre base zero-shot 24,0%) |
| Audio Lab difícil (11 clips) | cpWER 69,93%, DER 37,61% |

## Requisitos de hardware

- VRAM estimada: con 5,1B parámetros totales en bf16, la inferencia requiere aproximadamente 10–11 GB de VRAM solo para pesos, más overhead de activaciones y procesador de audio; en cuantización de 8 bits bajaría a unos 5–6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción con concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia individual en bf16.
- GPU consumer: cabe en RTX 4090/3090 en bf16; en GPUs de 12–16 GB sería necesario cuantizar, opción no documentada por el autor.
- Opciones de despliegue: transformers con `AutoModelForMultimodalLM` y `AutoProcessor` (receta oficial de la model card); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. Soporte de vLLM, llama.cpp, Ollama o TGI no está documentado.
- Latencia y throughput: no disponibles. El modelo requiere `max_new_tokens=384` por clip, lo que condiciona el coste por audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | cpWER (3 semillas) | DER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 E2B v10 Champion | 5,1B totales / 2,3B activos | no disponible | 53,90% | 37,46% | gemma | Hugging Face |
| Cohere Transcribe 2.0 + Pyannote | no disponible | no disponible | 70,40% | 56,21% | propietaria/comunitaria | pipeline modular |
| NVIDIA Nemotron 3.5 + Diar | no disponible | no disponible | 59,05% | 63,14% | NVIDIA Open Model License | pipeline modular |
| Pyannote Community-1 (solo diarización) | no disponible | no disponible | — | 40,10% | MIT/CC según versión | Hugging Face |

La ventaja del modelo es el enfoque de una sola pasada frente a pipelines de dos etapas, con mejor recuento exacto de hablantes (50,67% frente a 47,67% de Nemotron y 12,67% de Cohere) y mejor DER en solapamientos de 3–5 hablantes. Su debilidad relativa es el DER en campo lejano, donde Pyannote con VAD acústico dedicado obtiene 30,8%–37,9% frente al 44,5%–51,9% del modelo.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- En reuniones reales de campo lejano, las fronteras de silencio generan más falsas alarmas que un VAD acústico dedicado (12,9%–24,6% frente a 3,6%–9,5% de Pyannote), lo que empeora el DER en esos escenarios.
- Riesgo de alucinación en transcripciones de audio ruidoso o con habla muy solapada; la salida puede inventar intervenciones o fusionar hablantes.
- El recuento exacto de hablantes cae al 50,67% en el conjunto mixto de 300 clips, por lo que en producción conviene validar la salida.
- Licencia Gemma: uso comercial permitido bajo los Gemma Terms of Use, con obligaciones de atribución y restricciones de uso (prohibición de usos dañinos y de entrenar modelos competidores con la salida).
- Modelo de competición con 0 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni de soporte.
- No se publican cuantizaciones oficiales ni guías de despliegue en servidores de inferencia de alto rendimiento.
- La receta de entrenamiento (RLVR, PLE, interpolación de pesos) está documentada de forma resumida; la reproducibilidad completa no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vasanth009/gemma4-e2b-diar-halo-champion
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Conjunto de evaluación: https://huggingface.co/vasanth009/halo-gemma4-clean-eval
- Competición White Circle Halo: no disponible como enlace directo en la información proporcionada
- Paper o blog técnico: no disponible
- Repositorio de código (fork de Halo, carpeta `competition/`): no disponible como enlace directo en la información proporcionada
