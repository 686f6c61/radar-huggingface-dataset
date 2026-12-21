# tetiai/euphon-backchannel-r

## Resumen

Euphon Backchannel-R es un modelo de clasificación de texto multilingüe desarrollado por TetiAI S.r.l. (Milán) que decide qué reacción de escucha ("mm-hm", "oh no...", "wow", empatía, sorpresa, risa breve o silencio) debe emitir un agente de voz a partir de la transcripción en vivo de la conversación. Resuelve un problema específico de los agentes conversacionales full-duplex: los oyentes humanos no permanecen en silencio, sino que emiten señales breves de recepción (backchannels) mientras el interlocutor mantiene el turno, y un agente que no las emite suena artificial.

El modelo es un fine-tuning de `jhu-clsp/mmBERT-small` (61,0 M de parámetros, 22 capas, vocabulario recortado a 48.857 piezas para sus 98 idiomas) que recibe como entrada las últimas 512 bytes de palabras del usuario, opcionalmente la última línea del agente y las reacciones ya emitidas, y devuelve una distribución de probabilidad sobre 14 clases de reacción. Se distribuye en ONNX cuantizado a 8 bits (54 MB, referencia) y 4 bits (33 MB), con latencia de 50 ms por línea corta y 170 ms por turno largo en un solo hilo de CPU.

