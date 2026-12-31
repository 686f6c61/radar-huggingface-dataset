# packethush-ai/packethush-voice-isolation

## Resumen

packethush voice isolation es un modelo comercial de aislamiento de voz orientado a llamadas telefonicas y agentes de voz. Su funcion es conservar la voz del interlocutor y eliminar otras voces y ruido de fondo antes de las etapas de deteccion de actividad de voz (VAD), deteccion de turno y reconocimiento automatico del habla (ASR). Lo desarrolla packethush-ai y se distribuye bajo licencia propietaria "packethush-commercial".

El modelo trabaja sobre audio mono a 8 o 16 kHz en formatos PCM, mu-law y A-law, con procesamiento causal por tramas de 20 ms y una latencia anadida de 12 ms a 8 kHz y 16 ms a 16 kHz. Esta disenado para ejecutarse solo en CPU, sin GPU, con una capacidad declarada de 320 llamadas simultaneas a 8 kHz en un servidor de 8 vCPU (AWS c7i.2xlarge), es decir, 40 llamadas por vCPU.

Es relevante porque ataca un problema especifico de la telefonia y de los agentes conversacionales: la presencia de una segunda voz en la sala o junto al interlocutor degrada gravemente la transcripcion. Los pesos no estan publicados en el repositorio de Hugging Face; el acceso al modelo y al SDK se gestiona mediante solicitud en la web del proveedor, con una prueba gratuita de 30.000 minutos durante 30 dias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-to-audio causal; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (procesamiento por tramas de 20 ms, causal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) e ingles (en); la model card indica "todas las lenguas indias y ingles" sin ajuste de idioma |
| Licencia | packethush-commercial (licencia propietaria, etiqueta `license: other`) |
| Formato de pesos | no disponible; los pesos no estan en el repositorio de Hugging Face y se obtienen via SDK y clave de licencia |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, numero de capas o parametros). Lo que si se especifica es su comportamiento operativo: es un modelo causal que procesa audio en tramas de 20 ms, con la misma tasa y formato de salida que de entrada (PCM, mu-law o A-law, mono, 8 o 16 kHz), y que anade 12 ms de retardo a 8 kHz y 16 ms a 16 kHz. El procesamiento es estrictamente en CPU y funciona en Linux x86-64, Linux ARM64 y macOS sobre Apple silicon.

No se han publicado datos sobre el conjunto de entrenamiento, el numero de tokens o horas de audio utilizadas, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se describe ninguna innovacion tecnica concreta mas alla del enfoque de aislamiento de voz orientado a telefonia y su operacion en tiempo real sobre CPU. El modelo se integra mediante SDK en Python, Go, Rust, C y FreeSWITCH, y cuenta con plugins para Pipecat y LiveKit Agents.

## Capacidades

- Aislamiento de voz: conserva la voz del interlocutor y elimina otras voces presentes en la sala o cerca del interlocutor, ademas de ruido de trafico, ventiladores y multitudes.
- Cancelacion de ruido de fondo en llamadas telefonicas.
- Procesamiento de audio en formatos de telefonia: PCM, mu-law y A-law, mono, a 8 o 16 kHz, con el mismo formato de salida.
- Streaming causal en tiempo real por tramas de 20 ms, con latencia anadida de 12 ms (8 kHz) y 16 ms (16 kHz).
- Ejecucion exclusiva en CPU, sin necesidad de GPU.
- Soporte multilingue sin configuracion de idioma: todas las lenguas indias y el ingles.
- Integracion en pipelines de agentes de voz mediante SDK (Python, Go, Rust, C, FreeSWITCH) y plugins para Pipecat y LiveKit Agents.
- Procesamiento local: el audio no sale de la red del cliente.
- No se mencionan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes multi-paso; el modelo es exclusivamente de audio a audio.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo se coloca antes del VAD, la deteccion de turno y el ASR para que el agente de voz transcriba solo al interlocutor. En el benchmark abierto en hindi, la tasa de error de palabra con una segunda voz baja de 0,474 a 0,283, lo que reduce directamente las transcripciones erroneas y las respuestas fuera de contexto.
- Agentes de voz en entornos ruidosos: en centros de llamadas, oficinas abiertas o cabinas compartidas, elimina voces de companeros y ruido ambiental antes de que lleguen al reconocedor, manteniendo la latencia total baja (12 ms a 8 kHz).
- Integracion en pipelines existentes de Pipecat y LiveKit: se anade como filtro de audio de entrada (`PacketHushFilter` en Pipecat, `noise_cancellation` en LiveKit) sin reescribir el flujo del agente.
- Telefonia IP y centralitas FreeSWITCH: el SDK en C y el soporte de FreeSWITCH permiten insertar el aislamiento de voz en la ruta de audio de la centralita, con formatos mu-law y A-law nativos de telefonia.
- Despliegue a gran escala en servidores propios: con 320 llamadas a 8 kHz por servidor de 8 vCPU (40 por vCPU), es adecuado para operadores que necesitan procesar cientos de llamadas concurrentes sin GPUs y sin enviar audio a terceros.
- Cumplimiento y privacidad de datos: al ejecutarse en la infraestructura del cliente (Linux x86-64, ARM64 o macOS Apple silicon), el audio de las llamadas no abandona la red interna, lo que facilita requisitos de soberania y proteccion de datos.
- Evaluacion de calidad de ASR en produccion: el benchmark abierto (Open Call Benchmark, hindi) y el SDK permiten medir la mejora en WER antes y despues del filtrado con llamadas propias.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados en hindi a 8 kHz, transcritos con Deepgram nova-3.

