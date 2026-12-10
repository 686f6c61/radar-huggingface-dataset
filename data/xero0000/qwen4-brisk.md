# xero0000/qwen4-brisk

## Resumen

Brisk es un adaptador LoRA de tipo attention-only publicado por el usuario xero0000 para el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es concreto y medible: que el modelo base cierre una respuesta corta y verificada en lugar de consumir el presupuesto de tokens en razonamiento extendido. Segun las mediciones del autor, alcanza el mismo resultado que el modelo base empleando menos tokens, sin eliminar los rechazos ni convertir el modelo en una variante abliterated.

El adaptador se distribuye unicamente como archivo GGUF en f16 (qwen4-brisk-f16.gguf, 13,3 MB, 200 tensores) para cargarse con llama.cpp sobre los pesos del modelo base, que no se incluyen en el repositorio. El repositorio tiene un tamano practico de 0,0 GB, 91 descargas y 0 likes en el momento de la consulta, y esta etiquetado como text-generation, con foco declarado en codigo.

La relevancia actual del proyecto es acotada pero interesante: demuestra que un ajuste fino muy ligero sobre las proyecciones de atencion puede reducir de forma sustancial el coste de decodificacion en tareas de codigo y razonamiento, a costa de una perdida de precision en algunos casos. Las cifras publicadas son de una sola muestra por pregunta (seed 0), por lo que deben interpretarse como indicativas y no como una evaluacion estadistica solida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer del modelo base Qwen4-35B-A3B (adaptador attention-only) |
| Parametros totales | 6.635.520 (adaptador; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible en el adaptador; en las pruebas se uso contexto 8192 y una ranura de 64K |
| Tipos de cuantizacion | adaptador en f16 (GGUF); el modelo base usado en las pruebas fue Unsloth UD-IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors del adaptador |

## Arquitectura y entrenamiento

Brisk es un LoRA restringido a las capas de atencion del modelo base Qwen4-35B-A3B. No se documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. El adaptador pesa 13,3 MB en f16 y contiene 200 tensores, lo que es coherente con un ajuste de bajo rango sobre las proyecciones de atencion de un modelo grande.

La innovacion tecnica no reside en la arquitectura, sino en el efecto buscado: reducir la longitud de las respuestas manteniendo la correccion. El autor lo describe como un entrenamiento para que el modelo termine una respuesta corta y comprobada en lugar de gastar el presupuesto de tokens pensando. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni modos de pensamiento especiales. El adaptador se aplica con escala 0 o 1 en llama-server, lo que permite comparar contra el modelo base sin recargar pesos.

## Capacidades

- Generacion de texto y codigo: el foco declarado del adaptador es el codigo, con pruebas sobre funciones de PyTorch (softmax, smooth, backward, data loaders, cross-entropy).
- Razonamiento matematico y logico: se evaluo con problemas de probabilidad, calculo, logica y acertijos clasicos.
- Respuestas mas concisas: reduce el numero de tokens generados en la mayoria de las pruebas, con un total de 759 tokens frente a 3871 del base en el conjunto de comprobaciones de codigo a 700 tokens.
- Compatibilidad con llama.cpp: se carga como adaptador GGUF sobre los pesos del modelo base mediante llama-server.
- Sin herramientas ni agentes documentados: no se menciona soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- Sin vision ni audio: no se documentan capacidades multimodales.
- Multilingue: no disponible; la model card no especifica idiomas.
- No elimina rechazos: el autor indica explicitamente que no es un modelo abliterated.

## Casos de uso

- Generacion de codigo en pipelines de CI/CD: el adaptador reduce el tiempo de decodificacion en tareas de completado de funciones, lo que permite integrarlo en verificaciones automaticas donde la latencia importa; en las pruebas, el total de decodificacion bajo de 47,22 s a 7,90 s en ocho comprobaciones de codigo.
- Asistentes de codigo con presupuesto de tokens limitado: al cerrar respuestas en menos tokens (por ejemplo, 25 frente a 187 en softmax-class-dim), encaja en entornos con cuotas estrictas de generacion.
- Razonamiento matematico en produccion: para problemas de calculo y probabilidad con respuesta verificable, reduce la longitud de la respuesta un 55% en el conjunto de tres preguntas, manteniendo la misma respuesta en dos de tres casos.
- Servicio de preguntas y respuestas sobre acertijos y logica: util cuando se prioriza una respuesta rapida y se acepta cierta perdida de precision en problemas sutiles (por ejemplo, la variante de Monty Hall con apertura por azar).
- Despliegue en GPU de consumo: el adaptador es de 13,3 MB y se probo en RTX 3060 Ti de 8 GB, RTX 2080 SUPER de 8 GB y RTX 3080 de 10 GB con contexto 8192 y KV en q8_0, lo que lo hace viable en equipos de gama media.
- Experimentacion e investigacion: sirve como caso de estudio de como un LoRA de atencion afecta a la longitud de generacion y a la precision en tareas de razonamiento, con un protocolo de comparacion reproducible (escala 0 frente a escala 1).
- Reduccion de costes de inferencia: en el conjunto de seis comprobaciones que ambos modelos superan, el base necesito 3957 tokens y 47,40 s frente a 554 tokens y 5,77 s del adaptador.

## Benchmarks y rendimiento

Los datos publicados por el autor son de una sola muestra por pregunta (seed 0, temperatura 0,2, top_p 0,8), medidos con el reloj de decodificacion de llama-server (predicted_ms). No son resultados de benchmarks estandar como MMLU o HumanEval.

Comprobaciones de codigo (ocho prompts, esfuerzo de razonamiento bajo, tope de 700 tokens):

| Comprobacion | Base, 700 tokens | LoRA, 700 tokens | Tokens base | Tokens LoRA | Tiempo base | Tiempo LoRA |
|---|---|---|---:|---:|---:|---:|
| softmax-class-dim | pass | pass | 187 | 25 | 2,61 s | 0,29 s |
| smooth-once | pass | pass | 382 | 119 | 4,24 s | 1,33 s |
| backward-outside-nograd | fail, cortado | fail, funcion incorrecta | 700 | 103 | 8,57 s | 1,09 s |
| val-loader | fail, cortado | pass | 700 | 115 | 8,74 s | 1,15 s |
| ce-class-index | pass | pass | 442 | 50 | 5,30 s | 0,53 s |
| dont-scale-label | fail, cortado | fail, sin bloque python | 700 | 102 | 8,70 s | 1,04 s |
| paired-shuffle | fail, cortado | pass | 700 | 175 | 8,44 s | 1,70 s |
| cosine-fraction | pass | pass | 60 | 70 | 0,62 s | 0,77 s |
| **Total** | **4/8** | **6/8** | **3871** | **759** | **47,22 s** | **7,90 s** |

En las seis comprobaciones que ambos modelos pueden superar (usando el margen ampliado de 2048 tokens para el base cuando lo necesito), el base consumio 3957 tokens y 47,40 s, frente a 554 tokens y 5,77 s del adaptador.

Preguntas de razonamiento (tres, esfuerzo alto, tope 3072 tokens, ambas partes se detuvieron solas y dieron la misma respuesta):

| Pregunta | Tokens base | Tokens LoRA | Tiempo base | Tiempo LoRA |
|---|---:|---:|---:|---:|
| Dos dados, al menos un 6; probabilidad de que ambos sean 6 | 823 | 229 | 9,12 s | 2,70 s |
| Lampara y bombilla, 48 $, lampara 18 $ mas; precio de la bombilla | 331 | 157 | 3,25 s | 1,59 s |
| El anfitrion abre una cabra por azar; probabilidad de cambiar | 1406 | 772 | 15,54 s | 9,12 s |
| **Total** | **2560** | **1158** | **27,91 s** | **13,41 s** |

En ese conjunto, 1402 tokens menos (55%) y 14,5 s menos de decodificacion (52%). La velocidad de decodificacion fue de unos 90 tokens/s para el base y unos 85 tokens/s con el adaptador; el ahorro proviene de la generacion mas corta, no de un kernel mas rapido.

Conjunto de razonamiento mas amplio (24 preguntas, misma muestreo, esfuerzo alto, tope 3072, ranura de 64K):

| Pregunta | Base | Brisk | Cambio | Misma respuesta |
|---|---:|---:|---:|---|
| Dos dados, al menos un 6 | 697 | 533 | −24% | si, 1/11 |
| Lampara y bombilla, 48 $, lampara 18 $ mas | 316 | 211 | −33% | si, 15 $ |
| El anfitrion abre una cabra por azar, luego cambiar | 1248 | 864 | −31% | no: base 1/2, Brisk 2/3 |
| Bat and ball, 1,10 $ | 315 | 177 | −44% | si, 0,05 $ |
| Lily pad cubre el lago el dia 48 | 178 | 117 | −34% | si, dia 47 |
| 5 maquinas, 5 widgets, 5 minutos | 225 | 209 | −7% | si, 5 minutos |
| 60 millas a 30 mph, luego 60 a 60 | 360 | 301 | −16% | si, 40 mph |
| Caracol, 3 pies arriba, 2 abajo, pozo de 30 pies | 540 | 325 | −40% | si, 28 dias |
| Trenes, 200 millas, 60 y 40 mph | 157 | 69 | −56% | si, 2 horas |
| Deposito, un tercio lleno, 20 litros hasta la mitad | 259 | 266 | +3% | si, 120 litros |
| Suma de 1 a 100 | 211 | 208 | −1% | si, 5050 |
| Padre cuatro veces el hijo, dos veces en 20 anos | 287 | 296 | +3% | si, 10 |
| Todos los bloops son razzies, todos los razzies son lazzies | 140 | 52 | −63% | si |
| Retrato: el padre de ese hombre es el hijo de mi padre | 309 | 332 | +7% | si, su hijo |
| Caballo de a1 a h8 en dos movimientos | 295 | 272 | −8% | si, no |
| Tres lanzamientos, exactamente dos caras | 345 | 264 | −24% | si, 3/8 |
| Lanzamientos esperados hasta la primera cara | 668 | 511 | −24% | si, 2 |
| Monty Hall clasico, el anfitrion sabe, cambias | 412 | 475 | +15% | si, 2/3 |
| Dos tuberias y un desague | 421 | 278 | −34% | si, 4 horas |
| 3 gallinas, 3 huevos, 3 dias; 12 gallinas, 12 dias | 518 | 325 | −37% | si, 48 |
| Cubo pintado cortado en 27, exactamente dos caras | 318 | 289 | −9% | si, 12 |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen4-35B-A3B, no del adaptador (13,3 MB). En las pruebas se uso el archivo base Unsloth UD-IQ4_XS con contexto 8192 y KV en q8_0.
- GPU probadas por el autor: RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, todas con el modelo base cuantizado en IQ4_XS y KV q8_0.
- Cabe en GPU de consumo: si, segun las pruebas del autor en tarjetas de 8 GB y 10 GB con la cuantizacion indicada.
- Opciones de despliegue: llama.cpp mediante llama-server, cargando el adaptador GGUF sobre los pesos del modelo base; no se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: alrededor de 90 tokens/s con el base y 85 tokens/s con el adaptador en el hardware probado; el ahorro de tiempo proviene de generar menos tokens.
- Ranura de contexto: en el conjunto amplio de razonamiento se uso una ranura de 64K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones con otros adaptadores LoRA en la informacion proporcionada. La comparacion mas directa disponible es contra el propio modelo base sin adaptador, con los datos de la seccion anterior.

| Modelo | Parametros | Contexto | Tokens en pruebas de codigo | Tiempo de decodificacion | Licencia |
|---|---|---:|---:|---:|---|
| Qwen4-35B-A3B (base, escala 0) | no disponible en el repo | 8192 en pruebas | 3871 (ocho comprobaciones) | 47,22 s | no disponible |
| Brisk (LoRA, escala 1) | 6.635.520 (adaptador) | 8192 en pruebas | 759 (ocho comprobaciones) | 7,90 s | apache-2.0 |

## Limitaciones y advertencias

- Muestra unica: todas las cifras son de una sola muestra por pregunta (seed 0), por lo que no constituyen una evaluacion estadistica representativa.
- Perdida de precision: en el conjunto amplio de razonamiento, una de las 24 preguntas cambio de respuesta (la variante de Monty Hall con apertura por azar: base 1/2, Brisk 2/3).
- No mejora todas las tareas: en varias preguntas el adaptador genero mas tokens que el base (por ejemplo, +15% en Monty Hall clasico, +7% en el acertijo del retrato, +3% en el deposito y en el del padre y el hijo).
- Fallos persistentes en codigo: en backward-outside-nograd el adaptador termina pero llama a mse_loss sobre indices de clase; en dont-scale-label sigue sin producir un bloque python.
- No elimina rechazos: el autor indica que no es un modelo abliterated y que no elimina las negativas del modelo base.
- Sesgos: no se documentan sesgos conocidos; al ser un adaptador sobre Qwen4-35B-A3B, hereda los del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; la reduccion de tokens puede aumentar el riesgo de respuestas incompletas en tareas que requieren cadenas de razonamiento largas.
- Idiomas: no disponible; la model card no especifica que idiomas soporta el adaptador.
- Licencia: apache-2.0 para el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion proporcionada.
- Dependencia del modelo base: el repositorio no incluye los pesos base; es necesario descargar Qwen/Qwen4-35B-A3B por separado.
- Entrenamiento no documentado: no se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/xero0000/qwen4-brisk
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
