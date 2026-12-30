# VaniAgent/vani-tts-pa-harpreet

## Resumen
Vani TTS — Punjabi (Harpreet) es una voz masculina de síntesis de voz (text-to-speech) en punjabi (pa), desarrollada por VaniAgent sobre el modelo base Pravega Pocket TTS de dheeyantra. Está orientada a agentes de voz en tiempo real, centros de llamadas y telefonía en la India, con el objetivo de ofrecer audio natural y listo para IVR y soporte al cliente sin necesidad de GPU.

La model card indica que se trata de un modelo de TTS en streaming de aproximadamente 240 MB y 6 capas, diseñado para inferencia en CPU con dos núcleos físicos y salida de 24 kHz, 16 bits PCM mono. La información pública disponible corresponde a una vitrina de muestras de audio y métricas de fidelidad: no se distribuyen pesos, tokenizador ni código de inferencia en el repositorio de Hugging Face.

Su relevancia radica en la combinación de baja huella de memoria, streaming en CPU y calidad declarada de voz, lo que permite desplegar TTS regional en infraestructura de bajo coste. Debe tenerse en cuenta que el modelo base upstream es de investigación y uso no comercial, y que la disponibilidad de pesos está supeditada a solicitud directa al autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS en streaming de 6 capas (arquitectura base no detallada en la documentación) |
| Parame[t]ros totales | no disponible (huella indicada de aproximadamente 240 MB) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantización | no disponible; la model card menciona ejecución en CPU en FP32 |
| Idiomas soportados | Punjabi (pa) |
| Licencia | other (modelo base upstream de uso no comercial, research-only) |
| Formato de pesos | no disponible; el repositorio contiene únicamente muestras de audio, sin pesos, tokenizador ni código de inferencia |

## Arquitectura y entrenamiento
La model card describe un modelo TTS en streaming compacto de aproximadamente 240 MB y 6 capas, ejecutable en CPU con dos núcleos físicos y salida de 24 kHz, PCM signed de 16 bits y mono. No se detallan mecanismos de atención, arquitectura interna de encoder/decoder ni procedimiento de decodificación. El modelo deriva del base upstream dheeyantra/pravega-pocket-tts, sobre el que se ha realizado un ajuste fino para la voz masculina Harpreet.

No se especifican datos de entrenamiento, número de tokens, composición del dataset, ni si se emplearon técnicas como RLHF, DPO o fine-tuning supervisado. Tampoco se documentan innovaciones técnicas concretas más allá de la propia naturaleza de streaming y del objetivo de baja latencia en CPU.

## Capacidades
- Síntesis de voz (text-to-speech) en punjabi (pa) con voz masculina identificada como Harpreet.
- Generación en streaming orientada a aplicaciones en tiempo real y telefonía.
- Salida de audio a 24 kHz, PCM de 16 bits, mono, preparada para re-diezmado a 8 kHz en flujos de telefonía e IVR.
- Ejecución en CPU sin GPU y con huella indicada de aproximadamente 240 MB y bajo consumo de RAM por proceso servidor.
- Diseñada para cadencias conversacionales típicas de soporte al cliente: saludos, recordatorios de pago/EMI, advertencias de OTP, confirmaciones de cita o pago y avisos de helpline.
- No se documentan capacidades de clonación de voz, control por prompt, tool calling, agentes, vision, audio de entrada ni multilingüismo más allá del punjabi.

## Casos de uso
- Centros de llamada y agentes de voz en punjabi: el modelo puede generar respuestas habladas en tiempo real para flujos de atención al cliente, aprovechando su modo streaming y su diseño para CPU, lo que abarata despliegues en instalaciones regionales.
- IVR y recordatorios automáticos: avisos de vencimiento de EMI, estado de pedidos y callbacks de entrega, con una cadencia declarada equivalente a la del locutor humano (ratio de duración 0,999x) y salida convertible a 8 kHz para telefonía.
- Flujos fintech y bancarios: mensajes de advertencia sobre códigos OTP y avisos de KYC, con una voz consistente y fidelidad declarada de 0,9601 en similitud de locutor (WavLM-SV) sobre 8 frases no vistas.
- Automatización de citas y logística: confirmaciones de citas y actualizaciones operativas en punjabi, integrables en backend de baja latencia sin servidores GPU.
- Despliegue on-premise o edge en CPU: voz regional embebida en infraestructura existente, con reducción de coste al no requerir GPU y con un proceso servidor de baja memoria.
- Prototipado de experiencias de voz en investigacion: uso con estrictas condiciones de investigación no comercial, al estar el modelo base upstream restringido a ese ámbito.

## Benchmarks y rendimiento
La model card publica métricas de calidad de voz frente a la grabación original de estudio, evaluadas sobre 8 frases reservadas, en CPU y FP32.

