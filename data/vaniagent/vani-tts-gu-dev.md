# VaniAgent/vani-tts-gu-dev

## Resumen

Vani TTS — Gujarati (Dev) es un modelo de síntesis de voz (text-to-speech) en guyaratí desarrollado por VaniAgent, orientado a agentes de voz en tiempo real, centros de llamadas con IA y telefonía en el mercado indio. Se presenta como una variante fina del modelo base `dheeyantra/pravega-pocket-tts` y se distribuye en esta ficha como vista previa de investigación con fines no comerciales.

El modelo es una arquitectura de streaming compacta de 6 capas y aproximadamente 240 MB, diseñada para inferencia en CPU sobre dos núcleos físicos sin necesidad de GPU. Su salida es PCM mono de 16 bits a 24 kHz, lista para remuestreo a 8 kHz en llamadas telefónicas e IVR. La voz es masculina y está optimizada para cadencias conversacionales en guyaratí.

Es relevante porque cubre un hueco poco atendido: TTS de baja latencia para una lengua regional india con despliegue en hardware de bajo coste. Sin embargo, el repositorio de Hugging Face solo aloja muestras de audio y no publica pesos, tokenizadores ni código de inferencia, por lo que su evaluación real requiere solicitar acceso al autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas (detalle interno no disponible) |
| Parametros totales | no disponible (huella de ~240 MB) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo texto-a-audio) |
| Tipos de cuantizacion | no disponible (las muestras se generan en FP32) |
| Idiomas soportados | guyaratí (gu) |
| Licencia | other (research-only, non-commercial segun la model card) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

El modelo se describe como una arquitectura de streaming de 6 capas con un tamanó aproximado de 240 MB y una salida de audio a 24 kHz, 16 bits, PCM mono. La inferencia de referencia se ejecuta en CPU sobre dos núcleos físicos, con el objetivo de superar la velocidad de reproducción en tiempo real (faster-than-real-time) en guyaratí. No se detallan en la información disponible el tipo de bloque interno (transformer, convolucional o híbrido), la técnica de síntesis (autoregresiva, no autoregresiva o basada en difusión) ni el mecanismo de streaming.

El modelo parte de `dheeyantra/pravega-pocket-tts` como base y se presenta como una especialización para guyaratí con voz masculina. No hay datos públicos sobre la cantidad de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o fine-tuning supervisado en concreto.

## Capacidades

- Síntesis de voz en guyaratí con voz masculina, cadencia conversacional y salida PCM mono de 24 kHz a 16 bits.
- Generación en streaming apta para telefonía e IVR, con remuestreo sencillo a 8 kHz.
- Inferencia en CPU sin GPU, pensada para mayor velocidad que el tiempo real sobre dos núcleos físicos.
- Huella de memoria reducida (aprox. 240 MB), apta para despliegues on-premise o en el borde.
- Fidelidad de altavoz alta frente a la grabación de estudio original (similitud WavLM-SV de 0.9565 en 8 frases retenidas).
- Sin soporte documentado de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (no aplica a un TTS puro).
- Monolingüe en guyaratí; no se documentan capacidades multilingües.
- Modo "research preview" no comercial; no se ofrece acceso directo a los pesos en este repositorio.

## Casos de uso

- Atención al cliente automatizada en guyaratí: el modelo puede leer respuestas generadas por un LLM en un agente de voz, con latencia baja gracias a la inferencia en CPU y su salida en streaming a 24 kHz lista para telefonía.
- Centros de llamadas e IVR: recordatorios de EMI, estado de pedidos y avisos de entrega se sintetizan sin GPU, lo que reduce el coste por canal en despliegues de muchas líneas concurrentes.
- Flujos de verificación y fintech: lectura de códigos OTP y avisos de seguridad (por ejemplo, "no comparta su código") con dicción clara en guyaratí, usando la voz masculina incluida.
- Confirmaciones de citas y logística: mensajes cortos programados (hora y fecha de visita, cambios de reparto) que se generan al vuelo y se envían por telefonía o mensajería de voz.
- Despliegue on-premise o en el borde: empresas con requisitos de soberanía de datos pueden alojar el TTS en servidores sin GPU o en equipos modestos, manteniendo la voz dentro de su infraestructura.
- Prototipado de agentes de voz regionales: los equipos de producto pueden integrar las muestras y la API solicitada para validar experiencias conversacionales antes de pasar a producción, siempre que se respete la restricción no comercial.
- Accesibilidad: lectura de contenidos en guyaratí para usuarios con discapacidad visual, con ritmo cercano al humano (ratio de duración 0,988x respecto a la grabación original).

