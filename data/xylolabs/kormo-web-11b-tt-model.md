# Xylolabs/KORMo-Web-11B-tt-model

## Resumen

KORMo-Web-11B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo KORMo-VL/KORMo-Web-11B sobre un chip Blackhole P150 de Tenstorrent, usando el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, con un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es un bundle de inferencia con pesos cuantizados en bfp8 (13,27 GB) que se cargan desde el repositorio Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix.

El modelo subyacente, KORMo-Web-11B, es un modelo de 11.000 millones de parametros orientado a acciones de navegador (web agents), con arquitectura basada en LLaVA-OneVision y una torre de vision SigLIP que en esta variante no se carga. La ficha es relevante porque documenta una ruta de despliegue alternativa al ecosistema GPU habitual: hardware de Tenstorrent, cuantizacion bfp8 y un servidor compatible con OpenAI, con restricciones concretas (una sola peticion simultanea, contexto de 4224 tokens, solo texto).

Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., con licencia Apache-2.0 tanto para los scripts como para los pesos heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo LLaVA-OneVision (torre de vision SigLIP + proyector + LLM); en este bundle solo se carga la parte de texto |
| Parametros totales | 11B (segun el nombre del modelo base; no se detalla el desglose en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (formato empaquetado `bfp8-packed/`, 13,27 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos bajo la licencia de KORMo-VL/KORMo-Web-11B, tambien Apache-2.0 |
| Formato de pesos | bfp8 empaquetado para Tenstorrent (`bfp8-packed/`), cargado via tt-model-manager; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base KORMo-Web-11B sigue la arquitectura LLaVA-OneVision, que combina una torre de vision SigLIP con un proyector y un modelo de lenguaje de 11.000 millones de parametros. En esta variante para Tenstorrent, la torre de vision y el proyector estan presentes en los pesos pero no se cargan, de modo que la inferencia es exclusivamente de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Lo unico que indica la model card es que KORMo-Web esta entrenado para acciones de navegador (browser actions), lo que condiciona su comportamiento: si se le ofrece otra herramienta, puede seguir respondiendo con una llamada `click`, tal como hace el modelo original. La innovacion tecnica destacable de este bundle es el propio pipeline de despliegue: cuantizacion bfp8 para Tensix, kernels compilados en TT-NN y un servidor HTTP compatible con OpenAI gestionado por tt-model-manager.

## Capacidades

- Generacion de texto conversacional en formato chat (el pipeline declarado es text-generation).
- Ejecucion de acciones de navegador: el modelo esta entrenado para emitir llamadas de tipo `click` y otras acciones web.
- Soporte de tool calling en el sentido de que puede emitir llamadas a herramientas, aunque con el sesgo hacia acciones de navegador descrito en la model card.
- Razonamiento multi-paso orientado a tareas de agente web, heredado del entrenamiento del modelo base.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Vision: no disponible en este bundle, aunque los pesos contienen la torre SigLIP y el proyector, no se cargan.
- Modo thinking: no disponible.
- Audio: no disponible.

## Casos de uso

- Automatizacion de tareas de navegador en entornos controlados: el modelo esta entrenado especificamente para emitir acciones web, por lo que puede integrarse en un bucle de agente que reciba el estado de la pagina y devuelva la siguiente accion (`click`, etc.). Es adecuado porque su entrenamiento esta alineado con esa tarea, aunque conviene validar que no emita `click` cuando se le pide otra herramienta.
- Servidor de chat compatible con OpenAI en hardware Tenstorrent: el bundle expone un endpoint HTTP compatible con la API de OpenAI, lo que permite sustituir un backend GPU por un Blackhole P150 en prototipos y pruebas de integracion sin cambiar el codigo cliente.
- Evaluacion de hardware alternativo: util para equipos que quieren medir latencia, throughput y consumo de un modelo de 11B en un chip Blackhole P150 frente a una GPU, con una carga de trabajo real de generacion de texto.
- Procesamiento de texto por lotes con contexto moderado: con 4224 tokens de contexto y una sola peticion simultanea (`max_num_seqs = 1`), encaja en tareas secuenciales de resumen, clasificacion o extraccion sobre documentos cortos donde no se requiere concurrencia.
- Demostraciones y pruebas de concepto de agentes web: al ser un proyecto comunitario con licencia Apache-2.0, se puede usar en demos internas de automatizacion de navegador sin coste de licencia.
- Integracion en pipelines de CI para validar despliegues en Tenstorrent: los comandos `tt-model pull`, `serve`, `check` y `stop` permiten automatizar la verificacion de que el bundle arranca y responde correctamente en un entorno Linux x86_64 con TT-KMD >= 2.11.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix para mediciones de rendimiento e informes de precision, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM equivalente: los pesos en bfp8 ocupan 13,27 GB, que deben caber en la memoria del chip Blackhole P150 utilizado.
- GPU recomendadas: no aplica; el bundle esta disenado para 1 chip Blackhole P150 de Tenstorrent, no para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible; no se contempla ejecucion en RTX 4090 u otras GPU consumer.
- Requisitos de sistema: Linux x86_64, Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (instalado por `install.sh` si es necesario) y tt-model-manager.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI en el puerto 20000; se menciona vLLM en los tags, pero el procedimiento documentado es tt-model.
- Latencia y throughput: no se publican cifras. Se indica que el primer arranque tardo 6 minutos tras la descarga en 4 nucleos de un Ryzen 9 9950X porque compila los kernels TT-NN, y el siguiente arranque tardo 3 minutos. El servidor admite `max_num_seqs = 1`, es decir, una peticion simultanea.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de este bundle, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| KORMo-Web-11B-tt-model (este) | 11B | 4224 tokens | Apache-2.0 | 1x Blackhole P150 | Solo texto, bfp8, 1 peticion simultanea |
| KORMo-VL/KORMo-Web-11B (base) | 11B | no disponible | Apache-2.0 | GPU (no especificado) | Multimodal con torre SigLIP activa |
| Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix | 11B | no disponible | Apache-2.0 | 1x Blackhole P150 | Repositorio de pesos referenciado por este bundle |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria (agentes web de 11B) con datos verificables.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`): no es adecuado para cargas concurrentes en produccion.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`), inferior al de muchos modelos de 11B actuales.
- Solo texto: la torre de vision SigLIP y el proyector no se cargan, pese a estar en los pesos.
- Sesgo de accion: al estar entrenado en acciones de navegador, si se le ofrece otra herramienta puede seguir respondiendo con una llamada `click`, como advierte la model card.
- Arranque lento: 6 minutos en el primer lanzamiento por compilacion de kernels TT-NN y 3 minutos en lanzamientos posteriores, medido en 4 nucleos de un Ryzen 9 9950X.
- Dependencia de hardware especifico: requiere Blackhole P150, TT-KMD >= 2.11 y ttnn 0.83.0; no es portable a GPU sin recompilar o reconvertir.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento multilingue.
- Riesgo de alucinacion: no hay datos publicados de evaluacion de fidelidad; como modelo de 11B sin benchmarks disponibles, conviene validar en el caso de uso concreto.
- Licencia: scripts y pesos bajo Apache-2.0, lo que permite uso comercial, pero el proyecto es comunitario e independiente, no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sin descargas ni likes registrados en el momento de la consulta: ecosistema de soporte limitado.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/KORMo-Web-11B-tt-model
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Pesos para Tenstorrent: https://huggingface.co/Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets e informacion relacionada): https://github.com/XylolabsInc/tensix-bfp-gptq
