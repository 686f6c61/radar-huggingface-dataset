# vanch007/Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP

## Resumen

Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP es un port cuantizado a 6 bits en formato MLX del modelo fishaudio/realtime1-mini-thinker, desarrollado por el usuario vanch007. Se trata de un modelo de audio-lenguaje de tipo MoE (35B parametros totales, 3B activos) basado en la arquitectura hibrida Qwen3.5-35B-A3B con Gated DeltaNet, un codificador de audio causal de 32 capas y una cabeza de decodificacion especulativa MTP de una capa. El modelo original es de Fish Audio y esta disenado para agentes de voz full-duplex que reciben audio directamente y generan texto con razonamiento.

La relevancia de este port radica en tres decisiones tecnicas: la cuantizacion a 6 bits con group_size=64 para Apple Silicon (28,6 GiB de RAM activa), la preservacion completa de la cabeza MTP (785 tensores mtp.*) que otros ports comunitarios eliminaron, y una "abliteracion quirurgica" aplicada solo en las capas L16-L38 que elimina direcciones de rechazo en atencion y expertos MoE sin tocar las capas de fusion de audio L0-L15, el codificador de audio ni la cabeza MTP. El resultado es un modelo "uncensored" con mejor fidelidad en razonamiento de voz y tool calling que los ports de 3 y 4 bits, pensado para Macs de 36 GB en adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Qwen3.5-35B-A3B con Gated DeltaNet) + codificador de audio causal de 32 capas + cabeza MTP de 1 capa |
| Parametros totales | 35B (segun model card del port) |
| Parametros activos | 3B (segun model card del port) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (group_size=64) en MLX; codificador de audio en BF16 sin modificar; MTP en 6 bits |
| Idiomas soportados | en, zh |
| Licencia | fish-audio-community-license-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida MoE con Gated DeltaNet (atencion lineal) combinada con atencion causal clasica, de 35B parametros totales y 3B activos, identificada en la model card como Qwen3.5-35B-A3B. Sobre esa torre de texto se acopla un codificador de audio causal en streaming de 32 capas que procesa audio de 16 kHz directamente, y una cabeza de decodificacion especulativa MTP (Multi-Token Prediction) de una capa que acelera la generacion. El pipeline es audio-text-to-text: el modelo recibe audio bruto y produce texto, con soporte de modo de razonamiento mediante etiquetas think.

Este port concreto no ha sido reentrenado: es una cuantizacion y modificacion de pesos del modelo de Fish Audio. Los cambios aplicados son la cuantizacion a 6 bits de la torre de texto y de la cabeza MTP, la preservacion de los 785 tensores mtp.* (0,69 GB en 6 bits), el mantenimiento del codificador de audio en BF16 sin modificar (1,30 GB, latencia de codificacion de 30-41 ms en M3 Max) y una abliteracion quirurgica que ortogonaliza direcciones de rechazo en linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj y los 256 expertos enrutados (switch_mlp.down_proj) unicamente en las capas L16-L38. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto a partir de audio bruto (audio-text-to-text), con codificacion de audio en streaming de 30-41 ms.
- Razonamiento con modo think (etiquetas think) y soporte nativo de tool calling / function calling mediante etiquetas tool_call.
- Razonamiento tecnico en ingles y respuesta hablada de alta densidad en chino, segun las pruebas del autor.
- Comportamiento "uncensored" mediante abliteracion quirurgica en las capas L16-L38, sin modificar la fusion de audio ni el codificador.
- Decodificacion especulativa con cabeza MTP preservada, compatible con motores MLX MTP (oMLX): K=2 con 52,6% de aceptacion.
- Capacidades multilingues limitadas a ingles y chino.
- Pensado para agentes de voz full-duplex y pipelines de voz en tiempo real.

## Casos de uso

- Agente de voz en tiempo real en Apple Silicon: el modelo recibe audio de 16 kHz directamente con 30-41 ms de codificacion y 206-226 ms de TTFT, lo que permite construir asistentes conversacionales de baja latencia emparejados con un TTS en streaming como Drama-3-MLX-4bit.
- Atencion al cliente automatizada en ingles y chino: el modelo gestiona turnos de voz con razonamiento y tool calling nativo, adecuado para consultas tecnicas donde se requiere invocar funciones o consultar sistemas externos.
- Asistente tecnico local sin conexion: con 28,6 GiB de RAM activa cabe en Macs de 36 GB o superiores, permitiendo despliegues 100% locales sin dependencia de la nube.
- Pipelines de razonamiento con herramientas: el soporte nativo de etiquetas tool_call y think permite integrar el modelo en flujos de agente multi-paso que reciben instrucciones habladas y ejecutan acciones.
- Generacion de respuestas habladas de alta densidad en chino: las pruebas del autor muestran respuestas concisas y estructuradas en preguntas habladas, util para asistentes de voz en mandarin.
- Investigacion sobre abliteracion y seguridad en modelos MoE: el port documenta una tecnica quirurgica de ortogonalizacion de direcciones de rechazo limitada a capas concretas, sirviendo como referencia reproducible para estudiar el efecto de la abliteracion en modelos hibridos de audio.
- Evaluacion de decodificacion especulativa MTP en MLX: al preservar la cabeza MTP completa, el modelo permite medir ganancias de throughput (59,5 a 75,3 tok/s con K=2) en motores MLX.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (M3 Max 128 GB, MLX puro, emparejado con Drama-3-MLX-4bit):

