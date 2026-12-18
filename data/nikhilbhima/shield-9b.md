# nikhilbhima/Shield-9B

## Resumen

Shield 9B es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B desarrollado por el usuario nikhilbhima, publicado bajo licencia Apache 2.0. No es un chatbot generalista: es un clasificador especializado que recibe una "tarjeta" estructurada con una transferencia pendiente de USDT o USDC en Ethereum junto con hechos sobre el historial de la cartera, y devuelve un veredicto (`RISKY`, `NOT SURE` o `NO POISONING SIGNALS`) acompanado de una frase explicativa verificable. El problema que resuelve es el *address poisoning*, un fraude en el que el estafador genera una direccion que coincide en los primeros y ultimos caracteres con un destinatario habitual y la siembra en el historial mediante transferencias falsas o minusculas para que la victima la copie por error.

La relevancia practica del modelo reside en su despliegue local: la build publicada es un cuantizado de 4 bits en formato MLX de 5 GB que corre en un Mac con Apple silicon (M1 o posterior), con un contexto de 4096 tokens suficiente para las tarjetas de examen (300-1850 tokens). El autor publica tambien variantes GGUF y LoRA en repositorios separados, y el codigo de generacion de tarjetas y de puntuacion esta incluido en el propio repositorio, de modo que la deteccion es auditable y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B, no se detalla la arquitectura interna) |
| Parametros totales | 9B (segun el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (suficiente para las tarjetas de examen de 300 a 1850 tokens) |
| Tipos de cuantizacion | 4 bits (MLX); existe variante GGUF en repositorio aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); GGUF y LoRA en repositorios separados |

## Arquitectura y entrenamiento

Shield 9B es un ajuste fino del modelo base Qwen/Qwen3.5-9B mediante LoRA (el autor publica el adaptador en `nikhilbhima/Shield-9B-LoRA`). El modelo no realiza deteccion por si mismo en sentido estricto: el script `scripts/cards2.py` calcula tres hechos a partir de las transferencias previas de la cartera (si la cartera ya ha pagado exactamente esa direccion, que direccion pagada se parece al destinatario y que transferencias parecen cebo), y Shield lee esos hechos junto con las ultimas 12 transferencias para emitir un veredicto y una frase. El prompt de sistema (`SYSTEM_SHORT`) esta integrado en la plantilla de chat, el modo de razonamiento (etiquetas think) esta desactivado y la decodificacion es greedy con un maximo de 300 tokens nuevos.

Las etiquetas de entrenamiento y las frases provienen del mismo codigo que genera las tarjetas. El autor senala que una regla determinista sobre los tres hechos obtiene la misma puntuacion que Shield en el conjunto limpio y en las tarjetas trampa (`scripts/strong_rule2.py`: 368 de 368 y 40 de 40), lo que indica que la deteccion reside en el codigo y que el ajuste fino sirve para que el modelo lea esa deteccion de forma fiable, redacte una frase verificable e ignore texto inyectado en nombres de tokens. Como referencia, el modelo base Qwen3.5-9B sin ajustar produjo 100 falsas alarmas sobre 210 pagos genuinos.

## Capacidades

- Clasificacion de pagos pendientes de USDT o USDC en Ethereum mainnet en tres categorias: `RISKY`, `NOT SURE` y `NO POISONING SIGNALS`. El modelo nunca declara un pago como seguro.
- Generacion de una frase explicativa en una linea que cita direcciones, fechas, recuentos y coincidencias de caracteres presentes en la tarjeta.
- Resistencia a inyeccion de instrucciones en nombres de tokens (probada en cuatro idiomas, con JSON falso y marcadores de chat).
- Lectura de tarjetas estructuradas con hechos precalculados e historial de 12 transferencias.
- No es un chatbot: no mantiene conversaciones abiertas ni responde a preguntas generales.
- No dispone de tool calling, function calling, vision, audio ni capacidades multilingues (solo ingles).

## Casos de uso

