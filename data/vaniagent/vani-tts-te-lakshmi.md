# VaniAgent/vani-tts-te-lakshmi

## Resumen

Vani TTS — Telugu (Lakshmi) es un modelo de síntesis de voz (text-to-speech) en telugu, con voz femenina, desarrollado por VaniAgent y afinado a partir de `Thanushttk/pocket-tts-multilingual`. Está orientado a agentes de voz en tiempo real, centros de llamadas con IA y telefonía en la India, con un enfoque explícito en latencia baja y ejecución en CPU sin GPU.

El modelo es compacto (unos 240 MB) y se describe como un sistema de streaming de 6 capas capaz de generar voz en telugu más rápido que el tiempo real sobre 2 núcleos físicos de CPU. La salida es PCM mono de 16 bits a 24 kHz, lista para su remuestreo a 8 kHz en flujos telefónicos e IVR.

Es relevante ahora porque cubre un nicho poco atendido —TTS comercial de calidad para una lengua india regional concreta— con requisitos de infraestructura muy bajos. Conviene señalar, no obstante, que el repositorio de Hugging Face solo aloja muestras de audio y una tarjeta de demostración: no se publican pesos, tokenizadores ni código de inferencia, y el acceso se gestiona a través del sitio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming de 6 capas (arquitectura interna no detallada) |
| Parametros totales | no disponible (tamano de huella ~240 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (las muestras se generan en FP32) |
| Idiomas soportados | Telugu (`te`) |
| Licencia | CC-BY-4.0 (según la model card; acceso a pesos sujeto a licencia comercial en vaniagent.com) |
| Formato de pesos | no disponible (no se distribuyen pesos en el repositorio) |

## Arquitectura y entrenamiento

La model card únicamente indica que se trata de un modelo de TTS en streaming de 6 capas, con un modelo base `Thanushttk/pocket-tts-multilingual` sobre el que se ha realizado un ajuste fino. No se especifican el tipo de backbone (por ejemplo, si es un modelo autorregresivo de tokens de audio, un decodificador no autorregresivo o una arquitectura híbrida), el número de parámetros exacto, ni detalles de la tokenización acústica.

Tampoco se documentan el volumen de datos de entrenamiento, la composición del corpus en telugu, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. La única evidencia cuantitativa de entrenamiento y evaluación son las métricas de fidelidad frente a una grabación de estudio humana original sobre 8 frases reservadas, detalladas en la sección de benchmarks.

## Capacidades

- Síntesis de voz en telugu con voz femenina (personaje "Lakshmi").
- Generación en streaming con salida PCM mono de 16 bits a 24 kHz.
- Ejecución en CPU sin GPU, con un objetivo de rendimiento superior al tiempo real sobre 2 núcleos físicos.
- Huella de memoria reducida (~240 MB) y bajo consumo de RAM por proceso de servidor.
- Adecuado para texto conversacional corto: saludos, avisos de OTP, recordatorios de pago, confirmaciones de cita y mensajes de línea de ayuda.
- No se documenta soporte de tool calling ni de agentes; el modelo es un componente TTS dentro de un pipeline mayor.
- No se documenta capacidades multilingües: la única lengua soportada es telugu.
- No se documenta control de emociones, clonación de voz ni marcado prosódico explícito.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo genera respuestas habladas en telugu con cadencia conversacional y latencia adecuada para turnos de diálogo en un agente de voz, según las muestras de "Customer Helpline" incluidas en la tarjeta.
- Recordatorios de EMI y pagos: las muestras de "Greeting & EMI Reminder" y "Payment Confirmation" demuestran la locución de importes y fechas en telugu, útil en flujos de cobro y notificaciones salientes de entidades financieras.
- Avisos de seguridad en OTP y verificación: el ejemplo "OTP Verification Warning" muestra la lectura clara de dígitos sueltos y advertencias de no compartir el código, un requisito habitual en flujos KYC y de banca.
- IVR y automatización telefónica: la salida a 24 kHz mono en PCM se puede remuestrear a 8 kHz para centralitas y sistemas de respuesta de voz interactiva, con coste de CPU en lugar de GPU en cada nodo de la central.
- Confirmaciones de citas y logística: la muestra "Appointment Confirmation" cubre la locución de horas y fechas en telugu, aplicable a recordatorios de clínicas, entregas y reservas.
- Despliegue en edge u on-premise: al ejecutarse en CPU con ~240 MB, permite instalar TTS regional en servidores de bajo coste o en equipos locales sin acelerador gráfico.
- Reconocimientos cortos en agentes conversacionales: la muestra "Short Acknowledgement" ilustra respuestas de relleno breves que reducen la sensación de espera en un diálogo de voz.

## Benchmarks y rendimiento

La model card incluye una comparación de fidelidad frente a la grabación original de estudio en 8 frases reservadas, ejecutada en CPU y FP32:

| Metrica | Grabacion original | Vani TTS (Lakshmi) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0.9543 | 95,4 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,529 | 4,481 | -0,048 (98,9 % del original) |
| NISQAv2 Coloration (/ 5,0) | 3,807 | 4,462 | +0,655 |
| Ritmo (razón de duración) | 1,000x | 1,032x | ~3 % respecto al ritmo humano |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros sistemas TTS en telugu.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU.
- CPU: rendimiento superior al tiempo real sobre 2 núcleos físicos, según el autor (no se concretan el modelo de CPU ni la velocidad de reloj).
- Memoria: huella de aproximadamente 240 MB y bajo consumo de RAM por proceso de servidor.
- GPU: no requerida; no se documenta soporte ni aceleración por GPU.
- Opciones de despliegue: el autor ofrece un paquete autoalojado para CPU y una API de streaming; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ningún otro runtime concreto. Los pesos no están publicados en el repositorio.
- Latencia y throughput: no se publican cifras numéricas de latencia ni de factor de tiempo real; solo la afirmación cualitativa de "más rápido que el tiempo real" en 2 núcleos.
- Formato de salida: PCM mono, 16 bits, 24 kHz (downsampling a 8 kHz para telefonía e IVR).

## Comparativa con modelos similares

No se han publicado comparativas con otros sistemas TTS en telugu en la información disponible. Como referencia estructural dentro de la propia familia del autor:

| Modelo | Idioma | Voz | Tamano | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vani TTS — Telugu (Lakshmi) | Telugu | Femenina | ~240 MB | CPU, streaming | CC-BY-4.0 (pesos bajo licencia comercial en vaniagent.com) | Muestras en HF; pesos por solicitud |
| Vani TTS — Hindi (Nivedita, Charvi, Ananya, Arjun, Kavya) | Hindi | Femenina y masculina | no disponible | CPU, streaming | no disponible | Muestras en HF |
| Vani TTS — Tamil (Meera) | Tamil | Femenina | no disponible | CPU, streaming | no disponible | Muestras en HF |
| Thanushttk/pocket-tts-multilingual (modelo base) | Multilingue | no disponible | no disponible | no disponible | no disponible | Modelo base declarado |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio de Hugging Face solo contiene muestras de audio (`samples/*.wav`), una página `demo.html` y la tarjeta del modelo. No hay pesos, tokenizadores ni código de inferencia descargables; el acceso requiere acudir a vaniagent.com.
- Las métricas de calidad se basan en un conjunto de evaluación muy pequeño (8 frases reservadas) y no hay validación independiente publicada.
- No se documentan sesgos del modelo ni el origen y las condiciones de consentimiento de la voz original de estudio.
- No hay información sobre el comportamiento ante entradas fuera de dominio, texto largo, números complejos o signos de puntuación, con el consiguiente riesgo de prosodia incorrecta o pronunciación defectuosa.
- El soporte se limita al telugu; no se documenta manejo de texto mixto con inglés u otros idiomas, frecuente en el contexto empresarial indio.
- La licencia declarada es CC-BY-4.0, pero la propia tarjeta indica que el uso comercial de la voz y el acceso a pesos se gestionan a través del sitio del autor; conviene verificar las condiciones exactas antes de un despliegue en producción.
- La model card afirma que el modelo es "commercial-ready"; esta es una declaración del autor, no un aval verificable con los artefactos publicados.
- El modelo es un componente TTS: no incluye reconocimiento de voz, gestión de diálogo ni detección de fin de turno, que deben aportarse desde el pipeline del agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaniAgent/vani-tts-te-lakshmi
- Sitio del autor y acceso a pesos y API: https://vaniagent.com
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Vani TTS Hindi — Nivedita: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Vani TTS Hindi — Charvi: https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Vani TTS Hindi — Ananya: https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Vani TTS Hindi — Arjun: https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Vani TTS Hindi — Kavya: https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Vani TTS Tamil — Meera: https://huggingface.co/VaniAgent/vani-tts-ta-meera
