# Xylolabs/DaisyRose-27B-tt-model

## Resumen

DaisyRose-27B-tt-model es un paquete de despliegue publicado por Xylolabs que adapta el modelo de texto RadixArk/DaisyRose-27B (27.000 millones de parametros) para ejecutarse sobre aceleradores Tenstorrent Blackhole. No es un modelo entrenado desde cero: se trata de un bundle de manifiesto, scripts de instalacion y pesos cuantizados en formato bfp4 que permiten servir el modelo mediante un servidor HTTP compatible con OpenAI sobre la pila TT-NN.

La relevancia de este artefacto es de infraestructura mas que de investigacion: demuestra que un modelo denso de 27B puede servirse en hardware no-GPU (una unica chip Blackhole P150 o configuraciones multi-chip p300 y p300x2) con cuantizacion de 4 bits empaquetada (bfp4-packed, 22,45 GB de pesos) y un consumo medido de 83,7 W en el perfil de un chip. Incluye soporte de tool calling, modo think desactivable por defecto y un flujo de gestion con tt-model.

El modelo base esta liberado bajo licencia Apache-2.0, lo que facilita su uso comercial, aunque la model card no documenta idiomas soportados, arquitectura interna ni datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base RadixArk/DaisyRose-27B; transformer denso presumiblemente, sin detallar en la informacion proporcionada) |
| Parametros totales | 27.000 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens en el servidor de referencia (`max_model_len = 4224`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, empaquetado en `bfp4-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos heredan la licencia de RadixArk/DaisyRose-27B, tambien Apache-2.0) |
| Formato de pesos | Pesos bfp4-packed (repo auxiliar Xylolabs/DaisyRose-27B-Tenstorrent-Tensix, 22,45 GB, revision `e54813924349`); formato nativo del modelo base no disponible |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento de DaisyRose-27B. El bundle documenta unicamente la capa de ejecucion: pesos cargados en bfp4-packed desde el repositorio Xylolabs/DaisyRose-27B-Tenstorrent-Tensix y ejecutados con `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) sobre `ttnn==0.83.0`. La cuantizacion bfp4 corresponde a block floating point de 4 bits, y el repositorio asociado del autor (tensix-bfp-gptq) sugiere un pipeline de cuantizacion GPTQ orientado a bloques para Tensix, aunque no se detallan hiperparametros ni metricas de calibracion en esta ficha.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. El bundle menciona la existencia de datos de divergencia KL y precision de respuesta (answer-check accuracy) en el repositorio de pesos, pero no se incluyen valores. Un detalle operativo relevante es que el modo think de la plantilla de chat esta desactivado por defecto y se activa por peticion con `chat_template_kwargs.enable_thinking = true`; la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con OpenAI (`max_num_seqs = 1`, es decir, una peticion simultanea).
- Modo think opcional por peticion mediante `chat_template_kwargs`, desactivado por defecto.
- Soporte de tool calling / function calling, verificado con `tt-model check --tools`; el changelog indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas, con listas preservadas y ocultacion de cadenas de parada segun el changelog del 30 de diciembre de 2026.
- Inferencia en decodificacion con ventana de hasta 4.224 tokens (`max_model_len = 4224`).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Despliegue gestionado con `tt-model` (pull, serve, check, stop) sobre Linux x86_64 con TT-KMD >= 2.11.

## Casos de uso

- Servicio de chat local sobre hardware Tenstorrent: el bundle expone un endpoint compatible con OpenAI en el puerto indicado (`tt-model serve ... --port 20000`), de modo que un cliente existente puede apuntar a la maquina Blackhole sin cambiar codigo de aplicacion.
- Asistentes de programacion con tool calling: con el soporte verificado de herramientas y la conservacion de tipos de argumentos, el modelo puede invocar funciones estructuradas en flujos de agente locales.
- Razonamiento con modo think activable: en tareas que requieran cadena de razonamiento, el cliente puede activar `enable_thinking` por peticion, evitando el coste de generacion extendida en el resto de trafico.
- Prototipado en entornos con limite de consumo electrico: el perfil de un chip P150 mide 83,7 W con TTFT de 526 ms y 18,08 tokens/s, adecuado para despliegues de escritorio o laboratorio con presupuesto termico reducido.
- Evaluacion de portabilidad de modelos a TT-NN: el paquete sirve como referencia reproducible (commits fijados, version de `ttnn`, artefacto de 22,45 GB) para medir prestaciones de un 27B en Blackhole frente a GPU.
- Banco de pruebas de cuantizacion bfp4: el repositorio de pesos publica (segun la card) datos de divergencia KL y answer-check accuracy, utiles para validar perdida de calidad de la cuantizacion frente al modelo base.
- Inferencia de baja concurrencia en una sola maquina: con `max_num_seqs = 1` y 4.224 tokens de ventana, encaja en tareas secuenciales de resumen o clasificacion ligera sin necesidad de batching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si publica mediciones de rendimiento del despliegue, realizadas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL 512 y OSL 128:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 526,0 | 973,3 | 18,08 | 83,7 | 4,431 | 1 chip, bfp4-packed (d4096: 17,47) |
| p300 | 512 | 128 | 1 | 358,8 | 1.427,2 | 28,51 | 141,9 | 4,761 | 2 chips, bfp4-packed (d4096: 28,07) |
| p300x2 | 512 | 128 | 1 | 244,4 | 2.094,7 | 45,60 | 271,0 | 5,596 | 4 chips, bfp4-packed (d4096: 44,95) |

