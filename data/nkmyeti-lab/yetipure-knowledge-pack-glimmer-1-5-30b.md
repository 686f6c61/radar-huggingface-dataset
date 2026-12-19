# nkmyeti-lab/yetipure-knowledge-pack-glimmer-1.5-30b

## Resumen

`nkmyeti-lab/yetipure-knowledge-pack-glimmer-1.5-30b` no es un modelo de lenguaje en sentido estricto, sino un paquete de conocimiento (knowledge pack) para el modelo Muse Glimmer 1.5 de 30 000 millones de parametros. Lo publica el usuario nkmyeti-lab bajo licencia MIT y su funcion es registrar una tabla de pares "parafraseo + respuesta" que, cuando una consulta coincide con un hecho registrado, fuerza la emision de los tokens de respuesta mediante `logit_bias` en llama-server.

El repositorio incluye el codigo cliente (`glimmer15_knowledge_pack.py`), un fichero de hechos (`knowledge_pack.json`), un adaptador con los identificadores de token validados (`adapter_glimmer15.json`) y un test de autocomprobacion en CPU. La aportacion tecnica principal es documentar que, en Glimmer 1.5, la correccion simultanea de todos los tokens de respuesta a traves de chat completions falla (0/13 a cualquier fuerza entre 2,5 y 15), mientras que la correccion escalonada sobre el endpoint raw `/completion` alcanza 13/13 con fuerza 10.

