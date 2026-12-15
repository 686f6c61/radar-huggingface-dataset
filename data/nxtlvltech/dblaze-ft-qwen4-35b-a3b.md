# nxtlvltech/DBlaze-FT-Qwen4-35B-A3B

## Resumen

DBlaze-FT-Qwen4-35B-A3B es un modelo borrador (draft model) para decodificacion especulativa desarrollado por nxtlvltech. No es un modelo generativo autonomo, sino un drafter de arquitectura DFlash 2 de 5 capas y aproximadamente 395 millones de parametros que se usa junto a ThinkingCap-Qwen4-35B-A3B para acelerar la inferencia. Su funcion es predecir los siguientes tokens de forma rapida; el modelo grande verifica cada token propuesto y conserva solo aquellos que habria generado por si mismo, de modo que el contenido de las respuestas no cambia.

El modelo es un fine-tune de RadixArk/Qwen4-35B-A3B-Dflash2, reentrenado sobre respuestas generadas por modelos Qwen4 para que sus predicciones se alineen mejor con el comportamiento de ThinkingCap. Mantiene la misma arquitectura, el mismo formato de fichero y el mismo tamano que el drafter original de RadixArk, lo que permite usarlo como reemplazo directo en motores que ya soportan el drafter DFlash2 de Qwen4.

Su relevancia actual radica en que mejora el rendimiento de decodificacion especulativa en cargas de trabajo de agentes y tool calling, donde el drafter original era mas debil, con incrementos medidos de hasta el 17 % en tokens por segundo en Intel Arc Pro B70.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 (draft model para decodificacion especulativa), 5 capas |
| Parametros totales | 395.158.784 (aproximadamente 395M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo grande con el que se use; en las pruebas se uso ThinkingCap con 1M de contexto) |
| Tipos de cuantizacion | BF16 en el fichero original; el drafter admite redondeo de matrices a 4-bit al cargar en B-Line (por defecto) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico fichero BF16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DFlash 2 de RadixArk para drafters de decodificacion especulativa: 5 capas y unos 395 millones de parametros, con el mismo layout de ficheros y el mismo `config.json` que el drafter original. El fichero se distribuye como un unico safetensors en BF16 y mantiene `"quantization_config": null` en la configuracion para seguir siendo un reemplazo directo.

El entrenamiento consiste en un fine-tune de RadixArk/Qwen4-35B-A3B-Dflash2 sobre respuestas escritas por modelos Qwen4, con el objetivo de que el drafter prediga con mayor frecuencia lo que ThinkingCap-Qwen4-35B-A3B va a escribir a continuacion. Los datasets citados en la model card son nvidia/Nemotron-Agentic-v1 y nvidia/Nemotron-Post-Training-Dataset-v2. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Para obtener la aceleracion medida en B-Line, el modelo requiere la misma entrada de caracteristicas con la que fue entrenado (descrita en la model card como "Using it in other engines"); en otros motores carga tal cual y las respuestas siguen siendo correctas, aunque sin la mejora de velocidad.

## Capacidades

- Prediccion de tokens para decodificacion especulativa junto a ThinkingCap-Qwen4-35B-A3B.
- Aceleracion de inferencia en conversaciones de agentes con herramientas (tool calling).
- Aceleracion en conversaciones de agentes de atencion al cliente.
- Mejora del rendimiento en respuestas cortas con el modo thinking desactivado.
- Compatibilidad con el formato de drafter DFlash2 de RadixArk, lo que permite cargarlo en cualquier motor que soporte ese drafter (por ejemplo, builds de SGLang de RadixArk o B-Line).
- No modifica el contenido generado por el modelo grande: la verificacion garantiza respuestas identicas byte a byte a las obtenidas con el drafter original.
- No dispone de capacidades generativas propias (no es un modelo de chat, codigo o vision autonomo).

## Casos de uso

- Aceleracion de agentes con tool calling: en conversaciones de agentes con herramientas y modo thinking activado, el modelo eleva el rendimiento de 314,5 a 360,7 tok/s (+14,7 %) y de 2,64 a 3,35 tokens por paso en las pruebas con B-Line sobre dos Intel Arc Pro B70. Es adecuado porque fue entrenado especificamente sobre respuestas de modelos Qwen4 para alinearse con ThinkingCap.
- Agentes de atencion al cliente: en conversaciones de agente de atencion al cliente el incremento medido es del +14,2 % (de 310 a 354 tok/s). El drafter reduce la latencia percibida por el usuario sin alterar el texto de las respuestas.
- Respuestas cortas en produccion: con el modo thinking desactivado y decodificacion greedy, el rendimiento sube un +6,1 % (de 576,6 a 611,9 tok/s). Util para asistentes con respuestas breves y baja latencia.
- Despliegue como reemplazo directo en B-Line: el modelo mantiene el mismo formato y configuracion que el drafter de RadixArk, por lo que basta con sustituir la carpeta del drafter en un servidor B-Line existente para obtener la mejora sin cambios de codigo.
- Integracion en motores compatibles con DFlash2: cualquier motor que ejecute el drafter DFlash2 de Qwen4 de RadixArk (incluido el build de SGLang de RadixArk) puede cargar este fichero en GPUs NVIDIA, AMD o Intel. En esos motores carga tal cual; para reproducir la aceleracion medida hace falta la misma entrada de caracteristicas del entrenamiento.
- Evaluacion de decodificacion especulativa: util como referencia para medir tokens por paso y throughput en pipelines de investigacion sobre speculative decoding, dado que el autor publica metodologia detallada y resultados comparativos frente al drafter original.

