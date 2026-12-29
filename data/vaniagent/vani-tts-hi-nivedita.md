# VaniAgent/vani-tts-hi-nivedita

## Resumen

Vani TTS Hindi (Nivedita) es un modelo de síntesis de voz (text-to-speech) en streaming, con voz femenina en hindi e hinglish, desarrollado por VaniAgent como fine-tuning sobre los modelos abiertos `Indus-Labs/indus-pocket-tts` y `saryps-labs/pocket-tts-hindi`. Está diseñado específicamente para agentes de voz conversacionales en tiempo real y entornos de telefonía, con el objetivo de ofrecer latencia muy baja sin necesidad de GPU.

El modelo tiene 109.502.146 parámetros (unos 240 MB en FP32), una arquitectura compacta de 6 capas y un formato de pesos en safetensors gestionado por la librería `pocket-tts`. Su principal valor diferencial es que se ejecuta en CPU con solo dos núcleos físicos, con un tiempo hasta el primer audio (TTFA) de entre 120 y 220 ms y un factor de tiempo real (RTF) de aproximadamente 0,51-0,55.

Es relevante ahora porque cubre un nicho muy concreto: despliegues de voice agents en producción donde el coste de GPU es prohibitivo, como call centers, soporte al cliente y seguimiento saliente, con soporte nativo de code-mixing hindi-inglés (palabras como "payment", "OTP", "KYC" o "UPI") y lectura fiable de entidades numéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas (libreria pocket-tts) |
| Parametros totales | 109.502.146 (~240 MB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se recomienda FP32) |
| Idiomas soportados | Hindi (hi), ingles (en); code-mixing hindi-ingles (hinglish) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de la librería `pocket-tts`, con 6 capas y un total de 109.502.146 parámetros. Es un modelo de texto a voz orientado a streaming, con un tokenizador SentencePiece (`tokenizer.model`) y un archivo de configuración `config.yaml`. Para la síntesis utiliza un audio de referencia de la hablante (`ref.wav`) que define la identidad vocal "Nivedita".

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card indica que el modelo es un fine-tuning sobre `Indus-Labs/indus-pocket-tts` y `saryps-labs/pocket-tts-hindi`, ambos con licencia CC-BY-4.0. Destaca por su optimización para ejecución en CPU en FP32 y por la estabilidad de la identidad vocal, medida con WavLM-SV (0,9609 con 12 de 12 muestras por encima de 0,88). También se evaluó sobre un conjunto de 12 prompts de call center en hindi/hinglish que cubren saludos, code-mixing, OTP, números de teléfono, importes, horas, acrónimos KYC/UPI y nombres indios.

## Capacidades

- Síntesis de voz en hindi y hinglish con cambio natural entre devanagari e inglés cotidiano.
- Streaming de audio en tiempo real con TTFA de 120-220 ms y RTF de ~0,51-0,55 en 2 núcleos de CPU.
- Salida de audio en 24 kHz, PCM de 16 bits con signo, mono (reducible a 8 kHz para telefonía PSTN/SIP).
- Precisión alta en entidades: OTP de 4 o 6 dígitos, números de teléfono de 10 dígitos, importes en rupias o lakhs, fechas, horas y apellidos indios.
- Identidad vocal estable (WavLM-SV 0,9609) entre respuestas cortas y frases con múltiples cláusulas.
- Ejecución sin GPU con ~1,15 GB de RAM por proceso y ~240 MB de pesos.
- No incluye soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Atención al cliente telefónica en hindi: el modelo permite gestionar respuestas de un agente de voz basado en LLM con latencia de 120-220 ms, integrándose en un flujo SIP o PSTN con downsampleo a 8 kHz.
- Confirmación de pagos y seguimiento de pedidos en hinglish: la precisión en code-mixing y en lectura de importes (rupias, lakhs) permite comunicar estados de pago y direcciones sin ambigüedad.
- Envío automatizado de OTP y alertas de seguridad: la lectura exacta de códigos de 4 o 6 dígitos (10 de 10 dígitos en el número de helpline) es adecuada para validaciones telefónicas.
- Onboarding y verificación KYC/UPI: la pronunciación clara de acrónimos (UPI, KYC, PAN) y de tiempos de cita (por ejemplo, "10:30") reduce errores en flujos guiados.
- IVR interactivo en entornos con recursos limitados: al ejecutarse en 2 núcleos de CPU y ~1,15 GB de RAM por proceso, permite escalar horizontalmente en máquinas sin GPU.
- Campañas outbound de seguimiento empático: el tono cálido y la identidad vocal estable permiten mantener conversaciones naturales en recordatorios de cuotas y citas.
- Locución de avisos y notificaciones en aplicaciones con soporte hindi: la salida PCM de 24 kHz se puede reproducir directamente o recodificar para distintos canales.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados con FP32 en CPU sobre un conjunto de 12 prompts de call center en hindi/hinglish:

