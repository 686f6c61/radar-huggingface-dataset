# vanch007/Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP

## Resumen

Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP es un port cuantizado a 6 bits en formato MLX del modelo fishaudio/realtime1-mini-thinker, desarrollado por el usuario vanch007 para ejecución local en Apple Silicon. Se trata de un modelo de audio-texto-a-texto (pipeline audio-text-to-text) orientado a agentes de voz en tiempo real, con arquitectura híbrida MoE basada en Qwen3.5-35B-A3B (Gated DeltaNet), un codificador de audio causal en streaming de 32 capas y una cabeza de decodificación especulativa MTP de 1 capa.

El modelo resuelve la necesidad de razonamiento de voz de baja latencia en local: codifica audio de 16 kHz en 30-41 ms, logra un TTFT de 206-226 ms desde audio bruto y decodifica a 59,5 tok/s (75,3 tok/s con MTP activado, K=2). Su relevancia radica en combinar tres características poco habituales en un port comunitario: cuantización de alta precisión (6 bits, group_size=64) que mantiene la fidelidad de razonamiento y tool calling, preservación completa de la cabeza MTP (785 tensores) que otros ports descartaron, y una ablación quirúrgica de rechazo (abliterated) aplicada solo a las capas L16-L38 sin tocar el encoder de audio ni las capas de fusión.

El modelo está etiquetado como "uncensored" y "abliterated", lo que implica la eliminación ortogonal de direcciones de rechazo en las proyecciones de atención y en los 256 expertos enrutados, orientado a usos sin restricciones de contenido. Su licencia es la Fish Audio Community License 1.1, que condiciona el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE (Qwen3.5-35B-A3B, Gated DeltaNet) + encoder de audio causal en streaming de 32 capas + cabeza MTP de 1 capa |
| Parametros totales | 35B (según model card) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (group_size=64); encoder de audio en BF16 sin modificar |
| Idiomas soportados | en, zh |
| Licencia | fish-audio-community-license-1.1 |
| Formato de pesos | MLX safetensors (mtp.safetensors, audio_encoder.safetensors, pesos del tower) |

## Arquitectura y entrenamiento

El modelo base es fishaudio/realtime1-mini-thinker, una arquitectura híbrida que combina un tower de texto MoE de 35B parámetros totales y 3B activos (Qwen3.5-35B-A3B con Gated DeltaNet), un encoder de audio causal en streaming de 32 capas que procesa audio a 16 kHz, y una cabeza de decodificación especulativa MTP (multi-token prediction) de 1 capa. El port de vanch007 mantiene el encoder de audio en BF16 íntegro (1,30 GB) y preserva los 785 tensores `mtp.*` en 6 bits (0,69 GB), lo que permite usar motores MLX con soporte MTP como oMLX.

La innovación principal del port es la ablación quirúrgica de MoE y atención aplicada únicamente a las capas L16-L38: se ortogonalizan las direcciones de rechazo en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y los 256 expertos enrutados (`switch_mlp.down_proj`), dejando intactas las capas L0-L15 de fusión de audio, el encoder y la cabeza MTP. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento a partir de entrada de audio directa (audio-text-to-text), con modo de razonamiento mediante etiquetas think.
- Codificación de audio causal en streaming a 16 kHz con latencia de 30-41 ms.
- Tool calling y function calling nativo mediante etiquetas tool_call.
- Razonamiento multi-paso y soporte para agentes de voz en tiempo real.
- Decodificación especulativa mediante cabeza MTP (hasta 1,27× de aceleración con K=2 y 52,6% de tasa de aceptación).
- Capacidades multilingües limitadas a inglés (en) y chino (zh).
- Modo "uncensored" mediante ablación de direcciones de rechazo en capas L16-L38.
- Integración con TTS en streaming de 44,1 kHz (Drama-3-MLX-4bit) para pipelines de voz completos.

## Casos de uso

- Agentes de voz en tiempo real en local: el modelo codifica audio en 30-41 ms y responde con TTFT de ~206-226 ms, lo que permite conversaciones naturales por voz sin depender de la nube en Macs de 36-128 GB.
- Asistente técnico por voz en inglés: en pruebas con audio técnico (`02_en_reasoning`) el modelo produce recomendaciones estructuradas y precisas (por ejemplo, configuración de Mac de 128 GB) con TTFT de 239,5 ms, adecuado para consultas técnicas habladas.
- Atención al cliente automatizada en inglés y chino: el soporte multilingüe en/zh y el tool calling nativo permiten gestionar conversaciones multi-turno con integración de funciones externas (consultas de pedidos, reservas).
- Pipelines de voz completos con TTS: emparejado con Drama-3-MLX-4bit (44,1 kHz, RTF 2,66×) forma un stack de ASR-razonamiento-TTS co-residente en Apple Silicon con carga en 0,26 s.
- Razonamiento con tool calling en flujos agénticos: las etiquetas think y tool_call nativas permiten encadenar razonamiento y llamadas a herramientas en un solo modelo sin orquestación externa.
- Despliegue sin restricciones de contenido: la ablación de rechazo permite usos creativos o de investigación donde los filtros de seguridad del modelo base resultan limitantes, siempre dentro de los términos de la licencia comunitaria.
- Evaluación local en Apple Silicon: el port sirve como referencia para benchmarks MLX puros (sin PyTorch) con carga en frío de 2,24 s y 28,61 GiB de RAM unificada activa.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M3 Max de 128 GB (MLX puro, sin PyTorch):