## Benchmarks y rendimiento

Resultados medidos en B-Line rc8 sobre dos Intel Arc Pro B70 (tensor parallel 2), comparando con el drafter de RadixArk en las mismas tarjetas:

| Prueba | RadixArk (tok/s) | Este modelo (tok/s) | Cambio | Tokens por paso (RadixArk -> este) |
|---|---:|---:|---:|---|
| Conversaciones de agente con herramientas (48, thinking on) | 314,5 | 360,7 | +14,7 % | 2,64 -> 3,35 |
| - de ellas, tool calling | 335 | 392 | +17,0 % | 2,79 -> 3,61 |
| - de ellas, atencion al cliente | 310 | 354 | +14,2 % | 2,60 -> 3,29 |
| Respuestas cortas, thinking off, greedy (20) | 576,6 | 611,9 | +6,1 % | 5,07 -> 5,38 |
| Prompts mixtos, thinking on, greedy (8) | 426,1 | 442,7 | +3,9 % | 3,67 -> 3,81 |
| Codigo y matematicas, thinking off, greedy (12) | 501,2 | 508,1 | +1,4 % | 4,40 -> 4,47 |
| Chat, codigo, matematicas y prosa, thinking on (24) | 333,2 | 332,6 | -0,2 % (plano) | 2,81 -> 2,77 |
| Xenithium bench, temperatura 1.0, thinking on (8 tipos + 1/4/16 usuarios) | 180,6 | 180,3 | -0,2 % (plano) | 2,57 -> 2,54 |
| Xenithium bench, thinking off | 426,2 | 429,9 | +0,9 % (plano) | 3,55 -> 3,57 |

Re-medicion en B-Line rc9 (12 de diciembre de 2026, commit a7e4885), con dos B70 y una B70, en conjuntos mayoritariamente de chat, codigo, matematicas e historias con thinking off:

| rc9, tok/s | 2 tarjetas: RadixArk | 2 tarjetas: este modelo | 1 tarjeta: RadixArk | 1 tarjeta: este modelo |
|---|---:|---:|---:|---:|
| 1 usuario, codigo + matematicas, mediana de todas las ejecuciones | 559 | 568 (+1,5 %) | no disponible | no disponible |

En todas las pruebas, las 112 respuestas greedy y con semilla fija fueron identicas byte a byte a las del drafter de RadixArk. La model card indica que las variaciones inferiores al 2 % son ruido de medida.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,8 GB en BF16 (tamano del repo); al redondear las matrices del drafter a 4-bit en B-Line, el consumo es aun menor.
- GPU recomendadas: el autor midio sobre Intel Arc Pro B70 (una y dos tarjetas, tensor parallel 2). El fichero es un drafter DFlash2 estandar y puede cargarse en GPUs NVIDIA, AMD e Intel con motores compatibles (por ejemplo, el build de SGLang de RadixArk).
- Cabe en GPU de consumo: si, por su tamano (aproximadamente 395M de parametros y 0,8 GB en BF16), aunque el rendimiento depende del modelo grande que se sirva en paralelo; no se proporcionan mediciones en GPUs de consumo.
- Opciones de despliegue: B-Line (fork modificado de Xenithium de Niluthon) y motores que soporten el drafter DFlash2 de Qwen4 de RadixArk, como el build de SGLang de RadixArk. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 360,7 tok/s en conversaciones de agente con herramientas y 611,9 tok/s en respuestas cortas con thinking off, sobre dos Intel Arc Pro B70 con ThinkingCap-Qwen4-35B-A3B en formato 4-bit de B-Line, contexto de 1M, KV cache int8/int4 y 16 slots.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DBlaze-FT-Qwen4-35B-A3B (este modelo) | 395M (5 capas) | no disponible (depende del modelo grande) | +14,7 % en agentes con herramientas, +6,1 % en respuestas cortas frente al drafter de RadixArk | apache-2.0 | Hugging Face (nxtlvltech) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | aproximadamente 395M (5 capas) | no disponible | linea base del drafter DFlash2 para Qwen4 | no disponible | Hugging Face (RadixArk) |

No se han proporcionado datos de otros drafters comparables (por ejemplo, drafters para otros modelos Qwen o de otras familias) en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter de decodificacion especulativa junto a ThinkingCap-Qwen4-35B-A3B (o modelos compatibles con el drafter DFlash2 de Qwen4). No debe usarse como generador de texto independiente.
- La aceleracion medida se obtuvo en B-Line con dos Intel Arc Pro B70; en otras GPUs o motores el fichero carga tal cual, pero para reproducir la mejora hace falta la misma entrada de caracteristicas del entrenamiento.
- En cargas de chat, codigo, matematicas y prosa con thinking activado la mejora es plana (-0,2 %); el beneficio se concentra en agentes con herramientas y respuestas cortas con thinking off.
- Las variaciones por debajo del 2 % en tok/s se consideran ruido segun la metodologia del autor.
- `config.json` mantiene `"quantization_config": null`, lo que provoca un aviso de parseo inofensivo en Hugging Face ("quantization_config must be an object").
- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones de idioma; el contenido generado lo determina el modelo grande verificado, no el drafter.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del modelo grande con el que se combine.
- El modelo se creo en diciembre de 2026 y tiene un uso muy limitado (179 descargas, 3 likes), por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
- Modelo base (drafter original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo grande asociado (ThinkingCap-Qwen4-35B-A3B): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Motor B-Line (fork de Xenithium): https://github.com/nxtlvlyt/b-line
- Motor Xenithium original: https://github.com/Niluthon/Xenithium
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Agentic-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
