# Xylolabs/ETA0-27B-tt-model

## Resumen

ETA0-27B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo OpenMOSS-Team/ETA0-27B (27.000 millones de parametros) sobre aceleradores Tenstorrent Blackhole, en concreto un chip P150. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en bfp4-packed (18,41 GB) orientado a `ttnn==0.83.0`, con un servidor HTTP compatible con OpenAI y soporte de tool calling.

El problema que resuelve es la puesta en marcha reproducible de un modelo de 27B en hardware que no es GPU convencional, mediante el gestor `tt-model` de Tenstorrent, los runtimes `tensix-runner` y `tensix-kernels` de Xylolabs y un flujo de instalacion de un solo comando. Es relevante porque muestra inferencia de un modelo grande en silicio RISC-V/Tensix con un perfil de consumo moderado (77,8 W medidos en un chip, 261,0 W en cuatro chips).

La ficha cubre el modelo tal como se distribuye en este bundle: cuantizacion bfp4, ventana de servicio limitada a 4224 tokens, una sola peticion concurrente y solo texto en el endpoint HTTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de texto, segun pipeline_tag text-generation; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.000 millones (indicados en el nombre ETA0-27B; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens en el servidor del bundle (`max_model_len = 4224`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp4 (formato block floating point de 4 bits, empaquetado como `bfp4-packed`, 18,41 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el bundle y para los pesos del modelo base |
| Formato de pesos | bfp4-packed (formato propio para Tenstorrent); pesos cargados desde Xylolabs/ETA0-27B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base OpenMOSS-Team/ETA0-27B: no se detalla si emplea atencion estandar, capas lineales o una combinacion, ni el numero de capas, dimension de ocultos o cabezas de atencion. La unica referencia de dimension que aparece es d4096, asociada a mediciones de rendimiento del bundle, no a la arquitectura completa.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si documenta el bundle es la innovacion de despliegue: conversion de los pesos a bfp4-packed para el formato Tensix de Blackhole, compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`, y ejecucion mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`. La decodificacion no usa tecnicas especulativas declaradas.

## Capacidades

- Generacion de texto autoregresiva con conversacion multi-turno dentro de la ventana de 4224 tokens.
- Modo de razonamiento (thinking) desactivado por defecto; se activa con `"chat_template_kwargs": {"enable_thinking": true}` en la peticion. La model card gestiona etiquetas think en la plantilla.
- Tool calling y function calling: el bundle incluye una comprobacion especifica (`tt-model check --tools`) y, desde el cambio del 27 de diciembre de 2026, devuelve los resultados de herramientas en el formato nativo del modelo y conserva las etiquetas de herramientas en las respuestas.
- Servidor HTTP compatible con OpenAI, consumible por clientes y agentes que hablen el protocolo de chat completions.
- Integracion con agentes de programacion via el flujo de `tt-model` (`pull`, `serve`, `check`, `stop`).
- Capacidades multilingues: no disponible.
- Vision y audio: el modelo base los soporta segun la propia model card, pero este bundle solo enruta texto por el endpoint HTTP; las entradas de imagen y audio no estan disponibles.

## Casos de uso

- Inferencia local en soberania de hardware no-GPU: desplegar un modelo de 27B en un nodo Blackhole P150 dentro de una infraestructura propia, sin depender de CUDA ni de GPUs de terceros, usando el servidor compatible con OpenAI para puntos de integracion ya existentes.
- Prototipado de agentes de codigo en banco de pruebas: el flujo `tt-model` mas el prompt para agentes de programacion permite levantar el endpoint y validar tool calling de extremo a extremo antes de pasar a otro backend.
- Asistentes de chat internos con demanda baja: con `max_num_seqs = 1` el bundle encaja en escenarios de un solo usuario o una sola peticion simultanea, como herramientas internas de consulta o documentacion asistida.
- Evaluacion comparativa de cuantizacion: el bundle referencia metricas de divergencia KL y precision de comprobacion de respuestas en el repositorio de pesos, lo que permite medir el impacto de bfp4 frente a los pesos originales en tareas controladas.
- Razado (reasoning) con activacion explicita: para tareas de analisis puntual se puede activar el modo thinking por peticion sin pagar su coste en el trafico interactivo por defecto, manteniendo el modo desactivado en el resto.
- Investigacion en compilacion de kernels: el perfilado de TTFT, pp (prefill) y tg (decodificacion) por longitud de prompt sirve para estudiar el efecto de la cache `.tt-cache` y la escalabilidad de 1 a 2 y 4 chips.
- Despliegue en QuietBox 2: entorno de 4 chips p300c con 180 W TDP por chip, adecuado para laboratorios que necesitan capacidad de 27B con margen de consumo limitado frente a un servidor GPU equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas disponibles son de servicio, medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`) con ISL 512 y OSL 128 y 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 508,4 | 1.007,0 | 21,13 | 77,8 | 3,593 | bfp4-packed; d4096: 20,68 tg |
| p300 | 2 | 322,0 | 1.590,1 | 31,64 | 141,7 | 4,254 | bfp4-packed; d4096: 31,15 tg |
| p300x2 | 4 | 235,5 | 2.173,8 | 48,73 | 261,0 | 5,015 | bfp4-packed; d4096: 48,01 tg |

La escala de 1 a 4 chips mejora el throughput de decodificacion de 21,13 a 48,73 tok/s (2,31x) y reduce el TTFT de 508,4 a 235,5 ms (2,16x), con un coste energetico por token que pasa de 3,593 a 5,015 J/tok.

## Requisitos de hardware

- Acelerador: Blackhole P150 (1 chip) como minimo; configuraciones validadas de 2 chips (p300) y 4 chips (p300x2 / QuietBox 2).
- Memoria de pesos: 18,41 GB en bfp4-packed para el modelo completo, que deben caber en la memoria del o los chips Blackhole utilizados.
- Consumo: 77,8 W medidos en el perfil p150, 141,7 W en p300 y 261,0 W en p300x2; TDP de referencia de los chips p300c en QuietBox 2: 180 W.
- Compatibilidad con GPU de consumo: no aplica; este bundle esta construido para Tenstorrent Blackhole, no para CUDA.
- Software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model` (tt-model-manager), SFPI 7.96.0 (se instala en el entorno virtual del bundle si falta), ademas de `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`.
- Despliegue: `tt-model pull Xylolabs/ETA0-27B-tt-model --with-weights`, `tt-model serve ... --port 20000`; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI. La etiqueta vllm aparece en los tags del repositorio, pero el servidor del bundle es el de `tt-model`.
- Latencia y throughput: TTFT de 235,5 a 508,4 ms y 21,13 a 48,73 tok/s de decodificacion segun el numero de chips, con ISL 512 y OSL 128.
- Primera ejecucion: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia al primer lanzamiento de cada longitud nueva.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (mismo tamano, misma tarea o mismo hardware), por lo que la comparativa sustantiva se considera no disponible. La unica comparacion directa documentada es interna al propio bundle, entre el modelo base y su cuantizacion bfp4, y entre las configuraciones de 1, 2 y 4 chips recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`) y longitud maxima de modelo de 4224 tokens: no apto para carga concurrente ni para contextos largos.
- Solo texto en el endpoint HTTP; las capacidades de imagen y audio del modelo base no estan disponibles en este bundle.
- La cuantizacion bfp4 introduce perdida de precision frente a los pesos originales; el autor remite a metricas de divergencia KL y precision de comprobacion de respuestas en el repositorio de pesos, que no se detallan aqui.
- Compilacion de kernels por longitud de prompt en `.tt-cache` en el primer lanzamiento, con impacto en la latencia inicial.
- No se documentan idiomas soportados ni evaluaciones de sesgo; riesgo de alucinacion no cuantificado en la informacion disponible.
- Requiere una version concreta de `ttnn` (0.83.0), TT-KMD >= 2.11 y commits fijados de los runtimes: el bundle es sensible a versiones.
- Licencia Apache-2.0 tanto en los scripts del bundle como en los pesos del modelo base, con atribucion a Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; la model card aclara que no hay respaldo de la marca.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026: historial de uso y madurez del bundle muy limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-tt-model
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Pesos cuantizados para Tenstorrent Tensix: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Clon GPTQ para Tensix de Xylolabs (referenciado en los recursos graficos de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
