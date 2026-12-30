# Xylolabs/Hy4-flash-MLX-4bit

## Resumen

Hy4-flash-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Hy4-flash de Tencent, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es una arquitectura MoE (mixture of experts) de tipo image-text-to-text que acepta texto e imagenes como entrada y genera texto, segun los tags del repositorio. Esta version cuantizada ocupa 160,18 GB en text y Engram, y 163,55 GB incluyendo el drafter y el modulo de vision.

La relevancia de esta publicacion radica en que permite ejecutar en hardware Apple un modelo de escala muy grande que, en BF16, no cabria en estaciones de trabajo de consumo. Segun la model card, la cuantizacion mantiene un 86,9% de coincidencia de elecciones de token (top-1) respecto a la referencia BF16 sobre texto reservado, con una divergencia KL de 0,1848. El repositorio incluye un runtime propio (`hy4_mlx`) con modo de chat interactivo y niveles de esfuerzo de razonamiento configurables.

La licencia es la Tencent Hy License 1.0, distinta de las licencias permisivas habituales, por lo que conviene revisar sus terminos antes de cualquier uso comercial. El modelo soporta ingles y chino, y la fecha de actualizacion del repositorio es el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento del hub esta sin verificar y no debe usarse para inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), con componente Engram en E4M3 segun la referencia BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Tencent Hy License 1.0 (license: other) |
| Formato de pesos | safetensors (formato MLX) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano en disco | 160,18 GB (text + Engram); 163,55 GB con drafter y vision |
| Tamano del repo | 163,5 GB |
| Libreria | mlx (mlx-lm 0.32.2 en el quickstart) |
| Pipeline | image-text-to-text |
| Modelo base | tencent/Hy4-flash (relacion: quantized) |
| Modos de razonamiento | no_think, high, max |
| Descargas / likes | 688 / 0 |
| Fecha de creacion | 2026-11-19 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent segun los tags del repositorio (`moe`, `multimodal`, `image-text-to-text`), pero la informacion proporcionada no detalla el numero de expertos, la profundidad, el mecanismo de atencion ni el presupuesto de contexto. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo original.

La contribucion tecnica de esta publicacion es la cuantizacion a 4 bits en MLX y el empaquetado de componentes auxiliares: el repositorio integra un drafter (DFly2) para decodificacion especulativa y el modulo de vision, y la model card menciona un componente Engram que en la referencia BF16 se almacena en E4M3. El quickstart indica que el drafter y la vision suman unos 3,4 GB sobre los 160,18 GB de text y Engram. El runtime propio `hy4_mlx` expone chat interactivo y tres niveles de esfuerzo de razonamiento (`no_think`, `high`, `max`). La cuantizacion se evalua por divergencia KL frente a BF16 y por coincidencia top-1 de siguiente token sobre WikiText-2 y texto reservado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes: el pipeline declarado es image-text-to-text, con modulo de vision incluido en los pesos.
- Razonamiento configurable en tres niveles: `no_think`, `high` y `max` (etiquetas think gestionadas por el runtime).
- Decodificacion especulativa mediante el drafter DFly2 incluido en el repositorio.
- Modo chat interactivo y modo de una sola peticion mediante `python -m hy4_mlx.chat`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (la model card menciona un flujo para agentes de codigo, pero no describe capacidades de agente del modelo).
- Capacidades de codigo, matematicas, audio u otras: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac con memoria unificada amplia: el modelo acepta texto e imagenes y la cuantizacion a 4 bits reduce el peso a unos 163,55 GB, lo que permite cargarlo en equipos Apple Silicon con memoria unificada de 192 GB o superior.
- Analisis de documentos con imagenes: capturas de pantalla, tablas escaneadas o graficos se pueden pasar como entrada junto con la pregunta, aprovechando el modulo de vision incluido en el repo.
- Razonamiento controlado por coste: el parametro de esfuerzo (`no_think`, `high`, `max`) permite usar `no_think` para consultas rapidas y `max` para tareas que requieren cadenas de razonamiento largas, ajustando latencia por peticion.
- Chat conversacional bilingue ingles-chino: el modelo declara ambos idiomas, adecuado para equipos que trabajan con documentacion y usuarios en esas dos lenguas.
- Generacion acelerada con decodificacion especulativa: el drafter DFly2 incluido permite reducir el numero de pasos de decodificacion en time-to-first-token y throughput en inferencia con `mlx-lm`.
- Evaluacion e investigacion de cuantizacion: al publicar KL y top-1 frente a BF16 sobre WikiText-2 y texto reservado, el repo sirve como caso de estudio reproducible de cuantizacion 4-bit en MLX.
- Prototipado offline sin dependencia de la nube: la ejecucion con `mlx-lm` en local permite trabajar con datos sensibles que no deben salir de la maquina.

