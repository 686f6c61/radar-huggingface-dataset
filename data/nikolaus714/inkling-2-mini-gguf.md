# nikolaus714/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Inkling 2 Mini, desarrollado por Thinking Machines. Se trata de un modelo de mezcla de expertos (MoE) con 26.070.385.152 parametros totales y una arquitectura poco habitual denominada "looped mixture of experts": las capas intermedias se ejecutan tres veces por cada token procesado, lo que incrementa la profundidad efectiva del calculo sin aumentar el numero de parametros. El modelo acepta entrada de texto e imagen (pipeline image-text-to-text) y esta pensado para conversacion y uso general.

Esta distribucion concreta, publicada por el usuario nikolaus714, ofrece dos cuantizaciones del modelo de lenguaje (Q2_K y Q4_K_M) mas un proyector de vision independiente en F16, lo que permite ejecutar el modelo con llama.cpp y Ollama en hardware de consumo. Es relevante porque pone al alcance de equipos con GPU de gama alta consumer un modelo MoE multimodal de 26.000 millones de parametros que, en su version original, requiere formatos de pesos NVFP4/MXFP8.

La licencia Apache 2.0 del modelo base y de esta distribucion facilita el uso comercial, y la disponibilidad de tags listos para Ollama reduce la friccion de despliegue. El autor verifico ambas cuantizaciones con una prueba sintetica de 24 comprobaciones sobre una NVIDIA L4, cubriendo generacion de codigo, llamadas a herramientas, preguntas cortas y lectura de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas intermedias en bucle ("looped MoE"), transformer multimodal con proyector de vision |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (la prueba de referencia uso 4.096 tokens) |
| Tipos de cuantizacion | Q2_K (10,86 GB) y Q4_K_M (17,48 GB); proyector de vision en F16 (639 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en NVFP4/MXFP8 mixto |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 26,07 mil millones de parametros en el que las capas intermedias se ejecutan tres veces por token, un esquema de "looping" que repite bloques del transformer para aumentar la capacidad de razonamiento sin escalar el numero de parametros. La parte de vision se implementa mediante un proyector independiente que se distribuye como archivo F16 separado (mmproj) y que debe cargarse junto al modelo de lenguaje para procesar imagenes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cadena de cuantizacion es relevante para interpretar la calidad: los GGUF de este repositorio se generaron con `llama-quantize` a partir del GGUF BF16 publicado por ggml-org, que a su vez es una conversion ascendente del checkpoint original mixto NVFP4/MXFP8, no de un original en precision completa. Se usaron presets estandar Q2_K y Q4_K_M sin matriz de importancia; en Q2_K, 24 tensores requirieron cuantizacion de respaldo a mayor precision. El proyector F16 proviene de otra distribucion (InterpreticAI) y no del proceso de cuantizacion del modelo de lenguaje. Los metadatos y el listado de tensores se verificaron con llama.cpp b12612.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada de imagen (image-text-to-text) mediante el proyector F16: descripcion de imagenes y lectura de contenido visual, incluida la lectura de digitos en capturas de pantalla segun la prueba del autor.
- Llamada a herramientas / function calling: la prueba de referencia evaluo nombre de funcion y argumentos parseados en tareas de consulta de facturas.
- Razonamiento de varios pasos y uso como agente conversacional, aunque sin datos publicados de rendimiento en tareas agenticas complejas.
- Generacion de codigo: la prueba sintetica incluyo prediccion de salida de Python con 6/6 aciertos en ambas cuantizaciones.
- Capacidades multilingues: no disponible.
- No se documentan modos especiales como thinking mode, audio u otras modalidades mas alla de texto e imagen.

## Casos de uso

- Asistente conversacional local con soporte de imagenes: desplegado con llama.cpp u Ollama, el modelo puede mantener conversaciones multi-turno y responder sobre capturas o fotografias adjuntas gracias al proyector F16, sin enviar datos a la nube.
- Automatizacion de consultas con function calling: la prueba del autor valida la generacion de nombre de funcion y argumentos para busquedas de facturas, lo que permite integrarlo en flujos de back-office que resuelven consultas estructuradas contra APIs internas.
- Extraccion de datos de documentos visuales: lectura de digitos y contenido en capturas de pantalla, util para digitalizar comprobantes, tickets o paneles de monitorizacion en entornos con requisitos de privacidad.
- Generacion y asistencia de codigo en estaciones de trabajo: con Q4_K_M y offload parcial en una GPU de 12 GB, sirve como copiloto local para prediccion de salidas y fragmentos de Python, integrable en editores mediante un servidor compatible con la API de llama.cpp.
- Prototipado rapido de aplicaciones multimodales: los tags de Ollama permiten levantar un endpoint de texto e imagen en minutos, adecuado para validar ideas antes de invertir en infraestructura mayor.
- Procesamiento por lotes en GPU de gama media: con Q2_K (10,86 GB) y offload completo en una GPU de 16 GB, se pueden ejecutar tareas de clasificacion o resumen de texto e imagen en pipelines internos, aceptando el coste de calidad de la cuantizacion agresiva.
- Despliegue en entornos Windows con CUDA: el autor documenta el procedimiento con binarios CUDA 12 de llama.cpp b12612, lo que facilita su uso en equipos de desarrollo Windows con NVIDIA.

## Benchmarks y rendimiento

Los unicos datos publicados son la prueba sintetica de 24 comprobaciones ejecutada por el autor en una NVIDIA L4 con llama.cpp b12612, contexto de 4.096 tokens, una peticion a la vez, temperatura 0 y el mismo proyector F16. No son benchmarks estandar y no permiten comparacion directa con otros modelos.

| Comprobacion | Q2_K | Q4_K_M |
|---|---:|---:|
| Prediccion de salida Python | 6/6 | 6/6 |
| Nombre y argumentos de herramienta (facturas) | 6/6 | 6/6 |
| Preguntas cortas de libro mayor | 6/6 | 6/6 |
| Lectura de captura de cuatro digitos | 6/6 | 6/6 |
| Tasa de generacion mediana | 48,0 tokens/s | 39,7 tokens/s |
| Tiempo mediano por peticion | 2,75 s | 2,41 s |
| Memoria GPU tras inicializacion | 12.104 MiB | 18.308 MiB |

El empate en aciertos no demuestra calidad equivalente en tareas mas dificiles, y los tiempos corresponden exclusivamente al entorno L4 descrito. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q2_K ocupa 10,86 GB de pesos y, con proyector, contexto y runtime, supera los 12.104 MiB medidos en L4; Q4_K_M ocupa 17,48 GB y midio 18.308 MiB tras inicializacion.
- Una RTX 4070 de 12 GB no puede alojar Q4_K_M completo en VRAM; requiere offload parcial a RAM del sistema.
- Q2_K tampoco garantiza offload completo en 12 GB, ya que el proyector F16, el contexto y el runtime consumen memoria adicional; conviene reducir `-ngl` si es necesario.
- GPU recomendadas: NVIDIA L4 (validada por el autor), RTX 4090 (24 GB) para Q4_K_M completo, A100 o H100 para despliegues de mayor concurrencia; en gama consumer, RTX 4080/4090 o GPUs de 16 GB o mas para Q2_K.
- Opciones de despliegue: llama.cpp (build con soporte `inkling2_loop`, verificado con b12612), llama-server con `--jinja` y `--mmproj`, y Ollama mediante los tags `nikspence/inkling-2-mini:q2_k` y `:q4_k_m`.
- Throughput medido en L4: 48,0 tokens/s con Q2_K y 39,7 tokens/s con Q4_K_M, con tiempos medianos de peticion de 2,75 s y 2,41 s respectivamente. No hay datos de latencia en otras GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar del modelo base ni de sus alternativas en la informacion proporcionada, por lo que una comparacion de rendimiento seria especulativa. A continuacion se comparan solo caracteristicas verificables.

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini (este GGUF) | 26,07 mil millones (MoE) | no disponible | Texto e imagen | Apache 2.0 | GGUF Q2_K / Q4_K_M |
| Modelo base Inkling 2 Mini | 26,07 mil millones (MoE) | no disponible | Texto e imagen | Apache 2.0 | NVFP4/MXFP8 |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion parte de un BF16 derivado de un checkpoint NVFP4/MXFP8, no de pesos en precision completa; la calidad puede diferir del modelo original.
- Q2_K usa cuantizacion agresiva y 24 tensores con cuantizacion de respaldo; es esperable una perdida de calidad frente a Q4_K_M en tareas dificiles, aunque la prueba sintetica no la detecte.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento multilingue; se desconoce la cobertura de idiomas distinta del ingles.
- La prueba de referencia es sintetica, con 24 comprobaciones cortas y plantillas; no valida el rendimiento en razonamiento complejo, agentes de varios pasos ni contextos largos.
- El contexto maximo no esta documentado en la model card; la prueba uso 4.096 tokens y contextos mayores incrementan el consumo de memoria.
- El rendimiento medido corresponde a una unica NVIDIA L4 con una peticion concurrente; no predice velocidad ni memoria en portatiles u otros aceleradores.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para usos previstos y limitaciones adicionales.
- El soporte depende de builds recientes de llama.cpp con la arquitectura `inkling2_loop`; versiones antiguas no cargaran el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nikolaus714/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF BF16 de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Proyector de vision de InterpreticAI: https://huggingface.co/InterpreticAI/Inkling-2-Mini-GGUF
- Job de benchmark en Hugging Face: https://huggingface.co/jobs/nikolaus714/6b160a4b5f905d9800639f36
- Release de llama.cpp b12612: https://github.com/ggml-org/llama.cpp/releases/tag/b12612
- Tags de Ollama: https://ollama.com/nikspence/inkling-2-mini/tags
- Descarga de Ollama: https://ollama.com/download
