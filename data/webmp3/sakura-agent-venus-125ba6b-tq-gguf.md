# webmp3/Sakura-Agent-Venus-125BA6B-TQ-GGUF

## Resumen

Sakura-Agent-Venus-125BA6B-TQ-GGUF es una cuantizacion experimental, publicada por el usuario webmp3, del modelo inclusionAI/Agent-Venus-125BA6B, un modelo de agente multimodal de aproximadamente 125.700 millones de parametros de arquitectura MoE orientado a computer use, navegacion web y uso de herramientas. El autor del repo no es el autor original del modelo: se trata de una release comunitaria independiente que empaqueta todos los pesos en un unico archivo GGUF de 34,0 GB mediante cuantizacion trellis (tipos TQ2_T y TQK7) a unos 2 bits por peso para los expertos.

El objetivo es ejecutar un modelo de 125B en equipos con unos 38 GB de memoria de GPU, en particular AMD Strix Halo con 64 GB de memoria unificada, un escenario que queda fuera del alcance de las cuantizaciones GGUF convencionales. Requiere un runtime propio (solo Windows x64 con Vulkan, incluido en el repo) y una tabla n-gram compartida de 28,8 GB almacenada en SSD, por lo que no funciona en llama.cpp upstream ni con un unico archivo.

Su relevancia radica en que demuestra una via de cuantizacion muy agresiva para modelos MoE de gran tamano y en que hereda el rendimiento del modelo base en tareas de agentes (OSWorld-Verified 85,9 %; MCP-Atlas 89,8 %), aunque esos resultados corresponden al modelo sin cuantizar y la perdida por cuantizacion no ha sido medida por el autor del repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 125.743.653.760 (125,7 B) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de ejemplo del runtime; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Trellis quantization: TQ2_T y TQK7 (unos 2 bits por peso en expertos); tabla n-gram en IQ4_NL; proyector de vision en F16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other / qwen-community-1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | GGUF (archivo unico de 34,0 GB), mas tabla n-gram GGUF separada y mmproj GGUF opcional |

## Arquitectura y entrenamiento

El modelo base es Agent-Venus-125BA6B, de inclusionAI, con arquitectura de mezcla de expertos (MoE) y capacidad image-text-to-text, disenado especificamente para agentes que interactuan con entornos: computer use, navegacion web, busqueda y uso de herramientas via MCP. Los metadatos del Hub indican 125.743.653.760 parametros totales; el numero de parametros activos, la composicion del dataset y el proceso de entrenamiento (numero de tokens, RLHF/DPO, datos de computer use) no se detallan en la informacion proporcionada.

La aportacion de este repo concreto no es arquitectonica sino de cuantizacion: los expertos se almacenan en codigos trellis a unos 2 bits por peso, con dos tipos de tensor propios (TQ2_T y TQK7) que solo entiende el runtime incluido. La inferencia se apoya en tres piezas adicionales: una tabla de prediccion n-gram (PLE, prompT lookup) de 28,8 GB almacenada en SSD y compartida entre tamanos, un proyector multimodal F16 de 0,9 GB para imagenes y, opcionalmente, un modelo draft MTP (multi-token prediction) de 2,7 GB para decodificacion especulativa con hasta 3 tokens de borrador. La configuracion recomendada usa cache KV cuantizada a q8_0, attention flash activada y temperatura 1.0, top-p 0.95, top-k 20 y min-p 0.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino, orientado a tareas de agente.
- Computer use: control de interfaz grafica de escritorio (evaluado en OSWorld-Verified y OSWorld 2.1).
- Navegacion web y busqueda: interaccion con sitios web, incluidos entornos SaaS y tareas de busqueda profunda.
- Uso de herramientas y habilidades via MCP (evaluado en MCP-Atlas y Toolathlon-Verified).
- Razonamiento multi-paso y ejecucion de tareas de agente de largo horizonte.
- Capacidad multimodal image-text-to-text: acepta imagenes mediante el proyector mmproj (el autor del repo no ha probado imagenes con este archivo cuantizado).
- Decodificacion especulativa opcional con modelo draft MTP (3 tokens de borrador).
- API compatible con OpenAI expuesta en local por el runtime (`http://127.0.0.1:8080/v1`), sin interfaz web propia.

## Casos de uso

