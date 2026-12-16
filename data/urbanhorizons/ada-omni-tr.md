# urbanhorizons/ada-omni-tr

## Resumen

ADA Omni (`urbanhorizons/ada-omni-tr`) es un modelo de voz turco de extremo a extremo (audio-a-audio) de arquitectura única, desarrollado por urbanhorizons y publicado con licencia Apache 2.0. Combina el modelo multimodal Gemma-3n-E2B (torre de audio USM y "cerebro") con un talker congelado de 0,6 B derivado de `erkamk/qwen3-0.6b-tr` y un puente de prosodia de 20 MB (`ExactBaseProsodyBridge`), de modo que la entrada de micrófono se convierte en habla turca a 24 kHz sin pipeline externo de ASR (Whisper) ni cadena texto-a-TTS desconectada.

El objetivo es ofrecer un asistente de voz local con latencia de primera respuesta de audio de aproximadamente 0,86–1,40 s en una RTX 3060 de 12 GB (y 8 GB con `--low_vram`), soporte de full-duplex con interrupción (barge-in) en menos de 80 ms, palabra de activación nativa ("Ada") y reconocimiento de hablante por huella de voz. Está orientado a domótica, agentes con herramientas modulares (`@register_tool`) y despliegue en local.

Es relevante porque propone una alternativa de código abierto a los pipelines ASR+LLM+TTS en turco, un idioma con relativamente pocos modelos de voz locales de calidad, y porque documenta métricas de hardware reproducibles (RTF 0,37–0,39x, TTFA 174–215 ms en el talker) en lugar de estimaciones sintéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida en dos etapas: Gemma-3n-E2B (torre de audio USM + cerebro) + puente de prosodia Conv1D de 20 MB + talker congelado de 0,6 B (12,5 Hz RVQ-16) con CodePredictor de 5 capas y decodificador a 24 kHz |
| Parametros totales | No disponible (el cerebro es Gemma-3n-E2B; el talker es de 0,6 B; el puente pesa 20 MB) |
| Parametros activos | No disponible (Gemma-3n-E2B es de arquitectura MatFormer/E2B; no se detalla el número de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona ejecución en 12 GB y modo `--low_vram` para 8 GB, sin detallar formatos) |
| Idiomas soportados | Turco (tr) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,1 GB; se cita `ada_projector.pt` como puente de prosodia) |

## Arquitectura y entrenamiento

ADA Omni sigue un diseño de "arquitectura única" en el que el audio de micrófono a 16 kHz entra directamente en la torre de audio USM de Gemma-3n-E2B, sin ASR externo. La salida del cerebro (IDs de token más el `last_hidden_state` interno con vectores de prosodia) pasa por el `ExactBaseProsodyBridge` (v2.0, 20 MB), que realiza una alineación de vocabulario cruzado sin pérdida (coseno = 1,00) y un residual de prosodia Conv1D con regularización L2. Después, un talker congelado de 0,6 B con CodePredictor de 5 capas y decodificador a 12,5 Hz RVQ-16 genera habla turca a 24 kHz.

El sistema usa CUDA Graph dual (uno para el cerebro, ~40,1 tok/s en RTX 3060, y otro para el talker, ~180–210 ms de TTFA y RTF 0,37x). La personalización de voz es zero-shot con 5 segundos de `--ref_wav`, e incluye embeddings de hablante de código abierto bajo Apache 2.0 (voces femenina y masculina de ejemplo). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de voz turca de extremo a extremo a 24 kHz con prosodia natural, sin pipeline ASR+TTS separado.
- Comprensión de audio nativa mediante la torre USM de Gemma-3n (sin Whisper externo).
- Full-duplex con interrupción (barge-in) en menos de 80 ms.
- Palabra de activación nativa "Ada" para control de activación.
- Reconocimiento de hablante por huella de voz (voiceprint).
- Personalización de voz zero-shot con 5 segundos de audio de referencia.
- Soporte de herramientas IoT y de agente mediante `@register_tool` (herramientas modulares).
- Capacidades multilingües limitadas a turco e inglés.
- Integración con domótica (control de luces, recordatorios, consultas de tiempo).
- Capacidad de streaming de audio en tiempo real.

## Casos de uso

