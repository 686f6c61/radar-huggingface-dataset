# Xylolabs/Spark-X2.6-4B-Base-tt-model

## Resumen

Spark-X2.6-4B-Base-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de texto XHToken/Spark-X2.6-4B-Base sobre un chip Tenstorrent Blackhole P150. No es un modelo entrenado desde cero: es una bundle de inferencia (scripts, manifiesto y pesos en formato bfp8) orientada a un acelerador específico, servida mediante un servidor HTTP compatible con la API de OpenAI sobre `ttnn==0.83.0`.

El modelo base tiene 4B parámetros, es de tipo text-generation y sin plantilla de chat (es un modelo pretrained). La relevancia de esta ficha reside en que documenta una alternativa de inferencia sobre hardware no-GPU (Tenstorrent Blackhole), con métricas medidas en un QuietBox 2 (4x Blackhole p300c, 180 W TDP): TTFT de 129,2 ms, throughput de generación de 45,42 tok/s y 1,206 J/token para ISL 512 / OSL 128 con un usuario.

La licencia es Apache-2.0 tanto para los scripts del bundle como para los pesos heredados del modelo base. El proyecto es una iniciativa comunitaria independiente y no está afiliada, respaldada ni patrocinada por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (pesos del bundle, 8,91 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y pesos) |
| Formato de pesos | bfp8 (carpeta `bfp8/`, revision `b58a1ec74275`), cargados en Tenstorrent Tensix |

## Arquitectura y entrenamiento

El modelo base es XHToken/Spark-X2.6-4B-Base, un modelo de generacion de texto de 4B parametros. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si la arquitectura es un transformer denso clasico o una variante con atencion lineal u otras innovaciones.

El paquete tt-model de Xylolabs añade la capa de ejecucion sobre hardware Tenstorrent: utiliza `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`), con `ttnn==0.83.0`. Los pesos se cargan desde Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix en formato bfp8 (8,91 GB). El servidor expone una API compatible con OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`. En el primer arranque se compilan kernels TT-NN por longitud de prompt en `.tt-cache`.

## Capacidades

- Generacion de texto autoregresiva en modo completado (`/v1/completions`), ya que el modelo base no incluye plantilla de chat.
- Modo "thinking" opcional: desactivado por defecto, se activa con `"chat_template_kwargs": {"enable_thinking": true}` en la peticion (etiquetas think).
- Soporte de tool calls: el changelog del 2026-12-30 indica que los tool calls conservan los tipos de argumento.
- Soporte de streaming con listas y ocultacion de stop strings (segun el mismo changelog).
- Compatibilidad con servidor HTTP OpenAI-compatible, lo que facilita la integracion con clientes existentes.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole P150: despliegue de un modelo de 4B en un chip no-GPU cuando se quiere evitar el consumo de una GPU dedicada, con un perfil medido de 58,2 W y 1,206 J/token en ISL 512 / OSL 128.
- Prototipado de aplicaciones LLM con API OpenAI-compatible: usar `/v1/completions` con el servidor `tt-model serve` para validar prompts y flujos antes de migrar a otro backend.
- Generacion de texto en entornos de borde o laboratorio con presupuesto energetico ajustado: el perfil de 58,2 W en P150 encaja en despliegues donde el consumo por token es un criterio de seleccion.
- Evaluacion comparativa de cuantizacion bfp8: el bundle permite medir divergencia KL y accuracy frente al modelo base (referenciados en el repositorio de pesos) para decidir si bfp8 es aceptable en una tarea concreta.
- Automatizacion con tool calls en pipelines internos: el soporte de tool calls con tipos de argumento preservados permite encadenar acciones estructuradas desde un agente sencillo sobre el servidor HTTP.
- Flujos de continuacion de texto sin chat: al ser un modelo base sin plantilla de chat, es adecuado para tareas de completado (autocompletado de documentos, generacion de secuencias, relleno de plantillas) donde no se requiere formato conversacional.
- Banco de pruebas de kernels TT-NN: la cache `.tt-cache` y la compilacion por longitud de prompt permiten estudiar el coste de compilacion y reutilizacion en cargas repetitivas.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2, 4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 129,2 | 3.963,7 | 45,42 | 58,2 | 1,206 | 1 chip bfp8 (d4096: 43,73) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix para divergencia KL y accuracy de respuesta.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole P150 (1 chip), Linux x86_64, TT-KMD >= 2.11.
- VRAM equivalente: los pesos bfp8 ocupan 8,91 GB; la memoria real se asigna en el chip Blackhole, no en VRAM de GPU.
- GPU consumer: no aplica; este bundle esta disenado para aceleradores Tenstorrent. El modelo base XHToken/Spark-X2.6-4B-Base podria ejecutarse en GPU con otras herramientas, pero no se proporcionan datos al respecto.
- Despliegue: `tt-model` (tt-model-manager), con servidor HTTP OpenAI-compatible; se menciona vLLM en los tags, pero el flujo documentado es `tt-model pull` / `tt-model serve`. No se documenta soporte de llama.cpp ni Ollama.
- Compilacion: requiere SFPI 7.96.0 en el venv del bundle (lo aprovisiona `install.sh`).
- Latencia y throughput medidos: TTFT 129,2 ms, prefill 3.963,7 tok/s, generacion 45,42 tok/s con 1 usuario, ISL 512, OSL 128.
- Consumo: 58,2 W y 1,206 J/token en el perfil p150.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de 4B ni con otras implementaciones sobre Tenstorrent en la informacion proporcionada. La comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-tt-model | 4B | 4224 | apache-2.0 | Blackhole P150 | Bundle en Hugging Face |
| Alternativas 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: las respuestas no siguen un formato conversacional; usar `/v1/completions` para continuacion cruda.
- Servidor limitado a una sola secuencia (`max_num_seqs = 1`): no apto para alta concurrencia sin cambios en el despliegue.
- Contexto maximo de 4224 tokens: insuficiente para tareas que requieran ventanas mas largas.
- Respuestas pueden contener un token de control suelto (por ejemplo, el token de inicio de secuencia) hasta la siguiente build.
- Dependencia de hardware muy especifica (Blackhole P150, TT-KMD >= 2.11, Linux x86_64) y de versiones fijadas de dependencias (`ttnn==0.83.0`, SFPI 7.96.0): actualizaciones pueden romper la compatibilidad.
- La primera ejecucion compila kernels por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.
- Idiomas soportados no especificados; el comportamiento multilingue del modelo base no esta documentado en esta ficha.
- Sesgos y riesgo de alucinacion del modelo base: no se detallan en la informacion disponible; se recomienda validar en la tarea concreta y revisar las metricas de divergencia KL y accuracy referenciadas en el repo de pesos.
- Proyecto comunitario independiente: no cuenta con soporte oficial de Tenstorrent Inc. pese a usar sus marcas y hardware.
- Numero de descargas y likes en Zero en el momento de la consulta; se trata de un artefacto reciente (creado el 2026-12-21).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-tt-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-tt-model/
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