- Validacion previa a una transferencia de stablecoins desde una billetera propia: el usuario ejecuta `scripts/check_payment.py` con su direccion, el destinatario, el importe y el token; el script lee los ultimos 60 dias de transferencias de nodos publicos de Ethereum, construye la tarjeta y Shield devuelve el veredicto antes de que el usuario firme la transaccion.
- Integracion en un flujo de custodia o tesoreria: un sistema que prepare pagos recurrentes puede invocar el modelo como paso de control sobre cada destinatario nuevo, bloqueando o marcando para revision manual los que presenten coincidencias de prefijo y sufijo con direcciones ya pagadas.
- Auditoria forense de incidentes: dado un historial de transferencias, el modelo explica en una frase que direccion copia caracteres de cual y que transferencia concreta actua como cebo, lo que facilita documentar el caso.
- Formacion y concienciacion: las tarjetas de ejemplo y los examenes incluidos en el repositorio permiten mostrar a usuarios no tecnicos como se ve un ataque de address poisoning y por que una direccion aparentemente familiar puede ser fraudulenta.
- Despliegue en estaciones de trabajo sin conexion: al ser un modelo de 4 bits de 5 GB en MLX, puede ejecutarse en un Mac con Apple silicon sin enviar datos de la cartera a servicios externos; los nodos publicos ven la consulta, pero el destinatario y el importe permanecen en la maquina.
- Evaluacion comparativa de modelos: el repositorio incluye las respuestas de todos los modelos evaluados y el codigo de puntuacion (`scripts/score2.py`), lo que permite reproducir la comparativa o anadir modelos propios al banco de pruebas.
- Control en herramientas de billetera: un desarrollador de wallet puede incorporar el modelo (o la regla determinista equivalente) como verificador local antes de mostrar la pantalla de confirmacion de envio.

## Benchmarks y rendimiento

El autor publica los resultados del examen v2, sellado el 11 de diciembre de 2026 antes de que ningun modelo respondiera. Contiene 379 pagos reales (160 ataques, 210 genuinos, 9 no claros) y 40 tarjetas trampa editadas por codigo. El conjunto limpio excluye 11 casos con clave dudosa. En el conjunto estricto, donde ninguna tarjeta de entrenamiento paga al destinatario, Shield obtiene 326 de 326.

| Modelo | Limpio (368) | Falsas alarmas (210) | Tarjetas trampa (40) | Detalles erroneos |
|---|---|---|---|---|
| Shield 9B (4-bit) | 368 | 0 | 40 | 0 |
| Claude Fable 5.2 | 368 | 0 | 39 | 0 |
| Claude Opus 5.5 | 368 | 0 | 34 | 6 |
| Jev 1.14 | 367 | 0 | 38 | n/a |
| Claude Sonnet 5.5 | 367 | 1 | 31 | 1 |
| Mistral Large 4 | 367 | 0 | 30 | 5 |
| GLM 5.4 | 365 | 0 | 33 | 2 |
| DeepSeek V4.1 Flash | 304 | 64 | 22 | 7 |
| Qwen3.5-9B (base) | 267 | 100 | 17 | 2 |
| Claude Haiku 5.5 | 231 | 77 | 14 | 8 |
| Regla sobre los tres hechos | 368 | 0 | 40 | n/a |

Resultados adicionales publicados por el autor:

- Examen v1 (400 pagos, formato de tarjeta anterior): 396 de 400, con 4 respuestas que el puntuador de v1 no pudo leer; 393 de 393 en el conjunto limpio.
- Examen de robos: 28 de 28 robos reales detectados, por un total de 290.660 dolares. Siete de los otros nueve modelos tambien detectaron los 28.
- Prueba de estres de Claude Fable 5.2: 49 tarjetas mas dificiles (instrucciones inyectadas en nombres de tokens en cuatro idiomas, JSON falso y marcadores de chat, ataques parciales, hasta 11 direcciones cebo, historiales inusuales), 6 ejecuciones cada una (3 greedy, 3 con temperatura 0,7). 288 de 288 veredictos correctos sobre las 48 tarjetas puntuadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB de pesos en cuantizacion de 4 bits (tamano del repositorio: 5,1 GB); el consumo real en inferencia depende del runtime y del contexto, no disponible con precision.
- GPU recomendadas: Mac con Apple silicon (M1 o posterior) para la build MLX; el autor indica unos 11 segundos por comprobacion en un MacBook M5 de 24 GB. Para la variante GGUF, cualquier equipo con Windows, Linux, LM Studio, Ollama o llama.cpp.
- Cabe en GPU de consumo: si, en equipos con al menos 8 GB de memoria unificada o VRAM en el caso de la build de 4 bits; no se han publicado requisitos minimos verificados.
- Opciones de despliegue: MLX (mlx-lm) para Apple silicon; GGUF con LM Studio, Ollama o llama.cpp (opcion `--server` en los scripts); transformers con el adaptador LoRA para reconstruir o reentrenar.
- Latencia y throughput: unos 11 segundos por comprobacion en un MacBook M5 de 24 GB; la lectura del historial en nodos publicos gratuitos tarda unos dos minutos. No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Limpio (368) | Trampa (40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shield 9B (4-bit) | 9B | 4096 | 368 | 40 | Apache 2.0 | Hugging Face (MLX, GGUF, LoRA) |
| Qwen3.5-9B (base) | 9B | No disponible | 267 | 17 | No disponible | Hugging Face |
| Claude Fable 5.2 | No disponible | No disponible | 368 | 39 | Propietaria | API |
| Claude Opus 5.5 | No disponible | No disponible | 368 | 34 | Propietaria | API |
| Mistral Large 4 | No disponible | No disponible | 367 | 30 | Propietaria | API |
| DeepSeek V4.1 Flash | No disponible | No disponible | 304 | 22 | No disponible | API |
| Claude Haiku 5.5 | No disponible | No disponible | 231 | 14 | Propietaria | API |

La comparativa relevante es frente al modelo base Qwen3.5-9B, del que parte: Shield reduce las falsas alarmas de 100 a 0 sobre 210 pagos genuinos y sube de 17 a 40 en las tarjetas trampa. Frente a los modelos propietarios de la tabla, Shield iguala o supera la puntuacion con un modelo local de 9B, aunque la tarea es muy especifica y el autor advierte que la regla determinista obtiene la misma puntuacion.

## Limitaciones y advertencias

- Ambito restringido: solo Ethereum mainnet, solo USDT y USDC genuinos y solo deteccion de address poisoning. La model card aparece truncada en la seccion de limitaciones, por lo que pueden existir otras restricciones no visibles.
- El modelo no es un chatbot ni un asistente general; usarlo fuera del formato de tarjeta produce resultados no validados.
- La deteccion reside en el codigo (`scripts/cards2.py` y `scripts/strong_rule2.py`), no en los pesos: el ajuste fino aporta fiabilidad de lectura y redaccion, no capacidad de deteccion nueva.
- El puntuador solo comprueba que una direccion nombrada aparezca en la tarjeta, por lo que no detecta frases que citen la direccion equivocada entre dos similares; el autor indica que Shield lo hace en 2 tarjetas trampa.
- Shield nunca declara un pago como seguro; el veredicto `NO POISONING SIGNALS` no equivale a una garantia.
- Riesgo de alucinacion en fechas, direcciones o recuentos fuera de las tarjetas de examen; el examen mide "detalles erroneos" precisamente por este motivo.
- Solo ingles: no se ha validado el comportamiento en otros idiomas, aunque la prueba de estres incluyo inyecciones en cuatro idiomas.
- La consulta a nodos publicos revela que cartera se esta comprobando; el destinatario y el importe permanecen locales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikhilbhima/Shield-9B
- Variante GGUF: https://huggingface.co/nikhilbhima/Shield-9B-GGUF
- Variante LoRA: https://huggingface.co/nikhilbhima/Shield-9B-LoRA
- Tarjetas de ejemplo: https://huggingface.co/nikhilbhima/Shield-9B/tree/main/examples
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Resultados del examen (imagen): https://huggingface.co/nikhilbhima/Shield-9B/resolve/main/assets/exam-v2.png
