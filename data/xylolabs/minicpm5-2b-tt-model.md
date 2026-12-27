# Xylolabs/MiniCPM5-2B-tt-model

## Resumen

MiniCPM5-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje openbmb/MiniCPM5-2B (2.000 millones de parametros) sobre hardware Tenstorrent Blackhole, concretamente el chip P150. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en bfp8 (3,19 GB) que se sirven mediante un servidor HTTP compatible con la API de OpenAI, construido sobre tensix-runner, tensix-kernels y ttnn 0.83.0.

El problema que resuelve es la portabilidad: MiniCPM5-2B es un transformer de 2B orientado a generacion de texto, y este paquete lo adapta a aceleradores Tensix mediante cuantizacion bfp8 (un formato de bloque en coma flotante de 8 bits propio de la arquitectura Tensix) y un flujo de instalacion gestionado con tt-model-manager. Es relevante ahora porque demuestra que modelos open source pequenos pueden ejecutarse fuera del ecosistema CUDA, con metricas publicadas de latencia y throughput en un QuietBox 2.

La licencia del bundle de scripts y del manifiesto es Apache-2.0, y los pesos heredan la licencia Apache-2.0 de openbmb/MiniCPM5-2B. El catalogo de la model card no documenta la arquitectura interna, el contexto nativo del modelo base ni los idiomas soportados; el servidor limita `max_model_len` a 4224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante interna en la informacion disponible) |
| Parametros totales | 2B (segun el nombre del modelo base openbmb/MiniCPM5-2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4224 tokens en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (formato Tensix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos bfp8 en Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix (`bfp8/`, 3,19 GB); bundle con manifiesto y scripts |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip); validado en QuietBox 2 (4x Blackhole p300c, 180 W TDP) |
| Runtime | ttnn 0.83.0, tensix-runner, tensix-kernels, servidor HTTP compatible con OpenAI |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0, tt-model-manager |
| Concurrencia | `max_num_seqs = 1` (una sola peticion simultanea) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible informacion sobre la arquitectura interna del modelo base openbmb/MiniCPM5-2B (ni atencion, ni posicionamiento, ni innovaciones como attention lineal o decodificacion especulativa), ni sobre los datos de entrenamiento, la composicion del dataset, el numero de tokens o si se aplico RLHF o DPO. La model card se centra en el paquete de despliegue, no en el modelo base.

Lo que si documenta la card es la adaptacion al hardware: los pesos se cuantizan a bfp8 y se cargan desde el repositorio Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix (revision `15053d9d55d1`). La ejecucion se hace mediante tensix-runner y tensix-kernels con commits fijados en `install.sh`, sobre ttnn 0.83.0. El primer arranque compila kernels TT-NN para cada longitud de prompt en la cache `.tt-cache`. El repositorio tensix-bfp-gptq sugiere un pipeline de cuantizacion GPTQ hacia bfp8, aunque la card no detalla el procedimiento.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con la API de OpenAI (port 20000).
- Soporte de tool calling, verificado mediante `tt-model check --tools`; la version del 2026-12-27 devuelve los resultados de herramientas en el formato propio del modelo y conserva las etiquetas de herramienta en las respuestas.
- Capacidad de razonamiento segun se deduce de la mencion a etiquetas think en el base model, aunque la card no las detalla.
- Idiomas: no disponible.
- Vision, audio y multimodalidad: no disponibles en la informacion proporcionada.
- Multi-turno: soportado dentro del limite de 4224 tokens y con una sola peticion concurrente.

## Casos de uso

- Prototipado de inferencia en hardware no NVIDIA: permite validar pipelines LLM sobre Blackhole P150 sin portar codigo a CUDA, usando la API OpenAI-compatible.
- Agentes de codigo locales: la card incluye un prompt para que un agente de programacion ejecute `tt-model pull` y `tt-model serve`; encaja en flujos de desarrollo interno con hardware propio.
- Automatizacion de herramientas y function calling: el soporte de tool calling y las etiquetas de herramienta conservadas permiten integrar el modelo en orquestadores que envian JSON estructurado.
- Evaluacion comparativa de cuantizacion a bfp8: el repo de Tenstorrent-Tensix publica divergencia KL y precision de answer-check, lo que lo hace util para estudiar la perdida de calidad frente a la version original.
- Demostraciones de inferencia en borde o laboratorio: un chip P150 con 180 W TDP y bfp8 permite ejecutar un 2B en un dispositivo compacto para pruebas de concepto.
- Chat de un solo usuario en pruebas internas: el servidor con `max_num_seqs = 1` y `max_model_len = 4224` encaja en validacion manual, no en atencion al cliente concurrente.
- Benchmarking de throughput en Blackhole: las metricas publicadas (pp 7.245,7 tok/s y tg 124,49 tok/s) sirven como referencia para estimar prestaciones de otros modelos en el mismo hardware.

## Benchmarks y rendimiento

La card proporciona rendimiento de inferencia, no benchmarks academicos como MMLU o HumanEval.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 70,7 | 7.245,7 | 124,49 | 66,8 | 0,504 | 1 chip bfp8 (d4096: 104,76 tok/s tg) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). La card remite a Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix para divergencia KL y precision de answer-check, sin cifras en este documento.

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: 1 chip Tenstorrent Blackhole P150; no hay opcion de ejecucion en CPU ni en GPU NVIDIA documentada.
- Memoria: pesos bfp8 de 3,19 GB; el resto de la memoria se destina a KV cache y a compilacion de kernels.
- Plataforma: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0.
- Consumo: 66,8 W medidos en el perfil p150 (TTFT de 70,7 ms, generacion de 124,49 tok/s).
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) sobre ttnn 0.83.0; compatible con clientes que hablan la API de OpenAI.
- Latencia y throughput: 0,504 J/tok, 7.245,7 tok/s de prefill y 124,49 tok/s de decode en ISL 512 / OSL 128 con un usuario.
- Cache: el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que penaliza la primera peticion.
- Concurrencia: `max_num_seqs = 1`; no apta para carga multiusuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-tt-model (Xylolabs) | 2B | 4224 (servidor) | 1x Blackhole P150 | Apache-2.0 | Bundle + pesos bfp8 en HF |
| openbmb/MiniCPM5-2B | 2B | No disponible | GPU convencional | Apache-2.0 | Repo base en HF |
| Otros LLM de 2B en CUDA | No disponible | No disponible | RTX, A100, H100 | Variable | No disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables con benchmarks verificados para establecer una comparativa cuantitativa; la referencia natural es el propio openbmb/MiniCPM5-2B, del que este bundle es una adaptacion de despliegue.

