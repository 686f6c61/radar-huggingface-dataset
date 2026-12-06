# REXL3/Inkling-2-Mini-EXL3-4.23bpw-SAGE-REXL3

## Resumen

Inkling-2-Mini-EXL3-4.23bpw-SAGE-REXL3 es una cuantizacion experimental de tipo EXL3 realizada por REXL3 sobre el modelo multimodal thinkingmachines/Inkling-2-Mini, un modelo image-text-to-text de aproximadamente 7.460 millones de parametros. La cuantizacion aplica el metodo propietario SAGE (mixed-precision EXL3, no publicado) con una media de 4,23 bits por peso sobre las capas lineales del decodificador y la cabeza de salida, distribuyendo la precision de forma no uniforme: 4 bpw en las matrices de expertos, 5 bpw en los expertos de coda, 6 bpw en la atencion y 4 bpw en la cabeza.

El paquete ocupa 15,5 GB repartidos en 43 ficheros (25 shards, una cabeza de salida separada y el borrador DSpark con su plegado Markov), lo que permite servirlo en una unica GPU de consumo como la RTX 3090 con una ventana de 65.536 tokens. El modelo base pertenece a la familia inkling2_loop y esta disenado para conversacion y tareas de imagen-texto, con capacidades de razonamiento y tool calling.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion de 4 bits con perdida medida frente al BF16 de referencia (KL medio de 0,0137 nats y 93,7 % de acuerdo top-1); por otro, introduce un motor de inferencia propio (rexl3-serve) con decodificacion especulativa mediante el borrador DSpark, cuyos limites de rendimiento en contextos largos quedan documentados de forma inusualmente detallada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia inkling2_loop (detalles internos no disponibles) |
| Parametros totales | 7.464.307.200 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (ventana configurada en el servidor de referencia) |
| Tipos de cuantizacion | EXL3 mixed-precision (SAGE): 4 bpw expertos, 5 bpw expertos de coda, 6 bpw atencion, 4 bpw cabeza; media 4,23 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (43 ficheros, 25 shards, cabeza de salida separada, borrador DSpark) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia inkling2_loop, segun la etiqueta de familia declarada por el autor de la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; la model card de esta cuantizacion no los detalla y no se ha proporcionado la del modelo original.

La innovacion tecnica principal de este paquete es la cuantizacion SAGE, un esquema de precision mixta sobre EXL3 que asigna distintos anchos de bits a distintas partes de la red en funcion de su sensibilidad. Ademas, el paquete incluye un borrador de decodificacion especulativa propio (DSpark) con plegado Markov, que se ejecuta junto al modelo objetivo para acelerar la generacion. El servidor de referencia (rexl3-serve, familia inkling2_loop) es el unico motor probado: la model card indica explicitamente que no se ha validado con ExLlamaV3 ni con Transformers.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles (idiomas adicionales no documentados).
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Razonamiento con esfuerzo configurable (reasoning effort low y high en las evaluaciones).
- Generacion de codigo, evaluada con HumanEval.
- Razonamiento matematico, evaluado con GSM8K.
- Seguimiento de instrucciones con verificaciones estrictas, evaluado con IFEval.
- Tool calling multi-turno, evaluado con BFCL v4 en modo base.
- Decodificacion especulativa integrada mediante el borrador DSpark del propio paquete.
- Etiquetas think para el modo de razonamiento (mencionadas de forma implicita en la model card al hablar de reasoning tokens y bucles de razonamiento).

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imagen y texto y mantiene conversaciones multi-turno dentro de una ventana de 65.536 tokens, adecuado para interfaces de atencion al cliente donde el usuario adjunta capturas o documentos escaneados.
- Generacion de codigo asistida: con un 95,0 % en HumanEval (38/40) sobre el kit q200v2, es viable como autocompletado o generador de funciones en entornos de desarrollo, siempre que se validen las salidas con tests.
- Resolucion de problemas matematicos paso a paso: el 97,5 % en GSM8K (78/80) lo situa como candidato para tutoria automatica o verificacion de calculos en pipelines educativos.
- Extraccion de datos estructurados de documentos largos: la ventana de 64K permite procesar informes completos; conviene desactivar la especulacion (`--spec none`) porque en profundidades superiores a 8K el borrador reduce el throughput (de 60,5 a 44,2 tok/s en 32K).
- Agentes con tool calling en flujos multi-paso: dispone de soporte de function calling evaluado con BFCL v4, aunque el resultado estructural duro (8/20) aconseja supervision humana en cadenas de acciones criticas.
- Despliegue en hardware de consumo: con 15,5 GB de pesos cabe en una RTX 3090 de 24 GiB y alcanza 96-153 tok/s con especulacion en prompts cortos, lo que habilita prototipos locales de asistentes multimodales sin infraestructura de datacenter.
- Clasificacion y resumen de imagenes con instrucciones: el pipeline image-text-to-text permite generar descripciones, responder preguntas sobre figuras o transcribir contenido visual con instrucciones en lenguaje natural.

## Benchmarks y rendimiento

Evaluacion realizada por el autor con el motor REXL3 stock, una RTX 3090, decodificacion greedy, reasoning effort high y hasta 8.192 tokens de salida por peticion (kit q200v2):

| Metrica | Resultado |
|---|---|
| KL frente a la referencia BF16 (191 posiciones reservadas) | media 0,0137 nats (p50 0,0104, p95 0,0435, max 0,0860) |
| Acuerdo top-1 con la referencia | 93,7 % |
| NLL del siguiente token, paquete / referencia | 2,5858 / 2,5876 |
| GSM8K, 80 filas | 78/80 (97,5 %) |
| HumanEval, 40 filas | 38/40 (95,0 %) |
| IFEval, 40 filas (verificacion estricta) | 28/40 (70,0 %) |
| BFCL v4 multi-turno base, estructural duro 20 | 8/20 (40,0 %) |