| Métrica | Grabación original | Vani TTS (Harpreet) | Diferencia |
|---|---:|---:|---|
| Similitud de locutor (WavLM-SV) | no aplica | 0,9601 | 96,0 % de coincidencia |
| NISQA-TTS (MOS sobre 5,0) | 4,189 | 4,393 | +0,204 (104,9 % del original) |
| NISQAv2 Coloration (/ 5,0) | 4,150 | 4,429 | +0,279 |
| Pacing (ratio de duración) | 1,000x | 0,999x | aproximadamente 0 % de diferencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas cuantitativas con otros sistemas TTS en punjabi.

## Requisitos de hardware
- VRAM: no requiere GPU; la model card indica ejecución en CPU con dos núcleos físicos. La huella del modelo se sitúa en torno a 240 MB, con bajo consumo de RAM por proceso servidor.
- GPU recomendadas: no aplica; el diseño es específicamente CPU-first. No se documentan requisitos ni rendimiento en A100, H100 o RTX 4090.
- GPU de consumo: no es necesaria; el modelo está pensado para no usar GPU.
- Opciones de despliegue: la model card menciona paquete CPU autoalojado, API de streaming en tiempo real e integración de telefonía a través de VaniAgent. No se citan marcos como vLLM, llama.cpp, Ollama ni TGI, ni hay pesos descargables en el repositorio.
- Latencia y throughput: no se publican valores concretos de latencia ni de caracteres por segundo; se afirma que el modelo está diseñado para ser más rápido que tiempo real en dos núcleos CPU físicos.

## Comparativa con modelos similares
| Modelo | Idioma | Capacidades | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Vani TTS — Punjabi (Harpreet) | Punjabi (pa) | TTS en streaming, CPU, 24 kHz | no disponible | other (base no comercial) | no; solo muestras en Hugging Face, acceso bajo solicitud |
| dheeyantra/pravega-pocket-tts (base upstream) | no disponible | TTS (modelo base) | no disponible | research-only, no comercial | no disponible en la información proporcionada |
| Otras voces de VaniAgent (hindi: Nivedita, Charvi, Ananya, Arjun, Kavya) | Hindi (hi) | TTS en streaming en CPU | no disponible | other | no; vitrinas similares en Hugging Face |
| Alternativas TTS en punjabi de otros proveedores | Punjabi (pa) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la categoría y a las características declaradas.

## Limitaciones y advertencias
- Licencia: el modelo base upstream se describe como research-only y no comercial; cualquier uso comercial requiere contacto con VaniAgent y condiciones específicas.
- Disponibilidad: el repositorio de Hugging Face solo contiene muestras de audio; no hay pesos, tokenizador ni código de inferencia descargables, por lo que no es posible reproducir los resultados descritos.
- Idioma: soporte limitado a punjabi (pa); no se documentan otros idiomas ni cambios de voz.
- Evaluación: las métricas de calidad se basan en solo 8 frases reservadas, muestra reducida que limita la generalización de los resultados.
- Sesgos y alucinación: no se documentan sesgos ni tasas de error de pronunciación; en TTS, los errores se manifiestan como mala pronunciación o prosodia y no se cuantifican aquí.
- Producción: no se publican latencias, throughput, robustez ante números, abreviaturas o nombres propios, ni soporte de asteriscos/etiquetas SSML; todo ello debe validarse antes de un despliegue en telefonía.
- Trazabilidad: no se detalla el procedimiento de ajuste fino ni los datos de entrenamiento, lo que dificulta auditar el modelo.

## Enlaces
- Hugging Face: https://huggingface.co/VaniAgent/vani-tts-pa-harpreet
- Plataforma del autor: https://vaniagent.com
- Modelo base upstream: https://huggingface.co/dheeyantra/pravega-pocket-tts
- Voz hindi Nivedita: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Voz hindi Charvi: https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Voz hindi Ananya: https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Voz hindi Arjun: https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Voz hindi Kavya: https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Muestras de audio: https://huggingface.co/VaniAgent/vani-tts-pa-harpreet/resolve/main/samples/greeting_emi.wav, https://huggingface.co/VaniAgent/vani-tts-pa-harpreet/resolve/main/samples/payment_confirm.wav, https://huggingface.co/VaniAgent/vani-tts-pa-harpreet/resolve/main/samples/otp_security.wav, https://huggingface.co/VaniAgent/vani-tts-pa-harpreet/resolve/main/samples/helpline_callback.wav, https://huggingface.co/VaniAgent/vani-tts-pa-harpreet/resolve/main/samples/appointment_time.wav, https://huggingface.co/VaniAgent/vani-tts-pa-harpreet/resolve/main/samples/short_ack.wav
- Página de demostración interactiva: demo.html incluido en el repositorio
