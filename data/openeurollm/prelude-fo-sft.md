# openeurollm/prelude-fo-sft

## Resumen

Prelude 9B Faroese SFT (`openeurollm/prelude-fo-sft`) es un modelo de lenguaje de 9.093 millones de parametros desarrollado por OpenEuroLLM, derivado mediante ajuste fino supervisado (SFT) del checkpoint base de continuacion de preentrenamiento en feroes `openeurollm/prelude-fo-base`. El modelo parte de una arquitectura Qwen3 y esta especializado en conversacion (chat) con soporte para feroes (fo) e ingles (en). Su relevancia radica en ser uno de los pocos recursos abiertos dedicados a una lengua de bajos recursos como el feroes, con licencia Apache 2.0 y pesos en safetensors.

El repositorio no contiene un unico modelo, sino un conjunto de ablaciones de SFT organizadas por ramas Git, donde la rama `main` rastrea el mejor checkpoint de chat actual. El checkpoint principal (`mix-en99p5-fo0p5-lr1e5`) emplea una mezcla de datos del 99,5 % en ingles y 0,5 % en feroes, con una tasa de aprendizaje pico de 1e-5, y alcanza 68,3 en la media del conjunto `sft-suite-v0`, superando a Qwen3.5-9B no-thinking (68,1) y Gemma 4 12B IT (65,4) segun los datos del autor.

El modelo resuelve el problema de dotar de capacidades conversacionales y de instrucciones a un modelo preentrenado especificamente para feroes, manteniendo al mismo tiempo un rendimiento solido en ingles y en tareas generativas como traduccion y matematicas. El tamano del repositorio (345,6 GB) refleja que aloja multiples ramas de ablacion, no solo el checkpoint principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3) |
| Parametros totales | 9.093.567.488 (~9,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16 para inferencia) |
| Idiomas soportados | feroes (fo), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openeurollm/prelude-fo-base (rama hplt4-lr1e5-3ep, paso 7441) |
| Pipeline | text-generation |
| Tamano del repositorio | 345,6 GB (incluye multiples ramas de ablacion) |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura transformer de tipo Qwen3, heredada del checkpoint base `prelude-fo-base`, que a su vez proviene de un proceso de continuacion de preentrenamiento (CPT) sobre el modelo Qwen3 original. El ajuste fino supervisado (SFT) se realizo partiendo de la rama `hplt4-lr1e5-3ep` en el paso 7441 del modelo base. El entrenamiento se organiza en dos familias de ablaciones: una escalera de mezclas EN/FO con tasa de aprendizaje fija de 1e-5, y una rejilla hiperparametrica monolingue en feroes con 17 ramas que varian el dataset (`fo-human`, `fo-std`, `fo-ext`), la tasa de aprendizaje (3e-6 a 1e-4), las epocas (1 a 5), el tamano de batch (8, 16, 32) y el schedule (lineal o constante).

La innovacion principal no reside en la arquitectura sino en la metodologia de ablacion sistematica: cada configuracion de SFT se publica como una rama Git independiente, lo que permite reproducir y comparar el efecto de cada hiperparametro sobre el rendimiento en feroes y sobre la deriva (drift) en ingles. El checkpoint principal usa una mezcla dominada por ingles (99,5 %) con solo un 0,5 % de datos feroes (`fo-standard-v1`), lo que segun las metricas del autor maximiza la media global del suite manteniendo capacidades generativas en feroes. No se detalla en la informacion disponible si hubo RLHF o DPO; el proceso descrito es exclusivamente SFT.

## Capacidades

- Generacion de texto conversacional multi-turno en feroes e ingles mediante plantilla de chat (`apply_chat_template`).
- Seguimiento de instrucciones (IFEval) en ambos idiomas, con deriva medida en ingles del 5,5 % en el checkpoint principal.
- Razonamiento y tareas de conocimiento evaluadas mediante `FoQA` (F1 de 80,9 en el checkpoint principal).
- Ejecucion de funciones y agentes evaluada con `multi-bfcl-fo` (AST del 68,5 % en el checkpoint principal), lo que indica soporte de tool calling en feroes.
- Traduccion generativa feroes-ingles, segun la model card.
- Razonamiento matematico, segun la model card.
- Capacidad de recuperacion aumentada y fidelidad al contexto evaluada con `ragtruth-fo` (tasa de error del 1,91 %).
- No se menciona soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente en feroes: el modelo puede gestionar conversaciones multi-turno en feroes gracias a su plantilla de chat y a su ajuste SFT sobre datos `fo-standard-v1`, adecuado para entidades publicas o empresas que operan en las islas Feroe.
- Traduccion feroes-ingles en produccion: la model card indica que el checkpoint principal mantiene una traduccion generativa solida, por lo que puede integrarse en pipelines de traduccion automatica para documentacion oficial o contenido web.
- Asistentes con tool calling en feroes: el rendimiento en `multi-bfcl-fo` (68,5 % AST) lo hace util para agentes que deban invocar funciones o APIs en ese idioma, como reservas o consultas de datos.
- Sistemas RAG en feroes: la baja tasa de error en `ragtruth-fo` (1,91 %) indica que el modelo es fiable al responder preguntas basadas en contexto recuperado, util para bases de conocimiento corporativas.
- Generacion de codigo y tareas de instrucciones en ingles: al mantener un IFEval EN con solo un 5,5 % de deriva respecto al control, puede usarse como asistente de codigo o de tareas estructuradas en ingles sin degradar el rendimiento.
- Investigacion en lenguas de bajos recursos: las 17 ramas de la rejilla monolingue permiten a investigadores estudiar el efecto de hiperparametros de SFT sobre el feroes, sirviendo como banco de pruebas reproducible.
- Evaluacion de deriva linguistica: las ramas de mezcla EN/FO permiten analizar el compromiso entre rendimiento en ingles y en feroes, util para equipos que disenen estrategias de adaptacion linguistica.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card para el checkpoint principal y ramas seleccionadas de la escalera EN/FO (conjunto `sft-suite-v0`):

