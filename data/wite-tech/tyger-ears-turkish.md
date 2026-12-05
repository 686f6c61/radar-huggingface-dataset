# wite-tech/tyger-ears-turkish

## Resumen

tyger-ears-turkish es un ajuste fino de TYGER (nineninesix/tyger) especializado en la detección de turnos de conversación para agentes de voz telefónicos en turco. Desarrollado por wite-tech, el modelo escucha dos flujos de audio alineados —el micrófono del llamante y la reproducción del propio agente— y emite dos eventos: barge-in (el llamante interrumpe al agente) y endpoint (el llamante terminó su turno). Resuelve el problema clásico de los agentes de voz por teléfono: saber cuándo callarse y cuándo responder, con latencias bajas y sin falsas detecciones por el eco del agente.

Es relevante porque los controladores de turnos genéricos entrenados en conversaciones humanas en inglés fallan sobre voces sintéticas de TTS y sobre llamadas en turco: el TYGER original solo detectaba 5-7 de 30 interrupciones, mientras que este modelo detecta las 30 sin falsos barge-ins por eco. La arquitectura combina el reconocedor NVIDIA Nemotron ASR (638M parámetros, congelado) con un controlador GRU de 14M parámetros ajustado sobre unos 11.000 casos sintéticos de dos canales. El total es de 652M parámetros en FP32 (2,61 GB) y requiere unos 3 GB de memoria de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Nemotron ASR (638M, congelado) + controlador GRU de turnos (14M) |
| Parametros totales | 651.988.520 (652M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en saltos de 320 ms, decisiones cada 80 ms) |
| Tipos de cuantizacion | FP32 (pesos publicados); no disponible información de otras cuantizaciones |
| Idiomas soportados | Turco (tr); una prueba de control en inglés también pasó |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (2,6 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura TYGER: un reconocedor NVIDIA Nemotron ASR de 638M parámetros que permanece idéntico byte a byte al lanzamiento original, y un controlador de turnos basado en GRU de 14M parámetros (39 tensores `turn_taker.*`). El controlador decide cada 80 ms sobre audio alimentado en saltos de 320 ms y clasifica los eventos barge-in y endpoint a partir de los dos flujos de entrada.

El ajuste fino partió de TYGER (revisión `cd826db`) y se entrenó con unos 11.000 casos sintéticos de dos canales: el canal del agente son frases TTS en cuatro voces, y el canal del micrófono mezcla el eco del agente a distintos niveles y retardos (parcialmente a través de una respuesta de sala y una línea telefónica de banda estrecha) con voz real de llamantes turcos por teléfono y ruido de fondo. Las etiquetas se generan por construcción: barge-in mientras el llamante habla sobre el agente, y endpoint al final de la locución del llamante. Las grabaciones de llamantes son propietarias y no se publican; el repositorio no contiene audio.

## Capacidades

- Detección de barge-in: identifica cuándo el llamante empieza a hablar sobre la reproducción del agente, con una mediana de 0,74 s desde que el llamante comienza a hablar.
- Detección de endpoint (end-of-turn): determina cuándo el llamante ha terminado su turno, con una mediana de 0,32 s desde que el llamante se calla.
- Operación full-duplex: procesa simultáneamente el micrófono del llamante y la reproducción del agente, distinguiendo el eco del agente de la voz real del llamante (0 falsos barge-ins por minuto por eco en el test interno).
- Streaming en tiempo real: decisiones cada 80 ms sobre saltos de 320 ms, apto para llamadas telefónicas en vivo.
- Optimizado para audio telefónico: entrenado con líneas de banda estrecha y ecos con retardos variables.
- Soporte de múltiples sesiones concurrentes mediante slots del runtime (por ejemplo, 4 llamadas simultáneas).
- Eventos de backchannel desactivables mediante el parámetro `bc_thr`.

## Casos de uso

- Agentes de voz telefónicos en turco: el modelo gestiona el turno de palabra en llamadas atendidas por un agente TTS, decidiendo en tiempo real cuándo interrumpir la reproducción y cuándo responder.
- Centros de contacto con IVR conversacional: permite a los llamantes interrumpir al agente de forma natural (barge-in) sin falsos disparos por el eco del propio agente, algo crítico en líneas telefónicas.
- Automatización de atención al cliente en turco: la detección de endpoint con mediana de 0,32 s reduce el tiempo muerto entre el final del llamante y la respuesta del agente.
- Plataformas de agentes de voz multi-tenant: el runtime admite varias sesiones concurrentes (slots), por lo que un mismo servidor GPU puede servir varias llamadas simultáneas.
- Integración en pipelines de voz streaming: se alimenta con bloques de 5.120 muestras (320 ms a 16 kHz) por canal, encajando con arquitecturas de audio en tiempo real basadas en WebRTC o SIP.
- Sistemas de verificación de calidad de llamadas: la separación entre eco del agente y voz del llamante puede apoyar análisis de interrupciones y comportamiento del llamante.
- Prototipado de agentes de voz con tyger-s2s: el modelo se integra directamente configurando `ears.model` en el `config/default.yaml` del runtime open source.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre su test reservado (llamantes turcos reales sobre un agente TTS; el audio de test no es público), comparando con el TYGER original:

| Métrica | TYGER | tyger-ears-turkish |
|---|---|---|
| Interrupciones detectadas (de 30) | 5 a 7 | 30 |
| Falsos barge-ins por eco del agente (por minuto) | no medido | 0 |
| End of turn: correcto / anticipado / perdido (de 164) | 123 / 38 / 3 | 158 / 3 / 3 |
| Retardo desde que el llamante se calla hasta el endpoint (mediana) | 0,36 s | 0,32 s |
| Retardo del barge-in desde que el llamante empieza a hablar (mediana) | no disponible | 0,74 s |

No se han publicado comparativas con otros modelos de la categoría (por ejemplo, Smart Turn, LiveKit turn detector) en la información disponible.

## Requisitos de hardware

- Memoria de GPU: aproximadamente 3 GB para inferencia (el modelo ocupa 2,61 GB en FP32).
- GPU: requiere una GPU NVIDIA; el runtime tyger-s2s está orientado a CUDA. No se especifica una GPU mínima concreta; con ~3 GB de VRAM, GPUs de gama consumer como una RTX 3060 de 12 GB o superiores deberían ser suficientes (estimación, no dato oficial).
- Cabe holgadamente en cualquier GPU NVIDIA moderna de gama media o alta (RTX 3090/4090, A100, H100); la limitación práctica es la memoria, no el cómputo.
- Despliegue: mediante el runtime open source tyger-s2s (Apache-2.0), descargando los pesos con `hf download wite-tech/tyger-ears-turkish`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no aplica: es un modelo de audio, no un LLM).
- Latencia: decisiones cada 80 ms sobre saltos de audio de 320 ms; endpoint con mediana de 0,32 s y barge-in con mediana de 0,74 s.
- Throughput: configurable mediante slots del runtime (número de llamadas simultáneas por instancia); no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Idioma | Licencia | Comentario |
|---|---|---|---|---|---|
| tyger-ears-turkish (este) | Barge-in y end-of-turn full-duplex telefónico | 652M | Turco | OpenMDW-1.1 | Controlador GRU afinado sobre TTS y llamadas telefónicas turcas |
| nineninesix/tyger (base) | Barge-in y end-of-turn full-duplex | 652M | Inglés (conversaciones humanas) | no disponible en la información | Detecta solo 5-7 de 30 interrupciones sobre agente TTS en turco; 38 endpoints anticipados de 164 |
| Otros detectores de turno (Smart Turn, LiveKit, etc.) | Detección de end-of-turn | no disponible | no disponible | no disponible | No se han publicado comparativas en la información disponible |