## Benchmarks y rendimiento

Solo se han publicado metricas de fidelidad de cuantizacion frente a la referencia BF16 (KL y top-1), no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.). Segun la model card:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 160,18 | 0,2564 | 83,6% | 0,1848 | 86,9% |

La medicion de KL mide la divergencia frente a BF16 con Engram en E4M3 sobre WikiText-2 y texto reservado; top-1 es la proporcion de elecciones de siguiente token coincidentes. No hay resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 160,18 GB para text y Engram; 163,55 GB si se cargan drafter y vision. La model card recomienda mantener la carpeta del modelo en un SSD local.
- Memoria: no se publica la VRAM o memoria unificada exacta necesaria; con un peso de unos 163,55 GB, la inferencia requiere un equipo con memoria unificada holgadamente superior a esa cifra (en la practica, configuraciones Apple Silicon de 192 GB o mas).
- GPU recomendadas: no disponibles en la informacion proporcionada; el repositorio es especifico de MLX (Apple Silicon), no de CUDA.
- Cabe en GPU de consumo: no en GPUs consumer convencionales; solo en Apple Silicon con memoria unificada de gama alta.
- Opciones de despliegue: `mlx-lm==0.32.2` y el runtime `hy4_mlx` del repositorio. vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible, al ser pesos en formato MLX.
- Latencia y throughput: no disponibles. La decodificacion especulativa con el drafter DFly2 esta incluida para mejorar el rendimiento, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa con cifras: la informacion proporcionada no incluye tamaños de parametros activos, contexto ni benchmarks de tarea. Comparativa cualitativa con alternativas de la misma familia y de la misma tarea:

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash-MLX-4bit | MoE multimodal, 4-bit MLX, 163,55 GB | en, zh | Tencent Hy License 1.0 | Hugging Face, runtime MLX |
| tencent/Hy4-flash (base) | MoE multimodal, BF16 | en, zh | Tencent Hy License 1.0 | Hugging Face |
| Otras cuantizaciones MLX de Hy4-flash | 4-bit MLX | en, zh | no disponible | no disponible |
| Modelos multimodales abiertos de rango similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia Tencent Hy License 1.0 es de tipo "other" y no permisiva por defecto: revisar los terminos antes de cualquier uso comercial o redistribucion.
- La cuantizacion a 4 bits introduce perdida medible: top-1 del 86,9% en texto reservado implica que en torno al 13% de las predicciones difieren de BF16. No debe usarse como sustituto exacto del modelo original en tareas sensibles.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y no debe asumirse.
- La longitud de contexto y el comportamiento en contextos largos no estan disponibles.
- Riesgo de alucinacion inherente a modelos generativos, agravado por la cuantizacion; no hay evaluaciones de tarea publicadas que cuantifiquen este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Requiere Apple Silicon y un SSD local con al menos 164 GB libres; no hay soporte CUDA ni de runtimes estandar (vLLM, TGI, llama.cpp).
- La model card se actualizo el 28 de diciembre de 2026 retirando las columnas de chat porque los marcadores de la plantilla de chat se habian leido como texto plano; conviene verificar el runtime `hy4_mlx` frente a la version de `mlx-lm` indicada (0.32.2).
- El recuento de parametros del hub esta sin verificar; no debe derivarse de el el tamano del modelo ni los requisitos de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy4-flash-mlx-4bit/
- Metodologia y textos de benchmarking: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/blob/main/LICENSE
- Recursos graficos y codigo del runtime: https://github.com/XylolabsInc/tensix-bfp-gptq
