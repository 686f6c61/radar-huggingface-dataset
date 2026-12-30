# Xylolabs/Qwen3-4B-Instruct-2507-tt-model

## Resumen

Qwen3-4B-Instruct-2507-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-4B-Instruct-2507 (4.000 millones de parametros, licencia Apache-2.0) sobre hardware Tenstorrent Blackhole. No es un modelo nuevo: es un bundle de scripts, servidor HTTP compatible con la API de OpenAI y pesos pre-cuantizados en formato bfp8 que se cargan mediante tt-model-manager y el stack ttnn 0.83.0.

El paquete resuelve un problema concreto de infraestructura: llevar un LLM instructivo de tamano medio a aceleradores Tenstorrent sin tener que compilar ni portar el modelo manualmente. Los pesos en bfp8 empaquetado ocupan 5,43 GB y residen en el repositorio hermano Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix; el modelo se sirve en un unico chip Blackhole (32 GB de GDDR6) con un contexto por defecto de 4.224 tokens y modo de un solo usuario.

Es relevante ahora porque amplia el ecosistema de inferencia mas alla de GPU NVIDIA/AMD y porque el codigo de servidor expone tool calling y streaming en un endpoint compatible con OpenAI, lo que facilita integrar el modelo en pipelines existentes. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507); pesos convertidos a bfp8 empaquetado para Tenstorrent Blackhole |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507); no disponible el detalle exacto en la informacion proporcionada |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor incluido |
| Tipos de cuantizacion | bfp8 empaquetado (bfp8-packed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos: Apache-2.0 de Qwen) |
| Formato de pesos | bfp8-packed almacenado en el repo Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix (5,43 GB, commit 6f9fea42478d) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros afinado para instrucciones por el equipo de Qwen en Alibaba. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Lo especifico de esta ficha es la capa de despliegue: Xylolabs convierte los pesos a formato bfp8 empaquetado (un formato de bloque de 8 bits nativo del hardware Tensix de Blackhole) y los sirve sobre ttnn 0.83.0 con tensix-runner y tensix-kernels. El servidor es compatible con la API de OpenAI, mantiene tipos de argumentos en tool calls y oculta las cadenas de parada en streaming. La primera ejecucion compila kernels TT-NN por longitud de prompt en un directorio .tt-cache, por lo que hay un coste de compilacion inicial. No se emplea decodificacion especulativa ni MTP en las mediciones publicadas (decodificacion "plain decode").

## Capacidades

- Generacion de texto en modo instrucciones, heredada de Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling comprobable con el comando `tt-model check --tools`; el changelog del 2026-12-30 indica que los argumentos conservan sus tipos.
- Streaming de respuestas en el endpoint HTTP compatible con OpenAI, con cadenas de parada ocultas en el stream.
- Conversaciones multi-turno dentro del limite de 4.224 tokens de contexto.
- Trabajo con agentes de codigo: la model card incluye un prompt de inicio rapido pensado para que un agente de programacion ejecute el bundle.
- Capacidades de vision, audio, matematica o razonamiento largo: no disponibles en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 es text-only).

## Casos de uso

- Inferencia local en Blackhole P150: desplegar el modelo en una sola tarjeta Blackhole (32 GB GDDR6) sin GPU NVIDIA, usando `tt-model pull` y `tt-model serve`. Adecuado para entornos con hardware Tenstorrent disponible que quieran un asistente de 4B en local.
- Asistente de codigo interno: el modelo soporta tool calling y streaming, por lo que puede integrarse en un editor o CLI que llame a herramientas (lectura de ficheros, ejecucion de comandos) mediante el servidor compatible con OpenAI en el puerto 20000.
- Prototipado de agentes multi-paso: el servidor expone un endpoint estandar que cualquier framework de agentes puede consumir; el changelog reciente corrige la perdida de tipos en argumentos de herramientas, algo critico para pipelines de function calling.
- Atencion al cliente automatizada unilateral: con 4.224 tokens de contexto y un unico usuario simultaneo (`max_num_seqs: 1`), encaja en demos y entornos internos de bajo trafico donde la prioridad es latencia predecible mas que concurrencia.
- Validacion de hardware Tenstorrent en CI: el comando `tt-model check` permite asertar que el modelo arranca y responde en una maquina Blackhole, util para pruebas de regresion de drivers TT-KMD o de versiones de ttnn.
- Evaluacion comparativa de cuantizacion bfp8: los perfiles publicados (p150, p300, p300x2) permiten medir impacto de cuantizacion y escalado de chips midiendo TTFT, throughput y energia por token (J/tok).
- Clasificacion y extraccion de informacion en lotes pequenos: tareas de resumen, etiquetado y extraccion de campos a partir de prompts cortos, donde 84-133 tokens/s son suficientes para volumentes moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo publica metricas de rendimiento de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 119,0 | 4.302,3 | 84,06 | 78,6 | 0,903 | 1 chip bfp8-packed (d4096: 72,02) |
| p300 | 512 | 128 | 1 | 77,5 | 6.604,3 | 124,29 | 138,6 | 1,024 | 2 chips bfp8-packed (d4096: 106,53) |
| p300x2 | 512 | 128 | 1 | 65,0 | 7.877,7 | 132,95 | 218,8 | 1,517 | 4 chips bfp8-packed (d4096: 114,50) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

