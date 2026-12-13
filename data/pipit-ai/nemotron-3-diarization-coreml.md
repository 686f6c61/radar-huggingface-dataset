# pipit-ai/nemotron-3-diarization-coreml

## Resumen

Nemotron 3 Diarization CoreML es una conversión a CoreML del modelo Nemotron 3 Diarization de NVIDIA, un sistema de diarización de hablantes en streaming (Sortformer) capaz de distinguir hasta 8 voces simultáneas. Lo publica pipit-ai y está pensado para ejecutarse íntegramente en dispositivo en plataformas Apple (macOS 14+ e iOS 17+), aprovechando el Neural Engine o la GPU mediante la librería FluidAudio. El modelo base es un transformer RoPE de 31 capas con unos 100 millones de parámetros y resolución de salida de 10 ms.

La relevancia de esta conversión reside en que traslada un modelo de diarización de calidad de servidor a hardware de consumo Apple sin depender de la nube. Según la model card, reproduce la precisión del modelo original de NVIDIA en el conjunto AMI MHM: 9,47 DER en modo `offline` frente a los 9,25 de la tarjeta de NVIDIA, con una diferencia atribuida al runtime fp16 de CoreML frente al bf16 en GPU. Además, el preset `fast128` alcanza 9,36 DER con 100 % de acierto en el conteo de hablantes en las 16 reuniones de test de AMI.

El paquete ofrece varios presets que intercambian latencia, precisión y tamaño: desde `low` con 1,04 s de latencia hasta `offline` con 30,4 s, pasando por variantes split cuantizadas W8A8 de solo 95 MB totalmente residentes en el ANE. Todo el repositorio ocupa 1,2 GB e incluye pesos en formato CoreML (`.mlpackage`/`.mlmodelc`), no safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer RoPE de 31 capas (Sortformer, diarizacion en streaming) |
| Parametros totales | ~100 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio configurable por preset (desde 0,72 s hasta 27,2 s de audio por llamada) |
| Tipos de cuantizacion | fp16 (presets monoliticos) y W8A8 (presets split) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma en teoria) |
| Licencia | openmdw-1.1 |
| Formato de pesos | CoreML (`.mlpackage`/`.mlmodelc`), con fichero auxiliar `pre_encode_proj_t.bin` en los presets split |

## Arquitectura y entrenamiento

El modelo es un transformer con embeddings rotatorios (RoPE) de 31 capas y aproximadamente 100 millones de parámetros, diseñado para diarización de hablantes en streaming con hasta 8 hablantes simultáneos. La salida tiene resolución de 10 ms y el modelo consume audio mono a 16 kHz. La arquitectura sigue el enfoque Sortformer de NVIDIA, que formula la diarización como una tarea de ordenación de hablantes sobre una caché de hablantes más una FIFO de frames y una ventana de audio, lo que permite procesar flujos continuos sin recortes arbitrarios.

La model card no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base de NVIDIA, no a esta conversión. La innovación técnica de esta versión es la conversión a CoreML con dos modos de grafo: monolítico (un único fichero, integración más simple) y split (la parte previa al transformer, incluyendo stacking de features, proyección 1024→512, empaquetado de estado y máscaras, se ejecuta en el host, y el subgrafo CoreML queda 100 % residente en el ANE). Los presets split W8A8 reducen el peso a 95 MB y mantienen el conteo de hablantes al 100 % en la ventana de 10,24 s.

## Capacidades

- Diarización de hablantes en streaming con hasta 8 hablantes simultáneos.
- Detección de actividad de voz (VAD) integrada en el pipeline de diarización.
- Salida con resolución temporal de 10 ms (probabilidades por hablante y frames).
- Ejecución totalmente en dispositivo en Apple Silicon (ANE o GPU) mediante FluidAudio.
- Presets con distintos compromisos latencia/precisión: desde 1,04 s hasta 30,4 s de latencia.
- Conteo de hablantes por reunión (speaker-counting accuracy) con hasta 100 % en el preset `fast128`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de audio especializado.
- Capacidades multilingües: no documentadas; al operar sobre características acústicas, el idioma no debería afectar, pero no se aportan datos.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes en macOS: el preset `fast32` (2,88 s de latencia, 9,53 DER) permite procesar reuniones grabadas o en curso y asignar cada segmento a un hablante, integrándose en apps de notas que ya usan FluidAudio.
- Subtitulado casi en vivo en iOS: el preset `low` con 1,04 s de latencia y FIFO grande (264) es adecuado para captions con identificación de hablante en conversaciones de dos o pocas personas.
- Análisis de llamadas de atención al cliente en local: el preset `fast128` (100 % de acierto en conteo de hablantes) permite separar agente y cliente en grabaciones de call center sin enviar audio a la nube, cumpliendo requisitos de privacidad.
- Diarización por lotes de archivos de audio: el preset `offline` con 904x de velocidad en tiempo real y 30,4 s de latencia es la opción más rápida para procesar grandes volúmenes de grabaciones en un Mac.
- Apps de accesibilidad: identificación de quién habla en tiempo real en el dispositivo para personas con dificultades auditivas, usando el preset split W8A8 de 95 MB que cabe holgadamente y se ejecuta en el ANE.
- Investigación en procesamiento de voz: banco de pruebas para comparar protocolos de evaluación (referencias forzadas, collar 0) y estudiar el efecto de la ventana y la cuantización en el conteo de hablantes.
- Integración en pipelines de transcripción existentes: al ser un componente de diarización, se puede encadenar con un ASR para producir transcripciones etiquetadas por hablante en apps macOS/iOS.

