# srinath-exe/skycontrol-atc-command-2m

## Resumen

SkyControl ATC Command 2M (denominado internamente S1-2M, v5) es un transformer de 2.030.208 parámetros desarrollado por el usuario srinath-exe para OpenATC, un juego de navegador en el que el jugador actúa como controlador aéreo por voz. El modelo convierte la transcripción de una instrucción hablada por el controlador en una línea de comando estructurada que el simulador puede ejecutar (por ejemplo, "emirates eight six five, come on down to seven thousand" se traduce en `UAE865 Altitude 7000`), o bien devuelve `SAY AGAIN` cuando no puede determinar la intención o el destinatario.

Su relevancia radica en el enfoque: es un modelo extremadamente pequeño, entrenado desde cero con datos generados por el propio simulador, que se ejecuta íntegramente en el navegador sobre la CPU de un teléfono (2 MB en int8, 0,24 s de carga y 110-170 ms por comando, sin servidor). La arquitectura es de tipo Llama (bloques pre-norm, RoPE, SwiGLU, embeddings atados y caché KV) con 4 capas, anchura 192, 6 cabezas y una ventana de contexto de 512 tokens. Se publica bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pre-norm, RoPE, SwiGLU, embeddings atados, cache KV) |
| Parametros totales | 2.030.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 (safetensors) e int8 row-wise (formato `atc-s1-web-1`) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), JSON + binario int8 para navegador |
| Vocabulario | 1.349 tokens (BPE entrenado sobre texto ATC) |
| Capas / anchura / cabezas | 4 / 192 / 6 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas con anchura 192 y 6 cabezas de atención, implementado en `model.py` con bloques pre-norm, RoPE, SwiGLU, embeddings atados y caché KV. El tokenizador BPE tiene un vocabulario reducido de 1.349 tokens, entrenado específicamente sobre texto de control aéreo, lo que explica su tamaño total de 2 millones de parámetros.

El entrenamiento se realizó íntegramente con datos sintéticos generados por el simulador OpenATC, sin grabaciones reales de ATC ni transcripciones de terceros. El proceso tuvo varias fases: primero, aproximadamente 205.000 ejemplos procedentes de 11 aeropuertos (SFO, Heathrow, JFK, LAX, CDG, Dubái, Boston, Hong Kong, Haneda, Delhi y Singapur) con ruido de habla (muletillas, repeticiones, palabras mal oídas, intercambio de indicativos); después, pre-entrenamiento desde cero y ajuste con GRPO usando el simulador como recompensa (solo se premia un comando si el juego lo acepta y hace lo que se pretendía); a continuación, un fine-tune de "lenguaje libre" con 26.000 situaciones dichas de forma coloquial mezcladas con 50.000-60.000 filas de los datos originales; y finalmente dos rondas adicionales (v4 y v5) centradas en taxi paso a paso, correcciones a mitad de llamada, preguntas a la tripulación y llamadas cortadas.

## Capacidades

- Traducción de instrucciones habladas de control aéreo a comandos estructurados de simulador (altitud, rumbo, velocidad, taxi, cruce de pista, etc.).
- Resolución de indicativos a partir del contexto: el modelo recibe la lista de aeronaves en frecuencia (indicativo, nombre hablado, fase, altitud, rumbo) y resuelve formas habladas como "emirates eight six five" o "the Qantas" a la aeronave correcta.
- Detección de comandos no válidos o ambiguos mediante la salida `SAY AGAIN`.
- Restricción de los primeros tokens a los indicativos presentes en frecuencia, de modo que el modelo no puede inventar aeronaves.
- Manejo de ruido de habla: muletillas, repeticiones, palabras mal oídas e intercambio de indicativos.
- Comprensión de fraseología estándar y de lenguaje coloquial ("come on down to", "give me two one zero").
- Integración con una "puerta de seguridad" (`web/gate.json`) que decide entre enviar, pedir confirmación o pedir repetición.
- Ejecución en navegador sobre CPU de gama móvil sin servidor.

## Casos de uso

- Controlador aéreo en un juego de navegador: el modelo se carga en el cliente (2 MB en int8) y traduce cada transmisión del jugador en un comando que el simulador ejecuta, con latencias de 110-170 ms por comando sobre CPU de teléfono.
- Simuladores de formación ATC: permite a instructores y alumnos practicar fraseología en inglés con entrada de voz y salida estructurada, sin infraestructura de servidor ni GPU.
- Investigación en modelos de dominio muy específico: sirve como caso de estudio de un transformer de 2M parámetros entrenado desde cero con datos sintéticos y recompensa de simulador (GRPO) para una tarea cerrada.
- Evaluación de técnicas de cuantización en modelos diminutos: el repositorio incluye una comprobación int8 frente a fp32 (95,0 % exacto frente a 95,3 % en 300 líneas), útil como referencia para pipelines de despliegue en el borde.
- Prototipado de asistentes de voz para dominios con vocabulario restringido: el enfoque (tokenizador BPE de 1.349 tokens, contexto de 512 tokens, restricción de primeros tokens a entidades conocidas) es replicable para otros dominios con comandos estructurados.
- Componente de un pipeline de voz a comando: el modelo se combina con un modelo de reconocimiento de voz (el autor menciona haber probado 211 llamadas reales transcritas y también a través de su modelo de voz v2, con 154 aciertos de 211).
- Filtro de seguridad en interfaces de voz: la puerta de seguridad integrada (`gate.json`) decide entre enviar, pedir confirmación o pedir repetición, un patrón aplicable a asistentes de voz con acciones irreversibles.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones sobre el pipeline completo del juego (limpieza de texto, reglas, el modelo y la puerta de seguridad). "Enviado mal" significa que se emitió un comando que el controlador no pretendía; los comandos retenidos piden confirmación al jugador.

