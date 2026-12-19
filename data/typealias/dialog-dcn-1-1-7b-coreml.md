# typealias/Dialog-DCN-1-1.7B-CoreML

## Resumen

Dialog-DCN-1-1.7B-CoreML es la conversion a Core ML del modelo Dialog-DCN-1 1.7B de PolyAI, un modelo de decision disenado para agentes de voz que responde preguntas de opcion multiple sobre audio en tiempo real. A diferencia de un ASR o un LLM conversacional, no transcribe ni genera texto libre: dado un historial de dialogo (prompts de sistema, turnos del agente en texto y turnos del usuario en audio) y una pregunta con opciones, devuelve una probabilidad para cada opcion. Ejemplos tipicos son decidir si el interlocutor ha terminado de hablar, si se dirige al agente o a otra persona, o si un solapamiento es una interrupcion real o un simple "mm-hm".

La version Core ML esta pensada para ejecutarse integramente en el Apple Neural Engine de chips Apple silicon, sin GPU ni PyTorch, con macOS 15 o superior. Se ofrece en dos variantes: `faithful` (2,7 GB, numericamente equivalente al original en bf16) e `imperceptible` (2,2 GB, la mas pequena y con las mismas decisiones). El modelo base es un fine-tune de Qwen3-ASR-1.7B de Alibaba Cloud, con 1.700 millones de parametros, contexto de 2.048 tokens (a 13 tokens por segundo de audio) y licencia Apache 2.0.

Su relevancia practica esta en la latencia: en un Mac mini con M4 Pro, la variante `faithful` responde una pregunta en 101 ms de mediana (53 ms con menos de 2 s de audio), frente a 255 ms del original en PyTorch sobre GPU, manteniendo un 99,6 % de acuerdo con el original en fp32 y una precision del 90,5 % en EARS-bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-ASR-1.7B, convertido a Core ML para Apple Neural Engine |
| Parametros totales | 1,7 mil millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por prompt (audio codificado a 13 tokens por segundo) |
| Tipos de cuantizacion | Conversion Core ML en dos variantes: `faithful` (2,7 GB, equivalente al bf16 original) e `imperceptible` (2,2 GB, misma decision que el original); embeddings y cabeza en float16 (`embed_f16.npy`, `head_f16.npy`) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes `.mlpackage`/`.mlmodelc`), con tablas auxiliares `.npy` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base, PolyAI/Dialog-DCN-1-1.7B, es un fine-tune de Qwen3-ASR-1.7B (Qwen team, Alibaba Cloud, Apache 2.0) orientado a una tarea de clasificacion por opcion multiple sobre audio. La entrada es una lista de mensajes que combina prompts de sistema, turnos del agente como texto y turnos del usuario como audio (16 kHz mono float32), mas una o varias preguntas con hasta 26 opciones cada una. La salida es una distribucion de probabilidad sobre las opciones de cada pregunta. El audio se tokeniza a 13 tokens por segundo, y el limite de 2.048 tokens por prompt obliga a repartir automaticamente en grupos las preguntas que no caben juntas.

La conversion a Core ML preserva la numerica del original: la variante `faithful` se describe como numericamente tan cercana al original como sus propios pesos bf16, e `imperceptible` produce las mismas decisiones. Ambas comparten los ficheros `embed_f16.npy`, `head_f16.npy`, `mel_filters.npy` y `tokenizer.json` (0,6 GB en total); la tabla de embeddings esta mapeada en memoria, de modo que solo se leen las filas usadas por el prompt. La primera carga compila el modelo para el Neural Engine (uno o dos minutos) y macOS cachea el resultado. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de audio por opcion multiple en tiempo real, con probabilidad por opcion (hasta 26 opciones por pregunta).
- Decision de turno: si el interlocutor ha terminado de hablar, si seguira hablando o si no hay nada que responder.
- Deteccion de destinatario: si el usuario habla con el agente, con otra persona en la sala o consigo mismo.
- Deteccion de interrupciones reales (barge-in) frente a muletillas como "mm-hm".
- Identificacion de voz y de caracteristicas paralinguisticas ("como suena" el hablante), con muestras de voz etiquetadas en turnos previos del historial.
- Preguntas arbitrarias sobre el audio: presencia de musica de fondo, ruido, etc.
- Entrada multimodal de dialogo: prompts de sistema y turnos del agente en texto, turnos del usuario en audio.
- Ejecucion integra en Apple Neural Engine, sin GPU ni PyTorch.
- No es un generador de texto libre ni un ASR: no transcribe ni redacta respuestas.

## Casos de uso

