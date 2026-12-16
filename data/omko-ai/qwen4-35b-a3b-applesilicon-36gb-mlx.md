# omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-36GB-MLX es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token. El modelo base lo desarrolla el equipo Qwen, mientras que esta build la publica omko-ai dentro de su receta de cuantizacion "Omko Fit v1", orientada a ejecutar el modelo en Macs con Apple silicon de 36 GB de memoria unificada o mas mediante el runtime oMLX.

La relevancia de esta ficha radica en que es una build de 30,9 GB en disco, cuantizada a 3 bits, que mantiene una fidelidad alta respecto al modelo original: un KLD medio de 0,080 y un 91,9 % de coincidencia en el token top-1 frente al BF16 de referencia, medido sobre 854.335 tokens. Ademas, conserva la entrada multimodal texto-imagen del modelo base y aprovecha decodificacion especulativa con MTP (multi-token prediction), que oMLX activa automaticamente.

El modelo esta pensado para inferencia local en hardware Apple, con un rendimiento medido de 89 tokens por segundo en un Mac mini con Apple M5 Pro (48 GB). Su licencia es OOML (licencia propia del autor de la build), distinta de la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con MTP (multi-token prediction); cuantizada en MLX |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (build de 30,9 GB en disco); cuantizacion MLX con receta Omko Fit v1 |
| Idiomas soportados | no disponible (el modelo base se evalua con prompts multilingues, pero no se detalla la lista) |
| Licencia | OOML (licencia propia; el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia) |
| Formato de pesos | MLX safetensors (libreria mlx); existe tambien una build GGUF del mismo autor |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que permite un coste de computo por token comparable a un modelo denso de 3B manteniendo la capacidad de uno de 35B. Soporta entrada de texto e imagen (pipeline image-text-to-text) y dispone de MTP (multi-token prediction), una tecnica de decodificacion especulativa que predice varios tokens por paso para acelerar la generacion.

Esta build concreta no entrena un modelo nuevo: cuantiza los pesos del modelo base a 3 bits mediante la receta Omko Fit v1 del autor omko-ai, preservando la arquitectura MoE y las capacidades multimodales. La fidelidad de la cuantizacion se evalua comparando la distribucion de probabilidades de la build con el modelo BF16 original sobre 854.335 tokens generados a partir de 600 prompts de dominios de chat publico, codigo, uso de herramientas, matematicas y multilingue. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dominios generales, codigo, matematicas y uso de herramientas, segun los dominios cubiertos en la evaluacion del autor.
- Entrada multimodal texto-imagen: el pipeline es image-text-to-text y la API de oMLX acepta contenido de tipo `image_url`.
- Decodificacion especulativa mediante MTP, activada automaticamente en oMLX.
- Capacidades multilingues: el autor evalua con prompts multilingues, aunque no se detalla la lista de idiomas soportados.
- Compatibilidad con API compatible con OpenAI servida por oMLX en `http://localhost:8000/v1`, lo que facilita integrarla en aplicaciones y agentes existentes.
- No se documentan de forma explicita capacidades de tool calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo MoE de 35B en un Mac con 36 GB o mas de memoria unificada mediante oMLX, sin depender de la nube, gracias a la build de 30,9 GB y al offload de n-gramas en SSD que reduce la memoria residente a unos 23 GB.
- Asistentes de escritorio con vision: al aceptar imagenes en la API, el modelo puede analizar capturas de pantalla, documentos escaneados o fotografias dentro de una aplicacion local en macOS.
- Desarrollo de agentes locales: la API compatible con OpenAI permite conectar frameworks de agentes existentes apuntando a `localhost:8000` con el identificador `Qwen4-35B-A3B-MLX-36GB`.
- Prototipado de aplicaciones de chat privadas: el despliegue local evita enviar datos sensibles a servicios externos, adecuado para entornos con requisitos de privacidad.
- Evaluacion de cuantizaciones: investigadores pueden comparar esta build de 3 bits con las builds de 24 GB y 48 GB del mismo autor usando las metricas de KLD medio y coincidencia top-1 publicadas.
- Generacion de codigo asistida en local: el modelo base cubre dominios de codigo y la build mantiene un 91,9 % de coincidencia top-1 con el original, lo que la hace viable para autocompletado y generacion de codigo en el editor.
- Servidor de inferencia personal en red local: oMLX expone la API en el puerto 8000, permitiendo compartir el modelo entre varias aplicaciones del mismo Mac o de la red local.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion (KLD medio y coincidencia en el token top-1 frente al modelo BF16 original, sobre 854.335 tokens) y velocidad de generacion en oMLX:

