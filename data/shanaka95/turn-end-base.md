# shanaka95/turn-end-base

## Resumen

turn-end-base es un modelo de clasificación de audio de 88,17 millones de parámetros desarrollado por el usuario shanaka95, diseñado específicamente para la detección de fin de turno (end-of-turn) en agentes de voz. Su función consiste en escuchar a un único hablante y determinar en tiempo real cuándo ha terminado su intervención, de modo que un asistente de voz sepa cuándo debe responder. El modelo procesa audio en pasos de 20 ms sin utilizar información futura (streaming causal).

El modelo deriva de CueLight-Base y emplea el encoder de Whisper small convertido a una arquitectura causal. Se distribuye bajo licencia Apache-2.0 y está orientado a escenarios de despliegue en servidor o como modelo maestro (teacher) para destilación hacia variantes más ligeras como turn-end-nano. Su relevancia radica en que aborda un problema crítico en agentes de voz conversacionales: distinguir una pausa dentro del turno de un fin real de intervención, con una tasa de falsos positivos significativamente menor que las reglas simples basadas en silencio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper small modificado a causal (streaming) |
| Parámetros totales | 88.174.806 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento en pasos de 20 ms, streaming causal sin look-ahead) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el encoder de Whisper small, adaptado para operar de forma causal, lo que permite procesar el audio en streaming en pasos de 20 ms sin acceso a información futura. Para cada paso de 20 ms, el modelo produce seis salidas que tras aplicar una función sigmoide indican: si alguien está hablando, si el turno ha terminado, y si la voz volverá en los próximos 0,5, 1, 2 y 4 segundos.

El ajuste fino se realizó desde CueLight-Base durante aproximadamente 10 minutos sobre una única GPU RTX A4000, con aumento de datos mediante ruido, eco de sala y sonidos cortos. Los datos de entrenamiento provienen de múltiples fuentes: National Speech Corpus (IMDA Singapore), Smart Turn v3.2 (Daily/Pipecat), eot-bench (LiveKit), Harper Valley Bank corpus (Gridspace), Open Yap 1K, otoSpeech-full-duplex-280h, y bases de ruido y respuestas de impulso de sala (OpenSLR 28 y MUSAN). El audio se segmentó en turnos, se remuestreó a 16 kHz y se mezcló con ruido y eco. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación de audio en streaming para detección de fin de turno con resolución de 20 ms.
- Predicción de seis estados simultáneos por paso temporal: actividad de voz, fin de turno y retorno de la voz en cuatro horizontes temporales (0,5, 1, 2 y 4 segundos).
- Procesamiento causal sin look-ahead, apto para pipelines de voz en tiempo real.
- Funciona únicamente con la señal de audio, sin depender de transcripción textual.
- Soporte monolingüe en inglés.
- Integración con reglas de disparo configurables mediante el archivo `turn.json`.

## Casos de uso

- **Agentes de voz conversacionales en producción**: el modelo determina cuándo el usuario ha terminado de hablar para activar la respuesta del asistente, reduciendo las interrupciones prematuras gracias a su baja tasa de falsos positivos (4,4% frente al 8,2% de la regla de silencio de 1,8 s).
- **Sistemas de atención al cliente automatizada**: integrado en un pipeline de telefonía o VoIP, permite gestionar conversaciones multi-turno donde las pausas naturales del hablante no deben confundirse con el final de su intervención.
- **Procesamiento en servidor para aplicaciones de voz**: al tratarse de la variante "large" (88M de parámetros), está pensado para despliegue en servidor donde la precisión prima sobre la latencia de ejecución en cliente.
- **Modelo maestro para destilación**: su propósito declarado incluye servir como teacher para entrenar variantes más ligeras como turn-end-nano (0,49M de parámetros) orientadas a navegador.
- **Pipelines de voz full-duplex**: integrado en sistemas que requieren detección de actividad de voz semántica (semantic VAD) para coordinar turnos entre usuario y asistente.
- **Evaluación y benchmarking de sistemas de diálogo**: puede utilizarse como componente de referencia para medir la calidad de detección de fin de turno en entornos controlados con grabaciones a 16 kHz mono.

