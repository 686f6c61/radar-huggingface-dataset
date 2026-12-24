# nkmyeti-lab/yetipure-knowledge-pack-glimmer-1.5-30b

## Resumen

YetiPure Knowledge Pack Glimmer 1.5 30B es un paquete de conocimiento específico para el modelo Muse Glimmer 1.5, publicado por el usuario nkmyeti-lab en Hugging Face. No es un modelo de lenguaje entrenado desde cero, sino un componente de tipo *knowledge pack* que combina una tabla de hechos y alias con un mecanismo de sesgo de logits (logit_bias) aplicado sobre un servidor llama.cpp en ejecución.

El problema que resuelve es la inyección de hechos deterministas en un modelo ya entrenado sin necesidad de reentrenamiento ni fine-tuning: el usuario registra pares de pregunta y respuesta en un archivo JSON y el helper se encarga de redirigir la generación cuando la consulta coincide con una entrada registrada, dejando pasar la petición sin modificar cuando no hay coincidencia.

Es relevante por su enfoque pragmático y ligero: requiere únicamente un GGUF del modelo base (Muse Glimmer 1.5, del que no se detallan parámetros en la información disponible más allá de la referencia "30b" en el identificador), un servidor llama-server con soporte Jinja y una pequeña librería Python. Los resultados medidos por el autor son 13/13 en aciertos de redirección y 7/7 en no interferencia sobre consultas fuera de tabla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paquete de conocimiento (tabla de hechos con logit_bias por token sobre un modelo base Muse Glimmer 1.5); no es un modelo independiente |
| Parámetros totales | No disponible (el identificador del repo indica 30B referidos al modelo base, sin confirmación en la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la medición se hizo sobre Muse Glimmer 1.5 UD-Q4_K_XL, pero no es una cuantización del pack) |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | No aplica (el pack incluye JSON y Python; el modelo base usa GGUF) |

## Arquitectura y entrenamiento

El componente no tiene entrenamiento. Su funcionamiento se basa en un mecanismo de *logit_bias* aplicado token a token sobre el endpoint `/completion` de llama-server, con una fuerza de 10. El helper consulta `/tokenize` para obtener los IDs de los tokens de la respuesta y los cachea en `adapter_glimmer15.json`; el vocabulario del modelo base tiene 202.048 entradas.

La model card advierte de un detalle crítico: no usar el endpoint de chat sesgando todos los tokens de la respuesta a la vez, porque Glimmer 1.5 razona en un canal de razonamiento interno (etiquetas think) y esa forma se absorbe allí, obteniendo 0/13 aciertos con fuerzas entre 2,5 y 15. En cambio, el helper aplica el sesgo token a token por `/completion`. En las consultas que no coinciden con la tabla, el helper envía una petición de chat normal con `reasoning_effort=low` y sin sesgo alguno (en Glimmer 1.0 la variable se llamaba `reasoning_strength`, pero en 1.5 se ignora silenciosamente y el valor por defecto pasa a ser xhigh, con razonamiento mucho más largo).

## Capacidades

- Inyección determinista de hechos mediante una tabla de `prompt`, `aliases`, `answer` y `negatives`.
- Redirección de la respuesta cuando una consulta coincide con la tabla, con sinónimos y variantes de formulación.
- No intervención sobre consultas fuera de tabla: la salida es idéntica a la del modelo sin el pack.
- Exclusión explícita de coincidencias no deseadas mediante el campo `negatives`.
- Registro de la decisión de enrutado (el campo `routed` de la salida del helper).
- Funcionamiento sobre llama-server en local o en red (`base_url` configurable).
- Soporte bilingüe a nivel de contenidos de la tabla (inglés y japonés).
- Prueba de auto-test en CPU sin necesidad de cargar el modelo (`test_glimmer15_knowledge_pack.py`).

## Casos de uso