| Metrica | Resultado |
|---|---|
| NISQA-TTS (MOS) | 4,144 / 5,0 |
| NISQAv2 Coloration | 4,304 / 5,0 |
| Consistencia de hablante (WavLM-SV) | 0,9609 (12/12 > 0,88) |
| Precision en helpline de 10 digitos | 7,39 s, 10/10 digitos exactos |
| Real-Time Factor (RTF) | ~0,51-0,55 en 2 nucleos de CPU |
| Time to First Audio (TTFA) | ~120-220 ms |
| Tamano del modelo | ~240 MB (FP32) |
| Formato de salida | 24 kHz, 16-bit PCM, mono |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros modelos TTS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere VRAM; se ejecuta en CPU.
- RAM: aproximadamente 1,15 GB por proceso en FP32.
- CPU: 2 núcleos físicos por worker (`threads = physical_cores`).
- GPU: no necesaria; no hay datos de aceleración por GPU en la documentación.
- Opciones de despliegue: integración con la librería `pocket-tts` y reproducción directa de PCM; no se indican integraciones específicas con vLLM, llama.cpp, Ollama ni TGI (son frameworks para modelos de lenguaje).
- Latencia y throughput: TTFA de 120-220 ms y RTF de ~0,51-0,55 en 2 núcleos de CPU (genera más rápido que tiempo real).
- Precisión recomendada: FP32 para la mejor prosodia y claridad de consonantes.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Licencia | Idiomas | Ejecucion | Disponibilidad |
|---|---|---|---|---|---|---|
| VaniAgent/vani-tts-hi-nivedita | 109.502.146 | ~240 MB | CC-BY-4.0 | hi, en (hinglish) | CPU (2 nucleos), streaming | Hugging Face |
| VaniAgent/vani-tts-hi-charvi | No disponible | No disponible | No disponible | Hindi, ingl. (no especificado) | No disponible | Hugging Face |
| Indus-Labs/indus-pocket-tts | No disponible | No disponible | CC-BY-4.0 | No disponible | No disponible | Hugging Face |
| saryps-labs/pocket-tts-hindi | No disponible | No disponible | CC-BY-4.0 | Hindi (no detallado) | No disponible | Hugging Face |

No hay datos de benchmarks comparativos frente a estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado principalmente para hindi y hinglish de call center, puede presentar sesgos propios del dominio y de los hablantes de referencia.
- Riesgo de alucinacion o errores de pronunciacion: no se han reportado tasas de error en nombres propios poco frecuentes ni en dominios fuera de los evaluados.
- Recomendaciones de entrada: se deben proporcionar frases completas, texto plano, sin markdown, HTML ni emojis; no se recomienda streaming palabra a palabra.
- Bridge a telefonía: requiere un resampler con estado para bajar de 24 kHz a 8 kHz.
- Licencia: CC-BY-4.0 permite uso comercial y modificación, pero exige atribución; hay que mantener la atribución a `Indus-Labs/indus-pocket-tts` y `saryps-labs/pocket-tts-hindi`.
- Cobertura lingüística limitada a hindi, inglés y code-mixing hinglish; no se documentan otros idiomas.
- No dispone de capacidades de tool calling, function calling ni razonamiento; debe combinarse con un LLM externo en despliegues de agentes.
- No se especifica cuantización soportada; se recomienda FP32 y no se garantiza el rendimiento en otras precisiones.
- Repositorio con 0 descargas y 0 likes en la fecha consultada: no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Voz alternativa de la serie (Charvi): https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Modelo base 1: https://huggingface.co/Indus-Labs/indus-pocket-tts
- Modelo base 2: https://huggingface.co/saryps-labs/pocket-tts-hindi
- Muestras de audio (ejemplo EMI): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita/resolve/main/samples/greeting_emi.wav
- Muestras de audio (ejemplo hinglish): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita/resolve/main/samples/hinglish_payment.wav
- Muestras de audio (OTP): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita/resolve/main/samples/otp_security.wav
- Demostracion HTML incluida en el repo: `demo.html`
