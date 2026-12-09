# TontaubeAI/TontaubeV1.1-Turbo

## Resumen

TontaubeV1.1-Turbo es un modelo de síntesis de voz (text-to-speech) orientado a streaming de baja latencia, desarrollado por TontaubeAI. Se trata de la variante "Turbo" de la familia TontaubeV1.1, construida sobre el modelo base TontaubeV1.1-int4 y pensada específicamente para minimizar el tiempo hasta el primer audio: según el autor, 25 ms en una NVIDIA GeForce RTX 5090 con el modo de arranque `fast` (40 ms con el modo por defecto `natural`), y ejecución en tiempo real sobre CPU de escritorio sin GPU.

El modelo conserva las capacidades de la familia base: clonación de voz, prosodia cuidada y cinco controles de estilo deslizantes, con soporte para siete idiomas (inglés, alemán, español, francés, italiano, neerlandés y portugués). La innovación principal de Turbo es la generación por pasos cortos: en lugar de emitir segmentos completos de audio, el adaptador produce latentes que se convierten en audio de forma incremental mediante el decodificador acústico VibeVoice-1.5B de Microsoft.

El repositorio (4,1 GB) contiene únicamente el adaptador Turbo y sus artefactos auxiliares, no un modelo autónomo: requiere el servidor de inferencia `tontaube` (Python 3.12) y, en GPU, el modelo base TontaubeV1.1-int4 para el componente CB0. Su relevancia actual reside en la combinación de latencia muy baja, huella de memoria reducida (funciona en GPUs desde 4 GB) y despliegue sin PyTorch en CPU x86-64.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador sobre el modelo base TontaubeV1.1-int4 (componente CB0) con decodificador acústico VibeVoice-1.5B; cabezas `trunk`, `cb1_head`, `cb2_level`–`cb7_level`, `cond_row`, `flow_head` y `prompt_embeddings` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (adaptador en GPU), int4 con capas de 8 bits (`adapter_int4.safetensors`), float32 (adaptador completo), binario int4 para motor CPU |
| Idiomas soportados | en, de, es, fr, it, nl, pt |
| Licencia | tontaube-community-model-license-1.0 |
| Formato de pesos | safetensors (GPU), binario propietario `.bin` / `.voice.bin` (CPU) |

## Arquitectura y entrenamiento

Turbo no es un modelo completo sino un adaptador de streaming sobre TontaubeV1.1. El adaptador incluye un `trunk`, varias cabezas de predicción de códigos (`cb1_head` y `cb2_level` a `cb7_level`), una `cond_row`, una `flow_head` con sampler propio y `prompt_embeddings`. Las tablas de códigos del códec DualCodec (`codec_tables`, 0,1 GB) están congeladas. La salida del adaptador se convierte en audio mediante el decodificador acústico VibeVoice-1.5B, lo que permite emitir audio en pasos cortos en lugar de segmentos completos, base del comportamiento de streaming.

El adaptador se distribuye en float32 (ejecutado en bf16 en GPU, 2,0 GB) y en una versión int4 con capas de 8 bits (0,4 GB) que ahorra aproximadamente 0,65 GiB. El `sampler.json` define un sampler por defecto de 24 pasos para la `flow_head`, aunque el perfil de servicio en GPU usa 16. La versión CPU incluye el modelo CB0 en int4 con las filas de embedding de los controles de estilo y las tablas del front end de texto, empaquetado en formato binario propio sin PyTorch. No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe en inglés, alemán, español, francés, italiano, neerlandés y portugués.
- Clonación de voz a partir de muestras (`voices/*.voice.bin`).
- Control de estilo mediante cinco controles deslizantes que ajustan la prosodia.
- Streaming de audio de baja latencia con dos modos de arranque (`fast` y `natural`).
- Salida de audio PCM de 16 bits a 24 kHz, con opción de salida a 48 kHz.
- Emisión de audio incremental en pasos cortos mediante el decodificador VibeVoice-1.5B.
- Ejecución en GPU NVIDIA desde 4 GB de memoria y en CPU x86-64 (AVX2, FMA, F16C) sin GPU ni PyTorch.
- Compatibilidad con endpoints `/stream` (server-sent events), `/predict` y `/v1/audio/speech` compatible con la API de OpenAI.
- No se indica soporte de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Asistentes de voz conversacionales en tiempo real: el modelo emite el primer audio en decenas de milisegundos en GPU, lo que permite respuestas habladas fluidas en diálogos interactivos sin esperas perceptibles.
- Lectura de contenidos en aplicaciones móviles o web: con ejecución en CPU en tiempo real (0,8–0,96 s de cómputo por segundo de audio en un Ryzen 7 5800X), puede integrarse en servidores sin GPU para narrar artículos o notificaciones.
- Clonación de voz para locuciones personalizadas: a partir de muestras de voz, genera narraciones con la identidad vocal del usuario para audiolibros, podcasts o vídeos corporativos.
- Sistemas de atención al cliente con respuesta hablada: la compatibilidad con `/v1/audio/speech` permite sustituir motores TTS en infraestructuras existentes basadas en la API de OpenAI sin reescribir la integración.
- Doblaje y localización multilingüe: los siete idiomas soportados y los controles de estilo permiten adaptar un mismo guion a distintos mercados ajustando tono y prosodia.
- Accesibilidad y lectura de pantalla: la baja latencia y el funcionamiento en hardware modesto (GPUs desde 4 GB o CPU) lo hacen apto para entornos de escritorio y dispositivos con recursos limitados.
- Prototipado rápido de interfaces de voz: el servidor `tontaube` y el playground online permiten validar flujos de streaming con SSE antes de desplegar infraestructura propia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card y en el repositorio de benchmarks:

| Escenario | Métrica | Valor |
|---|---|---|
| RTX 5090, `start_mode` fast | Tiempo hasta primer audio | 25 ms |
| RTX 5090, `start_mode` natural | Tiempo hasta primer audio | 40 ms |
| RTX 5090, adaptador int4, fast | Velocidad de stream | ~22x tiempo real |
| RTX 5090, adaptador int4, natural | Velocidad de stream | ~27x tiempo real |
| CPU AMD Ryzen 7 5800X (8 núcleos) | Cómputo por segundo de audio | 0,8–0,96 s |
| CPU AMD Ryzen 7 5800X (8 núcleos) | Tiempo hasta primer audio | 0,8–2,2 s |

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de voz) en la información disponible. Los valores anteriores son mediciones del autor y se presentan como orientativos, no como requisitos.

## Requisitos de hardware

- VRAM estimada: el adaptador en bf16 ocupa 2,0 GB; la variante int4 ocupa 0,4 GB y ahorra unos 0,65 GiB. El servidor funciona en GPUs NVIDIA desde 4 GB de memoria.
- GPU recomendadas: RTX 5090 para latencia mínima (25 ms hasta primer audio); GPUs con 11,5 GiB o más y compute capability 8.0 o superior ejecutan automáticamente el adaptador bf16; GPUs menores, hasta 4 GB, usan `adapter_int4.safetensors`.
- CPU: Linux x86-64 con AVX2, FMA y F16C; la carpeta `cpu/` ocupa 1,5 GB y el decodificador de TontaubeV1.1-Flash 0,4 GB. No requiere PyTorch.
- Cabe en GPU de consumo: sí, en tarjetas desde 4 GB de VRAM.
- Opciones de despliegue: servidor propio `tontaube` (Python 3.12) con endpoints `/stream`, `/predict` y `/v1/audio/speech`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en RTX 5090 un stream corre a 22–27 veces tiempo real y en la CPU indicada a aproximadamente tiempo real.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, benchmarks de calidad o licencia) que permitan una comparativa rigurosa. El único modelo relacionado documentado es el propio VibeVoice-1.5B de Microsoft, empleado aquí como decodificador acústico, y el modelo base TontaubeV1.1-int4, del mismo autor. Comparativa con alternativas de la categoría: no disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el servidor `tontaube` y, en GPU, la descarga del modelo base TontaubeV1.1-int4 para el componente CB0.
- La licencia tontaube-community-model-license-1.0 es de tipo "other"; deben revisarse sus términos antes de cualquier uso comercial, ya que no se detallan en la información disponible.
- Riesgo de uso indebido de la clonación de voz (suplantación, deepfakes); la model card no describe salvaguardas específicas.
- No se han publicado métricas de calidad de síntesis (MOS, similitud de hablante, WER) que permitan evaluar la fidelidad frente a alternativas.
- El soporte de CPU tiene limitaciones funcionales declaradas: el servidor CPU "no acepta todavía" algunos campos disponibles en GPU (clonación, `controls`, `start_mode`, `sample_rate`), según el repositorio de inferencia.
- Los datos de latencia y throughput son mediciones del autor en hardware concreto y pueden no reproducirse en otros equipos.
- El modelo tiene un volumen de adopción muy bajo (29 descargas, 3 likes en el momento de la consulta), lo que limita la validación independiente.
- No se dispone de información sobre sesgos, composición de datos de entrenamiento ni evaluación multilingüe por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TontaubeAI/TontaubeV1.1-Turbo
- Modelo base: https://huggingface.co/TontaubeAI/TontaubeV1.1-int4
- Modelo TontaubeV1.1: https://huggingface.co/TontaubeAI/TontaubeV1.1
- Decodificador acústico VibeVoice-1.5B: https://huggingface.co/microsoft/VibeVoice-1.5B
- Repositorio de inferencia: https://github.com/craitech/tontaube
- Benchmarks: https://github.com/craitech/tontaube/blob/v1.4.1/BENCHMARKS.md#tontaubev11-turbo
- Benchmarks en CPU: https://github.com/craitech/tontaube/blob/v1.4.1/BENCHMARKS.md#tontaubev11-turbo-on-the-cpu
- Guía de niveles de GPU: https://github.com/craitech/tontaube/blob/v1.4.1/README.md#gpu-tiers-what-a-server-with-turbo-sets-by-itself
- Documentación de inferencia Turbo: https://github.com/craitech/tontaube/blob/v1.4.1/README.md#tontaubev11-turbo
- Playground online: https://tontaube.ai/playground
- Licencia: https://huggingface.co/TontaubeAI/TontaubeV1.1-Turbo/blob/main/LICENSE