## Limitaciones y advertencias

- Entrenado y probado con mezclas sintéticas de dos canales y clips reales de un solo canal, con solo cuatro voces TTS como agente. Una voz de agente distinta de las de entrenamiento puede provocar falsos barge-ins por el eco del propio agente; puede requerir un nuevo ajuste fino.
- Construido para habla telefónica en turco. Una prueba de control en inglés pasó, pero no se ha medido ningún otro idioma.
- La sincronía entre flujos es crítica: un flujo de reproducción desalineado 0,8 s o más respecto a su eco en el micrófono causa barge-ins perdidos y falsos. El eco debe llegar dentro de unos 0,4 s.
- Los llamantes muy silenciosos se detectan con menos fiabilidad: 25-27 de 30 interrupciones a -35 dBFS o menos, frente a 29-30 a niveles normales (medido sin eco en el micrófono).
- El reconocedor Nemotron incluido en el bundle es el original de NVIDIA, no fue modificado ni evaluado por el autor; para transcribir hay que usar un reconocedor propio.
- El runtime no finaliza el turno por silencio por sí solo: se recomienda añadir un timeout propio (el autor usa 1,2 s de silencio y un tope de 20 s).
- Las grabaciones de llamantes usadas en el entrenamiento son propietarias y no se publican; el audio de test tampoco es público, por lo que los resultados no son directamente reproducibles.
- La licencia OpenMDW-1.1 es permisiva, pero conviene revisar LICENSE.md para las condiciones exactas de uso comercial y redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wite-tech/tyger-ears-turkish
- Modelo base TYGER: https://huggingface.co/nineninesix/tyger
- Runtime open source tyger-s2s: https://github.com/nineninesix-ai/tyger-s2s
