# VaniAgent/vani-tts-ml-athira

## Resumen

Vani TTS — Malayalam (Athira) es un modelo de síntesis de voz (text-to-speech) en malayalam desarrollado por VaniAgent, un actor especializado en voces sintéticas para lenguas de la India. Se presenta como un modelo de streaming compacto de aproximadamente 240 MB, con una arquitectura de 6 capas, diseñado para ejecutarse en CPU sin necesidad de GPU y con latencia inferior al tiempo real sobre dos núcleos físicos.

El modelo resuelve un problema concreto: la ausencia de voces sintéticas en malayalam con calidad suficiente para agentes de voz telefónicos, centros de atención al cliente y flujos IVR en la India. Su salida es PCM mono de 24 kHz y 16 bits, pensada para su remuestreo a los 8 kHz típicos de la telefonía. Es relevante ahora porque el despliegue en CPU abarata la puesta en producción de voz regional sin depender de servidores con GPU.

Conviene señalar que el repositorio de Hugging Face no contiene pesos ni código de inferencia: solo aloja muestras de audio de demostración. El acceso a los pesos, la API de streaming y el despliegue autoalojado se gestionan a través del sitio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming TTS de 6 capas (detalles internos no disponibles) |
| Parametros totales | No disponible (huella de aproximadamente 240 MB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las muestras se generan en FP32) |
| Idiomas soportados | Malayalam (ml) |
| Licencia | CC-BY-4.0 (muestras); pesos bajo acceso comercial en vaniagent.com |
| Formato de pesos | No disponible (el repositorio no incluye pesos) |
| Modelo base | Thanushttk/pocket-tts-multilingual (fine-tune) |
| Frecuencia de salida | 24 kHz, PCM mono, 16 bits |
| Voz | Femenina (Athira) |

## Arquitectura y entrenamiento

El modelo deriva de un ajuste fino sobre Thanushttk/pocket-tts-multilingual, una base multilingüe de tipo «pocket» orientada a síntesis de voz ligera. La arquitectura descrita por el autor consta de 6 capas con capacidad de streaming, lo que permite emitir audio de forma incremental en lugar de esperar a generar la frase completa. No se detallan el número exacto de parámetros, la composición del dataset de entrenamiento ni si se emplearon técnicas de alineamiento como RLHF o DPO.

El dato técnico más relevante que publica el autor es el rendimiento en fidelidad frente a la grabación de estudio original, evaluado sobre 8 frases reservadas: similitud de hablante de 0,9673 (WavLM-SV), NISQA-TTS de 4,411 frente a 4,321 de la grabación original, NISQAv2 de coloración de 4,332 frente a 4,168, y una relación de duración de 1,033x, es decir, un ritmo aproximadamente un 3 % más lento que el humano. No se especifica el volumen de datos de entrenamiento ni la metodología de ajuste.

## Capacidades

- Síntesis de voz en malayalam con voz femenina (Athira) y cadencia conversacional.
- Streaming de audio en tiempo real: generación incremental apta para agentes de voz.
- Ejecución en CPU sobre dos núcleos físicos, con latencia inferior al tiempo real según el autor.
- Salida PCM mono de 24 kHz y 16 bits, lista para remuestreo a 8 kHz en telefonía e IVR.
- Huella reducida (aproximadamente 240 MB) con bajo consumo de RAM por proceso.
- Lectura de números, importes y códigos en contexto conversacional (OTP, recordatorios de pago, confirmaciones de cita, según las muestras publicadas).
- No se documentan capacidades de clonación de voz, control de emociones, ni soporte de otros idiomas distintos del malayalam.

## Casos de uso

- Atención al cliente telefónica en malayalam: el modelo puede gestionar respuestas habladas en flujos de soporte entrantes y salientes, con streaming de audio que reduce el tiempo hasta la primera sílaba percibida por el usuario.
- IVR y recordatorios automáticos: avisos de cuotas (EMI), estados de pedido y devoluciones de llamada, con salida a 24 kHz remuestreable a 8 kHz para integrarse en centralitas telefónicas.
- Flujos de verificación en banca y fintech: lectura clara de códigos OTP y avisos de seguridad, donde la inteligibilidad de dígitos es crítica y el modelo ofrece cadencia natural según las muestras del autor.
- Confirmaciones de cita y logística: mensajes de programación y seguimiento de entregas en malayalam, un caso donde el coste por minuto de síntesis en CPU resulta determinante.
- Despliegue en edge o servidores sin GPU: instalaciones locales en oficinas regionales o entornos con presupuesto de cómputo limitado, aprovechando que el modelo corre en dos núcleos de CPU.
- Integración en agentes de voz conversacionales: como capa TTS de un pipeline con ASR y un LLM, donde el streaming y la baja latencia permiten turnos de conversación fluidos.
- Accesibilidad y lectura de contenidos: locución de textos en malayalam para aplicaciones móviles o contenidos informativos dirigidos a hablantes de esa lengua.