Primer conjunto: 1.152 llamadas de prueba en hindi con una segunda voz entre 0 y 15 dB por debajo del interlocutor.

| Metrica | Antes | Despues |
|---|---|---|
| Tasa de error de palabra (WER) | 0,709 | 0,488 |
| Palabras que el interlocutor nunca dijo, por llamada | 17,9 | 6,5 |

Segundo conjunto: Open Call Benchmark (hindi), 104 interlocutores, cada uno escuchado de cuatro formas, con SDK 0.6.3.

| Condicion | WER antes | WER despues |
|---|---|---|
| Solo el interlocutor | 0,202 | 0,209 |
| Con ruido | 0,379 | 0,369 |
| Con una segunda voz | 0,474 | 0,283 |
| Con ruido y segunda voz | 0,482 | 0,425 |

No se han publicado resultados de benchmarks en la informacion disponible para otras metricas (por ejemplo, MMLU, HumanEval o GSM8K), que no aplican a un modelo de audio. Tampoco hay comparativas publicadas frente a otros sistemas de aislamiento de voz.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta exclusivamente en CPU, sin GPU.
- CPU: capacidad declarada de 320 llamadas simultaneas a 8 kHz en un servidor de 8 vCPU (AWS c7i.2xlarge), equivalente a 40 llamadas por vCPU.
- Plataformas soportadas: Linux x86-64, Linux ARM64 y macOS sobre Apple silicon.
- Latencia anadida: 12 ms a 8 kHz y 16 ms a 16 kHz, con procesamiento causal por tramas de 20 ms.
- Throughput: no se publica una cifra de throughput por nucleo mas alla de las llamadas concurrentes por vCPU indicadas.
- Opciones de despliegue: SDK propio en Python, Go, Rust, C y FreeSWITCH; plugins para Pipecat y LiveKit Agents. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Acceso: requiere clave de licencia (`PACKETHUSH_LICENSE_KEY`) y el modelo (`PACKETHUSH_MODEL`), obtenidos mediante solicitud en la web del proveedor. Prueba gratuita de 30.000 minutos durante 30 dias, sin tarjeta de credito.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas frente a otras soluciones de aislamiento de voz o cancelacion de ruido, y no se han encontrado en la informacion disponible cifras de parametros, contexto ni rendimiento de alternativas. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio de Hugging Face; el uso requiere solicitud de acceso, clave de licencia y, tras la prueba gratuita, un plan de pago (Growth: 30.000 rupias al mes, aproximadamente 323 dolares, por 500.000 minutos, 6 paise por minuto; desde 2 paise por minuto en volumen; precios sin GST).
- Licencia propietaria "packethush-commercial": no es software libre ni de codigo abierto; las condiciones de uso comercial, redistribucion y despliegue deben consultarse con el proveedor.
- La evaluacion publicada se limita a hindi a 8 kHz; no hay resultados publicados para ingles ni para 16 kHz, pese a que ambos estan soportados.
- En el benchmark abierto, cuando el interlocutor esta solo, el WER empeora ligeramente (de 0,202 a 0,209), lo que sugiere un coste minimo de calidad en condiciones limpias.
- Con ruido y segunda voz simultaneos, la mejora es menor (WER de 0,482 a 0,425) que con segunda voz sola (de 0,474 a 0,283).
- No se detalla la arquitectura interna ni el entrenamiento, por lo que no es posible evaluar sesgos del modelo, riesgos de alucinacion en el sentido de artefactos de audio, ni el comportamiento ante idiomas distintos de los soportados.
- El modelo esta pensado para telefonia (8 o 16 kHz, mono); no se indica soporte para audio de mayor frecuencia de muestreo ni multicanal.
- La integracion depende de un SDK propietario y de una clave de licencia; no hay pesos en formatos abiertos como safetensors o GGUF para inspeccion o cuantizacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/packethush-ai/packethush-voice-isolation
- Web del proveedor: https://packethush.ai
- Demo de audio: https://packethush.ai/hear
- Prueba interactiva: https://packethush.ai/#try
- Benchmarks: https://packethush.ai/benchmarks
- Precios: https://packethush.ai/pricing
- Acceso al modelo y SDK: https://packethush.ai/access
- Guia de integracion Pipecat y LiveKit: https://packethush.ai/integrations/freeswitch-livekit-pipecat
- Open Call Benchmark (hindi): https://huggingface.co/datasets/packethush-ai/open-call-hindi-v1
- Plugin de Pipecat: https://github.com/packethush-ai/pipecat-packethush
- Plugin de LiveKit Agents: https://github.com/packethush-ai/livekit-plugins-packethush
- Contacto: hello@packethush.ai