- Automatizacion de escritorio en Windows: el modelo puede ejecutar tareas guiadas por captura de pantalla y acciones de raton/teclado (computer use) gracias a su entrenamiento en OSWorld; encaja en estaciones de trabajo con Strix Halo o GPU de 48 GB.
- Agentes de navegacion web: automatizacion de flujos en aplicaciones SaaS y portales web mediante el perfil de agente entrenado para WebArena y SaaS-Bench.
- Asistente de busqueda profunda: pipelines de investigacion que consultan varias fuentes y sintetizan resultados, apoyandose en sus resultados en BrowseComp-V³ y MMSearch-Plus.
- Orquestacion de herramientas via MCP: integracion en sistemas de agentes que llaman a servidores MCP para manipular archivos, APIs y servicios, con resultados de referencia de 89,8 % en MCP-Atlas (modelo base sin cuantizar).
- Ejecucion local con privacidad en hardware de consumo alto: el archivo unico de 34 GB permite correr un agente de 125B en una maquina Strix Halo de 64 GB sin depender de la nube, con la API local compatible con OpenAI para conectar clientes propios.
- Prototipado de agentes en entornos de investigacion: util para experimentar con politicas de agente de gran escala en una sola GPU de 48 GB (o 2x24 GB) usando el runtime incluido.
- Evaluacion de cuantizacion trellis: el repo sirve como banco de pruebas para medir la degradacion de un MoE de 125B a ~2 bits por peso frente a las versiones estandar (el autor no ha publicado esas mediciones).

## Benchmarks y rendimiento

Los siguientes resultados son del modelo original sin cuantizar, publicados por Venus Team en la model card del modelo base. Porcentajes, mayor es mejor; en negrita el mejor resultado de cada fila. No miden estos archivos cuantizados: la degradacion por cuantizacion no ha sido cuantificada por el autor del repo.

| Benchmark | Agent-Venus 125B | Qwen3.8-Flash-Next (base) | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| **Computer use** | | | | | | |
| OSWorld-Verified | **85.9** | 74.2 | 75.2 | 78.6 | 72.2 | 61.2 |
| OSWorld 2.1 | **70.4** | 58.8 | 69.6 | 64.0 | 68.1 | 60.1 |
| WeaveBench | **83.6** | 68.4 | 80.4 | 77.9 | 57.4 | 55.7 |
| **Navegacion web y busqueda** | | | | | | |
| SaaS-Bench | **81.5** | 75.8 | 78.3 | 71.6 | 62.3 | 61.6 |
| WebArena-Verified | **67.2** | 64.9 | 67.1 | 62.1 | 66.1 | 65.5 |
| VisBrowse | **74.6** | 69.2 | 70.4 | 68.1 | 71.0 | 64.5 |
| BrowseComp-V³ | **60.0** | 58.3 | 56.0 | 55.7 | 58.7 | 52.3 |
| MMSearch-Plus | **65.2** | 63.9 | 61.9 | 59.0 | 62.9 | 55.8 |
| **Herramientas y habilidades** | | | | | | |
| MCP-Atlas | **89.8** | 78.5 | 83.9 | 81.0 | 78.0 | 83.0 |
| Toolathlon-Verified | **77.5** | 73.5 | 75.3 | ... | ... | ... |

La fila de Toolathlon-Verified queda truncada en la informacion proporcionada: solo se disponen los valores de Agent-Venus 125B (77,5), Qwen3.8-Flash-Next (73,5) y DeepSeek-V4.1-Flash-1017 (75,3); los valores de los demas modelos no estan disponibles. No se han publicado resultados de throughput ni latencia en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo: unos 35 GB con contexto de 64k segun el autor; el archivo de pesos ocupa 34,0 GB. Con 32 GB de memoria de GPU no arranca.
- Tabla n-gram: 28,8 GB que permanecen en SSD (no en GPU).
- Proyector de vision (opcional, solo imagenes): 0,9 GB en GPU.
- Draft MTP (opcional, para acelerar): 2,7 GB.
- GPU: Strix Halo de AMD con 64 GB de memoria unificada es el objetivo de diseno y el unico hardware en el que el autor lo ha probado. El calculo indica que tambien cabe en 38-40 GB, y con holgura en 48 GB (una tarjeta o 2x 24 GB). Con mas de 64 GB de memoria de GPU, los archivos estandar del repo Sakura-Agent-Venus-125BA6B-GGUF son la opcion preferible.
- Sistema operativo y software: Windows x64, CPU con AVX2, driver grafico con Vulkan y Microsoft Visual C++ Redistributable.
- Runtime: obligatorio el runtime propio incluido en el repo (`venus-tq-runtime-win-x64-vulkan.zip`); llama.cpp upstream no carga los tipos TQ2_T y TQK7. La opcion de tabla en ese runtime se llama `--model-ple`.
- Opciones de despliegue: solo el runtime Vulkan proporcionado, con API compatible con OpenAI en `http://127.0.0.1:8080/v1`. No hay soporte documentado para vLLM, Ollama, TGI ni llama-server estandar.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones, aunque senala que el MTP con 3 tokens de borrador acelera la generacion.

