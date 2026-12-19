# netprojects/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse Glimmer 1.5 30B es un modelo denso de 30.000 millones de parametros desarrollado por Meta Superintelligence Labs, orientado a programacion y tareas de agente, con razonamiento ajustable y una ventana de contexto de hasta 1 millon de tokens. Esta ficha cubre la conversion a MLX en 8 bits publicada por NetProjects, pensada para ejecutar el modelo en Apple Silicon (macOS) con soporte de entrada de imagen y llamadas a herramientas.

La build es una cuantizacion afina de 8 bits (grupo 64) de los pesos en precision completa de Meta, manteniendo el codificador de vision en bfloat16. Segun el autor, reproduce el siguiente token del modelo original en el 97,1% de las posiciones evaluadas, con una divergencia KL de 0,011 frente a la version BF16. El repositorio ocupa 33,5 GB y requiere un Mac con 64 GB de memoria unificada o mas; para equipos de 32-48 GB existe una build de 4 bits de 16,5 GB.

Su relevancia practica reside en que permite ejecutar localmente en hardware Apple un modelo de 30B con vision, tool calling y contexto muy largo, sin depender de GPU NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de vision (familia muse_glimmer) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 1M tokens |
| Tipos de cuantizacion | 8 bits afina, grupo 64 (vision en bfloat16); existe build alternativa de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con Usage Policy de Meta adicional |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con un codificador de vision integrado, lo que habilita la modalidad image-text-to-text. La model card indica que la version 1.5 lee las posiciones de imagen en un orden distinto respecto a la 1.0, por lo que requiere una version concreta de mlx-vlm (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`) para procesar imagenes correctamente.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica de entrenamiento disponible es la relativa al proceso de cuantizacion: conversion afina a 8 bits con grupo de 64, evaluada sobre 13.845 posiciones de token de texto con formato de chat (prosa, codigo, matematicas y otros idiomas) frente a la version BF16 ejecutada en MLX. El modelo incorpora un modo de razonamiento ajustable mediante el parametro `reasoning_effort` con cuatro niveles (low, medium, high, xhigh), en el que el modelo genera primero su razonamiento interno antes de la respuesta final.

## Capacidades

- Generacion de texto en modo conversacional multi-turno.
- Razonamiento ajustable en cuatro niveles de esfuerzo (low, medium, high, xhigh), con razonamiento interno previo a la respuesta.
- Programacion y generacion de codigo; el modelo base esta explicitamente orientado a coding y tareas de agente.
- Matematicas: la model card reporta 48/50 en GSM8K (50 preguntas, decodificacion greedy) tanto en la build de 4 bits como en la de 8 bits.
- Vision: entrada de imagenes (image-text-to-text), con soporte para preguntas sobre capturas de pantalla y similares.
- Tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso, segun la orientacion declarada del modelo base.
- Contexto de hasta 1 millon de tokens para documentos y conversaciones extensas.
- Capacidades multilingues: no se detallan los idiomas soportados.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar funciones y revisar codigo desde la propia maquina con mlx-vlm, sin enviar codigo a servicios externos, gracias a su orientacion a coding y a la cuantizacion de 8 bits que cabe en 64 GB de memoria unificada.
- Analisis de capturas de pantalla y documentacion tecnica: con entrada de imagen, puede responder preguntas sobre errores mostrados en pantallas o diagramas, usando el codificador de vision en bfloat16 incluido en la build.
- Agentes con tool calling: la combinacion de soporte de llamadas a herramientas y razonamiento multi-paso permite construir flujos de agente que consultan APIs o ejecutan acciones encadenadas.
- Procesamiento de repositorios y documentos largos: la ventana de hasta 1M tokens permite cargar ficheros completos o conversaciones extensas en una sola pasada, util para revision de codigo o resumen de documentacion.
- Razonamiento matematico y analisis paso a paso: los niveles de `reasoning_effort` permiten escalar el esfuerzo de razonamiento segun la dificultad de la tarea, con un rendimiento medido de 48/50 en GSM8K.
- Servidor local compatible con OpenAI: la build puede levantarse con `python -m mlx_vlm server --model ... --port 8000`, lo que permite conectar clientes existentes compatibles con la API de OpenAI en una red local.
- Prototipado e investigacion en Apple Silicon: investigadores que necesitan evaluar un modelo de 30B con vision y contexto largo en un MacBook Pro M5 Max (128 GB) disponen de una conversion verificada frente a BF16 con metricas de fidelidad publicadas.

## Benchmarks y rendimiento

Datos publicados por el autor de la build (MacBook Pro M5 Max, 128 GB, 19 de diciembre de 2026):

| Build | Tamano | Mismo siguiente token que precision completa | KL vs precision completa | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|
| 4 bits (pesos INT4 de Meta) | 16,5 GB | 84,4% | 0,133 | 48/50 | 17,9 GB |
| 8 bits (esta build) | 33,4 GB | 97,1% | 0,011 | 48/50 | 34,6 GB |

La comparacion de fidelidad se realizo sobre 13.845 posiciones de token de texto con formato de chat (prosa, codigo, matematicas y otros idiomas). GSM8K se ejecuto con decodificacion greedy y respuesta directa, sin razonamiento interno. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: la build de 8 bits ocupa 33,4 GB en disco y alcanzo 34,6 GB de memoria pico en las pruebas del autor; el autor recomienda 64 GB o mas de memoria unificada.
- Equipos recomendados: Mac con Apple Silicon de 64 GB o superior (las pruebas se hicieron en un MacBook Pro M5 Max de 128 GB). Para Mac de 32 GB y 48 GB el autor remite a la build de 4 bits (16,5 GB, 17,9 GB de pico).
- GPU: no aplica GPU NVIDIA; el despliegue es exclusivamente sobre Apple Silicon mediante MLX.
- Despliegue: mlx-vlm (version concreta del commit indicado) para inferencia en Python, y servidor compatible con OpenAI via `python -m mlx_vlm server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit (esta build) | 30B denso | hasta 1M | Si | Si | Apache 2.0 + Usage Policy | Hugging Face (MLX) |
| Muse-Glimmer-1.5-30B-MLX-4bit | 30B denso | hasta 1M | Si | Si | Apache 2.0 + Usage Policy | Hugging Face (MLX) |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B denso | hasta 1M | Si | Si | Apache 2.0 + Usage Policy | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo original: la build de 8 bits coincide en el siguiente token con BF16 en el 97,1% de las posiciones evaluadas, no en el 100%.
- Requiere una version concreta de mlx-vlm (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`) por el cambio en el orden de lectura de posiciones de imagen respecto a la version 1.0; versiones distintas pueden no procesar imagenes correctamente.
- Con niveles de `reasoning_effort` altos el modelo genera primero su razonamiento interno, por lo que hay que asignar un `max_tokens` suficiente; un limite bajo puede truncar la respuesta.
- El modelo base incluye una Usage Policy de Meta adicional a la licencia Apache 2.0; ambos documentos se aplican a esta build y deben revisarse antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se detallan los idiomas soportados, por lo que el rendimiento fuera del ingles no esta documentado.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni comportamiento en produccion.
- La build esta limitada a Apple Silicon con MLX; no es directamente utilizable en GPUs NVIDIA ni en entornos x86.
- NetProjects no esta afiliado a Meta; la build es una conversion de terceros.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build de 4 bits: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Perfil del autor de las builds: https://huggingface.co/netprojects
- Repositorio mlx-vlm (version requerida): https://github.com/Blaizzy/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web del autor de la build: https://netprojects.com/
