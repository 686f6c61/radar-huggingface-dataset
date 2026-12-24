# Xylolabs/Qwen3-4B-SafeRL-tt-model

## Resumen

Qwen3-4B-SafeRL-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-4B-SafeRL (4.000 millones de parametros, familia Qwen3, licencia Apache-2.0) sobre un chip Tenstorrent Blackhole P150 mediante los proyectos tensix-runner y tensix-kernels, con un servidor HTTP compatible con la API de OpenAI.

El bundle no es un modelo entrenado de cero, sino un artefacto de inferencia listo para usar con tt-model-manager: incluye scripts de instalacion, configuracion y pesos cuantizados en formato bfp8-packed (5,43 GB) que se cargan desde el repositorio Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix. Su relevancia radica en que lleva un modelo de 4B con soporte de tool calling a hardware de inferencia no-GPU (aceleradores Tenstorrent), ofreciendo throughput de 83,15 tokens/s en un solo chip y 131,29 tokens/s en cuatro chips P300.

El contexto por defecto es de 4.224 tokens y el servicio es de un solo usuario (max_num_seqs: 1), por lo que esta orientado a prototipado, validacion de tool calling y despliegues dedicados de baja concurrencia sobre Blackhole, no a produccion multi-tenant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun modelo base Qwen/Qwen3-4B-SafeRL) |
| Parametros totales | 4B (según denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens por defecto |
| Tipos de cuantizacion | bfp8-packed (formato Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y scripts) |
| Formato de pesos | bfp8-packed (5,43 GB), cargados desde Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix (commit c59a2d8b4132) |
| Modelo base | Qwen/Qwen3-4B-SafeRL |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip, 32 GB GDDR6); escalable a p300 y p300x2 |
| Runtime | tensix-runner + tensix-kernels sobre ttnn 0.83.0, servidor HTTP compatible OpenAI |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, tt-model-manager, SFPI 7.96.0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B-SafeRL, un modelo de la familia Qwen3 de 4.000 millones de parametros con afinado orientado a seguridad (SafeRL, segun el nombre del checkpoint base). La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se empleo RLHF, DPO u otro metodo de alineamiento; solo consta que el bundle es un finetune del checkpoint Qwen3-4B-SafeRL.

La innovacion tecnica del paquete esta en el stack de inferencia: los pesos se empaquetan en bfp8-packed, cuantizacion de punto flotante en bloque propia del ecosistema Tenstorrent, y se ejecutan con tensix-runner y tensix-kernels (commits fijados en install.sh) sobre ttnn 0.83.0. El servidor expone una API compatible con OpenAI y soporta tool calling, verificado con el comando `tt-model check --tools`. La primera ejecucion compila kernels TT-NN por longitud de prompt en la cache `.tt-cache`, lo que introduce una latencia inicial dependiente del tamano del prompt.

## Capacidades

- Generacion de texto autorregresiva mediante servidor HTTP compatible con OpenAI.
- Tool calling / function calling: la guia de inicio rapido incluye una comprobacion especifica (`tt-model check --tools`).
- Razonamiento y conversacion multi-turno dentro de la ventana de contexto de 4.224 tokens.
- Ejecucion sobre aceleradores Tenstorrent Blackhole (P150, p300, p300x2) sin GPU.
- Despliegue gestionado con tt-model-manager (pull, serve, check, stop).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Prototipado de agentes con tool calling sobre hardware Tenstorrent: el bundle permite validar funciones de llamada a herramientas con `tt-model check --tools` antes de invertir en GPUs, usando un chip Blackhole P150 de 32 GB.
- Servicio de asistente conversacional de baja concurrencia: con max_num_seqs: 1 y 4.224 tokens de contexto, encaja en demos internas, asistentes personales o entornos de desarrollo donde un unico usuario consume el endpoint.
- Evaluacion comparativa de aceleradores: las metricas publicadas (TTFT de 108,5 ms en P150 frente a 70,5 ms en p300x2 con ISL 512/OSL 128) permiten comparar rendimiento por vatio (71,5 W en P150, 222,2 W en p300x2) frente a GPUs.
- Despliegue en entornos con restricciones de consumo energetico: el perfil P150 opera con 0,816 J/token, adecuado para laboratorios o edge computing donde la eficiencia energetica prima sobre la concurrencia.
- Generacion de codigo y texto como backend compatible OpenAI: al exponer la API estandar en el puerto 20000, puede conectarse a clientes existentes (SDKs de OpenAI, frameworks de orquestacion) sin adaptadores propios.
- Inferencia offline en investigacion de seguridad: al estar basado en Qwen3-4B-SafeRL, sirve para estudiar comportamiento alineado por seguridad en un entorno reproducible y con pesos versionados por commit.
- Escalado horizontal controlado: el salto de P150 a p300 (120,92 tokens/s) y p300x2 (131,29 tokens/s) permite planificar capacidad por usuarios concurrentes, aunque el servicio actual siga siendo de un solo usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de rendimiento de inferencia en hardware Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 108,5 | 4.721,0 | 83,15 | 71,5 | 0,816 | 1 chip, bfp8-packed (d4096: 71,15) |
| p300 | 512 | 128 | 1 | 78,7 | 6.507,8 | 120,92 | 137,1 | 1,018 | 2 chips, bfp8-packed (d4096: 98,28) |
| p300x2 | 512 | 128 | 1 | 70,5 | 7.259,4 | 131,29 | 222,2 | 1,555 | 4 chips, bfp8-packed (d4096: 113,51) |