## Benchmarks y rendimiento

| Metrica | Grabacion original | Vani TTS (Athira) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9673 | 96,7 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,321 | 4,411 | +0,090 (102,1 % del original) |
| NISQAv2 coloracion (/ 5,0) | 4,168 | 4,332 | +0,164 |
| Ritmo (ratio de duracion) | 1,000x | 1,033x | Aproximadamente 3 % mas lento |

Evaluación realizada sobre 8 frases reservadas, en CPU y FP32, comparando la grabación humana de estudio con la síntesis. No se han publicado resultados de benchmarks estandarizados (MOS de evaluadores humanos, WER de ASR sobre la salida, latencia medida en milisegundos) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- CPU: funcionamiento declarado en tiempo real sobre 2 núcleos físicos.
- Memoria: huella de aproximadamente 240 MB y bajo consumo de RAM por proceso de servidor.
- GPU: no requerida; no se documenta uso de GPU (las muestras se generan en FP32 sobre CPU).
- Opciones de despliegue: paquete autoalojado en CPU y API de streaming ofrecidos por vaniagent.com; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no son herramientas orientadas a TTS.
- Latencia y throughput: el autor declara streaming más rápido que el tiempo real en 2 núcleos, sin cifras concretas de milisegundos ni de factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Idioma | Tamaño | Ejecucion | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Vani TTS — Malayalam (Athira) | Malayalam | Aproximadamente 240 MB, 6 capas | CPU, streaming | CC-BY-4.0 (muestras) | Solo bajo acceso en vaniagent.com |
| Thanushttk/pocket-tts-multilingual | Multilingue | No disponible | No disponible | No disponible | En Hugging Face (modelo base) |
| Otras voces de VaniAgent (hindi: Nivedita, Charvi, Ananya, Arjun, Kavya) | Hindi | No disponible | CPU, streaming | CC-BY-4.0 (muestras) | Solo bajo acceso en vaniagent.com |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos, tokenizadores ni código de inferencia; solo incluye muestras de audio y una página de demostración. No es posible ejecutar el modelo a partir de este repositorio.
- La licencia CC-BY-4.0 se aplica a las muestras de audio; el uso comercial de los pesos requiere licenciarlos a través de vaniagent.com, según indica el autor.
- El modelo solo cubre malayalam; no hay soporte declarado de otros idiomas ni de mezcla de lenguas (code-switching), frecuente en entornos reales de la India.
- Las métricas de calidad publicadas proceden de 8 frases reservadas, una muestra pequeña y sin evaluación con oyentes humanos en condiciones de telefonía.
- No se documentan sesgos, pero un modelo entrenado con una única voz de estudio hereda las características de esa voz y no permite variación de hablante.
- Riesgo de alucinación en sentido estricto no aplica a un sistema TTS, pero sí la posibilidad de errores de pronunciación en nombres propios, siglas o cifras no cubiertas en el entrenamiento; conviene validar la lectura de OTP e importes en producción.
- El despliegue en telefonía exige remuestreo de 24 kHz a 8 kHz; no se documenta si el modelo ofrece salida nativa a 8 kHz.
- No se especifican los requisitos de latencia en milisegundos ni el comportamiento bajo carga concurrente, datos necesarios para dimensionar un centro de llamadas.

## Enlaces

- Hugging Face: https://huggingface.co/VaniAgent/vani-tts-ml-athira
- Sitio del autor: https://vaniagent.com
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Voz hindi Nivedita: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita
- Voz hindi Charvi: https://huggingface.co/VaniAgent/vani-tts-hi-charvi
- Voz hindi Ananya: https://huggingface.co/VaniAgent/vani-tts-hi-ananya
- Voz hindi Arjun: https://huggingface.co/VaniAgent/vani-tts-hi-arjun
- Voz hindi Kavya: https://huggingface.co/VaniAgent/vani-tts-hi-kavya
