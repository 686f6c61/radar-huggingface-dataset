# OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B-EN

## Resumen

OAK-Decision-Duplex-Qwen3.5-0.8B-EN es un adaptador de clasificacion de texto desarrollado por OpenSparX que decide si un asistente de voz en ingles debe tomar el siguiente turno de conversacion en un entorno full-duplex. El modelo se situa entre el sistema de reconocimiento automatico del habla (ASR) y el modelo generador de respuestas, y clasifica cada transcripcion final en una de cinco acciones: `reply`, `ignore`, `wait`, `backchannel` o `stop`.

Resuelve un problema concreto de los asistentes de voz: una misma frase ("sure thing") puede requerir respuesta o ser solo un acuse de recibo, segun el contexto previo del asistente. El modelo evalua la transcripcion actual, hasta 32 tokens de historial del asistente y cuatro indicadores de estado (reproduccion en curso, finalidad del ASR, origen no usuario y presencia de historial) para emitir tres decisiones paralelas: accion, si se debe llamar al modelo generador e interrupcion de la reproduccion.

Se construye sobre el backbone de texto de 24 capas de Qwen3.5-0.8B, con las 23 primeras capas congeladas y un adaptador LoRA de rango 16 en la ultima capa. El checkpoint tiene 1.017.088 parametros entrenables (4,07 MB) y se distribuye bajo licencia Apache 2.0. Es relevante porque la version v0.1 reduce de 185 a 83 las llamadas al modelo generador en una replica de 185 transcripciones de prueba, lo que impacta directamente en latencia y coste de inferencia en sistemas de voz en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el backbone de texto Qwen3.5-0.8B (24 capas) con tres cabezas de decision paralelas (JEV) |
| Parametros totales | 1.017.088 parametros entrenables en el adaptador; el modelo base Qwen3.5-0.8B se aporta por separado (tamano del base no disponible en la informacion proporcionada) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 96 tokens para la transcripcion actual; hasta 32 tokens de historial del asistente; ventana del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en safetensors y requiere el base completo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model/duplex.safetensors`), con codigo Python incluido (`jev_duplex`) |

## Arquitectura y entrenamiento

El modelo usa un esquema de "judge" (arbitro) denominado JEV. El backbone de texto de Qwen3.5-0.8B tiene 24 capas y procesa hasta 96 tokens de entrada: la transcripcion actual tiene prioridad sobre un maximo de 32 tokens de historial del asistente. Se anaden cuatro flags de estado que codifican reproduccion en curso, finalidad del ASR, origen no usuario conocido y presencia de historial. Las capas 1 a 23 permanecen congeladas; solo la ultima capa incorpora actualizaciones LoRA de rango 16 en las matrices Q, V y O. Tres queries aprendidas de 256 dimensiones leen de forma independiente el estado compartido y puntuan opciones fijas para tres decisiones paralelas: accion (`reply`, `ignore`, `wait`, `backchannel`, `stop`), si se debe invocar al modelo generador y si se debe interrumpir la reproduccion. La arbitracion no requiere decodificacion de texto generativo, por lo que la latencia es baja.

El entrenamiento parte del modelo chino original (mismo esquema JEV) y se reentrena con formato de entrada en ingles, preguntas de decision en ingles y datos sinteticos independientes. Incorpora un decision head entrenado junto con el adaptador, sumando 1.017.088 parametros entrenables (4,07 MB). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El modelo no genera palabras: produce puntuaciones sobre opciones discretas.

## Capacidades

- Clasificacion de turno de conversacion en ingles con cinco acciones: `reply`, `ignore`, `wait`, `backchannel` y `stop`.
- Decision paralela de invocacion al modelo generador (`call_llm`) y de interrupcion de la reproduccion (`stop_playback`).
- Integracion con estado conversacional: flags de reproduccion, finalidad del ASR, origen no usuario e historial del asistente.
- Modo de evaluacion interactiva (`jev_duplex.demo`) con comandos `/ctx`, `/play` y `/reset`, y modo lote (`Judge.predict_batch`).
- Gestion de sesion en vivo mediante `Duplex` para suprimir finales repetidos, rastrear la ultima respuesta y cancelar un generador en curso.
- Interfaz de entrada JSONL para integracion streaming (`jev_duplex.serve`).
- No realiza generacion de texto, razonamiento general, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Arbitraje en asistentes de voz full-duplex en produccion: el modelo se coloca entre el ASR y el generador de respuestas para decidir si se invoca al modelo generador en cada transcripcion final. En la replica publicada redujo las llamadas de 185 a 83, con impacto directo en latencia y coste.
- Suprimir respuestas a conversaciones ajenas: cuando el usuario habla con otra persona ("Sam, where did you park the car?"), el modelo clasifica la transcripcion como `ignore` y deja continuar la reproduccion o la escucha sin invocar al generador.
- Gestionar confirmaciones y acuses de recibo: distingue "sure thing" como confirmacion (`reply`) o como backchannel (`backchannel`) segun la ultima frase del asistente, evitando respuestas innecesarias.
- Control por voz de interrupciones: una transcripcion "Stop talking" se clasifica como `stop`, cancelando la reproduccion sin generar una nueva respuesta, lo que funciona como control de usuario en sistemas manos libres.
- Integracion en pipelines orientados a OpenAI: el formato JSONL y el contrato de reproductor descritos en `docs/stream.md` permiten conectar el arbitro con endpoints compatibles con OpenAI.
- Filtrado de turnos en agentes de voz multi-turno: el uso de `Duplex` mantiene el historial del asistente, deduplica transcripciones finales repetidas y cancela generadores en curso cuando la nueva transcripcion invalida la respuesta pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica una replica especifica sobre 185 transcripciones finales de un conjunto de desafio, con un segundo modelo Qwen como responder:

| Metrica | Valor |
|---|---|
| Transcripciones evaluadas | 185 |
| Llamadas al generador sin arbitro | 185 |
| Llamadas al generador con arbitro | 83 |
| Solicitudes reales admitidas | 73 de 80 (91,25 %) |
| No solicitudes filtradas | 95 de 105 (90,48 %) |
| No solicitudes admitidas por error | 10 |
| Solicitudes rechazadas por error | 7 |

Los resultados completos, con las transcripciones y las salidas del responder con y sin arbitro, estan en `reports/finals_llm.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Requiere cargar el backbone Qwen3.5-0.8B completo (tamano del base no disponible en la informacion proporcionada) mas el checkpoint del adaptador de 4,07 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Un modelo base de 0.8B de parametros en precision FP16 cabe en GPUs consumer con 8 GB o mas de VRAM; en cuantizacion de 4 bits cabria en GPUs con 4-6 GB. Estos datos son estimaciones generales, no cifras publicadas por el autor.
- Despliegue: el repositorio incluye Python (`jev_duplex`) con `Judge.predict`, `Judge.predict_batch`, `Duplex` y `jev_duplex.serve`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, puesto que la arbitracion no usa generacion de texto.
- Latencia y throughput: no disponibles. La arbitracion no requiere decodificacion, lo que segun el autor reduce la carga frente a un enfoque de generacion de texto, pero no se publican cifras de milisegundos ni de peticiones por segundo.
- Requiere dependencia de PyTorch y descarga del snapshot del base en la primera inferencia (configurable con `JEV_BASE`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OAK-Decision-Duplex-Qwen3.5-0.8B-EN | Adaptador de clasificacion | 1.017.088 entrenables sobre Qwen3.5-0.8B | 96 tokens actuales + 32 historial | Arbitraje de turno en ingles | Apache 2.0 | Hugging Face |
| OAK-Decision-Duplex-Qwen3.5-0.8B | Adaptador de clasificacion | misma arquitectura JEV | misma ventana | Arbitraje de turno en mandarin | Apache 2.0 | Hugging Face |
| Modelos VAD (voice activity detection) de codigo abierto | Deteccion de actividad de voz | variable | no aplica | Detectar presencia de voz, no intencion semantica | variable | variable |

La comparativa con clasificadores de turno alternativos de codigo abierto no esta disponible en la informacion proporcionada. El autor unicamente menciona la version en mandarin como modelo hermano.

## Limitaciones y advertencias

- Es un adaptador de clasificacion, no un modelo generador: no produce texto, codigo ni razonamiento; necesita el base Qwen3.5-0.8B y codigo Python del repositorio para funcionar.
- Solo soporta ingles. Para mandarin existe un modelo separado.
- El host es responsable del procesamiento de audio, la atribucion de hablante, el control de reproduccion y la eleccion del responder; el modelo no realiza ASR ni separacion de hablantes.
- La ventana de contexto util es corta: 96 tokens para la transcripcion actual y hasta 32 para el historial. Conversaciones con turnos largos requieren truncado previo.
- Riesgo de alucinacion: al ser un clasificador sobre opciones fijas, no puede inventar texto, pero si puede clasificar mal la intencion; en la replica publicada admitio 10 no solicitudes y rechazo 7 solicitudes validas.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se detallan condiciones adicionales del base Qwen3.5-0.8B en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha (creado el 2026-12-18), por lo que no existe validacion externa de la comunidad.
- Una accion `reply` es solo una solicitud de generacion: la aplicacion debe autorizar cualquier accion del mundo real.
- La fecha de creacion es reciente y el repo ocupa 0,0 GB segun Hugging Face; no se detalla el peso del base en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B-EN
- Modelo hermano en mandarin: https://huggingface.co/OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentacion de streaming: `docs/stream.md` (referenciada dentro del repositorio del modelo)
- Replica de evaluacion: `reports/finals_llm.json` (referenciada dentro del repositorio del modelo)
- Muestras de contraste: `data/stress.jsonl` (referenciada dentro del repositorio del modelo)
- Checkpoint del adaptador: `model/duplex.safetensors` (incluido en el repositorio del modelo)
