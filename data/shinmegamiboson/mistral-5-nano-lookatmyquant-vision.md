# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision

## Resumen

Mistral-5-Nano-LookAtMyQuant-vision es un repositorio de cuantizacion del modelo multimodal Mistral 5 Nano, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El autor, shinmegamiboson, empaqueta el codificador de imagen Pixtral de Mistral 5 Nano en cuatro precisiones distintas (16 bits de referencia, 5,5, 4,0 y 2,5 bits por peso) que pueden combinarse con cualquiera de los tres modelos de texto cuantizados de la misma coleccion (24 GB, 32 GB y 38 GB).

El objetivo es reducir el coste en disco y VRAM de la torre de vision sin degradar la calidad: el codificador de 1,15 GB a 5,5 bits por peso obtiene 32 de 50 respuestas correctas en preguntas reales de graficos y documentos, igual que el modelo original con encoder BF16, mientras que la referencia ocupa 2,9 veces mas espacio. Ademas, la arquitectura subyacente es del tipo mezcla de expertos (MoE) con 95.000 millones de parametros totales y 7.000 millones activos, lo que explica que el repo completo ocupe 5,8 GB y pueda ejecutarse en equipos de consumo mediante el runtime `lamq` (LookAtMyQuant) que va cargando expertos desde disco o memoria del host.