## Requisitos de hardware

- Una tarjeta Tenstorrent Blackhole con 32 GB de GDDR6 (P150 o p300c/TT-QuietBox 2). Para los perfiles de 2 y 4 chips se necesita hardware Blackhole multi-chip.
- Linux x86_64 obligatorio y TT-KMD >= 2.11. El bundle instala SFPI 7.96.0 en el entorno virtual si falta.
- Pesos en bfp8-packed de 5,43 GB, cargados desde el repositorio Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix.
- NO cabe en GPU consumer NVIDIA/AMD: el formato de pesos bfp8-packed y los kernels TT-NN son especificos del hardware Tensix y no hay variantes GGUF, safetensors ni cuantizaciones AWQ/GPTQ publicadas en la informacion disponible.
- Despliegue mediante tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), ttnn 0.83.0 y el servidor HTTP compatible con OpenAI incluido en el bundle.
- Consumo medido: 78,6 W en un solo chip P150 con throughput de 84,06 tokens/s y 0,903 J/tok; 138,6 W en 2 chips (124,29 tok/s); 218,8 W en 4 chips (132,95 tok/s).
- La primera ejecucion compila kernels por longitud de prompt en .tt-cache, lo que anade latencia al arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-tt-model | 4.000 millones (bfp8) | 4.224 tokens por defecto | Tenstorrent Blackhole (32 GB) | Apache-2.0 | Hugging Face (0 descargas al consultar) |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4.000 millones | no disponible en la informacion proporcionada | GPU CUDA / CPU (safetensors) | Apache-2.0 | Hugging Face (modelo base de este paquete) |
| Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix | 4.000 millones | no disponible en la informacion proporcionada | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (pesos bfp8-packed, 5,43 GB) |
| Otros modelos 4B de la clase Qwen3 con despliegue vLLM en GPU | no disponible | no disponible | GPU CUDA | depende del modelo | no disponible |

La diferenciacion clave frente a las alternativas CUDA es el soporte nativo Blackhole y la telemetria energetica por token publicada; a cambio, el contexto por defecto baja a 4.224 tokens y la concurrencia esta limitada a un usuario.

## Limitaciones y advertencias

- Contexto reducido: 4.224 tokens por defecto, muy por debajo del contexto nativo del Qwen3 original (no disponible en la informacion proporcionada); el servidor no admite configuracion de concurrencia (`max_num_seqs: 1`).
- Hardware muy especifico: requiere Linux x86_64, un chip Blackhole y TT-KMD >= 2.11. No es ejecutable en GPU NVIDIA/AMD ni en CPU.
- Coste de primer arranque: compilacion de kernels TT-NN por longitud de prompt en .tt-cache.
- Cuantizacion bfp8: al ser una cuantizacion de 8 bits en bloques, la calidad puede degradarse respecto a los pesos originales; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinacion y sesgos: no se han publicado analisis en la informacion disponible; el modelo hereda los del Qwen3-4B-Instruct-2507 original.
- Idiomas: la model card no declara idiomas soportados; no hay garantia documentada de rendimiento en castellano.
- Proyecto comunitario independiente: Xylolabs no esta afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache-2.0 en scripts y servidor; los pesos conservan la licencia Apache-2.0 del modelo base. Uso comercial permitido por licencia, sujeto a las condiciones de Apache-2.0.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-20 y con cambios activos el 2026-12-30; extremar las pruebas antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-tt-model
- Repositorio de pesos bfp8: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tt-model/
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (recursos de marca): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
