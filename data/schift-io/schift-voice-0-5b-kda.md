# schift-io/schift-voice-0.5b-kda

## Resumen

Schift-Voice-0.5B-KDA es un runtime de síntesis de voz expresiva multilingüe (coreano, inglés y japonés) publicado por schift-io bajo licencia Apache 2.0. Deriva del modelo Qwen3-TTS-12Hz-0.6B-CustomVoice de Alibaba y lo reestructura para reducir el coste computacional del "talker" activo de 605,1 M a 495,1 M de parámetros, sustituyendo parte del trunk transformer por capas híbridas con Kimi Delta Attention (KDA) de estado O(1).

Su innovación principal es la separación explícita entre identidad de voz (packs `.svoice`, ~5,8 KB) y emoción/prosodia (packs `.semo`, ~3,0 MB), distribuidos como ficheros JSON verificables por SHA-256 y libres de pickle a través de Schift VoiceMarket Hub. Esto permite cambiar de hablante y de estilo emocional sin reentrenar ni recargar los pesos del modelo.

El modelo genera audio a 24 kHz a partir de tokens de habla a 12 Hz y está pensado para inferencia en una sola pasada sin classifier-free guidance (zero-CFG), lo que simplifica el despliegue en producción. El repositorio de pesos ocupa 0,9 GB y está orientado a GPUs de consumo como la RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 4 capas KDAHybridLayer (Kimi Delta Attention) y CodePredictor de 2 capas |
| Parametros totales | 495,1 M activos en el talker (0,495B) |
| Parametros activos | No es MoE; 495,1 M activos por inferencia |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,9 GB; el quickstart usa un bundle de release) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 24 capas: L00-L05 (núcleo multilingüe compartido con universal speaker hub), un inyector residual FP32 con gating por token en el límite de L05 que actúa solo sobre posiciones de audio, L06-L10 (trunk multilingüe compartido), L11-L17 (language pack intercambiable por idioma, 11,8 MB cada uno), L18-L25 con cuatro capas KDAHybridLayer basadas en Kimi Delta Attention con estado O(1) que ahorran 62,9 M de parámetros, y L26-L27 como codec readout. Un CodePredictor de 2 capas (c1..c15, 47,2 M de parámetros) genera los subcódigos del codec a 12 Hz, que se decodifican a WAV/FLAC a 24 kHz.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo es un finetune/derivado de Qwen3-TTS-12Hz-0.6B-CustomVoice, por lo que hereda el tokenizador de habla y el códec del modelo base. La innovación destacable es la inferencia en una sola pasada sin CFG, junto con el diseño de packs portables y verificables criptográficamente para identidad y emoción.

## Capacidades

- Síntesis de voz expresiva en coreano, inglés y japonés con un único modelo.
- Control de identidad de voz mediante packs `.svoice` (aproximadamente 5,8 KB por voz).
- Control de emoción y prosodia mediante packs `.semo` (aproximadamente 3,0 MB), con etiquetas como `excited`.
- Inferencia en una sola pasada (1-Pass Zero-CFG), sin necesidad de guiado clasificador.
- Salida de audio a 24 kHz en formato WAV o FLAC.
- Verificación de integridad SHA-256 de los packs de voz y emoción.
- Descarga de packs oficiales desde Schift VoiceMarket Hub mediante CLI (`schift-voice-kda pull`).
- Compatibilidad con `torch.compile` para acelerar la inferencia.
- No se documentan capacidades de tool calling, agentes ni visión; es un modelo exclusivamente TTS.

## Casos de uso