## Benchmarks y rendimiento

Resultados en AMI MHM test (16 reuniones, referencias de alineamiento forzado, collar 0, solapamiento incluido), según la model card:

| Preset | Tamano | Audio/llamada | Latencia | DER | SCA | Wall RTFx |
|---|---|---|---|---|---|---|
| `fast128` | 190 MB | 10,24 s | 10,56 s | 9,36 | 100,0 | 546x |
| `offline` | 190 MB | 27,2 s | 30,40 s | 9,47 | 87,5 | 904x |
| `fast32` | 190 MB | 2,56 s | 2,88 s | 9,53 | 93,8 | 179x |
| `c128-split-w8a8` | 95 MB | 10,24 s | 10,56 s | 9,63 | 100,0 | 364x |
| `low` | 190 MB | 0,72 s | 1,04 s | 9,75 | 75,0 | 31x |
| `fast32-split-w8a8` | 95 MB | 2,56 s | 2,88 s | 9,76 | 75,0 | 185x |
| `fast` | 190 MB | 0,72 s | 1,04 s | 10,07 | 68,8 | 44x |

Referencia del modelo original de NVIDIA bajo el mismo protocolo: 9,25 DER / 87,5 SCA en `offline` y 9,48 / 81,25 a 1,04 s de latencia. Las cifras de RTFx corresponden a un MacBook con M5 Pro en flujo único, ruta ANE para los presets split.

## Requisitos de hardware

- Ejecución en dispositivo Apple Silicon (M-series) con macOS 14+ o iOS 17+; no requiere GPU dedicada.
- Presets monoliticos: 190 MB de pesos en fp16; el preset `offline` no puede residir en el ANE por límite del compilador y usa GPU/CPU.
- Presets split W8A8: 95 MB de pesos, 100 % residentes en el ANE.
- Memoria: el repositorio completo ocupa 1,2 GB, pero cada preset carga solo su fichero; el consumo en ejecución no se detalla en la model card.
- Despliegue mediante FluidAudio (Swift); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo CoreML de audio.
- Rendimiento: hasta 904x de velocidad en tiempo real en `offline` y 546x en `fast128` sobre M5 Pro; el preset `low` baja a 31x por el mayor coste por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | DER (AMI MHM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3 Diarization CoreML (este) | ~100 M | hasta 27,2 s de audio por llamada | 9,36–10,07 segun preset | openmdw-1.1 | Hugging Face (CoreML) |
| Nemotron 3 Diarization (NVIDIA, base) | ~100 M | configurable | 9,25 (offline), 9,48 (1,04 s) | openmdw-1.1 | Hugging Face (bf16) |
| Alternativas de diarizacion (pyannote, NeMo) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo aporta comparación directa con el modelo base de NVIDIA; no se han publicado comparativas con otros sistemas de diarización en la información disponible.

## Limitaciones y advertencias

- La precisión depende fuertemente de la ventana: ventanas cortas (0,72 s) degradan el conteo de hablantes hasta 68,8–75,0 %, incluso en fp16.
- La cuantización W8A8 en ventanas cortas (`fast32-split-w8a8`) pierde 18,8 puntos de acierto en conteo de hablantes frente a fp16.
- El preset `offline` no puede ejecutarse en el ANE por limitación del compilador de CoreML y tiene 30,4 s de latencia.
- La diferencia de ~0,25 DER frente a NVIDIA se atribuye al runtime fp16 de CoreML frente a bf16 en GPU; no es un fallo corregible sin cambiar de precisión.
- Licencia openmdw-1.1: conviene revisar sus términos antes de uso comercial, aunque la model card no detalla restricciones adicionales.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede haber asignaciones erróneas de hablante en solapamientos o audio ruidoso.
- No hay información sobre sesgos por acento, género o idioma; el modelo no documenta evaluación fuera de AMI.
- Solo soportado en plataformas Apple; no hay conversión a otros runtimes en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pipit-ai/nemotron-3-diarization-coreml
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Librería FluidAudio: https://github.com/FluidInference/FluidAudio
- Referencias de alineamiento forzado: https://github.com/nttcslab-sp/diar-forced-alignment
- Paper citado (arXiv:2507.18446): https://arxiv.org/abs/2507.18446