Es relevante porque muestra un patron de inyeccion de conocimiento determinista y de bajo coste (sin reentrenamiento ni fine-tuning) especifico para modelos con canal de razonamiento, y porque documenta un fallo concreto de interaccion entre `logit_bias` y el canal de reasoning que afecta a cualquier implementacion que asuma el comportamiento de modelos sin reasoning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete no define arquitectura; el modelo base Muse Glimmer 1.5 usa un canal de razonamiento separado del contenido) |
| Parametros totales | 30 000 millones (segun el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el autor reporta mediciones con UD-Q4_K_XL |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (el paquete en si son ficheros JSON y Python; no contiene pesos) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos. Su mecanismo es un router de hechos: cada entrada de `knowledge_pack.json` define un `prompt`, una lista de `aliases` (parafraseos) y una `answer`, ademas de `negatives` que no deben rutear. Cuando una consulta coincide con un alias registrado, el cliente envia la peticion al endpoint raw `/completion` de llama-server con un prompt del tipo `"<consulta>\n答えは"` y aplica `logit_bias` unicamente al siguiente token de la respuesta, un paso cada vez, con fuerza recomendada 10. Tras el tramo sesgado se emiten dos tokens finales sin sesgo para que la respuesta cierre de forma natural (por ejemplo, "麦茶です。").

La innovacion tecnica documentada es la correccion escalonada (stepwise) frente a la correccion simultanea. En Glimmer 1.5, un diccionario `logit_bias` que cubra todos los tokens de la respuesta en una llamada de chat completions es absorbido por el canal de razonamiento: el autor mide 0/13 aciertos en fuerzas 2,5, 10 y 15, y a fuerza 15 obtiene 13/13 de longitud agotada con contenido vacio. La ruta raw `/completion` con sesgo token a token alcanza 13/13 a fuerza 10 y 15. En caso de fallo del router no se aplica sesgo alguno (pass-through), lo que produce un rechazo 7/7 identico a la linea base sin correccion.

El paquete depende de la variable `reasoning_effort` de llama-server (renombrada desde `reasoning_strength` en Glimmer 1.0; el nombre antiguo se ignora silenciosamente y toma el valor por defecto `xhigh`). Los identificadores de token de respuesta son especificos del modelo, con un vocabulario de 202 048 entradas, y el cliente los re-deriva mediante `/tokenize` y los cachea.

## Capacidades

- Inyeccion determinista de hechos: fuerza respuestas exactas para consultas que coinciden con un alias registrado, sin fine-tuning.
- Enrutamiento por parafraseo: acepta variantes de la consulta definidas en `aliases`.
- Rechazo controlado: las consultas en `negatives` y las que no coinciden con ningun alias pasan sin sesgo, con salida identica a la linea base.
- Compatibilidad con modelos de razonamiento: funciona con el canal de reasoning de Glimmer 1.5 mediante la ruta raw `/completion` y correccion escalonada.
- Soporte multilingue limitado a los idiomas del modelo base: ingles y japones (el ejemplo de la model card es en japones).
- Autocomprobacion en CPU: `test_glimmer15_knowledge_pack.py` valida enrutamiento 13/13, rechazo 7/7 y la forma escalonada.
- No dispone de tool calling, capacidades de agente, vision ni audio propias; el paquete es texto unicamente (sin `mmproj`).

## Casos de uso

- Respuestas canonicas en soporte al cliente: registrar preguntas frecuentes con sus parafraseos y forzar la respuesta oficial exacta, evitando variaciones de redaccion no aprobadas por el equipo de contenido.
- Fichas de producto y precios: mantener un `knowledge_pack.json` versionado con precios, referencias y disponibilidad, de modo que las consultas coincidentes devuelvan el dato vigente sin reentrenar el modelo.
- Asistentes en japones con terminologia fija: el ejemplo de la model card ("ヨハネは何を飲むのが好き？" -> "麦茶です。") ilustra el caso de nombres propios y respuestas de marca que el modelo base podria reformular de forma incorrecta.
- Cumplimiento y textos legales: forzar avisos o clausulas literales cuando la consulta coincide con un supuesto registrado, manteniendo el resto de conversaciones sin interferencia.
- Evaluacion de robustez de routers: usar `negatives` y el test de CPU para medir tasas de falsos positivos antes de desplegar un paquete en produccion.
- Prototipado de memoria externa ligera: sustituir una base de datos vectorial por una tabla de hechos con enrutamiento exacto en escenarios de pocos cientos de entradas y baja latencia.
- Investigacion sobre interaccion entre `logit_bias` y canales de razonamiento: el repositorio sirve como referencia reproducible del fallo de la correccion simultanea y de la solucion escalonada.

## Benchmarks y rendimiento

Los unicos datos publicados son las mediciones del autor con el modelo cuantizado UD-Q4_K_XL, fechadas el 2026-12-20:

| Ruta | Fuerza 0 | Fuerza 10 | Fuerza 15 | Rechazo |
|---|---|---|---|---|
| Chat completions con dict simultaneo | 0/13 | 0/13 | 0/13 | 7/7 identico |
| Raw `/completion` escalonado | 0/13 | 13/13 | 13/13 | pass-through |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Muse Glimmer 1.5 de 30 000 millones de parametros y de la cuantizacion empleada (el autor usa UD-Q4_K_XL).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: llama-server con `--jinja --parallel 1`, en modo solo texto y sin `mmproj`.
- Latencia y throughput: no disponibles. El coste adicional del paquete es de una llamada a `/tokenize` por token de respuesta (cacheada) y de una peticion raw `/completion` con `n_predict=1` por paso de correccion.
- El test de autocomprobacion (`test_glimmer15_knowledge_pack.py`) se ejecuta en CPU.

## Comparativa con modelos similares

| Aspecto | yetipure-knowledge-pack-glimmer-1.5-30b | Qwen4 knowledge pack (mencionado por el autor) | Engramer (Summer110622) |
|---|---|---|---|
| Tipo | Paquete de conocimiento + cliente Python | Paquete de conocimiento + cliente Python | Proyecto inspirador |
| Modelo objetivo | Muse Glimmer 1.5 (30B) | Qwen4 | No disponible |
| Mecanismo | `logit_bias` escalonado sobre `/completion` | `logit_bias` simultaneo sobre chat completions | No disponible |
| Fuerza recomendada | 10 | 10 | No disponible |
| Idiomas | en, ja | No disponible (variante ja-v1 citada) | No disponible |
| Licencia | MIT | No disponible | MIT |
| Resultado medido | 13/13 enrutamiento, 7/7 rechazo | No disponible en la informacion | No disponible |

## Limitaciones y advertencias

- El paquete no contiene pesos: requiere descargar y servir el modelo base Muse Glimmer 1.5 de forma independiente.
- La correccion simultanea de todos los tokens de respuesta no funciona en Glimmer 1.5 (0/13); cualquier integracion que asuma el patron de Qwen4 fallara silenciosamente.
- La variable `reasoning_strength` de Glimmer 1.0 se ignora sin aviso en 1.5 y toma el valor `xhigh`; hay que usar `reasoning_effort`.
- La compatibilidad entre DFlash-2 y `logit_bias` no esta verificada y debe validarse por separado antes de combinarlos.
- Los identificadores de token de respuesta son especificos del modelo (vocabulario de 202 048 entradas); reutilizar el adaptador con otro modelo o cuantizacion puede producir sesgos sobre tokens incorrectos.
- El enrutamiento es por coincidencia con alias registrados: las consultas fuera de la tabla no reciben correccion y dependen por completo del modelo base, con el riesgo de alucinacion asociado.
- Cobertura linguistica limitada a ingles y japones; no hay datos sobre otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni validacion externa conocida.
- Licencia MIT: permite uso comercial, pero el modelo base puede tener condiciones propias que deben revisarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-knowledge-pack-glimmer-1.5-30b
- Proyecto inspirador (Engramer): https://github.com/Summer110622/Engramer