Trece filas se cortaron en el limite de 8.192 tokens dentro de bucles de razonamiento greedy (una frase repetida hasta el tope, sin respuesta) y se contabilizan como incorrectas: diez de IFEval, dos de HumanEval y una de razonamiento duro. Las treinta filas de IFEval que terminaron obtuvieron 28 aciertos. Veinte filas de razonamiento duro se capturaron y diecinueve finalizaron; una revision manual independiente propone 19/20, pero el autor no la ha aceptado y no se puntuan aqui. SixCat no se ejecuto en este motor.

Rendimiento de servicio con una sola peticion simultanea (RTX 3090, 1 slot, ventana de 65.536 tokens, cache de prefijo desactivada):

| Categoria de prompt | Tokens de prompt | TTFT | TPOT, spec off → on | Velocidad, spec off → on | Tiempo total, spec off → on |
|---|---:|---|---|---|---|
| Prosa | 445-520 | 0,34 s | 14,1 → 10,4 ms | 70,7 → 96,4 tok/s | 3,83 → 2,88 s |
| Chat | 63-537 | 0,24 s | 14,1 → 9,8 ms | 70,8 → 102,3 tok/s | 3,84 → 2,73 s |
| Codigo | 63-418 | 0,19 s | 14,1 → 7,5 ms | 71,2 → 132,4 tok/s | 3,78 → 2,11 s |
| Salida estructurada | 63-577 | 0,25 s | 14,1 → 6,5 ms | 70,8 → 152,9 tok/s | 3,76 → 1,86 s |
| Razonamiento (matematicas, logica) | 60-85 | 0,12 s | 14,0 → 7,7 ms | 71,4 → 129,6 tok/s | 3,61 → 2,03 s |
| Documento largo, 32K | 31.603-32.700 | 21,25 s | 16,5 → 22,6 ms | 60,5 → 44,2 tok/s | 25,47 → 27,10 s |
| Documento largo, 64K | 62.715-64.299 | 44,79 s | 18,8 → 33,8 ms | 53,3 → 29,6 tok/s | 49,57 → 53,57 s |

El autor documenta que la especulacion deja de compensar a partir de unos 8K tokens de contexto: una ronda especulativa cuesta 25 ms en profundidad 0, 46 ms a 31K y 61 ms a 61K, para 1,7-2,4 tokens por ronda. El procesamiento de prompt se mantiene en 1.507 → 1.501 tok/s (32K) y 1.416 → 1.411 tok/s (64K). El arranque hasta estado listo es de 21,9 s con cache de pagina caliente.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 15,5 GB; con la ventana de 65.536 tokens y cache KV se recomienda una GPU de 24 GiB. No se dispone de cifras exactas de VRAM total en produccion.
- GPU recomendadas: RTX 3090 (SM86) es la plataforma validada por el autor; tarjetas con 24 GiB o mas (RTX 4090, A100, H100) deberian ser suficientes por capacidad, aunque no se han validado.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GiB con el perfil documentado.
- Opciones de despliegue: exclusivamente `rexl3-serve` (familia inkling2_loop) con el borrador DSpark del paquete. No probado con ExLlamaV3, Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,12-0,34 s en prompts cortos y 21-45 s en documentos de 32-64K; generacion de 96-153 tok/s con especulacion en prompts cortos y 29-60 tok/s en documentos largos sin especulacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base sin cuantizar ni de otras cuantizaciones del mismo modelo en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3-4.23bpw-SAGE-REXL3 | 7,46 B | 65.536 | Apache 2.0 | safetensors EXL3 | Cuantizacion experimental, motor propio |
| thinkingmachines/Inkling-2-Mini (BF16) | no disponible | no disponible | Apache 2.0 | safetensors | Referencia de calidad; sin datos publicos en esta ficha |
| Otras cuantizaciones de Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | No se han localizado en la informacion disponible |

## Limitaciones y advertencias

- Cuantizacion experimental y no publicada: el metodo SAGE no tiene documentacion tecnica; la reproducibilidad de los pesos depende del motor REXL3 y del fingerprint del paquete.
- Perdida de calidad medible: KL medio de 0,0137 nats y 93,7 % de acuerdo top-1 frente a BF16, con cola de hasta 0,0860 nats en el percentil maximo.
- Bucles de razonamiento: 13 de las filas evaluadas se cortaron en el limite de 8.192 tokens repitiendo una frase sin responder, lo que indica un riesgo real de degeneracion en modo greedy con esfuerzo alto.
- IFEval estricto en el 70,0 % y BFCL v4 estructural duro en el 40,0 %: el seguimiento de instrucciones y el tool calling multi-turno son los puntos mas debiles medidos.
- La especulacion DSpark penaliza contextos largos (hasta un 44 % menos de throughput en 64K); el autor recomienda `--spec none` para documentos largos.
- Compatibilidad limitada: solo se ha probado con rexl3-serve; ExLlamaV3, Transformers y otros motores no estan validados.
- Idiomas soportados no documentados; no se debe asumir un rendimiento multilingue sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental del paquete y la ausencia de garantias del autor aconsejan validacion exhaustiva antes de produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/REXL3/Inkling-2-Mini-EXL3-4.23bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del modelo base referenciada: ed40e7da625f594fc9c4990f5f66be24873c22d7
- No se han localizado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