- Asistente de voz para domótica: el modelo puede recibir órdenes habladas en turco y ejecutar herramientas registradas (`@register_tool`) para controlar luces, ajustar brillo o programar recordatorios, con latencia de primera respuesta de audio de ~0,86–1,40 s en una RTX 3060.
- Atención al cliente en turco con conversaciones multi-turno: el barge-in de menos de 80 ms permite interrumpir al asistente de forma natural, y la palabra de activación "Ada" facilita el control de cuándo escucha el sistema.
- Automatización del hogar con reconocimiento de hablante: la huella de voz permite distinguir entre usuarios autorizados y no autorizados antes de ejecutar acciones sobre dispositivos IoT.
- Asistente personal de recordatorios y agenda: el modelo puede generar respuestas habladas con resúmenes del día y avisos programados, integrado en un dispositivo local sin dependencia de la nube.
- Investigación en modelos de voz full-duplex: sirve como referencia reproducible para estudiar alineación de vocabulario cruzado, puentes de prosodia y decodificación en streaming con CUDA Graph.
- Prototipado de agentes de voz con herramientas: los desarrolladores pueden registrar funciones personalizadas y evaluar el comportamiento del agente en un entorno local con GPU de consumo.
- Evaluación de modelos de voz en turco: útil para comparar calidad, latencia y naturalidad frente a pipelines Whisper+LLM+TTS en un idioma con pocos recursos de voz abiertos.

## Benchmarks y rendimiento

| Metrica | Valor | Hardware |
|---|---|---|
| Velocidad del cerebro (Gemma-3n) | 40,1 tok/s (24,9 ms/tok) | RTX 3060 12 GB, Dual CUDA Graph |
| TTFA del talker | 174–215 ms | RTX 3060 12 GB |
| RTF | 0,37–0,39x | RTX 3060 12 GB |
| Latencia extremo a extremo (primera respuesta de audio) | ~0,86–1,40 s | RTX 3060 12 GB |
| Barge-in | < 80 ms | RTX 3060 12 GB |
| VRAM en ejecución | 9,96 GB | RTX 3060 12 GB |
| Cos de alineación de vocabulario cruzado | 1,00 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,96 GB medidos en RTX 3060 12 GB; modo `--low_vram` para GPU de 8 GB.
- GPU recomendadas: NVIDIA RTX 3060 de 12 GB (referencia medida); cualquier GPU con al menos 8 GB de VRAM en modo bajo consumo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y en GPU de 8 GB con `--low_vram`.
- Opciones de despliegue: ejecución local con CUDA Graph dual; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: TTFA de 174–215 ms en el talker, RTF 0,37–0,39x, 40,1 tok/s en el cerebro y latencia extremo a extremo de ~0,86–1,40 s en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA Omni (`urbanhorizons/ada-omni-tr`) | Gemma-3n-E2B + talker 0,6 B | No disponible | Audio-a-audio turco full-duplex | Apache 2.0 | Hugging Face |
| Pipeline Whisper + LLM + TTS en turco | Variable | Variable | ASR + LLM + TTS desconectados | Variable | Múltiple |
| Gemma-3n-E2B-it (`unsloth/gemma-3n-E2B-it`) | E2B | No disponible | Multimodal texto/audio/imagen | Términos de Gemma | Hugging Face |
| Qwen3-0.6B-tr (`erkamk/qwen3-0.6b-tr`) | 0,6 B | No disponible | LLM de texto en turco | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el repositorio es una arquitectura de referencia para investigación y asistente de voz personal/domótico; no es un dispositivo médico, asesor clínico ni sistema de llamadas de emergencia.
- No debe usarse para decisiones no supervisadas de carácter crítico o de seguridad.
- Idiomas limitados a turco e inglés; no se documenta soporte para otros idiomas.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma-3n puede estar sujeto a los términos de licencia de Gemma, que deben revisarse antes de un despliegue comercial.
- El rendimiento medido se limita a una RTX 3060 de 12 GB; no hay datos de latencia o throughput en otras GPU.
- No se documentan formatos de cuantización ni opciones de despliegue en servidores de inferencia estándar (vLLM, TGI, llama.cpp).
- La información sobre entrenamiento (tokens, dataset, RLHF/DPO) no está disponible, lo que dificulta evaluar la reproducibilidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/urbanhorizons/ada-omni-tr
- Modelo base Gemma-3n-E2B-it: https://huggingface.co/unsloth/gemma-3n-E2B-it
- Modelo base Qwen3-0.6B-tr: https://huggingface.co/erkamk/qwen3-0.6b-tr
- Muestras de audio: https://huggingface.co/urbanhorizons/ada-omni-tr/resolve/main/samples/demo_kadin_1.wav
- Muestras de audio: https://huggingface.co/urbanhorizons/ada-omni-tr/resolve/main/samples/demo_erkek_1.wav
