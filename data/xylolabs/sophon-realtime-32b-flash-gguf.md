# Xylolabs/Sophon-Realtime-32B-Flash-GGUF

## Resumen

Sophon-Realtime-32B-Flash-GGUF es la distribucion en formato GGUF del modelo de texto (denominado "thinker" en la model card) de adventists-ai/Sophon-Realtime-32B-Flash, un modelo de 32.762 millones de parametros orientado a generacion de texto conversacional. La conversion y cuantizacion la realiza Xylolabs mediante llama.cpp, con el objetivo de permitir la inferencia local en hardware de consumo y en servidores sin GPU de gran capacidad. Es relevante porque pone a disposicion de la comunidad un modelo de ~32B en cuantizaciones que van desde Q8_0 (34,82 GB) hasta Q3_K_M (15,97 GB), con metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 publicadas por el autor de la conversion.

El paquete GGUF incluye exclusivamente los pesos del modelo de texto: el encoder de audio, el "talker" y las voces del modelo original no estan incluidos. Por tanto, esta distribucion no reproduce las capacidades multimodales o de voz del modelo base, sino unicamente la generacion de texto. Los idiomas declarados son chino (zh) e ingles (en), y la licencia es Apache 2.0, heredada del modelo original.

La ficha se centra en la version cuantizada, ya que es el artefacto publicado en este repositorio. La informacion sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de texto; detalles no publicados en la informacion disponible) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 32768` (32K tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); referencia BF16 en el modelo base |
| Tamano del repo | 157,1 GB (incluye todas las cuantizaciones e imatrix) |
| Modelo base | adventists-ai/Sophon-Realtime-32B-Flash-BF16 |
| Libreria | gguf / llama-cpp |
| Requisito de runtime | llama.cpp `cd959bae` o superior |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, uso de MoE, etc.). Se sabe que el modelo original Sophon-Realtime-32B-Flash incluye componentes adicionales (encoder de audio, talker y voces) que no forman parte de esta distribucion GGUF, y que el artefacto aqui publicado corresponde unicamente al submodelo de texto. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

La innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: Xylolabs convierte los pesos BF16 a GGUF y aplica cuantizacion con una matriz de importancia (imatrix) de 30,60 MB, generando siete variantes. El autor publica metricas de fidelidad frente a BF16 (divergencia KL media y acuerdo top-1) sobre 512 fragmentos de 512 tokens (40 de WikiText-2, 20 de chat y 20 de held-out), lo que permite evaluar la perdida de calidad por cuantizacion. El ejemplo de ejecucion emplea `--jinja`, lo que sugiere soporte de plantillas de chat Jinja en llama.cpp.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Conversacion multi-turno (etiqueta `conversational` en los tags del repositorio).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que facilita su integracion en servicios de inferencia.
- No incluye capacidades de audio, voz ni vision: el encoder de audio, el talker y las voces del modelo base no estan presentes en este GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp en una maquina con suficiente VRAM o RAM para mantener conversaciones multi-turno en chino e ingles, sin depender de APIs externas.
- Prototipado de chatbots bilingues: gracias a su soporte declarado de zh y en, sirve para construir asistentes que atiendan a usuarios en ambos idiomas con una sola instancia.
- Inferencia en servidores sin GPU de datacenter: las cuantizaciones Q4_K_M (19,76 GB) e IQ4_XS (17,69 GB) permiten ejecutar un modelo de ~32B en GPUs de consumo con 24 GB de VRAM o en configuraciones CPU+GPU con offload parcial.
- Evaluacion de calidad de cuantizacion: los datos de KL y top-1 publicados permiten a un equipo elegir el compromiso tamano/calidad adecuado (por ejemplo, Q5_K_M con 97,5 % de acuerdo top-1 en WikiText-2 frente a Q3_K_M con 91,61 %).
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial y su modificacion sin obligaciones de copyleft.
- Backend de texto para pipelines propios: al ser compatible con endpoints y con llama-server, puede integrarse como servicio de generacion de texto en aplicaciones internas (resumen, redaccion asistida, clasificacion conversacional) en los idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 34,82 GB | 0,000685 | 98,81 % | 0,000573 | 99,02 % | 0,000611 | 98,41 % |
| Q6_K | 26,88 GB | 0,002299 | 98,08 % | 0,001711 | 98,31 % | 0,001823 | 97,84 % |
| Q5_K_M | 23,21 GB | 0,004594 | 97,50 % | 0,003465 | 97,96 % | 0,003409 | 97,31 % |
| Q4_K_M | 19,76 GB | 0,013806 | 95,73 % | 0,011394 | 96,18 % | 0,009583 | 95,72 % |
| Q4_K_S | 18,77 GB | 0,016686 | 95,29 % | 0,012971 | 96,10 % | 0,011656 | 95,14 % |
| IQ4_XS | 17,69 GB | 0,020251 | 94,75 % | 0,013146 | 96,16 % | 0,014480 | 95,06 % |
| Q3_K_M | 15,97 GB | 0,050523 | 91,61 % | 0,033689 | 93,35 % | 0,038118 | 91,82 % |

## Requisitos de hardware

- VRAM para pesos: Q8_0 requiere 34,82 GB solo para pesos; Q6_K 26,88 GB; Q5_K_M 23,21 GB; Q4_K_M 19,76 GB; Q4_K_S 18,77 GB; IQ4_XS 17,69 GB; Q3_K_M 15,97 GB.
- Cache KV: en f16 consume 262.144 bytes por token, es decir, 8,59 GB a 32K de contexto (dato del autor).
- GPU recomendadas: no se especifican modelos concretos. Por capacidad de VRAM, Q8_0 encaja en A100 80 GB o H100; Q4_K_M e IQ4_XS encajan en GPUs de 24 GB (por ejemplo, RTX 4090) con contexto moderado; Q3_K_M puede caber en GPUs de 16-24 GB segun contexto y cache KV.
- GPU de consumo: si, las cuantizaciones Q4_K_M, Q4_K_S, IQ4_XS y Q3_K_M son aptas para GPUs de consumo de 24 GB, con margen limitado para el cache KV a contextos largos.
- Opciones de despliegue: llama.cpp (requiere build `cd959bae` o superior), con `llama-server` como servidor; el ejemplo del autor es `./build/bin/llama-server -m Sophon-Realtime-32B-Flash-Q4_K_M.gguf --jinja -ngl 99 -c 32768`. Otras herramientas compatibles con GGUF (Ollama, etc.) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo de referencia estructural, se puede comparar con otras distribuciones GGUF de modelos de ~32B, pero sin cifras de benchmarks no se ofrece tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de benchmarks |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-GGUF | 32,76 B | no disponible (ejemplo a 32K) | Apache 2.0 | GGUF | no disponible |
| Alternativas de ~32B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

## Limitaciones y advertencias

- Solo texto: no incluye encoder de audio, talker ni voces del modelo base, por lo que no reproduce sus capacidades multimodales o de voz.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- Perdida de calidad por cuantizacion: Q3_K_M baja al 91,61 % de acuerdo top-1 en WikiText-2 y presenta KL de 0,050523, notablemente peor que Q5_K_M o superiores; para produccion se recomienda Q5_K_M o Q6_K si el hardware lo permite.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de robustez en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor de la conversion remite a la licencia declarada por adventists-ai para el modelo original; conviene verificar la model card upstream antes de un despliegue comercial.
- Requiere una version concreta de llama.cpp (`cd959bae` o superior); versiones anteriores pueden no cargar correctamente el modelo o la plantilla Jinja.
- El contexto maximo real del modelo base no esta documentado; el valor de 32K del ejemplo es una configuracion de ejecucion, no una especificacion confirmada.
- El repositorio ocupa 157,1 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo archivo es recomendable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF
- Modelo base (BF16): https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Model card del modelo original: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash/blob/c1707df90481566d21bf99afef5fbc2a39da0fc6/README.md
- Repositorio de llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