| Metrica | Valor |
|---|---|
| Tiempo de carga en frio | 2,24 s |
| RAM unificada activa | 28,61 GiB |
| Codificacion de audio 16 kHz (32L causal MLX) | 30,3 - 41,3 ms |
| TTFT desde audio bruto (EN / ZH) | 206,6 ms / 225,9 ms |
| Velocidad de decodificacion (MTP OFF -> MTP K=2 ON) | 59,5 tok/s -> 75,3 tok/s (1,27x, 52,6% de aceptacion) |
| TTS emparejado (Drama-3-MLX-4bit, 44,1 kHz) | Carga co-residente 0,26 s, RTF estable 2,66x |

Comparativa del autor frente a Haru-4B (haru_mlx BF16) con las mismas entradas de audio EN/ZH:

| Dimension | Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP + Drama-3-MLX-4bit | Haru-4B (haru_mlx BF16) |
|---|---|---|
| Arquitectura | 35B-A3B audio-directo con razonamiento + TTS MLX 44,1 kHz | 4B end-to-end full-duplex de latente continuo 7,5 Hz |
| Velocidad / latencia | Codificacion 30-41 ms, TTFT 206-239 ms, 56,9-59,5 tok/s; TTS RTF 2,66x | Stream RTF 0,35x, TTFA ZH 595 ms |
| Razonamiento tecnico EN | Correcto y estructurado (TTFT 239,5 ms) | Alucinacion con monologo no relacionado |
| Q&A hablado ZH | Respuesta concisa y de alta densidad | Respuesta generica breve |
| Tool calling y uncensored | Soporte nativo think/tool_call + abliteracion quirurgica + MTP | Modelo base de chat 4B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM activa estimada: 28,61 GiB de RAM unificada activa en M3 Max 128 GB, segun el autor; el tamano del repositorio es de 32,1 GB.
- GPU recomendadas: Apple Silicon con 36 GB, 48 GB, 64 GB o 128 GB de memoria unificada (el autor indica que cabe comodamente en esos perfiles).
- Compatibilidad con GPU consumer: no aplica a GPUs NVIDIA/AMD; el formato MLX esta orientado exclusivamente a Apple Silicon.
- Opciones de despliegue: motores MLX (incluido oMLX con soporte MTP); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados (M3 Max 128 GB): carga en frio 2,24 s, TTFT 206,6 ms (EN) / 225,9 ms (ZH), decodificacion 59,5 tok/s con MTP desactivado y 75,3 tok/s con MTP K=2 activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP | 35B totales / 3B activos | no disponible | TTFT 206-239 ms, 59,5-75,3 tok/s en M3 Max | fish-audio-community-license-1.1 | Hugging Face (51 descargas) |
| fishaudio/realtime1-mini-thinker (modelo base) | 35B totales / 3B activos | no disponible | no disponible en la informacion proporcionada | fish-audio-community-license-1.1 | Hugging Face |
| Haru-4B (haru_mlx BF16) | 4B | no disponible | RTF 0,35x en streaming, TTFA ZH 595 ms | no disponible | Hugging Face |

La comparativa con Haru-4B proviene de las pruebas del propio autor del port y no de evaluaciones independientes. No se dispone de datos de otros modelos de audio-lenguaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero la abliteracion quirurgica elimina direcciones de rechazo en L16-L38, lo que puede reducir la capacidad del modelo de negarse a peticiones daninas o sensibles.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; las pruebas del autor muestran alucinacion en el modelo comparado Haru-4B, no en este, pero no hay evaluaciones independientes.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta disponible.
- Restricciones de licencia: la fish-audio-community-license-1.1 es una licencia "other" que debe revisarse antes de cualquier uso comercial; no se detallan sus terminos en la informacion disponible.
- Caveat para produccion: el port esta orientado exclusivamente a Apple Silicon (MLX) y no es portable directamente a GPUs NVIDIA; el tamano del repositorio (32,1 GB) exige Macs de al menos 36 GB de memoria unificada.
- La model card del port no documenta el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion del modelo base.
- El recuento de parametros no ha sido verificado por la plataforma; los datos de arquitectura provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- TTS emparejado recomendado por el autor: https://huggingface.co/vanch007/Drama-3-MLX-4bit
