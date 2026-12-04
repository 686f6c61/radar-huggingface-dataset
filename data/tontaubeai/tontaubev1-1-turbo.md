# TontaubeAI/TontaubeV1.1-Turbo

## Resumen

TontaubeV1.1-Turbo es un modelo de síntesis de voz (text-to-speech) con clonación de voz y soporte multilingüe, desarrollado por TontaubeAI como variante orientada a streaming de baja latencia dentro de la familia TontaubeV1.1. Su objetivo es reducir el tiempo hasta el primer audio en aplicaciones interactivas (asistentes, agentes conversacionales, doblaje en vivo) manteniendo la prosodia, la clonación de voz y los cinco controles de estilo del modelo base. Según el autor, alcanza un primer audio de 25 ms en una NVIDIA GeForce RTX 5090 con el modo de arranque `fast` (40 ms con el modo `natural` por defecto) y puede ejecutarse en GPUs desde 4 GB de memoria, además de en CPU x86-64 sin GPU ni PyTorch.

El modelo no es un TTS completo autónomo: es un adaptador (Turbo) que se apoya en el modelo CB0 de TontaubeV1.1-int4 y en el decodificador acústico VibeVoice-1.5B de Microsoft para convertir la salida en audio por pasos cortos, lo que permite emitir PCM en streaming mediante server-sent events. El repositorio ocupa 4,1 GB e incluye pesos en float32, un adaptador cuantizado int4 y una carpeta `cpu/` con el motor nativo para Linux x86-64.

Es relevante ahora porque demuestra que un TTS multilingüe con clonación puede operar en tiempo real sobre hardware de consumo (e incluso en CPU) con latencias de decenas de milisegundos, un umbral crítico para agentes de voz conversacionales. Habla inglés, alemán, español, francés, italiano, neerlandés y portugués, y se distribuye bajo una licencia comunitaria propia (tontaube-community-model-license-1.0) que conviene revisar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador (trunk, cabezas cb1_head y cb2_level a cb7_level, cond_row, flow_head, prompt_embeddings) sobre el modelo CB0 de TontaubeV1.1-int4, con decodificador acústico VibeVoice-1.5B |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Float32 (adaptador), bf16 (inferencia en GPU), int4/int8 mixtos (`adapter_int4.safetensors`), int4 en el motor CPU (`cb0.bin`) |
| Idiomas soportados | Inglés, alemán, español, francés, italiano, neerlandés, portugués |
| Licencia | tontaube-community-model-license-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (adaptador float32 e int4), binarios propios del motor CPU (`.bin`, sin safetensors ni PyTorch) |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 4,1 GB |
| Modelo base | TontaubeAI/TontaubeV1.1-int4 |
| Sample rate de salida | 24 kHz por defecto (opción de 48 kHz según benchmarks) |
| Voces predefinidas | 46 voces en `cpu/voices/*.voice.bin` |
| Pasos del sampler | 24 por defecto (16 en el perfil de servido GPU) |
| Hardware mínimo | GPU NVIDIA desde 4 GB; CPU x86-64 Linux con AVX2, FMA y F16C |

## Arquitectura y entrenamiento

Turbo es un adaptador que se monta sobre el modelo CB0 de TontaubeV1.1-int4 y produce latentes que el decodificador acústico VibeVoice-1.5B convierte en audio. El adaptador incluye un `trunk`, varias cabezas de predicción (`cb1_head` y `cb2_level` a `cb7_level`), una fila de condicionamiento (`cond_row`), una cabeza de flujo (`flow_head`) y embeddings de prompt, además de las tablas de códigos congeladas del códec DualCodec (`codec_tables`, 0,1 GB). La normalización de latentes de VibeVoice se guarda aparte en `latent_norm.json`. En GPU el adaptador se ejecuta en bf16 (2,0 GB); la variante `adapter_int4.safetensors` (0,4 GB) mezcla capas de 4 y 8 bits y ahorra unos 0,65 GiB, lo que permite bajar hasta tarjetas de 4 GB.

La innovación principal es el modo de streaming: en lugar de generar segmentos completos, el modelo emite audio en pasos cortos mediante server-sent events, con un modo de arranque `fast` que prioriza el tiempo hasta el primer audio. El sampler del `flow_head` usa 24 pasos por defecto (16 en el perfil de servido GPU). Para CPU existe un motor nativo (sin PyTorch) con los mismos pesos en formato binario propio, que incluye `cb0.bin` en int4 y las 46 voces predefinidas. No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe en siete idiomas (inglés, alemán, español, francés, italiano, neerlandés y portugués).
- Clonación de voz a partir de prompts de referencia.
- Cinco controles de estilo (sliders) heredados de TontaubeV1.1 para modular la expresividad.
- Streaming de audio de baja latencia con salida PCM de 16 bits en server-sent events.
- Dos modos de arranque: `fast` (menor tiempo hasta el primer audio) y `natural` (por defecto).
- Salida a 24 kHz por defecto, con opción de 48 kHz según los benchmarks.
- Ejecución en GPU NVIDIA o en CPU x86-64 Linux sin GPU ni PyTorch.
- 46 voces predefinidas incluidas en el paquete CPU.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de voz.

## Casos de uso

