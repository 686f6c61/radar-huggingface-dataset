# Xylolabs/KORMo-Web-11B-tt-model

## Resumen

KORMo-Web-11B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo KORMo-VL/KORMo-Web-11B (11B parametros, orientado a acciones de navegador web) sobre un solo chip Tenstorrent Blackhole P150. El bundle incluye scripts, manifiesto y kernel compilados para el stack TT-NN (ttnn 0.83.0) y expone un servidor HTTP compatible con la API de OpenAI a traves de tensix-runner y tensix-kernels.

El modelo base es un finetune de la familia KORMo-Web, con arquitectura derivada de LLaVA-OneVision (segun los tags del repositorio) y entrenado para generar acciones de navegador (clicks, interacciones). Esta variante concreta solo carga la parte de texto: la torre de vision SigLIP y el proyector presentes en los pesos no se cargan, por lo que el endpoint resultante es unicamente de chat de texto.

Su relevancia es practica: demuestra que un modelo de 11B cuantizado a bfp8 (13,27 GB empaquetados) puede servirse en hardware no-GPU de Tenstorrent con una interfaz compatible con OpenAI, lo que facilita integrarlo en pipelines existentes. El modelo se publico el 22 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de LLaVA-OneVision (transformer; el tag llava_onevision aparece en el repositorio), ejecutada sobre TT-NN |
| Parametros totales | 11B (segun el nombre del modelo base KORMo-Web-11B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8 empaquetado (bfp8-packed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto; pesos sujetos a la licencia de KORMo-VL/KORMo-Web-11B, tambien apache-2.0) |
| Formato de pesos | bfp8-packed (13,27 GB), cargados desde Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base es KORMo-VL/KORMo-Web-11B, un finetune de 11B parametros cuya arquitectura sigue la linea de LLaVA-OneVision, combinando un codificador visual SigLIP con un LLM. En esta variante de despliegue, la torre de vision y el proyector se descartan en tiempo de carga, de modo que solo opera el componente de lenguaje. La ejecucion se realiza sobre TT-NN 0.83.0 con kernels Tensix compilados para un chip Blackhole P150, a traves del runtime tensix-runner y del conjunto de kernels tensix-kernels (commits fijados en install.sh).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento. El modelo base esta orientado a tareas de navegador web (generacion de acciones como click) y es un finetune del modelo original, segun los metadatos de base_model. La innovacion principal de este repositorio concreto no esta en el modelo sino en el empaquetado: una cuantizacion bfp8 empaquetada que reduce el peso a 13,27 GB y un servidor HTTP compatible con OpenAI listo para ejecutarse con tt-model.

## Capacidades

- Generacion de texto y conversacion en formato chat.
- Generacion de acciones de navegador web (el modelo base esta entrenado para emitir llamadas tipo `click`).
- Soporte de tool calling: si se le ofrece otra herramienta, puede seguir respondiendo con una llamada `click` como hace el modelo upstream, por lo que el soporte de herramientas arbitrarias no esta garantizado.
- Servidor HTTP compatible con OpenAI (endpoint de chat completions).
- Capacidades multilingues: no disponibles en la documentacion.
- Vision: no disponible en esta variante, ya que la torre SigLIP y el proyector no se cargan.
- No se documentan modos de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Automatizacion de navegador web: el modelo puede emitir acciones de tipo `click` para pilotar un navegador en tareas de scraping o rellenado de formularios; es el proposito original del modelo base.
- Prototipado en hardware Tenstorrent: uso del bundle para validar flujos de despliegue en Blackhole P150 sin depender de GPUs NVIDIA, con una API compatible con OpenAI que simplifica la integracion.
- Evaluacion de cuantizacion bfp8: comparar la calidad de salida del modelo de 11B cuantizado a bfp8 frente al modelo base en tareas de texto, para decidir si la perdida de precision es aceptable.
- Chat de texto autoalojado en entornos con requisitos de hardware especificos: el servidor de una sola peticion (max_num_seqs = 1) encaja en escenarios de baja concurrencia con un unico usuario o tarea.
- Generacion asistida en pipelines internos de baja latencia: al ejecutarse localmente y con contexto de 4224 tokens, puede usarse para tareas cortas de generacion o reescritura de texto dentro de un flujo automatizado.
- Investigacion sobre inferencia en aceleradores no-GPU: el repositorio sirve como referencia reproducible (commits fijados en install.sh) para estudiar el rendimiento de TT-NN y Tensix en modelos de 11B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha de Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix para mediciones de rendimiento y precisión.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole P150; no se contempla ejecucion en GPU.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager (tt-model).
- Peso en disco/memoria: 13,27 GB en formato bfp8-packed.
- Tiempo de arranque: la primera ejecucion tardo 6 minutos en 4 nucleos de un Ryzen 9 9950X por la compilacion de los kernels TT-NN; la segunda tardio 3 minutos.
- Opciones de despliegue: tt-model pull y tt-model serve (con --with-weights y --port 20000), con servidor HTTP compatible con OpenAI.
- Concurrencia: max_num_seqs = 1, es decir, una sola peticion simultanea; max_model_len = 4224.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria en hardware Tenstorrent ni en el mismo rango de 11B orientados a acciones de navegador.

## Limitaciones y advertencias

- Servidor de una sola peticion: max_num_seqs = 1 impide atender peticiones concurrentes; no es adecuado para cargas de produccion con varios usuarios.
- Solo texto: la torre de vision SigLIP y el proyector no se cargan, por lo que no se pueden realizar tareas multimodales pese a que el modelo base las soporta.
- Sesgo hacia acciones de navegador: si se le ofrece otra herramienta, puede seguir respondiendo con una llamada `click`, igual que el modelo upstream.
- Contexto reducido a 4224 tokens en este despliegue.
- Idiomas soportados no documentados; no se garantiza el comportamiento multilingue.
- Riesgo de alucinacion: no se documenta; al tratarse de un modelo orientado a acciones, conviene validar las llamadas generadas antes de ejecutarlas.
- Licencia: scripts y manifiesto bajo Apache-2.0 (Copyright 2026 Jiyong Youn y Xylolabs Inc.); los pesos siguen la licencia de KORMo-VL/KORMo-Web-11B (apache-2.0). Conviene revisar la ficha del modelo base antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Primera ejecucion lenta: la compilacion de kernels TT-NN anade varios minutos de espera.
- Vacio de validacion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye benchmarks propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-tt-model
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Pesos para Tenstorrent: https://huggingface.co/Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de referencia tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