Medidas realizadas en Blackhole p300c (TT-QuietBox 2, TDP de 180 W, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (P150) con 32 GB de GDDR6 como minimo; tambien soporta p300 (2 chips) y p300x2 (4 chips).
- Sistema operativo Linux x86_64 obligatorio, con TT-KMD >= 2.11 y SFPI 7.96.0 (este ultimo se instala automaticamente en el venv del bundle si falta).
- No requiere GPU NVIDIA/AMD; no aplica la estimacion de VRAM convencional, ya que los pesos bfp8-packed ocupan 5,43 GB en la memoria del chip Blackhole.
- Gestion de despliegue mediante tt-model-manager: `tt-model pull --with-weights`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`.
- No es compatible con vLLM estandar, llama.cpp, Ollama ni TGI: el stack es especifico de Tenstorrent (tensix-runner, tensix-kernels, ttnn 0.83.0). La etiqueta vllm aparece en los tags del repositorio, pero la informacion disponible solo describe el servidor HTTP propio del bundle.
- Rendimiento esperado en P150: TTFT de 108,5 ms con ISL 512, throughput de generacion de 83,15 tokens/s y 0,816 J/token a 71,5 W.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, con el coste de arranque que ello implica.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad para comparar con modelos de 4B comparables. La comparativa disponible es frente a otros perfiles del mismo hardware:

| Perfil | Chips Blackhole | Throughput tg (tok/s) | TTFT (ms) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|
| p150 | 1 | 83,15 | 108,5 | 71,5 | 0,816 |
| p300 | 2 | 120,92 | 78,7 | 137,1 | 1,018 |
| p300x2 | 4 | 131,29 | 70,5 | 222,2 | 1,555 |

Comparacion con alternativas de la misma categoria (Qwen3-4B en GPU u otros aceleradores): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Servicio de un solo usuario (max_num_seqs: 1): no apto para cargas concurrentes sin escalar a p300 o p300x2 y aun asi la configuracion publicada es de un usuario.
- Contexto por defecto de 4.224 tokens, insuficiente para documentos largos o conversaciones extensas; la informacion no indica si puede ampliarse en este stack.
- Requiere Linux x86_64, un chip Tenstorrent Blackhole y TT-KMD >= 2.11; no funciona en macOS, Windows ni GPUs convencionales.
- La compilacion inicial de kernels TT-NN por longitud de prompt en `.tt-cache` anade latencia de arranque y requiere espacio en disco.
- Riesgo de alucinacion inherente al modelo base Qwen3-4B-SafeRL; el nombre "SafeRL" sugiere alineamiento de seguridad, pero no hay datos publicados de evaluacion de seguridad en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue en español sin validacion propia.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente de Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas registradas de Tenstorrent.
- Los scripts del bundle son Copyright (c) 2026 Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos mantienen la licencia upstream apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y ausencia de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