| Conjunto de prueba | Comandos enviados bien | Comandos enviados mal | No-comandos enviados por error |
|---|---|---|---|
| Examen independiente: lenguaje cotidiano, escrito por otro autor | 51 de 60 | 1 | 0 de 12 |
| Examen de estrés: 12 categorías difíciles | 82 de 86 | 0 | 1 de 34 |
| Lenguaje cotidiano held-out | 58 de 62 | 0 | 0 de 5 |
| Lenguaje cotidiano, indicativos SkyWest | 54 de 55 | 0 | - |
| Taxi paso a paso y cruce de pista | 42 de 84 | 2 | 0 de 12 |
| Conversación: correcciones, preguntas a la tripulación, llamadas cortadas | 15 de 31 | 1 | 0 de 26 |
| Fraseología estándar | 183 de 190 | 3 | 0 de 13 |
| **Total de los siete** | **485 de 568** | **7** | **1 de 102** |
| Controladores reales: 211 llamadas ATC transcritas, nunca vistas en entrenamiento | 163 de 211 | 0 | - |
| Las mismas 211 llamadas a través del modelo de voz (v2) | 154 de 211 | 0 | - |
| Trabajo de tierra difícil: 156 llamadas largas de taxi, cruce y hold-short | 96 de 156 | 3 | - |
| Examen ciego: lenguaje no visto, 279 líneas | 92 de 234 | 10 | 7 de 45 |

La versión v4 sobre los mismos siete exámenes obtuvo 458 aciertos, 15 envíos erróneos y 7 no-comandos enviados. La exportación int8 obtiene un 95,0 % exacto frente al 95,3 % de fp32 en una comprobación de 300 líneas (`web/quant_check.json`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.030.208 parámetros, el modelo fp32 ocupa aproximadamente 8 MB y la exportación int8 unos 2 MB, por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU. El autor lo ejecuta en CPU de teléfono (0,24 s de carga y 110-170 ms por comando).
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU de gama móvil.
- Opciones de despliegue: inferencia directa en PyTorch (`example.py` con `torch` y `safetensors`) y exportación int8 en navegador mediante `web/model.json` + `web/model.bin` (formato `atc-s1-web-1`) junto con `web/gate.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,24 s de carga y 110-170 ms por comando en CPU de teléfono según el autor.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo es un caso muy específico (2M parámetros, dominio ATC, entrenado desde cero con datos de simulador) y no se dispone de alternativas de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Números: el modelo espera el texto tal como lo deja el paso de limpieza del juego, con los números hablados convertidos a dígitos ("heading 300", "180 knots"). El habla dígito a dígito sin procesar ("three zero zero") suele producir `SAY AGAIN`.
- En lenguaje nunca visto (examen ciego), solo aproximadamente 4 de cada 10 comandos se envían correctamente; la mayoría del resto se retienen para confirmación y 17 de 279 líneas se enviaron mal.
- El trabajo de tierra complejo (taxi paso a paso, cruce de pista) es un punto débil: 42 de 84 en el examen específico.
- Las conversaciones con correcciones, preguntas a la tripulación y llamadas cortadas solo aciertan 15 de 31.
- La regla de publicación de v4 (más aciertos y ningún aumento de envíos erróneos o no-comandos enviados en todos los exámenes) no se cumplió por completo; v4 se publicó como mejor en conjunto, con las pérdidas listadas en Results.
- Una sexta ronda entrenada con lenguaje de radio real entendió más llamadas reales (185 de 211) pero olvidó parte del lenguaje coloquial del juego, por lo que no se publicó.
- Solo soporta inglés.
- El modelo está diseñado para el contexto concreto del juego (lista de aeronaves en frecuencia, restricción de primeros tokens a indicativos presentes); fuera de ese contexto su comportamiento no está caracterizado.
- No se usaron grabaciones reales de ATC ni transcripciones de terceros para el entrenamiento; todos los datos son generados por el juego.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srinath-exe/skycontrol-atc-command-2m
- Juego OpenATC: https://openatc.aeon-labs.site
