# VaniAgent/vani-tts-ta-karthik

## Resumen

Vani TTS — Tamil (Karthik) es un modelo de síntesis de voz (text-to-speech) en tamil, con voz masculina, desarrollado por VaniAgent y presentado como un modelo de streaming de baja latencia pensado para agentes de voz, centros de llamadas y telefonía en la India. Según la model card, se trata de un modelo compacto de aproximadamente 240 MB y 6 capas que puede ejecutarse íntegramente en CPU, sin GPU, con un objetivo de generación más rápida que el tiempo real sobre 2 núcleos físicos.

El repositorio de Hugging Face es un escaparate de muestras de audio: la model card indica explícitamente que no se publican pesos, tokenizadores ni código de inferencia descargables, y que el acceso a los pesos, la licencia comercial de la voz y la API de streaming se gestionan a través de vaniagent.com. El modelo se presenta como un ajuste fino (finetune) del modelo base Thanushttk/pocket-tts-multilingual.

La relevancia actual del modelo radica en su propuesta de TTS indio de bajo coste en CPU para voz conversacional en tamil, con salida de 24 kHz, 16 bits PCM mono, apta para reenvío a telefonía de 8 kHz, y métricas de similitud de hablante y calidad perceptual publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica "6-layer streaming TTS model") |
| Parametros totales | no disponible (huella declarada de ~240 MB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (las muestras se generan en FP32) |
| Idiomas soportados | tamil (ta) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (no se publican pesos en el repositorio) |

Otros datos declarados: salida de audio a 24 kHz, 16 bits PCM firmado, mono; ejecución en CPU sin GPU; tamaño del repo en Hugging Face de 0,0 GB.

## Arquitectura y entrenamiento

La información disponible es muy limitada. La model card describe un modelo de TTS en streaming de 6 capas y aproximadamente 240 MB, derivado mediante ajuste fino del modelo base Thanushttk/pocket-tts-multilingual. No se detallan el tipo de arquitectura interna (transformer, híbrida u otra), el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o muestras utilizadas, ni si se emplearon técnicas de ajuste como RLHF o DPO.

Tampoco se especifican innovaciones técnicas concretas más allá de la propia capacidad de streaming en CPU y de la salida de audio preparada para telefonía. Las métricas publicadas por el autor comparan el audio sintetizado con grabaciones de estudio de referencia en 8 frases reservadas, generadas en CPU y FP32, e incluyen similitud de hablante (WavLM-SV) y calidad perceptual (NISQA-TTS y NISQAv2).

## Capacidades

- Síntesis de voz en tamil con voz masculina ("Karthik"), orientada a un tono conversacional.
- Generación en streaming de baja latencia sobre CPU, sin necesidad de GPU.
- Salida de audio a 24 kHz, 16 bits PCM firmado y mono, lista para remuestreo a 8 kHz en flujos telefónicos y de IVR.
- Huella reducida (~240 MB) con bajo consumo de RAM por proceso de servidor.
- Similitud de hablante declarada de 0,9581 (95,8 %) frente a la grabación de estudio original en frases no vistas.
- Pensado para integrarse en agentes de voz, centralitas automatizadas y flujos de verificación.
- No se documentan otras capacidades como clonación de voz, control de emoción, soporte multilingüe adicional ni tool calling, al tratarse de un modelo de TTS.

## Casos de uso

- Atención al cliente automatizada en tamil: el modelo puede locutar respuestas de un agente de voz en centros de llamadas entrantes y salientes, con cadencia conversacional y salida apta para telefonía.
- Recordatorios de pago y avisos de cuotas (EMI): la model card incluye ejemplos de locución de importes y fechas, adecuados para notificaciones automatizadas de financiación.
- Flujos de verificación con OTP: lectura clara de códigos numéricos y avisos de seguridad para procesos de autenticación y KYC.
- Confirmaciones de citas y logística: locución de fechas, horas y estados de pedido en llamadas o mensajes de voz automatizados.
- IVR y centralitas telefónicas: al entregar PCM mono a 24 kHz, la señal puede remuestrearse a 8 kHz para su inserción en flujos de telefonía existentes.
- Despliegue en el borde o en instalaciones propias: al ejecutarse en CPU con ~240 MB, permite servicios de voz regionales sin servidores GPU.
- Mensajes de helpline y callbacks: locuciones breves de derivación a soporte o confirmación de recepción, con latencia baja en streaming.

## Benchmarks y rendimiento

La model card publica una comparación entre la grabación de estudio original y el modelo, evaluada en 8 frases reservadas, en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Karthik) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9581 | 95,8 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,124 | 3,918 | -0,206 (95,0 % del original) |
| NISQAv2 Coloration (/ 5,0) | 4,221 | 3,960 | -0,261 |
| Ritmo (ratio de duración) | 1,000x | 1,023x | ~2 % respecto al ritmo humano |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: la model card declara ejecución en CPU sin GPU, con generación más rápida que el tiempo real sobre 2 núcleos físicos.
- Huella de memoria: aproximadamente 240 MB de modelo, con bajo consumo de RAM por proceso de servidor.
- GPU: no requerida; no se documentan requisitos ni configuraciones con GPU.
- Precisión: las muestras publicadas se generan en FP32; no se detallan opciones de cuantización.
- Despliegue: la model card menciona un paquete autoalojado para CPU y una API de streaming, pero no se publican pesos ni código de inferencia en Hugging Face, por lo que no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras concretas más allá de la afirmación de streaming más rápido que el tiempo real en 2 núcleos de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamano | Ejecucion | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| Vani TTS — Tamil (Karthik) | TTS en streaming | Tamil (ta) | ~240 MB, 6 capas | CPU, sin GPU | CC-BY-4.0 (muestras) | No publicados en Hugging Face; acceso via vaniagent.com |
| Thanushttk/pocket-tts-multilingual | TTS multilingue (modelo base) | Multilingue | No disponible | No disponible | No disponible | Referenciado como base |
| Otros modelos TTS de VaniAgent (hindi: Nivedita, Charvi, Ananya, Arjun, Kavya) | TTS en streaming | Hindi (hi) | No disponible | CPU | CC-BY-4.0 en muestras | Acceso via vaniagent.com |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio de Hugging Face contiene únicamente muestras de audio; no incluye pesos, tokenizador ni código de inferencia, por lo que no es utilizable directamente desde el hub.
- El acceso a los pesos y el uso comercial de la voz están sujetos a las condiciones de vaniagent.com, más allá de la licencia CC-BY-4.0 indicada para las muestras.
- Solo se declara soporte para tamil; no hay evidencia de capacidades multilingües en esta variante.
- Las métricas publicadas se basan en 8 frases reservadas, una muestra pequeña que no permite extrapolar robustez en producción.
- No se documentan sesgos, tasas de alucinación en pronunciación ni comportamiento ante texto fuera de dominio (siglas, números, código).
- No se especifican requisitos de licencia para despliegue en producción ni compatibilidad con frameworks de inferencia estándar.
- La model card incluye etiquetas de "commercial-ready", pero no se detallan los términos contractuales concretos.

## Enlaces

- Hugging Face: https://huggingface.co/VaniAgent/vani-tts-ta-karthik
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Plataforma del autor: https://vaniagent.com
- Otras voces de VaniAgent (hindi): https://huggingface.co/VaniAgent/vani-tts-hi-nivedita, https://huggingface.co/VaniAgent/vani-tts-hi-charvi, https://huggingface.co/VaniAgent/vani-tts-hi-ananya, https://huggingface.co/VaniAgent/vani-tts-hi-arjun, https://huggingface.co/VaniAgent/vani-tts-hi-kavya
