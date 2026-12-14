# Xylolabs/Sophon-Realtime-32B-Flash-GGUF

## Resumen

Sophon-Realtime-32B-Flash-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo de texto (denominado "thinker" en la model card) de adventists-ai/Sophon-Realtime-32B-Flash, publicada por Xylolabs para su uso con llama.cpp. El modelo original completo incluye un encoder de audio, un modulo "talker" y voces, pero esta version GGUF contiene unicamente el componente de texto, por lo que no conserva las capacidades de audio del modelo upstream.

El modelo base cuenta con 32.762.123.264 parametros (aproximadamente 32,8 mil millones) y esta orientado a generacion de texto conversacional en chino e ingles. Xylolabs ha generado siete cuantizaciones (desde Q8_0 hasta Q3_K_M) junto con un fichero imatrix, e incluye una tabla de divergencia KL y acuerdo top-1 frente a BF16 para cada una, lo que permite elegir el compromiso entre tamano y fidelidad de forma informada.

La relevancia de esta publicacion reside en que hace desplegable en hardware de consumo un modelo de 32B que de otro modo requeriria BF16 (unos 65 GB). Con Q4_K_M (19,76 GB) se mantiene un 95,73 % de acuerdo top-1 en WikiText-2, lo que lo situa como una opcion practica para inferencia local con llama.cpp. La licencia Apache 2.0, declarada por el autor original, facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de texto; el modelo upstream es multimodal con encoder de audio y talker, no incluidos en este GGUF) |
| Parametros totales | 32.762.123.264 (aproximadamente 32,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de ejecucion usa `-c 32768` (32K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (con imatrix) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |
| Tamano del repo | 157,1 GB (incluye todas las cuantizaciones) |
| Requiere | llama.cpp `cd959bae` o superior |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La model card de Xylolabs describe el modelo upstream como un sistema multimodal compuesto por un encoder de audio, un "thinker" (el modelo de texto) y un "talker" con voces; esta publicacion GGUF contiene exclusivamente los pesos del thinker convertidos a GGUF y cuantizados. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion con imatrix (importancia matrix), que genera un fichero `.imatrix` de 30,60 MB para guiar la cuantizacion de baja precision. Xylolabs documenta la fidelidad de cada cuantizacion mediante divergencia KL media y acuerdo top-1 frente a BF16 sobre fragmentos de 512 tokens (40 de WikiText-2, 20 de chat y 20 de held-out), lo que constituye una evaluacion de cuantizacion mas rigurosa de lo habitual.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento de un solo turno y multi-turno en formato chat (el ejemplo usa `--jinja` para aplicar la plantilla de chat).
- El modelo upstream es multimodal (audio), pero esta version GGUF no incluye encoder de audio, talker ni voces, por lo que no soporta entrada ni salida de audio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en chino e ingles: con Q4_K_M (19,76 GB) y 32K de contexto, puede gestionar dialogos multi-turno en una estacion de trabajo con una sola GPU de 24 GB, manteniendo un 96,18 % de acuerdo top-1 en datos de chat frente a BF16.
- Despliegue en hardware de consumo: la cuantizacion IQ4_XS (17,69 GB) permite ejecutar el modelo en GPUs de 24 GB o en configuraciones con offload parcial a CPU, conservando un 96,16 % de acuerdo top-1 en chat.
- Prototipado de aplicaciones de chat con llama.cpp: el servidor `llama-server` con `--jinja` expone una API compatible con endpoints, adecuada para integrar el modelo en un backend de pruebas sin depender de servicios en la nube.
- Investigacion sobre cuantizacion: la tabla de divergencia KL y acuerdo top-1 por cuantizacion sirve como referencia para estudiar el impacto de la cuantizacion en modelos de 32B con imatrix.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, es apto para procesar texto sensible sin enviarlo a terceros.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix y las metricas publicadas permiten reproducir y comparar el comportamiento de distintas cuantizaciones sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a BF16), no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 34,82 GB | 0,000685 | 98,81 % | 0,000573 | 99,02 % | 0,000611 | 98,41 % |
| Q6_K | 26,88 GB | 0,002299 | 98,08 % | 0,001711 | 98,31 % | 0,001823 | 97,84 % |
| Q5_K_M | 23,21 GB | 0,004594 | 97,50 % | 0,003465 | 97,96 % | 0,003409 | 97,31 % |
| Q4_K_M | 19,76 GB | 0,013806 | 95,73 % | 0,011394 | 96,18 % | 0,009583 | 95,72 % |
| Q4_K_S | 18,77 GB | 0,016686 | 95,29 % | 0,012971 | 96,10 % | 0,011656 | 95,14 % |
| IQ4_XS | 17,69 GB | 0,020251 | 94,75 % | 0,013146 | 96,16 % | 0,014480 | 95,06 % |
| Q3_K_M | 15,97 GB | 0,050523 | 91,61 % | 0,033689 | 93,35 % | 0,038118 | 91,82 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para los pesos: de 15,97 GB (Q3_K_M) a 34,82 GB (Q8_0).
- Cache KV: 262.144 bytes por token en f16, es decir, 8,59 GB a 32K de contexto (dato de la model card). El total a 32K para Q8_0 ronda los 43,4 GB solo de pesos y cache.
- GPU recomendadas: para Q8_0 y 32K de contexto se necesita una GPU de 48 GB o mas (A6000, A100 40/80 GB, H100). Para Q4_K_M con contexto moderado basta una GPU de 24 GB (RTX 4090, A5000).
- Cabe en GPU de consumo: si. Q4_K_M (19,76 GB) e IQ4_XS (17,69 GB) caben en 24 GB de VRAM con contexto limitado; Q3_K_M (15,97 GB) deja mas margen para cache KV. En GPUs de 16 GB solo cabria Q3_K_M con contexto reducido o con offload parcial.
- Opciones de despliegue: llama.cpp (requiere `cd959bae` o superior). No se mencionan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable. A continuacion se comparan unicamente caracteristicas objetivas documentadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-GGUF | 32,8B | 32K (ejemplo) | Apache 2.0 | GGUF | Solo texto; cuantizaciones con imatrix y metricas KL |
| Modelo base (BF16) | 32,8B | no disponible | Apache 2.0 | BF16 | Multimodal completo (audio + texto) |
| Alternativas de 32B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- Esta version GGUF no incluye el encoder de audio, el talker ni las voces del modelo upstream; no soporta entrada ni salida de audio.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas), por lo que no se puede evaluar su calidad frente a alternativas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La cuantizacion Q3_K_M degrada notablemente la fidelidad (91,61 % de acuerdo top-1 en WikiText-2 frente a 98,81 % de Q8_0); para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 la declara el autor original (adventists-ai); Xylolabs solo realizo la conversion y cuantizacion. Conviene verificar los terminos en el repositorio upstream antes de uso comercial.
- Requiere una version concreta de llama.cpp (`cd959bae` o superior); versiones anteriores pueden no cargar los pesos correctamente.
- El repositorio ocupa 157,1 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Model card del modelo original: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash/blob/c1707df90481566d21bf99afef5fbc2a39da0fc6/README.md
- Benchmarks completos: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
