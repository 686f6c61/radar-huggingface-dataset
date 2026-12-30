# VaniAgent/vani-tts-mr-prachi

## Resumen

Vani TTS — Marathi (Prachi) es un modelo de síntesis de voz (text-to-speech) en idioma maratí desarrollado por VaniAgent, orientado a agentes de voz en tiempo real, centros de llamadas con IA y telefonía en la India. El modelo se presenta como un sistema compacto de aproximadamente 240 MB con seis capas, diseñado para streaming y para ejecutarse íntegramente en CPU sin necesidad de GPU.

El repositorio de Hugging Face no contiene pesos, tokenizadores ni código de inferencia: aloja únicamente muestras de audio y material de evaluación. El acceso a los pesos, a la API de streaming y al paquete de despliegue en CPU se gestiona a través del sitio del autor (vaniagent.com). El modelo deriva de un ajuste fino (finetune) sobre `Thanushttk/pocket-tts-multilingual`.

Su relevancia radica en la combinación de huella reducida, salida lista para telefonía (24 kHz, PCM de 16 bits con signo, mono) y voz femenina natural en maratí, un idioma con cobertura limitada en sistemas TTS comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo TTS en streaming de 6 capas (detalle arquitectónico no disponible) |
| Parámetros totales | No disponible (huella reportada de ~240 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (las muestras se generaron en FP32 sobre CPU) |
| Idiomas soportados | Maratí (mr) |
| Licencia | CC-BY-4.0 (los pesos requieren acceso/licencia comercial vía VaniAgent) |
| Formato de pesos | No disponible (no se publican pesos en el repositorio) |

## Arquitectura y entrenamiento

El modelo se describe como un TTS en streaming de 6 capas con un tamaño aproximado de 240 MB, pensado para inferencia en tiempo real sobre 2 núcleos físicos de CPU. No se aportan detalles sobre el mecanismo de atención, el codificador acústico ni el vocoder. La salida es audio a 24 kHz, PCM de 16 bits con signo en mono, apta para remuestreo hacia llamadas telefónicas a 8 kHz y flujos IVR.

Se trata de un ajuste fino sobre `Thanushttk/pocket-tts-multilingual` especializado en una voz femenina concreta (Prachi). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación publicada compara 8 frases reservadas del estudio original con la generación del modelo en CPU y FP32.

## Capacidades

- Síntesis de voz femenina en maratí con cadencia conversacional.
- Streaming en tiempo real con latencia baja sobre CPU (sin GPU).
- Salida de audio a 24 kHz, PCM de 16 bits con signo, mono, preparada para telefonía e IVR.
- Huella reducida (~240 MB) y bajo consumo de RAM por proceso de servidor.
- Fidelidad de hablante alta: similitud con la voz de estudio original de 0,9537 (95,4 %) en frases no vistas.
- Soporte de escenarios de atención al cliente: saludos, recordatorios de pago, avisos de OTP y confirmaciones de cita.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento, dado que es un modelo TTS puro.

## Casos de uso

- Atención al cliente automatizada en maratí: el modelo gestiona respuestas habladas de un agente de voz o de un bot de soporte con cadencia natural, adecuado para volúmenes elevados porque no requiere GPU.
- Centros de llamadas y IVR: la salida a 24 kHz mono se remuestrea a 8 kHz para telefonía, de modo que puede integrarse directamente en flujos de llamadas entrantes y salientes.
- Recordatorios de EMI y pagos: genera avisos hablados de cuotas mensuales y confirmaciones de pago con una voz clara y consistente, apta para banca y fintech.
- Verificación y avisos de OTP: produce mensajes de seguridad con dígitos hablados de forma inteligible, apropiados para flujos de KYC y autenticación.
- Confirmaciones de citas y logística: automatiza llamadas o mensajes de confirmación de horarios y estados de pedidos en maratí.
- Despliegue en edge y on-premise: al ejecutarse en 2 núcleos de CPU con ~240 MB, permite instalar TTS regional en servidores sin GPU o en entornos con recursos limitados.

## Benchmarks y rendimiento

Evaluación publicada sobre 8 frases reservadas, comparando la grabación de estudio original con la generación del modelo (CPU, FP32):

| Métrica | Grabación de estudio original | Vani TTS (Prachi) | Diferencia |
|---|---:|---:|---|
| Similitud de hablante (WavLM-SV) | — | 0,9537 | 95,4 % de coincidencia |
| NISQA-TTS (MOS / 5,0) | 4,437 | 4,450 | +0,013 (100,3 % del original) |
| NISQAv2 Coloration (/ 5,0) | 4,141 | 4,409 | +0,268 |
| Ritmo (ratio de duración) | 1,000x | 1,089x | ~9 % respecto al ritmo humano |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en 2 núcleos físicos de CPU con un rendimiento superior al tiempo real, según el autor.
- Huella de memoria: ~240 MB de pesos, con bajo consumo de RAM por proceso de servidor.
- GPU: no requiere GPU; no se especifican recomendaciones de A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no aplica, al estar orientado a CPU.
- Opciones de despliegue: paquete de autoalojamiento en CPU y API de streaming gestionada por VaniAgent; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: se afirma streaming en tiempo real y latencia baja, sin cifras concretas publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio de Hugging Face solo contiene muestras de audio; no hay pesos, tokenizadores ni código descargables. El uso real exige obtener acceso a través de vaniagent.com.
- La licencia CC-BY-4.0 figura en la tarjeta, pero el autor indica que el uso comercial de los pesos requiere licencia gestionada por VaniAgent; conviene verificar las condiciones contractuales antes de producción.
- Idioma único: maratí (mr); no hay soporte documentado de otros idiomas ni de mezcla de idiomas.
- No se publican detalles de sesgos, datos de entrenamiento ni riesgos de alucinación, aunque al ser un TTS el riesgo se limita a pronunciación o prosodia incorrectas en texto fuera de dominio.
- Los benchmarks provienen de solo 8 frases reservadas; la generalización a dominios léxicos amplios no está documentada.
- El modelo no dispone de capacidades de razonamiento, tool calling ni agentes; debe combinarse con un LLM o un sistema de diálogo externo.
- El tamaño del repositorio es de 0.0 GB, lo que confirma la ausencia de artefactos de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/VaniAgent/vani-tts-mr-prachi
- Modelo base: https://huggingface.co/Thanushttk/pocket-tts-multilingual
- Sitio del autor: https://vaniagent.com
- Voces relacionadas en hindi: https://huggingface.co/VaniAgent/vani-tts-hi-nivedita, https://huggingface.co/VaniAgent/vani-tts-hi-charvi, https://huggingface.co/VaniAgent/vani-tts-hi-ananya, https://huggingface.co/VaniAgent/vani-tts-hi-arjun, https://huggingface.co/VaniAgent/vani-tts-hi-kavya
- Voces relacionadas en tamil: https://huggingface.co/VaniAgent/vani-tts-ta-meera