Es relevante ahora porque demuestra una via practica de llevar un modelo multimodal MoE de gran escala a GPU de 12-24 GB y a Apple Silicon, con presets que ajustan la cache de expertos y la precision del encoder de vision. El proyecto se publico el 18 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); torre de vision Pixtral + modelo de texto |
| Parametros totales | 95B (segun el modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 7B (segun el modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16 bits (BF16 de referencia), 5,5 bits por peso (1,15 GB), 4,0 bits por peso (0,83 GB), 2,5 bits por peso (0,52 GB) para el encoder de vision; presets de texto de 38 GB, 32 GB y 24 GB |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (propietaria, open weight) |
| Formato de pesos | Pesos cuantizados para el runtime lamq (LookAtMyQuant); no se indica formato safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente combina un encoder de vision Pixtral con un modelo de lenguaje de tipo MoE de 95B parametros totales y 7B activos. La cuantizacion de este repositorio se centra en la torre de vision: el encoder original en BF16 ocupa 3,34 GB y se ofrecen versiones comprimidas de 1,15 GB (5,5 bits por peso), 0,83 GB (4,0 bits por peso) y 0,52 GB (2,5 bits por peso). Las cuatro precisiones son intercambiables con los tres modelos de texto de la coleccion (24 GB, 32 GB y 38 GB).

No se proporcionan detalles sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el metodo especifico de cuantizacion mas alla de los bits por peso declarados. La evaluacion de fidelidad del encoder se hace con similitud coseno frente a la referencia de 16 bits sobre una imagen sintetica: 0,960337 para 5,5 bpw, 0,957632 para 4,0 bpw y 0,918480 para 2,5 bpw. Existe tambien un repositorio de modelos draft (`Mistral-5-Nano-LookAtMyQuant-mtp`) para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen y pregunta en lenguaje natural.
- Comprension de graficos (ChartQA) y documentos escaneados (DocVQA), con extraccion de valores numericos y texto.
- Aritmetica basica y razonamiento textual, verificado en el ejemplo `What is 17 times 23?`.
- Ejecucion local en Apple Silicon y NVIDIA CUDA mediante `lamq generate` y `lamq serve` (API HTTP en el puerto configurado).
- Servido como endpoint persistente con cache configurable de expertos (`--cache-gb`).
- Seleccion automatica de encoder de vision (`--vision auto`) o precision explicita (`--vision 5.5bpw`).
- No se documentan tool calling, function calling, modo de razonamiento explicito ni soporte multilingue en la informacion disponible.

## Casos de uso

- Analisis local de graficos de negocio en un portatil Apple Silicon: con el preset `24gb_mac` y el encoder de 5,5 bpw, el modelo responde preguntas como que ano tuvo mas ventas sobre una imagen `chart.png` sin depender de la nube.
- Procesamiento de facturas y documentos escaneados: el encoder de 5,5 bpw mantiene un 96 % de acierto en DocVQA y 0,9600 de similitud ANLS, adecuado para extraccion de campos en pipelines documentales en local.
- Asistente de escritorio con API local: `lamq serve --port 8080` expone un endpoint HTTP con cache de expertos de 10 GB, util para integrar preguntas sobre capturas y documentos en una herramienta interna.
- Prototipado en GPU de consumo de 12-16 GB: los presets `16gb` y `12gb` con `--device cuda` permiten ejecutar el modelo de 24 GB volcando expertos desde memoria del host, valido para evaluacion de calidad antes de invertir en hardware.
- Investigacion sobre cuantizacion de encoders de vision: las cuatro precisiones publicadas con sus metricas de similitud coseno y acierto permiten estudiar la curva calidad-tamano en un caso real.
- Despliegue de bajo coste para consultas puntuales sobre imagenes: el encoder de 0,52 GB a 2,5 bpw sigue logrando 31/50 respuestas correctas con el modelo de 24 GB, lo que reduce la huella al minimo en entornos con disco limitado.

## Benchmarks y rendimiento

Resultados publicados por el autor con el modelo de texto de 32 GB sobre 25 preguntas ChartQA y 25 de DocVQA con imagenes reales:

| Modelo de texto | Precision Pixtral | Tamano (GB) | Similitud coseno | ChartQA | DocVQA | Global | DocVQA ANLS |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original | 16 bits (BF16) | 3,34 | Referencia | 32 % | 96 % | 64 % | 0,9983 |
| 32 GB | 16 bits (BF16) | 3,34 | Referencia | 32 % | 92 % | 62 % | 0,9583 |
| 32 GB | 5,5 bpw | 1,15 | 0,960337 | 32 % | 96 % | 64 % | 0,9600 |
| 32 GB | 4,0 bpw | 0,83 | 0,957632 | 28 % | 88 % | 58 % | 0,9183 |
| 32 GB | 2,5 bpw | 0,52 | 0,918480 | 28 % | 92 % | 60 % | 0,9583 |

Resultados con el modelo de texto de 24 GB:

| Precision Pixtral | Aciertos con 24 GB |
|---|---:|
| BF16 | 30/50 |
| 5,5 bpw | 30/50 |
| 4,0 bpw | 30/50 |
| 2,5 bpw | 31/50 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Las cifras de ChartQA y DocVQA son de conjuntos propios de 25 preguntas cada uno, con tolerancia numerica en ChartQA.

## Requisitos de hardware

- VRAM estimada: el preset de texto de 24 GB mas el encoder de 5,5 bpw (1,15 GB) requiere aproximadamente 25 GB de VRAM totales; el preset de 12 GB reduce la huella mediante streaming de expertos desde memoria del host y permite ejecutar el modelo de 24 GB.
- GPU recomendadas: NVIDIA con CUDA (`--device cuda`) donde quepa el modelo de 24 GB o superior; el preset de 16 GB se ejecuta en GPU de 16 GB. Para los modelos de 32 GB y 38 GB no se indica requisito de VRAM concreto.
- GPU de consumo: si cabe en GPU de 12 GB y 16 GB usando los presets `12gb` y `16gb` del repo de 24 GB, a costa de cargar expertos desde memoria del host.
- Apple Silicon: soportado de forma nativa mediante el preset `24gb_mac`, que hace streaming de expertos desde disco; el tamano de cache se controla con `--cache-gb`.
- Opciones de despliegue: runtime `lamq` (LookAtMyQuant) version 0.8.8 o superior, instalado con `pip install lookatmyquant` en Apple Silicon o `pip install 'lookatmyquant[cuda]'` en NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-LookAtMyQuant-vision (este) | 95B totales / 7B activos (modelo base) | no disponible | 32/50 ChartQA + DocVQA con encoder 5,5 bpw y texto 32 GB | mistral-5-ecosystem-open-weight-license | Repositorio, runtime lamq |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | 32/50 con encoder BF16 de referencia | licencia del modelo base, no detallada | Modelo base, runtime estandar del ecosistema |
| Mistral-5-Nano-LookAtMyQuant-32GB | 95B totales / 7B activos | no disponible | 64 % global en la evaluacion del autor | mistral-5-ecosystem-open-weight-license | Repositorio, runtime lamq |
| Mistral-5-Nano-LookAtMyQuant-24GB | 95B totales / 7B activos | no disponible | 30/50 con encoder BF16 | mistral-5-ecosystem-open-weight-license | Repositorio, runtime lamq |

La comparativa con familias alternativas de modelos multimodales no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno (25 preguntas ChartQA y 25 de DocVQA), por lo que los porcentajes tienen alta varianza y no son comparables con benchmarks oficiales completos.
- El encoder a 4,0 bpw baja el acierto global del 64 % al 58 % con el modelo de 32 GB; no conviene usar la precision mas baja sin verificar la tarea concreta.
- La cuantizacion de 2,5 bpw reduce la similitud coseno a 0,918480 frente a la referencia, con posible perdida de detalles finos en imagenes densas.
- La licencia `mistral-5-ecosystem-open-weight-license` es propietaria de tipo open weight; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- El runtime `lamq` exige version 0.8.8 o superior para el modelo de 24 GB y su preset de 12 GB.
- El streaming de expertos desde disco o memoria del host incrementa la latencia y depende de la velocidad de almacenamiento; no se publican cifras de rendimiento.
- El repositorio no indica idiomas soportados, longitud de contexto ni comportamiento en tool calling; estos puntos deben validarse antes de llevarlo a produccion.
- No se describen sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El modelo cuenta con 0 descargas y 0 likes, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio principal: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
- Coleccion completa (cinco repositorios): https://huggingface.co/collections/shinmegamiboson/mistral-5-nano-lookatmyquant-6b24b44f638d3be5618e99c8
- Modelo de 38 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-38GB
- Modelo de 32 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Modelo de 24 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB
- Modelos draft: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision/blob/main/LICENSE.md