| Build | Tamano (GB) | KLD medio | Mismo token top-1 | Velocidad (tok/s) |
|---|---|---|---|---|
| tc3oliver oQ4h-hc8-ple2-mtp | 30,06 | 0,100 | 91,3 % | no disponible |
| Omko MLX 36GB (esta build) | 30,86 | 0,080 | 91,9 % | 89 |
| mlx-community oQ3e-mtp | 30,86 | 0,181 | 87,8 % | 95,1 |
| Chungulus MXFP4 | 32,12 | 0,352 | 81,3 % | no disponible |
| mlx-community 4bit | 32,15 | 0,294 | 83,3 % | no disponible |

Las velocidades se midieron en un Mac mini con Apple M5 Pro (48 GB) ejecutando oMLX. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: Mac con Apple silicon y 36 GB o mas de memoria unificada. Con SSD N-gram Offload activado, oMLX mantiene unos 23 GB de la build en memoria.
- Tamano en disco: 30,9 GB.
- GPU: exclusivamente Apple silicon (M-series); no se menciona soporte para GPUs NVIDIA o AMD en esta build. Existe una build GGUF del mismo autor para llama.cpp en GPUs, CPUs y Macs desde 12,95 GB.
- Software: oMLX 0.8.5 o superior y macOS 15 o superior. Es necesario activar Trust Remote Code (el tokenizer es codigo Python) y SSD N-gram Offload.
- Rendimiento medido: 89 tokens por segundo en un Mac mini con Apple M5 Pro (48 GB); la build mlx-community oQ3e-mtp alcanza 95,1 tok/s en el mismo equipo.
- Despliegue: oMLX (aplicacion de barra de menus o `omlx-cli serve`) expone una API compatible con OpenAI; no se documenta soporte para vLLM, TGI ni Ollama en esta build.
- Parametros de muestreo recomendados por el autor: temperature 1.0, top-p 0.95, top-k 20, min-p 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KLD / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MLX 36GB (esta build) | 35B totales / 3B activos | no disponible | 0,080 / 91,9 % | OOML | MLX, 30,9 GB |
| Omko MLX 24GB | 35B totales / 3B activos | no disponible | 0,241 / 86,1 % | OOML | MLX, 23,7 GB, solo texto |
| Omko MLX 48GB | 35B totales / 3B activos | no disponible | 0,060 / 93,0 % | OOML | MLX, 34,9 GB |
| mlx-community oQ3e-mtp | 35B totales / 3B activos | no disponible | 0,181 / 87,8 % | no disponible | MLX, 30,86 GB |
| mlx-community 4bit | 35B totales / 3B activos | no disponible | 0,294 / 83,3 % | no disponible | MLX, 32,15 GB |
| Chungulus MXFP4 | 35B totales / 3B activos | no disponible | 0,352 / 81,3 % | no disponible | MLX, 32,12 GB |
| omko-ai GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | GGUF, desde 12,95 GB |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen4-35B-A3B; la comparativa se centra en fidelidad y tamano, no en capacidades distintas.

## Limitaciones y advertencias

- La licencia OOML es propia del autor de la build y no coincide con la licencia del modelo base; es necesario revisar ambas antes de un uso comercial.
- El modelo base puede presentar sesgos y alucinaciones habituales en modelos de lenguaje; la cuantizacion a 3 bits anade una perdida de fidelidad medible (KLD medio de 0,080, 91,9 % de coincidencia top-1), por lo que no es equivalente al modelo BF16.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse ninguna cifra.
- La build esta restringida a Apple silicon con 36 GB o mas y al runtime oMLX 0.8.5+; no es portable a GPUs NVIDIA ni a otros runtimes sin usar la build GGUF.
- Requiere activar Trust Remote Code porque el tokenizer es codigo Python, lo que implica ejecutar codigo del repositorio.
- El rendimiento de 89 tok/s se midio en un Mac mini con M5 Pro (48 GB); en equipos con menos memoria o generaciones anteriores el throughput sera menor.
- Los idiomas soportados no estan listados; la evaluacion multilingue del autor no garantiza cobertura de todos los idiomas.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; los datos de 35B/3B provienen de la model card del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX 24GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build MLX 48GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX (repositorio y releases): https://github.com/jundot/omlx y https://github.com/jundot/omlx/releases
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Equipo Qwen: https://huggingface.co/Qwen
