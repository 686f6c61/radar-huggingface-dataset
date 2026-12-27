# Xylolabs/gemma-4-E4B-it-tt-model

## Resumen

`Xylolabs/gemma-4-E4B-it-tt-model` es un paquete de despliegue publicado por Xylolabs que permite servir `google/gemma-4-E4B-it`, un modelo instructivo de generacion de texto, sobre un unico chip Blackhole de Tenstorrent. No es un modelo entrenado desde cero: agrupa los pesos cuantizados en formato `bfp8-packed/` procedentes del repositorio `Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix` junto con la configuracion necesaria para exponer un endpoint de chat compatible con generacion de texto.

La relevancia practica del paquete es que traslada un modelo instructivo de la familia Gemma 4 al ecosistema de aceleradores Tenstorrent mediante `tt-model-manager`, un stack de codigo abierto que instala TT-NN 0.83.0 y SFPI 7.96.0 y ejecuta la inferencia con `tensix-runner` y `tensix-kernels`. El endpoint acepta mensajes de texto y genera una respuesta cada vez utilizando la plantilla de chat de Gemma.

El repositorio tiene traccion baja en el momento de la ficha (0 descargas y 0 likes) y se publica con licencia Apache-2.0. La informacion disponible no detalla arquitectura interna, numero de parametros, longitud de contexto ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E4B-it`; el paquete TT no detalla la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (`bfp8-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | paquete TT (`bfp8-packed/`), gestionado por `tt-model-manager` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni sus datos de entrenamiento. Se sabe que deriva de `google/gemma-4-E4B-it` (etiqueta `base_model:google/gemma-4-E4B-it` y `base_model:finetune:google/gemma-4-E4B-it`) y que el paquete distribuye pesos en precision bfp8 generados para el acelerador Tensix de Blackhole. No consta si hubo un ajuste fino posterior por parte de Xylolabs ni que datos, etapas de RLHF o DPO se emplearon.

El elemento tecnico diferencial esta en la capa de ejecucion, no en el propio modelo: el paquete se sirve con `tt-model-manager` sobre x86-64 Linux y un chip Blackhole, instala TT-NN 0.83.0 y SFPI 7.96.0, y utiliza `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`. El endpoint genera una respuesta por vez con la plantilla de chat de Gemma. El changelog de 2026-12-27 anade soporte para resultados de herramientas en el formato propio del modelo, errores claros ante peticiones invalidas y conservacion de las etiquetas de herramienta en las respuestas.

## Capacidades

- Generacion de texto conversacional a traves de un endpoint HTTP servido por `tt-model` (`tt-model serve ... --port 20000`).
- Uso de la plantilla de chat de Gemma para estructurar conversaciones de usuario y asistente.
- Soporte parcial de herramientas: la model card menciona resultados de herramientas en el formato del modelo y etiquetas de herramienta en las respuestas, junto con una comprobacion `tt-model check --no-tools` que desactiva las herramientas.
- Comprobacion rapida de inferencia mediante `tt-model check --no-tools "What is 17 * 24?"`.
- Razonamiento aritmetico basico verificable en la guia de inicio.
- Generacion de una respuesta cada vez; no se documenta procesamiento por lotes ni streaming.
- Capacidades de vision, audio, agentes multi-paso o modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un chatbot de texto sobre hardware Tenstorrent: el paquete permite levantar un endpoint de chat con dos comandos (`tt-model pull` y `tt-model serve`) en una maquina x86-64 Linux con un chip Blackhole, sin depender de GPUs.
- Laboratorios de investigacion en aceleradores alternativos: sirve para evaluar el rendimiento y la precision de la inferencia en bfp8 sobre Tensix frente a GPUs convencionales con el mismo modelo base.
- Prototipos de asistentes conversacionales con plantilla de chat de Gemma: el endpoint aplica dicha plantilla, lo que facilita integrar el modelo en interfaces de chat existentes que ya hablan el formato de Gemma.
- Pruebas de integracion de tool calling: la version del 2026-12-27 gestiona resultados de herramientas en el formato del modelo y conserva las etiquetas de herramienta en las respuestas, lo que permite validar flujos de funcionamiento con herramientas antes de llevarlos a produccion.
- Validacion de pipelines de despliegue de modelos: `tt-model-manager` actua como gestor de catalogo y cache (`tt-model-cache`, `tt-model-catalog`), por lo que el paquete puede usarse para probar flujos de aprovisionamiento de modelos en entornos con hardware Tenstorrent.
- Docencia y demostraciones de inferencia en hardware no GPU: un equipo con un unico chip Blackhole y el prompt de inicio rapido permite mostrar un modelo instructivo funcional en clase o en talleres, con comprobaciones simples como la multiplicacion 17 x 24.
- Banco de pruebas de cuantizacion bfp8: comparar las respuestas del paquete bfp8 con las del modelo base para medir la degradacion introducida por la cuantizacion en tareas de chat y aritmetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: un unico chip Tenstorrent Blackhole (etiquetas `blackhole`, `quietbox2`, `p150`; la card indica "on one Blackhole chip").
- CPU y sistema operativo: x86-64 con Linux; `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- VRAM o memoria del acelerador estimada: no disponible (la card no publica cifras de memoria).
- GPU compatibles: no aplica; el paquete esta orientado explicitamente a Blackhole y no documenta ejecucion en GPU convencionales.
- Despliegue: `tt-model-manager` (`tt-model pull Xylolabs/gemma-4-E4B-it-tt-model --with-weights` y `tt-model serve Xylolabs/gemma-4-E4B-it-tt-model --port 20000`), con `tensix-runner` y `tensix-kernels` como componentes de ejecucion.
- Latencia y throughput: no disponibles; la card solo indica que se genera una respuesta cada vez.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Prestacion de pesos: el paquete referencia `bfp8-packed/` en `Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix` en el commit `bf3441b7c57c9be35f4f87e34b40f342d30931e2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acelerador objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-tt-model | no disponible | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | GPU convencional | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Blackhole | no disponible en la informacion proporcionada | Hugging Face (origen de los pesos bfp8) |

La informacion disponible no permite establecer comparativas cuantitativas con alternativas de la misma categoria, ya que no se publican parametros, contexto ni resultados de evaluacion para ninguno de los tres repositorios citados.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Existe riesgo de alucinacion propio de un modelo generativo de texto; no se publican tasas de error ni evaluaciones de fidelidad factual.
- La longitud de contexto no esta indicada, por lo que no se puede garantizar el manejo de conversaciones largas.
- El endpoint genera una respuesta cada vez, lo que limita el throughput en cargas concurrentes.
- El paquete solo esta documentado para x86-64 Linux con un chip Blackhole; no hay instrucciones para GPU, Apple Silicon u otros aceleradores.
- El soporte de herramientas se describe de forma limitada (formato de resultados de herramienta y conservacion de etiquetas); no se detalla el esquema de llamadas a funciones ni su fiabilidad.
- Licencia Apache-2.0 indicada tanto para el codigo del bundle como para los pesos; conviene verificar las condiciones del modelo base `google/gemma-4-E4B-it` antes de un uso comercial, ya que en esta ficha no se detallan.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y sus marcas se citan solo como referencia.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha; la validacion externa es escasa.
- El changelog del 2026-12-27 indica que hay que volver a descargar el paquete para obtener las correcciones de formato de herramientas y de errores; las copias anteriores pueden comportarse de forma distinta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pesos bfp8 de origen: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix/tree/bf3441b7c57c9be35f4f87e34b40f342d30931e2/bfp8-packed
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
