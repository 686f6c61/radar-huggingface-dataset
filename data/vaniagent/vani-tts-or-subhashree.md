# VaniAgent/vani-tts-or-subhashree

## Resumen
Vani TTS — Odia (Subhashree) es un modelo de texto a voz (TTS) en odia (ଓଡ଼ିଆ) con voz femenina, desarrollado por VaniAgent y orientado a agentes de voz en tiempo real, centros de llamadas con IA y telefonía. Se presenta como un modelo de streaming compacto de unos 240 MB y 6 capas, capaz de funcionar directamente en CPU sin necesidad de GPU, con salida a 24 kHz, PCM de 16 bits con signo y mono.

El modelo deriva de un ajuste fino sobre `dheeyantra/pravega-pocket-tts` y se publica como vista previa de investigación con fines no comerciales. Su relevancia radica en que cubre un idioma con poca cobertura en TTS open source como es el odia, y lo hace con un coste de cómputo reducido (dos núcleos físicos de CPU) y latencia apta para telefonía.

Es importante señalar que el repositorio de Hugging Face solo aloja muestras de audio y material de demostración: no incluye pesos, tokenizadores ni código de inferencia descargable. El acceso a los pesos y a la API se gestiona a través de vaniagent.com.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de streaming basada en el modelo base `dheeyantra/pravega-pocket-tts`, con 6 capas (familia de arquitectura no disponible) |
| Parametros totales | No disponible (huella del modelo en disco de ~240 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las muestras se generan en FP32) |
| Idiomas soportados | Odia (`or`) |
| Licencia | `other` (base de investigación, solo uso no comercial) |
| Formato de pesos | No disponible (el repositorio no publica pesos; solo muestras de audio y `demo.html`) |

## Arquitectura y entrenamiento
El modelo se describe como un TTS de streaming de 6 capas, compacto (~240 MB) y diseñado para inferencia más rápida que el tiempo real sobre dos núcleos físicos de CPU. La familia exacta de arquitectura (por ejemplo, transformer o variante ligera) no se detalla en la model card; tampoco se especifican el número de parámetros totales ni la configuración interna. El modelo base es `dheeyantra/pravega-pocket-tts`, sobre el cual VaniAgent ha realizado un ajuste fino para la voz femenina Subhashree en odia.

No se han publicado datos sobre el corpus de entrenamiento (número de tokens o de horas de audio, composición del dataset, procedimiento de entrenamiento o métodos de alineación como RLHF/DPO). La única información de calidad disponible es la evaluación de fidelidad frente a una grabación de estudio original, realizada en FP32 sobre CPU y con 8 frases retenidas. Tampoco se documentan innovaciones técnicas adicionales más allá del enfoque de streaming y la ejecución en CPU.

## Capacidades
- Síntesis de voz en odia (ଓଡ଼ିଆ) con voz femenina identificada como Subhashree.
- Generación en streaming apta para interacción en tiempo real con agentes de voz.
- Ejecución en CPU sin GPU, con un consumo de memoria bajo por proceso de servidor.
- Salida de audio a 24 kHz, PCM de 16 bits con signo y mono, preparada para remuestreo a 8 kHz en telefonía y sistemas IVR.
- Modulación conversacional orientada a avisos de OTP, recordatorios de pago, confirmaciones de cita y atención al cliente.
- No se indica soporte de tool calling, de agentes multi-paso ni de capacidades de visión o audio de entrada; se trata de un modelo exclusivamente de texto a voz.
- No se indica clonación de voz ni control de emociones o estilos más allá de la voz fija Subhashree.

## Casos de uso
- Centros de llamadas con IA para odia: el modelo puede atender consultas entrantes y salientes en odia con latencia de streaming en CPU, lo que permite desplegar agentes telefónicos sin servidores con GPU.
- Sistemas IVR y recordatorios telefónicos: la salida a 24 kHz, PCM de 16 bits y mono se puede remuestrear a 8 kHz para telefonía, de modo que encaja en avisos de EMI, estados de pedido y devoluciones de llamada.
- Flujos de verificación en fintech y banca: resulta adecuado para leer avisos de OTP y mensajes de KYC en odia con una cadencia clara y conversacional, reduciendo el riesgo de mala comprensión del código.
- Confirmaciones de citas y automatización logística: el modelo permite generar mensajes de confirmación y seguimiento en odia para usuarios de zonas con baja cobertura de otros idiomas indios.
- Despliegue on-premise o en el borde: con ~240 MB y solo dos núcleos de CPU, se puede instalar en sedes locales o en equipos modestos donde no hay GPU disponible.
- Integración en plataformas de voz propias mediante API de streaming: permite construir asistentes personalizados en odia con la voz Subhashree, siempre que se solicite acceso a los pesos o a la API a través de vaniagent.com.
- Evaluación comparativa de TTS indic: como modelo de referencia de 6 capas y ~240 MB, sirve para medir la calidad y el coste de alternativas ligeras en CPU durante proyectos de investigación no comerciales.