- Atención al cliente con hechos corporativos fijos: registrar horarios, direcciones, precios o políticas en `knowledge_pack.json` para que cualquier reescritura de la pregunta devuelva la respuesta canónica, mientras las preguntas generales siguen pasando al modelo.
- Asistentes de personajes o agentes con datos biográficos: fijar gustos, relaciones o trasfondo de un personaje en la tabla y añadir `negatives` para campos parecidos (por ejemplo, distinguir bebida de comida).
- Cumplimiento normativo y etiquetado legal: garantizar que ciertas respuestas institucionales se reproduzcan literalmente sin depender de la generación libre del modelo.
- FAQ sobre especificaciones técnicas de producto: mantener la fuente de verdad en un JSON y evitar que el modelo parafrasee cifras críticas.
- Sistemas de soporte en japonés e inglés sobre un mismo hecho: los alias permiten cubrir formulaciones en ambos idiomas hacia una respuesta fija.
- Entornos offline o de baja GPU: al delegar en llama-server y un GGUF cuantizado (la medición usó UD-Q4_K_XL), la solución funciona en un solo equipo y sin dependencias de servicios externos.
- Prototipado rápido sin reentrenamiento: iterar sobre hechos editando JSON; añadir, eliminar o sustituir entradas sin recompilar ni reentrenar.

## Benchmarks y rendimiento

Resultados medidos por el autor el 2026-12-20 sobre Muse Glimmer 1.5 (UD-Q4_K_XL):

| Prueba | Resultado |
|---|---|
| Formulaciones distintas de una consulta registrada que alcanzan la respuesta esperada | 13/13 |
| Consultas fuera de tabla sin alteración respecto al modelo sin pack | 7/7 |
| Sesgo por todos los tokens de la respuesta en chat con fuerza 2,5–15 | 0/13 |
| Auto-test CPU de enrutamiento | 13/13 |
| Auto-test CPU de rechazo | 7/7 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El pack no carga pesos propios; hereda los requisitos del modelo base Muse Glimmer 1.5 en GGUF (la medición se hizo con UD-Q4_K_XL).
- Se requiere llama-server con soporte `--jinja` y `--parallel 1`; escucha por defecto en `http://127.0.0.1:8080`.
- No se necesita archivo `mmproj`; el flujo es solo de texto.
- VRAM concreta: no disponible en la información proporcionada, ya que no se especifica el tamaño ni la cuantización del prompt casero.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp (llama-server) exclusivamente, según la documentación del pack.
- Latencia y throughput: no disponibles.
- Existe un self-test en CPU que no requiere cargar el modelo (`python3 test_glimmer15_knowledge_pack.py`).

## Comparativa con modelos similares

| Aspecto | YetiPure Knowledge Pack Glimmer 1.5 30B | Summer110622/Engramer | Paquete Qwen4 del mismo autor |
|---|---|---|---|
| Tipo | Knowledge pack con logit_bias | Referencia de inspiración | Knowledge pack para Qwen4 |
| Parámetros | No aplica | No disponible | No aplica |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | 13/13 · 7/7 medidos | No disponible | No disponible |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | Hugging Face (bachiller, 0 descargas) | GitHub | Repositorio separado mencionado en la card |

No se dispone de datos públicos de rendimiento de otras alternativas de inyección de conocimiento en la información proporcionada.

## Limitaciones y advertencias

- Es un componente específico para Muse Glimmer 1.5: los IDs de tokens del vocabulario (202.048) no son portables a otros modelos; la card señala que el pack de Qwen4 es un repositorio aparte.
- No se debe aplicar sesgo simultáneo sobre todos los tokens de la respuesta a través del endpoint de chat: la card documenta 0/13 de aciertos con fuerza entre 2,5 y 15 porque Glimmer 1.5 absorbe esa señal en su canal de razonamiento.
- En Glimmer 1.5 la variable `reasoning_strength` se ignora silenciosamente y el valor por defecto de `reasoning_effort` pasa a xhigh; el helper debe fijar `reasoning_effort=low` en las consultas sin coincidencia para evitar un razonamiento muy largo.
- La combinación de DFlash-2 con logit_bias está sin verificar según el autor.
- La fuerza de sesgo está fijada en 10 según la medición; no se documenta el comportamiento con otros valores.
- Riesgo de falsos positivos en el enrutado si los alias son demasiado genéricos: el campo `negatives` existe precisamente para mitigarlo y debe mantenerse.
- Sesgos y alucinaciones del modelo subyacente no se documentan en la información disponible; el pack solo acota la respuesta cuando la consulta coincide con la tabla.
- Uso comercial permitido por la licencia MIT, sin restricciones adicionales en la card (fuera de las que imponga la licencia del modelo base, que no figura en el material).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de despliegue en producción ni de terceros contrastando las mediciones.
- El identificador contiene "30b" pero la card no detalla tamaños, contexto ni arquitectura del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-knowledge-pack-glimmer-1.5-30b
- Proyecto de referencia (inspiración): https://github.com/Summer110622/Engramer
