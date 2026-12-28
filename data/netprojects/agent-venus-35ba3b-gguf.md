# netprojects/Agent-Venus-35BA3B-GGUF

## Resumen

Agent-Venus-35BA3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros, de los cuales 3.000 millones estan activos por token, desarrollado por el equipo Venus de Ant Group y publicado en Hugging Face como `inclusionAI/Agent-Venus-35BA3B`. Se trata de un ajuste fino completo de Qwen4-35B-A3B orientado especificamente al trabajo con agentes: manejo de herramientas, ficheros, navegadores y aplicaciones de escritorio, con entrada de texto e imagen.

La ficha que nos ocupa es la cuantizacion GGUF de esos pesos, publicada por NetProjects (Paris Michalas) el 27 de diciembre de 2026 bajo licencia Apache 2.0, para su uso en llama.cpp y aplicaciones basadas en el. El repositorio ocupa 221,3 GB e incluye cinco variantes cuantizadas (Q4_K_M, Q4_K_XL, Q5_K_XL, Q6_K_XL y Q8_0) mas un proyector de vision BF16 de 0,9 GB.

Su relevancia radica en que la version original supera a su modelo base en uso de ordenador (83,1 frente a 61,2 en OSWorld-Verified), ambito en el que los modelos abiertos suelen quedarse atras, y ahora puede ejecutarse en hardware de consumo y Apple Silicon gracias a la cuantizacion con matriz de importancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Qwen4-35B-A3B; incluye capa MTP y tabla de n-gramas |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35.000 millones segun model card |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo (soporte nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (35,2 GB), Q4_K_XL (38,8 GB), Q5_K_XL (41,9 GB), Q6_K_XL (44,5 GB), Q8_0 (60,0 GB); proyector de vision BF16 (0,9 GB) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien existen builds MLX LayerFit de 2,5, 3, 4, 5 y 6 bits del mismo modelo |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite una generacion mucho mas rapida y un coste de memoria inferior al de un modelo denso del mismo tamano. La cuantizacion GGUF conserva la capa de prediccion multi-token (MTP) y la tabla de n-gramas del original, y el proyector de vision se distribuye como fichero aparte (`mmproj`, 0,9 GB) que se carga con `--mmproj`.

Agent-Venus-35BA3B es un ajuste fino completo de Qwen4-35B-A3B realizado por el equipo Venus de Ant Group, pero la model card del repositorio GGUF no detalla el corpus de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: conversion de los pesos BF16 originales con el convertidor de llama.cpp, matriz de importancia calculada sobre Qwen4-35B-A3B con 300 ventanas de 512 tokens de texto de calibracion, y layout dinamico por tensor tomado de Unsloth para Qwen4, salvo en Q8_0, que es un build estandar. Las mediciones se hicieron con llama.cpp b12974.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" y niveles de esfuerzo (`xhigh` por defecto; `low` y `high` configurables mediante `chat_template_kwargs`).
- Entrada image-text-to-text: lectura de texto e imagenes mediante el fichero `mmproj`.
- Uso de herramientas y function calling, con soporte para devolver el resultado al modelo en la misma conversacion (se verifica en el chequeo posterior a la subida).
- Uso de ordenador (computer use): el equipo Venus recomienda servir el modelo con sus 19 herramientas de escritorio y la skill CUA propias.
- Ejecucion en aplicaciones de escritorio, navegadores y gestion de ficheros.
- Multilingue limitado a ingles y chino.
- Modo servidor compatible con la API de chat de llama.cpp (`llama-server`) mediante plantilla Jinja.

## Casos de uso

- Automatizacion de escritorio: control de aplicaciones mediante los 19 tools de escritorio de Agent-Venus, con puntuacion reportada de 83,1 en OSWorld-Verified, idoneo para tareas repetitivas de escritorio en Mac o estaciones de trabajo con 48 GB de RAM.
- Asistentes de terminal y DevOps: Terminal-Bench 2.1 de 86,7 en la version original; encaja en agentes que ejecutan comandos, interpretan salidas y proponen correcciones en pipelines, sirviendose del tool calling nativo.
- Atencion al cliente con escalado a herramientas: conversaciones multi-turno con ventana de 32K tokens y llamadas a funciones de consulta de estado, ideal para soporte en ingles y chino.
- Revision de capturas y documentos: el modelo lee imagenes, por lo que puede revisar pantallazos de errores, formularios o interfaces antes de responder o de accionar un tool.
- Agente de investigacion con MCP: el 85,7 en MCP-Atlas indica buen comportamiento coordinando varios servidores MCP, util para asistentes de desarrollo que consultan documentacion, repositorios y tickets.
- Ejecucion local en Apple Silicon: los builds MLX LayerFit de 2,5 a 6 bits permiten portar la misma capacidad de agente a portatiles Mac sin GPU dedicada.
- Generacion asistida de codigo con pensamiento configurable: usar `reasoning_effort: low` para autocompletar y `xhigh` para depuracion de casos limite, ajustando la latencia al tipo de tarea.

## Benchmarks y rendimiento

Resultados publicados por el equipo Venus para el modelo original (no para los ficheros GGUF):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad de comportamiento (media de 10) | 81,6 | 77,7 |

Calidad de las cuantizaciones del repositorio, medida con llama.cpp b12974:

| Fichero | Tamano | KL de BF16 (8 dominios) | Matematicas (de 50) | Mismo token top | Memoria en su test (16K) |
|---|---|---|---|---|---|
| Q4_K_XL (recomendado) | 38,8 GB | 0,063 | 48 | 90,6 % | 26 GB |
| Q4_K_M | 35,2 GB | 0,072 | 47 | 89,9 % | 25 GB |
| Q5_K_XL | 41,9 GB | 0,048 | 48 | 91,8 % | 29 GB |
| Q6_K_XL | 44,5 GB | 0,042 | 47 | 92,6 % | 31 GB |
| Q8_0 | 60,0 GB | 0,033 | 48 | 93,2 % | 39 GB |

## Requisitos de hardware

- Memoria en el test del autor con 16K de contexto y `--lazy-mode on`: entre 25 GB (Q4_K_M) y 39 GB (Q8_0); la tabla de n-gramas permanece en SSD, por lo que el pico es inferior al tamano del fichero.
- Plataformas indicadas como compatibles: Q4_K_XL, Q4_K_M, Q5_K_XL y Q6_K_XL caben en un Mac de 48 GB; Q8_0 necesita un Mac de 64 GB.
- GPU de consumo: con 24 GB de VRAM no se garantiza ninguna variante (la mas ligera ocupa 35,2 GB en disco y exige unos 25 GB de memoria); se requiere un sistema con 32 GB o mas, o dos GPU de 24 GB.
- GPU de centro de datos recomendadas: A100 80 GB, H100 80 GB o dos GPU de 48 GB; no hay datos publicados de rendimiento en ellas.
- Opciones de despliegue: `llama-server` (API de chat compatible, plantilla Jinja y `--mmproj`), derivados de llama.cpp como Ollama o interfaces con soporte GGUF, y MXFP/MLX con los builds LayerFit para Apple Silicon.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20`, `-c 32768`, `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (GGUF) | 35B MoE, 3B activos | 32.768 tokens | OSWorld 83,1; Terminal-Bench 86,7 | Apache 2.0 | GGUF en llama.cpp, MLX LayerFit |
| Qwen4-35B-A3B | 35B MoE, 3B activos | no disponible | OSWorld 61,2; Terminal-Bench 85,4 | no disponible | GGUF de Unsloth incluido |
| inclusionAI/Agent-Venus-35BA3B (BF16) | 35B MoE, 3B activos | no disponible | Misma base sin cuantizar | Apache 2.0 | Pesos BF16 originales |

Qwen4-35B-A3B es la alternativa obvia, con parametros y entorno comparables, pero su rendimiento en uso de ordenador es 21,9 puntos inferior en OSWorld-Verified y su licencia no esta documentada en el material disponible. El modelo BF16 de inclusionAI es la referencia de calidad a la que apuntan las cuantizaciones (KL de 0,033 a 0,072 y 89,9 a 93,2 % de coincidencia en el token top).

## Limitaciones y advertencias

- Solo se admiten ingles y chino; otros idiomas no estan declarados.
- Riesgo de alucinacion propio de un modelo de 35B cuantizado; verificar respuestas en tareas cripticas antes de encadenar acciones sobre sistemas reales.
- Para uso de ordenador, el equipo Venus advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor: hay que usar sus 19 tools y la skill CUA.
- Los LLM como Agent-Venus-35BA3B pueden ejecutar comandos, editar ficheros y manipular interfaces: aislar el entorno (contenedores, maquinas virtuales, permisos restringidos) antes de exponerlo a datos reales.
- Las cifras de benchmarks provienen del modelo sin cuantizar; no hay evaluacion publicada de los ficheros GGUF en los benchmarks de agentes.
- El test de matematicas (50 preguntas de GSM8K) es demasiado pequeno para diferencias de uno o dos aciertos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y sus terminos adicionales antes de distribuir un producto.
- `--lazy-mode on` reduce la memoria residente a costa de leer la tabla de n-gramas desde SSD; sin el, los requisitos de memoria pueden acercarse al tamano del fichero.
- Requiere una build de llama.cpp con soporte Qwen4; el autor probo b12974 y no hay garantia con versiones anteriores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Agent-Venus: https://github.com/inclusionAI/Agent-Venus
- Definiciones de herramientas para computer use: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Builds MLX LayerFit 4-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit
- Builds MLX LayerFit 3-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit
- Builds MLX LayerFit 2.5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit
- Builds MLX LayerFit 5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit
- Builds MLX LayerFit 6-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit
- Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