## Benchmarks y rendimiento

Evaluación de fidelidad frente a la grabación de estudio original en 8 frases retenidas (CPU, FP32), según la model card:

| Métrica | Grabación original | Vani TTS (Subhashree) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0.9502 | 95,0 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4.223 | 4.279 | +0,056 (101,3 % del original) |
| NISQAv2 Coloración (/ 5,0) | 4.088 | 4.242 | +0,154 |
| Ritmo (ratio de duración) | 1,000x | 1,157x | Dentro del ~16 % del ritmo humano |

No se han publicado resultados de benchmarks en la informacion disponible para pruebas estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS. No hay datos de latencia medida en milisegundos ni de throughput (caracteres o segundos de audio por segundo de cómputo) más allá de la afirmación de streaming más rápido que el tiempo real en dos núcleos de CPU.

## Requisitos de hardware
- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU con un footprint de ~240 MB y bajo consumo de RAM por proceso.
- CPU recomendada: dos núcleos físicos son suficientes para streaming más rápido que el tiempo real, según el autor.
- GPU: no se requiere GPU; no hay datos de rendimiento en GPU proporcionados.
- No se indican modelos concretos de GPU (A100, H100, RTX 4090 u otros) porque el caso de uso principal es CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni existen pesos descargables en el repositorio; el despliegue se gestiona mediante la API de streaming o el paquete autoalojado para CPU ofrecido en vaniagent.com.
- Latencia y throughput: solo se afirma que funciona en streaming más rápido que el tiempo real en CPU; no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vani TTS — Odia (Subhashree) | ~240 MB, 6 capas (parámetros totales no disponibles) | No disponible | Odia | `other` (no comercial) | Solo muestras en HF; pesos bajo solicitud |
| dheeyantra/pravega-pocket-tts (modelo base) | No disponible | No disponible | No disponible en la ficha | No disponible | Repositorio en Hugging Face |
| Otras voces de VaniAgent (p. ej. Hindi Nivedita, Charvi, Ananya, Arjun, Kavya) | Familia de ~240 MB según el autor | No disponible | Hindi y otros idiomas indios | `other` (no comercial) | Muestras en HF; pesos bajo solicitud |

No se dispone de resultados de benchmarks comparativos frente a alternativas de TTS en odia, por lo que la comparación se limita a datos de tamaño, licencia y disponibilidad.

## Limitaciones y advertencias
- Licencia `other` asociada a un modelo base de investigación y solo uso no comercial; el uso comercial requiere contactar con VaniAgent para obtener una licencia o un despliegue personalizado.
- El repositorio de Hugging Face no contiene pesos, tokenizadores ni código de inferencia: solo incluye muestras de audio y una página de demostración. Sin acceso a través de vaniagent.com, no se puede ejecutar el modelo.
- Cobertura lingüística limitada al odia (`or`); no hay datos sobre mezcla con inglés ni sobre otros idiomas indios.
- Voz femenina fija (Subhashree): no se documentan control de estilo, emoción, clonación de voz ni voces masculinas.
- Evaluación de calidad reducida a 8 frases retenidas y a métricas automáticas (WavLM-SV, NISQA-TTS, NISQAv2); no se ha publicado evaluación humana a gran escala ni medición en dominios ruidosos de telefonía.
- Riesgo de errores en la lectura de números, códigos OTP o nombres propios en odia, ya que no se documentan tasas de error de pronunciación.
- Ritmo un 15,7 % más lento que la grabación humana original (ratio 1,157x), lo que puede afectar a la naturalidad en conversaciones largas.
- Es una vista previa de investigación (research preview): cabe esperar cambios en pesos, API y condiciones de acceso sin garantía de estabilidad para producción.
- No se han documentado sesgos de género, edad o dialecto en la voz, ni datos sobre el origen del audio de grabación de la voz original.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/VaniAgent/vani-tts-or-subhashree
- Modelo base: https://huggingface.co/dheeyantra/pravega-pocket-tts
- Sitio del autor para acceso a pesos y API: https://vaniagent.com
- Voz Hindi Nivedita: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Voz Hindi Charvi: https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Voz Hindi Ananya: https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Voz Hindi Arjun: https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Voz Hindi Kavya: https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Muestras de audio (`samples/greeting_emi.wav`, `samples/payment_confirm.wav`, `samples/otp_security.wav`, `samples/helpline_callback.wav`, `samples/appointment_time.wav`, `samples/short_ack.wav`) y `demo.html` dentro del repositorio de Hugging Face.
