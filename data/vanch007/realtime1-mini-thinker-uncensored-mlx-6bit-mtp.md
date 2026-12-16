# vanch007/Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP

## Resumen

Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP es una cuantizacion de 6 bits en formato MLX del modelo fishaudio/realtime1-mini-thinker, un modelo de audio-lenguaje (audio-text-to-text) disenado para agentes de voz en tiempo real. Lo publica el usuario vanch007 y esta orientado exclusivamente a Apple Silicon, con un peso activo de 28,6 GiB en RAM unificada.

El modelo base combina una torre de texto MoE de 35B parametros totales y 3B activos (arquitectura hibrida Qwen3.5-35B-A3B con Gated DeltaNet), un codificador de audio causal en streaming de 32 capas y una cabeza MTP de decodificacion especulativa de 1 capa. Esta version aplica una ablacion quirurgica de rechazo (abliterated) en las capas L16-L38 y preserva la cabeza MTP completa, algo que otras cuantizaciones comunitarias habian eliminado.

Su relevancia radica en ofrecer inferencia de audio a texto de baja latencia (TTFT de 206-226 ms desde audio crudo) en hardware de consumo de Apple, con soporte nativo de razonamiento y tool calling, pensado para emparejarse con un motor TTS en streaming como Drama-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: MoE Qwen3.5-35B-A3B (Gated DeltaNet) + codificador de audio causal de 32 capas + cabeza MTP de 1 capa |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (group_size=64) en MLX; codificador de audio en BF16 sin modificar |
| Idiomas soportados | en, zh |
| Licencia | fish-audio-community-license-1.1 (other) |
| Formato de pesos | MLX (safetensors: modelo principal, audio_encoder.safetensors, mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina un transformer MoE con Gated DeltaNet (una variante de atencion lineal) para la torre de texto, con 35B parametros totales y 3B activos por token. A esto se anade un codificador de audio causal en streaming de 32 capas que procesa audio a 16 kHz, y una cabeza de decodificacion especulativa MTP (Multi-Token Prediction) de 1 capa que acelera la generacion.

Esta cuantizacion concreta aplica tres modificaciones sobre el modelo base: cuantizacion a 6 bits con group_size=64 en la torre de texto (28,6 GiB de RAM activa), preservacion integra de los 785 tensores de la cabeza MTP (0,69 GB en 6 bits) y ablacion quirurgica de direcciones de rechazo en las capas L16-L38 (proyecciones out_proj de atencion lineal y self-attention, shared_expert.down_proj y los 256 expertos enrutados), dejando intactas las capas L0-L15 de fusion de audio, el codificador de audio y la MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto a partir de audio (audio-text-to-text) con razonamiento explicito mediante etiquetas think.
- Razonamiento tecnico en ingles y respuesta hablada concisa en chino.
- Tool calling y function calling nativos (etiquetas tool_call).
- Modo de razonamiento multi-paso orientado a agentes de voz.
- Procesamiento de audio en streaming con codificacion causal de baja latencia (30-41 ms).
- Decodificacion especulativa mediante cabeza MTP para acelerar la generacion.
- Modelo abliterated (sin direcciones de rechazo) en las capas L16-L38.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agente de voz en tiempo real en macOS: el modelo procesa audio a 16 kHz con TTFT de 206-226 ms y se empareja con un TTS en streaming (por ejemplo Drama-3-MLX-4bit a 44,1 kHz) para construir un asistente conversacional full-duplex local en un Mac de 36-128 GB.
- Atencion al cliente automatizada en ingles y chino: la ventana de audio directo y el modo think permiten respuestas estructuradas y concisas en conversaciones multi-turno sin depender de la nube.
- Asistente tecnico de voz: el modelo genera recomendaciones tecnicas estructuradas (por ejemplo, seleccion de hardware) a partir de consultas habladas, con razonamiento explicito antes de responder.
- Automatizacion con tool calling por voz: las etiquetas tool_call permiten invocar funciones externas (calendario, busqueda, control de dispositivos) desde comandos hablados en un pipeline de agentes.
- Transcripcion y analisis de audio en local: el codificador causal de 32 capas permite procesar flujos de audio en tiempo real para resumen o Q&A sobre contenido hablado.
- Prototipado de investigacion en modelos de voz sin censura: la ablacion quirurgica de rechazo facilita estudiar el comportamiento del modelo en dominios sensibles manteniendo intacta la fusion de audio.
- Pipelines de CI/CD para evaluacion de agentes de voz: la carga en frio de 2,24 s y la decodificacion de 57-60 tok/s permiten ejecutar pruebas automatizadas de latencia y calidad en Apple Silicon.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M3 Max de 128 GB, en MLX puro, emparejado con Drama-3-MLX-4bit:

| Metrica | Valor |
|---|---|
| Tiempo de carga en frio | 2,24 s |
| RAM unificada activa | 28,61 GiB |
| Codificacion de audio 16 kHz (32 capas causales) | 30,3 - 41,3 ms |
| TTFT desde audio crudo (EN / ZH) | 206,6 ms / 225,9 ms |
| Velocidad de decodificacion | 56,9 - 59,5 tok/s |
| TTS emparejado (Drama-3-MLX-4bit, 44,1 kHz) | carga 0,26 s, RTF 2,66x |

Comparativa cualitativa del autor frente a Haru-4B (haru_mlx BF16) con las mismas entradas de audio EN/ZH:

| Dimension | Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP + Drama-3 | Haru-4B (haru_mlx BF16) |
|---|---|---|
| Arquitectura | 35B-A3B audio-directo con razonamiento think + TTS 44,1 kHz | 4B end-to-end full-duplex de latentes continuos a 7,5 Hz |
| Velocidad / latencia | Audio enc 30-41 ms, TTFT 206-239 ms, 56,9-59,5 tok/s; TTS RTF 2,66x | Stream RTF 0,35x, TTFA en ZH 595 ms |
| Razonamiento tecnico EN | Correcto y estructurado (TTFT 239,5 ms) | Alucinacion con monologo irrelevante |
| Q&A hablado ZH | Respuesta hablada concisa y densa | Respuesta generica de una linea |
| Tool calling y uncensored | Si, nativo con think y tool_call | No, modelo base de chat de 4B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 28,61 GiB de RAM unificada activa en cuantizacion de 6 bits; el codificador de audio ocupa 1,30 GB en BF16 y la cabeza MTP 0,69 GB en 6 bits.
- GPU recomendadas: Apple M3 Max con 36 GB, 48 GB, 64 GB o 128 GB de memoria unificada; el autor la ha validado en un M3 Max de 128 GB.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con al menos 36 GB de memoria unificada; no es compatible con GPU NVIDIA ni AMD (formato MLX).
- Opciones de despliegue: MLX (script run_audio.py incluido), motores MLX con soporte MTP como oMLX; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frio 2,24 s, TTFT 206,6 ms (EN) / 225,9 ms (ZH), decodificacion 56,9-59,5 tok/s, codificacion de audio 30,3-41,3 ms en M3 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP | 35B totales / 3B activos | no disponible | TTFT 206-226 ms, 57-60 tok/s (M3 Max) | fish-audio-community-license-1.1 | Hugging Face, solo MLX |
| Haru-4B (haru_mlx BF16) | 4B | no disponible | RTF 0,35x en streaming, TTFA ZH 595 ms | no disponible | Hugging Face, MLX |
| fishaudio/realtime1-mini-thinker (base) | 35B totales / 3B activos | no disponible | no disponible | fish-audio-community-license-1.1 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; la ablacion de rechazo puede aumentar la probabilidad de respuestas inapropiadas o inseguras en dominios sensibles.
- Riesgo de alucinacion: presente como en cualquier LLM; el autor documenta alucinaciones en el modelo comparado Haru-4B, pero no hay evaluaciones formales de fiabilidad para este modelo.
- Limitaciones de contexto e idioma: solo soporta ingles y chino; la longitud de contexto no esta documentada.
- Restricciones de licencia: la fish-audio-community-license-1.1 es una licencia comunitaria con condiciones especificas; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Caveats para produccion: formato exclusivo MLX, incompatible con ecosistemas CUDA; requiere Macs de al menos 36 GB de RAM unificada; el modelo es una cuantizacion comunitaria no oficial (0 descargas y 0 likes en el momento de la ficha) y la ablacion puede degradar la calidad en tareas que requieran rechazo de contenido.
- La etiqueta "uncensored" implica que el modelo puede generar contenido que otros modelos rechazan; se recomienda moderacion externa en despliegues publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Realtime1-Mini-Thinker-Uncensored-MLX-6bit-MTP
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- TTS emparejado recomendado: https://huggingface.co/vanch007/Drama-3-MLX-4bit