Su relevancia actual radica en que cubre la pieza que falta en las arquitecturas de agentes de voz con detección de turno: es el complemento de Euphon VAD-R, que decide *cuándo* encaja una reacción, mientras Backchannel-R decide *cuál*. Funciona con cualquier reconocedor de voz y se integra en Pipecat y LiveKit Agents.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small, 22 capas, vocabulario de 48.857 piezas) para clasificacion de texto |
| Parametros totales | 61,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 bytes de palabras del usuario (ventana de entrada) |
| Tipos de cuantizacion | ONNX 8 bits (54 MB, recomendado) y ONNX 4 bits (33 MB) |
| Idiomas soportados | 98 idiomas (en, es, pt, fr, de, it, nl, pl, ru, uk, tr, ar, fa, he, hi, ur, bn, ta, te, mr, zh, yue, ja, ko, vi, th, id, ms, tl, sw, ro, el, cs, sk, hu, sv, no, da, fi, is, bg, sr, hr, bs, sl, mk, sq, lt, lv, et, be, ca, gl, eu, cy, lb, fo, oc, yi, af, am, so, ha, yo, zu, rw, lg, mg, pcm, gu, kn, ml, pa, si, or, as, sd, ku, ckb, az, kk, uz, ky, tg, tk, ka, hy, tt, ba, my, km, lo, jv, su, ceb, tpi, ht, jam) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (8 bits y 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de 22 capas con 61,0 M de parámetros al que se recortó el vocabulario a las 48.857 piezas necesarias para cubrir los 98 idiomas declarados. Sobre esa base se realizó un fine-tuning para una tarea de clasificación de 14 clases que representan reacciones de escucha: "mm-hm" plano, empatía, sorpresa, risa breve, alivio, ternura, reacciones positivas y la clase `none` para cuando el silencio es preferible. La entrada combina las palabras del usuario hasta el momento (últimos 512 bytes), la última línea del agente (opcional) y el historial de reacciones ya emitidas, de modo que el modelo puede evitar repetir la misma reacción de forma consecutiva.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta que el modelo no requiere que se le indique el idioma: la detección es implícita a partir del texto. El runtime por defecto incorpora una salvaguarda que evita reacciones ligeras (positivas, risa, ternura, alivio, sorpresa) ante contenido que pueda ser triste o grave, lo que reduce el riesgo de respuestas inapropiadas en noticias negativas.

## Capacidades

- Clasificación de reacciones de escucha en 14 clases, incluida la clase `none` (silencio).
- Funciona con la salida de cualquier reconocedor de voz, procesando texto incremental a medida que llega.
- Multilingüe en 98 idiomas sin necesidad de indicar el idioma de entrada.
- Entrada opcional con la última línea del agente y el historial de reacciones previas para mantener coherencia y evitar repeticiones.
- Salvaguarda integrada que suprime reacciones ligeras ante contenido potencialmente triste o grave.
- No es un modelo generativo: no produce texto libre, solo probabilidades por clase.
- No soporta tool calling, agentes multi-paso ni razonamiento extendido; su alcance es la clasificación puntual.

## Casos de uso

- Agentes de voz full-duplex en atención al cliente: el modelo se invoca en cada pausa breve del usuario o en el evento `backchannel` de Euphon VAD-R para emitir un "mm-hm" o una reacción empática, manteniendo la sensación de escucha activa durante explicaciones largas.
- Integración en Pipecat y LiveKit Agents: mediante `pip install "pipecat-euphon-vad-r[reactions]"` o `pip install "livekit-plugins-euphon-vad-r[reactions]"`, el evento de backchannel del VAD se traduce directamente en la reacción adecuada dentro del pipeline existente.
- Asistentes de salud o soporte emocional: ante noticias como "mi padre está en el hospital", el modelo devuelve empatía con una salvaguarda que evita reacciones ligeras, adecuado para contextos sensibles donde una risa o un "wow" sería inapropiado.
- Sistemas de toma de turnos en tiempo real: al ejecutarse solo cuando se solicita una reacción y con latencias de 50-170 ms en CPU, encaja en bucles de conversación donde el presupuesto de latencia es ajustado y no hay GPU disponible.
- Despliegue en el borde o en navegador: los archivos ONNX de 33-54 MB permiten ejecutar el modelo en dispositivos con recursos limitados o en el propio navegador, como demuestra la demo en Hugging Face Spaces.
- Localización de agentes de voz a mercados con idiomas de bajos recursos: al cubrir 98 idiomas sin configuración adicional, permite desplegar un mismo agente en mercados como turco, hindi, indonesio o suajili con una sola integración.
- Evaluación de calidad conversacional: el modelo puede usarse para anotar grabaciones transcritas y medir si un agente humano o sintético emite backchannels en los momentos adecuados.

## Benchmarks y rendimiento

Los resultados publicados corresponden al archivo ONNX de 8 bits con la configuración por defecto, sobre datos retenidos de 98 idiomas:

| Prueba retenida | Resultado |
|---|---|
| Noticias cotidianas nunca vistas en estas palabras (2.002 líneas) | 85,6 % con reacción adecuada |
| Noticias cotidianas nunca vistas en ninguna forma (842 líneas) | 58,1 % |
| Líneas fáciles de confundir (nacimiento y pérdida, boda y cancelación, despedidas, modismos, enfado con el agente; 1.549 líneas) | 84,9 % |
| Líneas ordinarias con reacción especial innecesaria | 9,8 % |
| Noticias tristes o graves con reacción ligera | 4,1 % |
| Conversación larga ordinaria (5.799 pausas): reacción aceptable | 90,9 % |
| Reacción especial en conversación ordinaria aceptada por el juez | 69,5 % |
| Momentos emocionales claros en escenas habladas cortas (830) | 58,2 % (el propio etiquetador coincide consigo mismo en un 83 %) |

Comparativa 8 bits frente a 4 bits:

| Métrica | 8 bits (54 MB) | 4 bits (33 MB) |
|---|---|---|
| Noticias cotidianas nunca vistas en estas palabras | 85,6 % | 82,3 % |
| Líneas confundibles | 84,9 % | 79,3 % |
| Noticias tristes con reacción ligera | 4,1 % | 6,9 % |
| Conversación larga ordinaria aceptable | 90,9 % | 90,4 % |

Por idioma, en noticias cotidianas la mediana es del 80 %, con inglés al 91 % e italiano al 87 %; los idiomas con menos texto en línea (hausa, bashkir, kurdo soraní) se sitúan entre el 53 % y el 59 %. Las cifras por idioma son aproximadas porque cada uno cuenta con unas 30 líneas de test.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. Los archivos ocupan 54 MB (8 bits) y 33 MB (4 bits).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles y navegadores.
- Opciones de despliegue: paquete `euphon-backchannel-r` (`pip install euphon-backchannel-r`), integraciones con Pipecat y LiveKit Agents, y distribución ONNX para ejecución en navegador (demo en Hugging Face Spaces).
- Latencia: 50 ms por línea corta y 170 ms por turno largo en un solo hilo de CPU; 26 ms y 71 ms respectivamente con cuatro hilos. El modelo solo se ejecuta cuando se solicita una reacción.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la información disponible. Euphon Backchannel-R resuelve una tarea muy específica (clasificación de reacciones de escucha en agentes de voz full-duplex) para la que no se documentan alternativas directas en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos: el rendimiento cae notablemente en idiomas con poco texto en línea (hausa, bashkir, kurdo soraní, 53-59 %), y las cifras por idioma son aproximadas por el reducido tamaño de las muestras de test (unas 30 líneas).
- Alucinación: no aplica en sentido generativo, pero el modelo puede clasificar erróneamente; el error más habitual es devolver un "mm-hm" plano en lugar de la reacción especial, y con menor frecuencia una emoción equivocada.
- Riesgo de reacción inapropiada: aunque el runtime por defecto suprime reacciones ligeras ante contenido triste, la tasa de noticias graves con reacción ligera es del 4,1 % en 8 bits y del 6,9 % en 4 bits.
- Contexto: la ventana de entrada se limita a los últimos 512 bytes de palabras del usuario, por lo que información anterior en turnos muy largos queda fuera.
- Licencia: Apache 2.0, permisiva para uso comercial con atribución y aviso de licencia.
- Caveat de producción: el modelo solo decide la reacción, no el sonido ni las palabras; el desarrollador debe mapear cada clase a la voz del agente. Requiere un reconocedor de voz que entregue texto incremental y, para el disparo óptimo, el evento `backchannel` de Euphon VAD-R.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetiai/euphon-backchannel-r
- Demo en vivo (Hugging Face Space): https://huggingface.co/spaces/tetiai/euphon-backchannel-r
- Modelo complementario Euphon VAD-R: https://huggingface.co/tetiai/euphon-vad-r
- Paquete Pipecat: https://pypi.org/project/pipecat-euphon-vad-r/
- Paquete LiveKit Agents: https://pypi.org/project/livekit-plugins-euphon-vad-r/
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
