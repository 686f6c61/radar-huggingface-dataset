# Xylolabs/Sophon-Realtime-32B-Flash-GGUF

## Resumen

Sophon-Realtime-32B-Flash-GGUF es la version cuantizada en formato GGUF del modelo de texto (denominado "thinker") de adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs el 29 de noviembre de 2026 para su uso con llama.cpp. Se trata de un decoder de texto de 32.762.123.264 parametros (unos 32,8 mil millones) orientado a generacion conversacional en chino e ingles, con licencia Apache 2.0 y mas de 15.700 descargas en el Hub.

Su relevancia practica es la reduccion de requisitos de memoria para ejecutar un modelo de 32B en local: el repo ofrece cuantizaciones desde Q3_K_M (15,97 GB) hasta Q8_0 (34,82 GB), con metricas publicadas de divergencia KL y acuerdo top-1 frente al BF16 de referencia. Con la cuantizacion Q4_K_M (19,76 GB) el modelo cabe en una GPU de 32 GB manteniendo 32K de contexto, un umbral al alcance de tarjetas de consumo de gama alta y de estaciones de trabajo modestas.

Esta ficha cubre exclusivamente esta conversion GGUF: la arquitectura detallada, los datos de entrenamiento y las capacidades del modelo original no se detallan en la informacion disponible y remiten a la model card de adventists-ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto tipo decoder; el original combina un componente "thinker" de texto y se etiqueta como realtime) |
| Parametros totales | 32.762.123.264 (32,8B) |
| Parametros activos | no disponible (sin indicios de arquitectura MoE en la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada `-c 32768`; maximo nativo del modelo original no disponible) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, con matriz de importancia imatrix |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 (declarada por adventists-ai para el modelo original; Xylolabs realizo la conversion y cuantizacion) |
| Formato de pesos | GGUF (llama.cpp, compatibles con `llama-server`) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a una conversion de pesos: Xylolabs transformo los pesos BF16 del "thinker" de adventists-ai/Sophon-Realtime-32B-Flash a GGUF y los cuantizo con `imatrix` (fichero `Sophon-Realtime-32B-Flash.imatrix`, 30,60 MB), una tecnica que ajusta los errores de cuantizacion segun la importancia de cada matriz medida sobre datos de calibracion. El repo cubre solo el decoder de texto; el componente de tiempo real del modelo original no se incluye en esta publicacion.

No se dispone en la informacion proporcionada de los detalles de arquitectura (tipo de atencion, normalizacion, configuracion de capas), del numero de tokens de entrenamiento, de la composicion del dataset ni de si se aplicaron fases de RLHF o DPO. El autor original no detalla estos datos en la model card citada en esta publicacion; para el "thinker" y su funcionamiento en tiempo real hay que consultar la documentacion de adventists-ai. La innovacion verificable de esta publicacion es la conversion con calibracion imatrix y la publicacion de metricas de fidelidad por cuantizacion.

## Capacidades