## Comparativa con modelos similares

Comparativa con los modelos de referencia que aparecen en la model card del modelo base (cifras del modelo sin cuantizar; parametros y contexto de los competidores no disponibles):

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125B (base de esta ficha) | 125,7 B (MoE) | No disponible; 64k usado en runtime | OSWorld-Verified 85,9; MCP-Atlas 89,8 | qwen-community-1.0 | Hugging Face (inclusionAI y cuantizaciones de webmp3) |
| Qwen3.8-Flash-Next (base declarado) | No disponible | No disponible | OSWorld-Verified 74,2; MCP-Atlas 78,5 | No disponible | No disponible |
| DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | OSWorld-Verified 75,2; OSWorld 2.1 69,6 | No disponible | No disponible |
| GLM-5.3-Flash | No disponible | No disponible | OSWorld-Verified 78,6 | No disponible | No disponible |
| Qwen4-35B-A3B | No disponible (MoE con 3B activos segun nombre) | No disponible | MCP-Atlas 83,0; OSWorld-Verified 61,2 | No disponible | No disponible |

Dentro de la categoria concreta de este repositorio (cuantizaciones de un mismo modelo para memoria limitada), la alternativa directa son los archivos estandar de webmp3/Sakura-Agent-Venus-125BA6B-GGUF, indicados por el autor para equipos con mas de 64 GB de memoria de GPU.

## Limitaciones y advertencias

- Este archivo no carga en llama.cpp upstream: requiere el runtime Vulkan propio solo para Windows x64; no hay runtime Linux o macOS documentado.
- El archivo del modelo no arranca solo: exige la tabla n-gram de 28,8 GB del repo principal y el runtime incluido.
- Los benchmarks publicados describen el modelo sin cuantizar; a ~2 bits por peso la degradacion real puede ser significativa y no ha sido medida.
- El soporte de imagenes con este archivo no ha sido probado por el autor (el proyector existe, pero sin validacion).
- Licencia qwen-community-1.0: es necesario revisar el enlace LICENSE antes de cualquier uso comercial; la model card no detalla las condiciones.
- Idiomas limitados a ingles y chino; rendimiento en castellano no documentado.
- Riesgo de alucinacion y decisiones erroneas propias de un agente que controla el ordenador: el autor advierte de iniciarlo con permisos limitados y revisar que acciones puede ejecutar.
- Es una release comunitaria experimental, no oficial de inclusionAI; sin soporte del autor original y con 0 likes y 4.648 descargas en el momento de la consulta.
- No hay mediciones de latencia, throughput ni estabilidad publicadas para este archivo.
- El contexto maximo del modelo base no esta disponible; la configuracion probada usa 64k con cache KV q8_0, lo que consume memoria adicional.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-TQ-GGUF
- Repo principal con tabla n-gram, proyector y archivos estandar: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Archivo de pesos: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-TQ-GGUF/resolve/main/Sakura-Agent-Venus-125BA6B-TQ-38GB.gguf
- Runtime Windows Vulkan: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-TQ-GGUF/blob/main/runtime/venus-tq-runtime-win-x64-vulkan.zip
- Tabla n-gram: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-GGUF/resolve/main/Sakura-Agent-Venus-125BA6B-NGRAM-IQ4_NL.gguf
- Proyector de vision: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-GGUF/resolve/main/mmproj-Sakura-Agent-Venus-125BA6B-F16.gguf
- Modelo draft MTP: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Microsoft Visual C++ Redistributable: https://aka.ms/vs/17/release/vc_redist.x64.exe