## Benchmarks y rendimiento

Evaluado sobre 452 pausas de conversaciones reales (86 finales de turno y 366 pausas internas), ninguna utilizada en entrenamiento:

| Sistema | Finales detectados en 2 s | Pausas mal clasificadas como fin | Igual, pausas > 2 s | Precisión global |
|---|---|---|---|---|
| Regla de silencio 1,8 s (sin modelo) | 94,2% | 8,2% | 83% | 92,3% |
| turn-end-nano (0,49M parámetros) | 91,9% | 8,2% | 79% | 91,8% |
| **turn-end-base** | 91,9% | **4,4%** | **45%** | **94,9%** (intervalo 95%: 91–98) |

El autor advierte que el conjunto de test es pequeño y que se compararon varias versiones sobre él, por lo que el rendimiento real puede diferir en algunos puntos porcentuales.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible explícitamente; con 88M de parámetros en precisión completa (fp32) serían aproximadamente 350 MB de pesos, y en fp16 unos 176 MB, aunque el modelo no especifica cuantizaciones soportadas.
- **GPU recomendadas**: el entrenamiento se realizó en una RTX A4000; para inferencia, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente.
- **Compatibilidad con GPU de consumo**: sí, cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia en tiempo real.
- **Opciones de despliegue**: el repositorio proporciona un script `turn_end.py` ejecutable con Python, numpy, soundfile y huggingface_hub. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo es de clasificación de audio, no de generación de texto).
- **Latencia y throughput**: no se proporcionan cifras explícitas; el procesamiento es en pasos de 20 ms en streaming causal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento (precisión global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turn-end-base | 88,17M | Streaming 20 ms causal | 94,9% | Apache-2.0 | Hugging Face |
| turn-end-nano | 0,49M | Streaming 20 ms causal | 91,8% | No disponible | Hugging Face (shanaka95/turn-end-nano) |
| Regla de silencio 1,8 s | 0 | N/A | 92,3% | N/A | N/A |

## Limitaciones y advertencias

- **Debilidad conocida en ruido sin habla**: en entornos ruidosos sin nadie hablando, el modelo reporta aproximadamente 15 finales de turno falsos cada 10 minutos, frente a 2 del modelo nano. El autor recomienda colocar un detector de voz (VAD) por delante.
- **Sesgo por voces ajenas**: el modelo debe alimentarse únicamente con el micrófono del usuario; cualquier otra voz se contabiliza como habla y puede alterar la detección.
- **Reinicio obligatorio tras respuesta del asistente**: es necesario reiniciar el estado del modelo cada vez que el asistente ha hablado.
- **Idioma**: soporta únicamente inglés; no se ha validado en otros idiomas.
- **Tamaño del conjunto de evaluación**: el test de 452 pausas es pequeño y se compararon varias versiones sobre él, por lo que el rendimiento real puede variar algunos puntos porcentuales.
- **Licencias de los datos**: aunque el modelo es Apache-2.0, los datos de entrenamiento mantienen sus propias licencias (Singapore Open Data Licence, CC BY 4.0, Apache-2.0), lo que puede afectar a redistribuciones o usos derivados.
- **Riesgo de alucinación**: no aplica directamente (es un clasificador, no un generador), pero sí existe riesgo de falsos positivos y falsos negativos en la detección de fin de turno.

## Enlaces

- [Hugging Face: shanaka95/turn-end-base](https://huggingface.co/shanaka95/turn-end-base)
- [Repositorio CueLight (GitHub)](https://github.com/sshah03/CueLight)
- [turn-end-nano](https://huggingface.co/shanaka95/turn-end-nano)
- [Scicom-intl/semantic-vad-eot (dataset)](https://huggingface.co/datasets/Scicom-intl/semantic-vad-eot)
- [eot-bench-data (LiveKit)](https://huggingface.co/datasets/livekit/eot-bench-data)
- [Harper Valley Bank corpus (Gridspace)](https://github.com/cricketclub/gridspace-stanford-harper-valley)
- [Open Yap 1K](https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k)
- [otoSpeech-full-duplex-280h](https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h)