- Generacion de texto conversacional en chino e ingles (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Papel de "thinker" en una pipeline de tiempo real: el modelo original combina un componente de texto con el sistema realtime, y esta publicacion aporta el decoder de texto.
- Integracion con llama.cpp y `llama-server`, incluyendo plantilla de chat via Jinja (`--jinja`) para formatear turnos de conversacion.
- Compatible con endpoints (`endpoints_compatible`), lo que facilita su servicio detras de APIs que siguen la convencion de chat completions.
- Ejecucion local con descarga directa desde el Hub (`llama-server -hf ...:Q4_K_M`).
- No hay evidencia en la informacion disponible de tool calling, function calling, modo vision, audio, modo thinking explicito ni capacidades de agentes; deben verificarse en la model card del modelo original.

## Casos de uso

- Asistente conversacional bilingue chino-ingles: el modelo puede sostener dialogos multi-turno con hasta 32K tokens de contexto, suficiente para hilos largos de soporte o sesiones de consulta sin perder el historial.
- Inferencia local en equipos de trabajo y estaciones con una sola GPU: con Q4_K_M (19,76 GB) cabe en tarjetas de 32 GB y permite atender documentacion interna sin enviar datos a terceros.
- Frontend de chat sobre API: desplegado con `llama-server --jinja` expone una API compatible con chat completions, integrable en aplicaciones web o herramientas de escritorio.
- Resumen y reescritura de documentos extensos: la ventana de 32K permite condensar informes, actas o articulos tecnicos en una sola pasada, aunque con precision reducida en cuantizaciones bajas (ver limitaciones).
- Prototipado de pipeline de tiempo real: al ser el decoder "thinker" del modelo Sophon-Realtime, sirve para experimentar y depurar la parte textual de ese esquema antes de mover el sistema completo al modelo BF16.
- Experimentacion de investigacion en cuantizacion: las metricas publicadas de divergencia KL y top-1 por cuantizacion convierten este repo en un punto de comparacion util para estudios sobre calibracion imatrix en modelos de 32B.
- Evaluacion de habla en chino e ingles en entornos con RAM/VRAM limitada: con Q3_K_M (15,97 GB) puede desplegarse en GPU de 24 GB, aceptando una perdida medible de fidelidad (91,61 % de acuerdo top-1 en WikiText-2).

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor (fragmentos de 512 tokens; 40 de WikiText-2, 20 de chat y 20 held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 34,82 GB | 0,000685 | 98,81 % | 0,000573 | 99,02 % | 0,000611 | 98,41 % |
| Q6_K | 26,88 GB | 0,002299 | 98,08 % | 0,001711 | 98,31 % | 0,001823 | 97,84 % |
| Q5_K_M | 23,21 GB | 0,004594 | 97,50 % | 0,003465 | 97,96 % | 0,003409 | 97,31 % |
| Q4_K_M | 19,76 GB | 0,013806 | 95,73 % | 0,011394 | 96,18 % | 0,009583 | 95,72 % |
| Q4_K_S | 18,77 GB | 0,016686 | 95,29 % | 0,012971 | 96,10 % | 0,011656 | 95,14 % |
| IQ4_XS | 17,69 GB | 0,020251 | 94,75 % | 0,013146 | 96,16 % | 0,014480 | 95,06 % |
| Q3_K_M | 15,97 GB | 0,050523 | 91,61 % | 0,033689 | 93,35 % | 0,038118 | 91,82 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (incluyendo KV cache y 1 GB de buffers, segun el propio autor): 32 GB con Q4_K_M (19,8 GB de archivo) y contexto de 32K; 48 GB o mas con Q8_0 (34,8 GB) y contexto de 32K.
- Perfiles de tarjeta recomendados: A100/H100 (40-80 GB) o RTX A6000 48 GB para Q8_0; RTX 5090 (32 GB) o similares de 32 GB para Q4_K_M.
- En GPU de consumo de 24 GB (RTX 4090, 3090) solo entran las cuantizaciones de menor tamano (Q3_K_M, IQ4_XS) o Q4_K_M con contexto reducido o descarga parcial de capas a CPU; no hay datos del autor para ese escenario.
- Opciones de despliegue: llama.cpp con `llama-server` (probado por el autor, version `cd959bae` o posterior), compatible con `--jinja` y `-ngl 99`; servidores compatibles con GGUF y flujos basados en llama.cpp.
- Velocidad y latencia estimadas: no disponibles (no se publican cifras de tokens por segundo ni latencia).
- Fichero sidecar de calibracion: `Sophon-Realtime-32B-Flash.imatrix` (30,60 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente a BF16 | Licencia | Distribucion |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-GGUF (esta publicacion) | 32,8B | 32K en la configuracion recomendada | KL 0,0138 y top-1 95,73 % en Q4_K_M (WikiText-2) | Apache 2.0 | Repo GGUF en el Hub; solo decoder de texto |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 (modelo base) | 32,8B | no disponible | Referencia sin cuantizar | Apache 2.0 | Repo BF16; incluye el sistema completo |
| Otras conversiones de 32B para llama.cpp | no disponible | no disponible | no disponible | no disponible | no disponibles en la informacion proporcionada |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada; la unica comparacion verificable es con el BF16 original, que actua como referencia de fidelidad. La comparativa deberia ampliarse con modelos de texto de ~32B de la misma familia de cuantizacion antes de tomar una decision de despliegue.

## Limitaciones y advertencias

- El repo contiene unicamente el decoder de texto ("thinker"); el componente de tiempo real del sistema Sophon no se incluye, por lo que no se puede reproducir el comportamiento realtime completo con estos ficheros.
- No hay datos publicados de rendimiento en las tareas de la model card (MMLU, codigo, matematicas) para esta cuantizacion; las metricas de KL miden fidelidad respecto al BF16, no calidad absoluta.
- Riesgo de alucinacion: inherente a los modelos generativos; el autor no publica evaluaciones de factualidad en esta publicacion.
- Idiomas: solo chino e ingles; el rendimiento en castellano u otros idiomas no esta soportado oficialmente, aunque la arquitectura pueda producir texto.
- Cuantizaciones bajas: Q3_K_M cae a un 91,61 % de acuerdo top-1 en WikiText-2 y a un 93,35 % en chat; inadmisible para tareas que dependan de precision (codigo, matematicas).
- Licencia Apache 2.0 declarada por adventists-ai para el modelo original; el uso comercial queda sujeto a los terminos de esa licencia y a la verificacion de que la declaracion se mantiene en el repo base.
- Requisitos de software: la descarga directa con `-hf` necesita llama.cpp `cd959bae` o posterior; versiones anteriores pueden fallar con la plantilla Jinja.
- El repo ocupa 157,1 GB al alojar todas las cuantizaciones; conviene descargar solo el fichero que se vaya a usar.
- No hay informacion sobre sesgos de genero, etnicos o sociopoliticos, ni sobre filtros de seguridad aplicados al modelo base.

## Enlaces

- Repo GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Repo BF16 (version citada): https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash/blob/c1707df90481566d21bf99afef5fbc2a39da0fc6/README.md
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF/blob/main/BENCHMARKS.md
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del toolkit de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