| Rama | Mezcla EN/FO | Core v0 Avg | multi-ifeval-fo P-S | multi-bfcl-fo AST | FoQA F1 | ragtruth-fo (↓) | IFEval EN drift (↓) |
|---|---|---:|---:|---:|---:|---:|---:|
| `main` (mix-en99p5-fo0p5) | 99,5 % / 0,5 % | 68,3 | 55,5 | 68,5 % | 80,9 | 1,91 % | 5,5 % |
| mix-en98p75-fo1p25 | 98,75 % / 1,25 % | 65,8 | 50,4 | 65,5 % | 81,4 | 2,35 % | 5,7 % |
| mix-en97p5-fo2p5 | 97,5 % / 2,5 % | 65,7 | 51,4 | 64,9 % | 80,9 | 2,38 % | 5,7 % |
| mix-en95-fo05 | 95 % / 5 % | 62,3 | 49,1 | 61,6 % | 76,1 | 2,03 % | 4,2 % |
| mix-en90-fo10 | 90 % / 10 % | 60,9 | 45,2 | 61,4 % | 76,0 | 3,12 % | 3,8 % |
| mix-en75-fo25 | 75 % / 25 % | 59,4 | 44,8 | 58,3 % | 75,1 | 4,17 % | 1,9 % |
| mix-en50-fo50 | 50 % / 50 % | 54,7 | 40,4 | 57,9 % | 66,0 | 5,83 % | 2,1 % |
| mix-en100-ctrl | 100 % EN | 64,0 | 51,8 | 61,8 % | 78,5 | 2,21 % | 5,9 % |

Segun el autor, el checkpoint principal (68,3) supera a Qwen3.5-9B no-thinking (68,1) y a Gemma 4 12B IT (65,4) en la media del suite. No se proporcionan resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18,2 GB solo para pesos (9,09 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion en 8 bits: aproximadamente 9,1 GB de pesos; en 4 bits: aproximadamente 4,5 GB. Los tipos de cuantizacion concretos no estan disponibles en la informacion proporcionada.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en produccion con alto throughput; RTX 4090 (24 GB) suficiente para bfloat16 con batch pequeno o para cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 (24 GB) en bfloat16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: compatible con `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`); no se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser safetensors de arquitectura Qwen3 es probable que herramientas estandar lo soporten.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Core v0 Avg (sft-suite-v0) | Licencia | Idiomas |
|---|---|---:|---:|---|---|
| Prelude 9B Faroese SFT (main) | 9,1 B | no disponible | 68,3 | Apache 2.0 | fo, en |
| Qwen3.5-9B (no-thinking) | ~9 B | no disponible | 68,1 | segun Qwen | multilingue |
| Gemma 4 12B IT | ~12 B | no disponible | 65,4 | segun Gemma | multilingue |

La comparacion se basa exclusivamente en la media del suite interno del autor, por lo que no es directamente extrapolable a benchmarks estandar. No se dispone de datos de contexto ni de otros benchmarks para una comparacion mas completa.

## Limitaciones y advertencias

- El checkpoint principal esta entrenado con solo un 0,5 % de datos en feroes, lo que puede limitar la calidad en tareas complejas en ese idioma frente a la rama 100 % feroes.
- Existe una deriva medible en ingles (5,5 % en IFEval EN) respecto al control, que puede afectar a tareas de instrucciones en ingles en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad fuera de `ragtruth-fo`.
- La longitud de contexto no esta documentada en la informacion proporcionada, por lo que no se puede garantizar el rendimiento en contextos largos.
- El modelo solo declara soporte de feroes e ingles; no se garantiza un comportamiento fiable en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 puede arrastrar condiciones adicionales que conviene verificar.
- El repositorio (345,6 GB) contiene multiples ramas de ablacion; cargar la rama `main` por defecto descarga solo el checkpoint principal, pero conviene fijar la revision explicitamente.
- No se han publicado datos de sesgos; se recomienda evaluacion especifica antes de desplegar en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-fo-sft
- Modelo base (CPT): https://huggingface.co/openeurollm/prelude-fo-base
- Documentacion de resultados SFT: https://github.com/OpenEuroLLM/faroese-collection/blob/main/docs/sft-results.md
- Repositorio del proyecto: https://github.com/OpenEuroLLM/faroese-collection