## Benchmarks y rendimiento

Evaluación publicada en la model card frente a la grabación de estudio original, sobre 8 frases retenidas, en CPU con FP32:

| Metrica | Grabacion original | Vani TTS (Dev) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0.9565 | 95.7 % de coincidencia |
| NISQA-TTS (MOS / 5.0) | 3.876 | 3.471 | -0.405 (89.6 % del original) |
| NISQAv2 Coloration (/ 5.0) | 4.018 | 4.420 | +0.402 (más limpio) |
| Ritmo (ratio de duración) | 1.000x | 0.988x | dentro del 1 % del ritmo humano |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no aplican a un modelo de síntesis de voz. Tampoco hay cifras de latencia ni de throughput medidas.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU. La memoria RAM por proceso no se detalla, aunque la huella del modelo es de aproximadamente 240 MB.
- GPU recomendadas: ninguna es obligatoria. Las muestras publicadas se generaron en CPU en FP32.
- Cabida en GPU de consumo: no aplica como requisito; es un modelo de CPU. Si se desea acelerar, cualquier GPU con memoria suficiente para 240 MB sería técnicamente viable, aunque no se documenta soporte.
- Opciones de despliegue: no se publican pesos, tokenizadores ni código de inferencia en el repositorio; la model card remite a vaniagent.com para la API de streaming en tiempo real y el paquete autoalojado en CPU.
- Latencia y throughput estimados: no disponibles cifras concretas; la model card afirma que el modelo supera el tiempo real (faster-than-real-time) en dos núcleos físicos de CPU en guyaratí.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros / huella | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| Vani TTS — Gujarati (Dev) | TTS en streaming | guyaratí | ~240 MB, 6 capas | no aplica | other (research-only, non-commercial) | No (solo muestras; acceso vía vaniagent.com) |
| dheeyantra/pravega-pocket-tts | TTS base | no disponible | no disponible | no aplica | no disponible | Modelo base referenciado por VaniAgent |
| Vani TTS — Hindi (varias voces) | TTS en streaming | hindi | mismo diseño (~240 MB) segun la suite VaniAgent | no aplica | other (research-only) | No (muestras y acceso comercial vía vaniagent.com) |
| Vani TTS — Tamil | TTS en streaming | tamil | no disponible | no aplica | other | No (la model card queda truncada en el enlace) |

No se dispone de datos comparativos de rendimiento con alternativas como XTTS, Bark o modelos de TTS pensados para lenguas indias en la información proporcionada.

## Limitaciones y advertencias

- Es una vista previa de investigación no comercial; no se permite producción comercial sin solicitar acceso al autor.
- El repositorio de Hugging Face no contiene pesos, tokenizadores ni código de inferencia; no es evaluable ni replicable directamente.
- Modelo monolingüe en guyaratí; no se documenta soporte para otras lenguas ni cambios de voz.
- Solo se ofrece una voz masculina; la variedad de hablantes no está detallada.
- Riesgo de alucinación y de errores de pronunciación no cuantificado: no hay evaluación de precisión de texto a voz sobre números, nombres propios o texto fuera de dominio.
- La métrica NISQA-TTS cae un 10,4 % respecto a la grabación original, por lo que la calidad natural puede ser ligeramente inferior en frases difíciles.
- La licencia es "other" y la model card describe el modelo base como *research-only, non-commercial*; cualquier uso comercial requiere acuerdo con el autor.
- No hay datos sobre dependencias del entorno de ejecución, soporte de cuantización ni rendimiento bajo carga concurrente en producción.
- La model card afirma disponibilidad en "10+ Indian languages" en la plataforma, pero en este repositorio solo se documenta guyaratí.
- Cualquier integración en telefonía requiere validar la latencia real de extremo a extremo tras el remuestreo a 8 kHz y la reproducción en streaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-gu-dev
- Modelo base: https://huggingface.co/dheeyantra/pravega-pocket-tts
- Plataforma VaniAgent: https://vaniagent.com
- Vani TTS Hindi (Nivedita): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Vani TTS Hindi (Charvi): https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Vani TTS Hindi (Ananya): https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Vani TTS Hindi (Arjun): https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Vani TTS Hindi (Kavya): https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Repositorio de muestras de audio: https://huggingface.co/VaniAgent/vani-tts-gu-dev/resolve/main/samples/