- Doblaje multilingüe de contenido: un mismo pipeline puede sintetizar el mismo guion en coreano, inglés y japonés cambiando el language pack, manteniendo la identidad de voz con el mismo `.svoice`.
- Audiolibros y narración expresiva: el uso de packs `.semo` permite alternar estilos emocionales (por ejemplo, `excited`) sin regenerar el modelo, adecuado para narraciones con cambios de tono.
- Asistentes de voz embebidos: con 495,1 M de parámetros y RTF de 0,599 bajo `torch.compile` en RTX 4090, cabe en GPUs de consumo y puede ejecutarse en tiempo real en un servidor modesto.
- Prototipado de voces personalizadas: la separación entre pesos e identidad permite distribuir packs de voz ligeros y verificables, útil para estudios que necesitan muchas voces sin duplicar el modelo.
- Localización de videojuegos: la generación a 24 kHz y el control de emoción facilitan producir líneas de diálogo con variaciones de prosodia para distintos personajes.
- Investigación en TTS expresivo: la arquitectura KDA y el esquema de packs portables sirven como base reproducible para experimentos de atención lineal en síntesis de voz.
- Generación de avisos y locuciones automatizadas: la inferencia en una sola pasada reduce la latencia y simplifica el despliegue en servicios de anuncios por voz.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en RTX 4090 con inferencia 1-Pass Zero-CFG:

| Metrica | Baseline 28L + 5L CP | Schift-Voice-0.5B-KDA |
|---|---:|---:|
| Computo activo del talker (excl. text LUT) | 605,1 M | 495,1 M (-110,0 M) |
| Velocidad en PyTorch eager (RTF) | 1,76 | 0,98 (1,02x tiempo real) |
| Velocidad con `torch.compile` (RTF) | no disponible | 0,599 (1,67x tiempo real; 2,94x vs baseline) |
| CER coreano neutral held-out (12 clips) | 2,77 % | 2,78 % (9/12 con 0,0 %; rango dinamico 7,4 dB) |
| WER ingles neutral held-out (6 clips) | 0,00 % | 0,00 % (6/6; rango dinamico 5,5 dB) |
| CER japones neutral held-out (6 clips) | 0,00 % | 0,00 % (6/6; rango dinamico 3,8 dB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS. No hay comparaciones con otros sistemas TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio de pesos ocupa 0,9 GB, por lo que la inferencia en FP32 requeriría del orden de 2 GB de VRAM más buffers de audio, aunque el autor no lo confirma.
- GPU de referencia en los benchmarks: NVIDIA RTX 4090.
- Cabe en GPU de consumo: sí, según los benchmarks publicados en RTX 4090; no se documentan pruebas en GPUs de gama inferior.
- Opciones de despliegue: CLI oficial `schift-voice-kda` con extra `[cuda]`, soporte de `torch.compile`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,98 en eager y 0,599 con `torch.compile` en RTX 4090, es decir, entre 1,02x y 1,67x tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| Schift-Voice-0.5B-KDA | 495,1 M | ko, en, ja | Apache 2.0 | no disponible | KDA híbrida, packs `.svoice`/`.semo` |
| Qwen3-TTS-12Hz-0.6B-CustomVoice | ~0,6 B | no disponible en la informacion | no disponible en la informacion | no disponible | Modelo base del que deriva |
| Otros TTS open source | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion |

## Limitaciones y advertencias

- Solo cubre coreano, inglés y japonés; no hay soporte documentado de castellano ni de otros idiomas.
- El modelo es TTS: no procesa texto como LLM ni admite tool calling, agentes o razonamiento multi-paso.
- Los benchmarks se limitan a clips neutrales held-out (12 en coreano, 6 en inglés, 6 en japonés); la muestra es pequeña y no evalúa emociones ni voces fuera del conjunto.
- La calidad fuera de los packs oficiales de VoiceMarket Hub no está validada; los packs de voz y emoción se distribuyen por un hub propietario del autor.
- No se documentan sesgos, riesgo de alucinación acústica ni comportamiento ante textos fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por posibles atribuciones heredadas del modelo base Qwen.
- No se especifican requisitos de VRAM, formatos de pesos alternativos ni soporte de cuantización, lo que limita la planificación de despliegues en hardware distinto de la RTX 4090.
- El modelo se publicó el 13 de diciembre de 2026 y no registra descargas ni likes, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/schift-io/schift-voice-0.5b-kda
- Repositorio de código: https://github.com/schift-io/schift-voice-05b-kda
- Especificación del formato VoiceMarket: VOICEMARKET_FORMAT.md (en el repositorio de Hugging Face)
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Licencia: LICENSE y NOTICE (en el repositorio de Hugging Face)