- Asistentes de voz conversacionales: el modelo emite el primer audio en 25-40 ms en una RTX 5090, lo que permite respuestas habladas casi inmediatas en diálogos multi-turno sin esperas perceptibles.
- Agentes telefónicos y atención al cliente automatizada: el streaming por pasos cortos y la clonación de voz permiten mantener una identidad de marca consistente en llamadas en tiempo real, ejecutándose en GPUs modestas de 4 GB.
- Doblaje y locución en producción de vídeo: los cinco controles de estilo y las 46 voces predefinidas facilitan generar pistas de voz con prosodia ajustable en varios idiomas desde un mismo pipeline.
- Audiolibros y contenido accesible: la clonación de voz permite narrar textos largos con una voz concreta y la salida a 48 kHz ofrece calidad suficiente para publicación.
- Integración en aplicaciones de escritorio y edge: la carpeta `cpu/` con motor nativo (sin PyTorch) permite desplegar TTS en máquinas Linux x86-64 sin GPU, útil para quioscos, sistemas embebidos o entornos con hardware restringido.
- Prototipado rápido de productos de voz: el servidor `tontaube serve` con endpoint `POST /stream` y la posibilidad de guardar la respuesta como WAV simplifican la validación de ideas sin infraestructura GPU.
- Localización de contenidos multimedia: al cubrir siete idiomas, un mismo flujo puede generar versiones habladas de un texto para distintos mercados manteniendo el estilo y la voz.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card y en el repositorio de benchmarks son los siguientes:

| Escenario | Métrica | Valor |
|---|---|---|
| RTX 5090, `start_mode` `fast` | Tiempo hasta el primer audio | 25 ms |
| RTX 5090, `start_mode` `natural` | Tiempo hasta el primer audio | 40 ms |
| RTX 5090, `fast` | Throughput de streaming | ~22x tiempo real |
| RTX 5090, `natural` | Throughput de streaming | ~27x tiempo real |
| CPU AMD Ryzen 7 5800X (8 núcleos) | Cómputo por segundo de audio | 0,8-0,96 s |
| CPU AMD Ryzen 7 5800X (8 núcleos) | Tiempo hasta el primer audio | 0,8-2,2 s |

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de voz) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en bf16 ocupa 2,0 GB; la variante int4 ocupa 0,4 GB y ahorra unos 0,65 GiB. El servidor selecciona automáticamente bf16 en GPUs de 11,5 GiB o más con compute capability 8.0+, e int4 en GPUs más pequeñas, hasta tarjetas de 4 GB.
- GPU recomendadas: NVIDIA RTX 5090 para máximas prestaciones (25 ms hasta el primer audio); cualquier GPU NVIDIA desde 4 GB funciona con el adaptador int4.
- Cabe en GPU de consumo: sí, desde tarjetas de 4 GB con la cuantización int4.
- CPU: Linux x86-64 con AVX2, FMA y F16C; funciona en tiempo real aproximado en un Ryzen 7 5800X (8 núcleos).
- Opciones de despliegue: servidor propio `tontaube` (pip install tontaube) con endpoint `POST /stream`; en GPU descarga automáticamente TontaubeV1.1-int4 para CB0; en CPU usa la carpeta `cpu/` (1,5 GB) y el decodificador de TontaubeV1.1-Flash (0,4 GB). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en RTX 5090, ~22-27x tiempo real; en CPU, ~1x tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TontaubeV1.1-Turbo | TTS streaming con clonación | 7 | No disponible | tontaube-community-model-license-1.0 | Hugging Face + servidor propio |
| TontaubeV1.1 (base) | TTS con clonación | 7 | No disponible | No disponible | Hugging Face |
| VibeVoice-1.5B (Microsoft) | Decodificador acústico / TTS | No disponible | No disponible | No disponible | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento comparables con otros modelos TTS de la misma categoría (por ejemplo, XTTS, Bark, Piper o Kokoro), por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La licencia tontaube-community-model-license-1.0 está etiquetada como "other"; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial o redistribución.
- No se han publicado métricas de calidad de voz (MOS, similitud de clonación, WER) ni detalles del dataset de entrenamiento, lo que dificulta evaluar sesgos y robustez.
- El modelo depende del decodificador VibeVoice-1.5B de Microsoft y del modelo base TontaubeV1.1-int4, por lo que hereda sus limitaciones y condiciones de uso.
- El motor CPU requiere Linux x86-64 con AVX2, FMA y F16C; no hay soporte documentado para macOS, Windows nativo ni ARM.
- La clonación de voz conlleva riesgos de suplantación de identidad y deepfakes; es necesario implementar consentimiento y controles de uso.
- El servidor CPU no admite todavía todas las funciones del servidor GPU (la model card indica que algunas capacidades "no las toma aún"), por lo que la paridad de funcionalidades no está garantizada.
- No se documentan sesgos lingüísticos por idioma ni el rendimiento relativo entre los siete idiomas soportados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TontaubeAI/TontaubeV1.1-Turbo
- Modelo base: https://huggingface.co/TontaubeAI/TontaubeV1.1-int4
- Modelo TontaubeV1.1: https://huggingface.co/TontaubeAI/TontaubeV1.1
- Decodificador VibeVoice-1.5B: https://huggingface.co/microsoft/VibeVoice-1.5B
- Repositorio de inferencia: https://github.com/craitech/tontaube
- Benchmarks: https://github.com/craitech/tontaube/blob/v1.4.0/BENCHMARKS.md#tontaubev11-turbo
- Benchmarks en CPU: https://github.com/craitech/tontaube/blob/v1.4.0/BENCHMARKS.md#tontaubev11-turbo-on-the-cpu
- Documentación del servidor: https://github.com/craitech/tontaube/blob/v1.4.0/README.md#tontaubev11-turbo
- Playground: https://tontaube.ai/playground
- Licencia: https://huggingface.co/TontaubeAI/TontaubeV1.1-Turbo/blob/main/LICENSE
