# turion-ai/turion-jev-2b-MLX-4bit

## Resumen

Turion Jev 2B MLX 4-bit es la version cuantizada a 4 bits en formato MLX del modelo Turion Jev 2B, desarrollado por Turion AI. No es un modelo generativo al uso: se trata de un modelo de decision ("decision model") que, dado un estado (por ejemplo, un texto de entrada) y un conjunto de preguntas tipadas (opcion multiple, si/no, puntuacion de 0 a 5), devuelve una probabilidad para cada opcion en un unico forward pass. No genera texto libre.

El modelo se apoya en la arquitectura Qwen3.5 (tag `qwen3_5`) con 1.881.825.088 parametros totales, y esta pensado para tareas de enrutamiento, clasificacion y toma de decisiones tipo "system one". La version MLX 4-bit ocupa 1,06 GB y esta optimizada para Apple Silicon, con un tiempo de peticion mediano de 447 ms en un MacBook Air M4.

Su relevancia actual radica en que ofrece una alternativa determinista y eficiente a los LLM generativos para tareas de decision estructurada, con una perdida de calidad pequena respecto a los pesos BF16 (Proxy Full de 74,29 frente a 75,82) y una huella de memoria muy reducida que permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag `qwen3_5`), modelo de decision |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe version BF16 y version GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en otro repo |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, segun el tag `qwen3_5` de Hugging Face. A diferencia de un LLM generativo, Turion Jev 2B no produce texto: tras un prompt fijo, lee los logits de los codigos de opcion y los escala mediante una temperatura especifica por tipo de pregunta. Los ficheros `prompt_config.json` y `calibration.json` acompanan a los pesos y contienen esa configuracion, y el paquete `turion_jev` (incluido en `code/`) construye el prompt y lee los logits.

Una innovacion tecnica destacable es la reutilizacion de cache en peticiones con multiples preguntas: el tramo inicial compartido se lee una sola vez y su cache se copia para cada pregunta. Segun la model card, en una peticion de ocho preguntas sobre un texto de 1.300 tokens, el modelo de 0.8B paso de 6,7 s a 3,8 s. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos detalles se remiten al repo de los pesos BF16.

## Capacidades

- Clasificacion y decision estructurada: devuelve probabilidades por opcion para preguntas de tipo multiple choice, si/no (`noul`) y puntuacion de 0 a 5.
- Enrutamiento: asignacion de un estado de entrada a un equipo, categoria o accion concreta.
- Respuesta a multiples preguntas en una sola peticion, con cache compartida del tramo inicial.
- Salida probabilistica calibrada por tipo de pregunta (no muestreo de un unico token).
- API compatible con TypeSafe mediante `POST /v1/systemone`.
- Integracion con Python a traves de `turion_jev.predictor.Predictor`.
- No genera texto libre ni soporta tool calling, agentes o razonamiento multi-paso en el sentido de un LLM generativo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo devuelve la probabilidad de que corresponda a facturacion, tecnologia, ventas u otra categoria, lo que permite dirigir el ticket al equipo adecuado con un unico forward pass.
- Triage de urgencia: con una pregunta de tipo si/no ("¿requiere respuesta hoy?"), el modelo clasifica la urgencia de un mensaje y prioriza la cola de atencion.
- Moderacion y etiquetado de contenido: clasificacion de textos en categorias predefinidas con probabilidades por opcion, util para pipelines de anotacion automatica.
- Puntuacion de riesgo o severidad: uso de preguntas de tipo escala 0-5 para asignar un nivel de gravedad o prioridad a un caso.
- Clasificacion por lotes en dispositivos Apple: al ocupar 1,06 GB y responder en torno a 447 ms por peticion en un MacBook Air M4, es adecuado para procesar volumenes moderados en local sin GPU dedicada.
- Filtrado previo en pipelines RAG o de agentes: usar el modelo como clasificador rapido que decide que rama de un flujo debe activarse antes de invocar un LLM generativo mas costoso.
- Extraccion de decisiones estructuradas en formularios o encuestas: conversion de respuestas de texto libre en opciones cerradas con probabilidad asociada.

## Benchmarks y rendimiento

La model card proporciona una medida propia denominada Proxy Full (0,6 x dominios vistos + 0,4 x dominios nuevos sobre conjuntos reservados de 600 preguntas por conjunto, corregida por azar). No es el Decision Index oficial.

| Pesos | Tamano | Proxy Full | Tiempo de peticion |
|---|---:|---:|---:|
| 4-bit (este repo) | 1,06 GB | 74,29 | 447 ms |
| BF16 (comparacion) | no disponible | 75,82 | no disponible |

El tiempo de peticion es la mediana para una peticion a la vez en un MacBook Air M4 (24 GB). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,06 GB para los pesos 4-bit, mas overhead del runtime MLX.
- Hardware objetivo: Apple Silicon (el formato MLX esta disenado para chips M-series); probado en MacBook Air M4 con 24 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a este repo MLX; para CUDA se remite a la version GGUF o BF16.
- Cabe en cualquier Mac con Apple Silicon y memoria unificada suficiente (holgadamente en equipos de 8 GB o mas).
- Opciones de despliegue: servidor propio `python -m turion_jev.serve --backend mlx`; `mlx_lm.load` puede leer los pesos, pero no produce la respuesta correcta por si solo. Para llama.cpp, usar el repo GGUF; para transformers/vLLM, el repo BF16.
- Latencia: mediana de 447 ms por peticion en MacBook Air M4; con cache compartida, una peticion de ocho preguntas sobre 1.300 tokens se reduce de 6,7 s a 3,8 s (dato del modelo 0.8B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turion Jev 2B MLX 4-bit | 1,88 B | no disponible | Modelo de decision (clasificacion probabilistica) | Apache-2.0 | Hugging Face (MLX, GGUF, BF16) |
| Turion Jev 2B (BF16) | 1,88 B | no disponible | Modelo de decision | Apache-2.0 | Hugging Face |
| Turion Jev 0.8B | no disponible (citado en model card) | no disponible | Modelo de decision | no disponible | Hugging Face (coleccion Turion Jev) |

No se dispone de datos de benchmarks comparativos con modelos de clasificacion de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: no debe usarse como LLM conversacional ni de chat.
- Una llamada de tipo chat completion muestrearia un unico token y perderia las probabilidades; es necesario usar el paquete `turion_jev` y los ficheros de configuracion.
- Proxy Full es una medida propia del autor, no el Decision Index oficial, por lo que no es directamente comparable con metricas externas.
- La cuantizacion 4-bit introduce una perdida de calidad respecto a BF16 (74,29 frente a 75,82 en Proxy Full).
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingue.
- Longitud de contexto no disponible: el rendimiento con entradas muy largas no esta documentado.
- Riesgo de calibracion: las probabilidades dependen de `calibration.json` y de la temperatura por tipo de pregunta; cambios en el prompt pueden alterar los resultados.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse los ficheros `LICENSE` y `NOTICE`.
- El repo MLX esta orientado a Apple Silicon; en otras plataformas debe usarse la version GGUF o BF16.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turion-ai/turion-jev-2b-MLX-4bit
- Modelo base BF16: https://huggingface.co/turion-ai/turion-jev-2b
- Version GGUF: https://huggingface.co/turion-ai/turion-jev-2b-GGUF
- Coleccion de todos los tamanos: https://huggingface.co/collections/turion-ai/turion-jev