No se indican resultados del modelo base frente a alternativas, ni metricas de calidad asociadas a la cuantizacion.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole `P150` (1 chip) en la configuracion minima; perfiles documentados con 2 chips (`p300`) y 4 chips (`p300x2`, QuietBox 2).
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11 y el gestor `tt-model` de tenstorrent/tt-model-manager; `install.sh` instala SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- VRAM: no disponible (el despliegue no usa GPU). Los pesos bfp4-packed ocupan 22,45 GB en el repositorio de pesos.
- GPU recomendadas: no aplica; el paquete esta orientado exclusivamente a Blackhole. No se documenta una ruta de ejecucion en GPU para este bundle, por lo que no cabe en GPU de consumo mediante estos scripts.
- Consumo: 83,7 W en P150, 141,9 W en p300 y 271,0 W en p300x2, siempre con un solo usuario concurrente.
- Opciones de despliegue: `tt-model pull/serve/check/stop` con servidor HTTP compatible con OpenAI en el puerto configurado; la etiqueta `vllm` aparece en la metadata del repositorio, aunque la card describe el servidor propio de los scripts. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 526,0 / 358,8 / 244,4 ms y generacion de 18,08 / 28,51 / 45,60 tok/s en p150 / p300 / p300x2 para ISL 512 y OSL 128.
- Coste de arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`; no se publica la duracion de esa compilacion.

## Comparativa con modelos similares

No se han publicado comparativas del modelo base ni del bundle frente a alternativas en la informacion disponible. La tabla siguiente recoge unicamente los datos conocidos de este artefacto y de su modelo base; el resto de campos queda como no disponible.

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/DaisyRose-27B-tt-model | 27B (heredado del base) | 4.224 en servidor de referencia | bfp4-packed (22,45 GB) | Apache-2.0 | Hugging Face, bundle tt-model; 0 descargas, 0 likes a 30-12-2026 |
| RadixArk/DaisyRose-27B (base) | 27B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Xylolabs/DaisyRose-27B-Tenstorrent-Tensix | 27B | No disponible | bfp4-packed | Apache-2.0 (segun card del bundle) | Hugging Face |

## Limitaciones y advertencias

- El servidor de referencia limita la concurrencia a una sola peticion (`max_num_seqs = 1`) y el contexto a 4.224 tokens; no es apto para cargas con alto paralelismo sin cambios en el stack.
- La primera ejecucion compila kernels por longitud de prompt, lo que introduce latencia adicional en cargas con muchas longitudes distintas.
- El bundle esta restringido a Linux x86_64 con Blackhole P150/P300 y TT-KMD >= 2.11; no hay soporte documentado para GPU, CPU ni otros aceleradores.
- La cuantizacion bfp4 puede degradar la calidad respecto al modelo base; la card remite a metricas de divergencia KL y answer-check accuracy en el repositorio de pesos, pero no aporta cifras en esta ficha.
- No se documentan idiomas soportados, sesgos conocidos, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero los scripts son copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; conviene revisar `LICENSE` y `NOTICE` del bundle.
- Proyecto comunitario independiente: la propia card declara que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y que Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- Repositorio con 0 descargas y 0 likes y creado el 20-12-2026: la trazabilidad externa y la validacion por terceros son practicamente inexistentes.
- La metadata incluye la etiqueta `vllm`, pero la card describe el servidor de los scripts; conviene no asumir compatibilidad directa con un despliegue vLLM estandar.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/DaisyRose-27B-tt-model
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Pesos para Tenstorrent Tensix: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/daisyrose-27b-tt-model/
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion bfp4 con GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