| Metrica | Valor |
|---|---|
| Tiempo de carga en frío | 2,24 s |
| RAM unificada activa | 28,61 GiB |
| Codificación de audio 16 kHz (32L causal MLX) | 30,3-41,3 ms |
| TTFT desde audio bruto (EN / ZH) | 206,6 ms / 225,9 ms |
| Velocidad de decodificación (MTP OFF → MTP K=2 ON) | 59,5 tok/s → 75,3 tok/s (1,27×, 52,6% aceptación) |
| TTS emparejado (Drama-3-MLX-4bit, 44,1 kHz) | Carga co-residente 0,26 s, RTF estable 2,66× |

Comparativa del autor frente a Haru-4B (haru_mlx BF16) con entradas de audio EN/ZH idénticas:

| Dimensión | Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP + Drama-3 | Haru-4B (haru_mlx BF16) |
|---|---|---|
| Arquitectura | 35B-A3B audio-directo con razonamiento think + TTS 44,1 kHz | 4B end-to-end 7,5 Hz full-duplex |
| Velocidad / latencia | Enc. audio 30-41 ms, TTFT 206-239 ms, 56,9-59,5 tok/s; TTS RTF 2,66× | Stream RTF 0,35×, ZH TTFA 595 ms |
| Razonamiento técnico EN | Correcto y estructurado (TTFT 239,5 ms) | Alucinación (monólogo no relacionado) |
| Q&A hablado ZH | Respuesta concisa y densa | Línea genérica breve |
| Tool calling y uncensored | Sí, think/tool_call nativos, ablación y MTP | No, modelo chat 4B base |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 28,61 GiB activos en el port de 6 bits (tower de texto 6 bits + encoder BF16 1,30 GB + cabeza MTP 0,69 GB); el repo ocupa 32,1 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 36 GB, 48 GB, 64 GB o 128 GB (validado en M3 Max de 128 GB); no está pensado para GPUs NVIDIA ni CUDA (formato MLX).
- Cabe en GPU de consumo: sí, en Macs con 36 GB o más de memoria unificada.
- Opciones de despliegue: MLX (librería `mlx`), motores con soporte MTP como oMLX; script `run_audio.py` incluido para audio-in → text-out.
- Latencia y throughput: carga en frío 2,24 s, codificación de audio 30-41 ms, TTFT 206-226 ms, 59,5 tok/s sin MTP y 75,3 tok/s con MTP K=2; TTS emparejado con RTF 2,66×.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP | 35B totales / 3B activos | no disponible | TTFT 206-226 ms, 59,5-75,3 tok/s, enc. audio 30-41 ms | fish-audio-community-license-1.1 | Hugging Face (MLX, Apple Silicon) |
| Haru-4B (haru_mlx BF16) | 4B | no disponible | Stream RTF 0,35×, ZH TTFA 595 ms; falla en razonamiento técnico EN según el autor | no disponible | Hugging Face (MLX) |
| fishaudio/realtime1-mini-thinker (base) | 35B totales / 3B activos | no disponible | Referencia del port; sin ablación ni cuantización 6-bit | fish-audio-community-license-1.1 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo solo cubre inglés y chino, sin soporte declarado para castellano.
- Riesgo de alucinación: presente en modelos de razonamiento de voz; el autor documenta alucinaciones en el modelo comparado Haru-4B, pero no cuantifica la tasa del propio modelo.
- Limitaciones de contexto o idioma: longitud de contexto no disponible; idiomas limitados a en y zh.
- Restricciones de licencia: Fish Audio Community License 1.1 condiciona el uso comercial; es necesario revisar los términos antes de producción.
- El etiquetado "uncensored"/"abliterated" implica que el modelo puede generar contenido sin los filtros del modelo base; requiere salvaguardas externas en producción.
- El port es específico para Apple Silicon (MLX); no es desplegable en GPUs NVIDIA/CUDA sin conversión.
- El recuento de parámetros está sin verificar según la propia ficha de Hugging Face; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- La ablación quirúrgica de L16-L38 puede degradar capacidades no evaluadas; el autor solo reporta pruebas cualitativas en dos casos (EN reasoning y ZH voice).

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- TTS emparejado: https://huggingface.co/vanch007/Drama-3-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