- Turn-taking en agentes de voz: el modelo decide en unos 100 ms si el usuario ha terminado su turno, lo que permite al agente responder sin esperas artificiales ni cortar al hablante. Es adecuado por su latencia (101 ms de mediana en M4 Pro) y su precision del 90,5 % en EARS-bench.
- Deteccion de barge-in en atencion al cliente: distinguir una interrupcion real de un "mm-hm" evita que el agente se detenga ante muletillas y que ignore interrupciones legitimas.
- Enrutado de conversacion en entornos con varias personas: preguntas como "quien es el interlocutor" permiten saber si el usuario habla con el agente o con alguien de la sala, util en recepciones, call centers o asistentes de sala.
- Identificacion de hablante en llamadas: incluyendo muestras de voz etiquetadas en turnos previos, el modelo responde "cuya voz es" para separar al titular de terceros.
- Analisis de calidad de llamada: preguntas sobre musica de fondo, ruido o tono del hablante permiten enrutar llamadas a revision humana o activar politicas de calidad.
- Asistentes de voz locales en macOS: al ejecutarse en el Neural Engine de Apple silicon, encaja en aplicaciones de escritorio que no quieren depender de GPU ni de servicios en la nube.
- Automatizacion de reservas y tramites telefonicos: el ejemplo de la model card (recepcion de hotel con referencias de reserva de 6 caracteres) muestra el patron de preguntas encadenadas sobre el mismo audio, cuyo coste marginal es bajo.

## Benchmarks y rendimiento

Resultados en EARS-bench (456 preguntas muestreadas de los 38 conjuntos, con audios de 0,3 s a 2 minutos), medidos en un Mac mini con M4 Pro. El acuerdo se calcula frente al modelo original en fp32; se incluye el original en bf16 como referencia.

| Modelo | Precision | Acuerdo con original (fp32) | Latencia mediana | Audio < 2 s |
|---|---|---|---|---|
| Original, bf16, PyTorch en GPU | 90,1 % | 99,6 % | 255 ms | 154 ms |
| `faithful` (Neural Engine) | 90,5 % | 99,6 % | 101 ms | 53 ms |
| `imperceptible` (Neural Engine) | 90,5 % | 99,6 % | 100 ms | 46 ms |

La latencia corresponde a una llamada que responde una pregunta e incluye el audio. Varias preguntas sobre el mismo audio cuestan poco mas que una.

## Requisitos de hardware

- Requiere un Mac con Apple silicon y macOS 15 o posterior; no hay soporte para GPU NVIDIA ni para CPU x86.
- Ejecucion integra en Apple Neural Engine; no se usa GPU ni PyTorch en inferencia.
- Tamano en disco: 2,7 GB para `faithful`, 2,2 GB para `imperceptible`, mas 0,6 GB compartidos (`embed_f16.npy`, `head_f16.npy`, `mel_filters.npy`, `tokenizer.json`); el repo completo ocupa 4,8 GB.
- Memoria: la tabla de embeddings esta mapeada en memoria, por lo que solo se cargan las filas usadas por el prompt; no se publica una cifra de VRAM o memoria unificada necesaria.
- Primera carga: compila el modelo para el Neural Engine (uno o dos minutos); macOS cachea el resultado y las cargas posteriores son rapidas.
- Despliegue: paquete Python `dialog_dcn_coreml` (dependencias `coremltools`, `numpy`, `tokenizers`, `soundfile`, `scipy`) y script de linea de comandos `dialog_dcn_coreml.py`.
- Latencia medida: 101 ms de mediana con `faithful` y 100 ms con `imperceptible` (53 ms y 46 ms con menos de 2 s de audio) en un M4 Pro. No se publica throughput.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria (modelos de decision de dialogo sobre audio). La unica referencia directa es el propio modelo original:

| Modelo | Parametros | Contexto | Precision EARS-bench | Latencia mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PolyAI/Dialog-DCN-1-1.7B (bf16, PyTorch GPU) | 1,7B | 2.048 tokens | 90,1 % | 255 ms | Apache 2.0 | Hugging Face |
| `faithful` (Core ML, Neural Engine) | 1,7B | 2.048 tokens | 90,5 % | 101 ms | Apache 2.0 | Hugging Face |
| `imperceptible` (Core ML, Neural Engine) | 1,7B | 2.048 tokens | 90,5 % | 100 ms | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo funciona en Mac con Apple silicon y macOS 15 o superior; no es desplegable en Linux, Windows ni servidores con GPU NVIDIA.
- La primera carga tarda uno o dos minutos por la compilacion para el Neural Engine.
- El contexto esta limitado a 2.048 tokens por prompt; con audio a 13 tokens por segundo, las preguntas que no caben se agrupan automaticamente, lo que anade llamadas.
- Maximo de 26 opciones por pregunta.
- La model card no declara la lista de idiomas soportados; no se puede asumir cobertura multilingue sin verificacion.
- No es un generador de texto ni un ASR: no produce transcripciones ni respuestas libres, solo probabilidades sobre opciones predefinidas.
- No se dispone de informacion sobre sesgos, tasa de alucinacion o comportamiento fuera de dominio; al ser un clasificador, el riesgo se traduce en decisiones erroneas sobre las opciones, no en texto inventado.
- Licencia Apache 2.0, con avisos de terceros: Dialog-DCN-1 es (c) PolyAI y deriva de Qwen3-ASR-1.7B de Alibaba Cloud (Apache 2.0, fichero `LICENSE-Qwen3-ASR`); revisar `NOTICE` antes de redistribuir.
- El repo tiene 4,8 GB y 0 descargas en el momento de la consulta; conviene validar la variante `faithful` frente a `imperceptible` en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/Dialog-DCN-1-1.7B-CoreML
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B
- Pagina del modelo en PolyAI: https://poly.ai/dialog-dcn-1
- Codigo de PolyAI: https://github.com/PolyAI-LDN/dialog-dcn-1