## Limitaciones y advertencias

- Servidor monousuario (`max_num_seqs = 1`) y limite de 4224 tokens en `max_model_len`; contextos mas largos deben truncarse o dividirse en el cliente.
- La primera ejecucion compila kernels TT-NN por longitud de prompt, lo que provoca una latencia inicial elevada en `.tt-cache` vacia.
- Requiere hardware Tenstorrent Blackhole P150; no hay ruta de ejecucion documentada en CUDA, ROCm ni CPU.
- Idiomas soportados, sesgos y tasas de alucinacion no documentados en la informacion disponible.
- Licencia Apache-2.0 en scripts y pesos, pero el bundle no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole son propiedad de Tenstorrent.
- El servidor implementa un subconjunto de la API OpenAI: hay errores claros para peticiones invalidas y las etiquetas de herramienta se conservan en las respuestas, lo que puede requerir parseo propio en el cliente.
- El paquete es un bundle de despliegue, no un modelo entrenado por Xylolabs; cualquier cambio de calidad respecto al base depende de la cuantizacion bfp8.
- Descargas y likes en cero en el momento de la consulta; ecosistema joven y sin validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Pesos bfp8: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantizacion bfp8 GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Licencia Apache-2.0 del bundle: incluida en el repositorio (`LICENSE`, `NOTICE`)
