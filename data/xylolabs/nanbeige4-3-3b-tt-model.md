# Xylolabs/Nanbeige4.3-3B-tt-model

## Resumen

Nanbeige4.3-3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Nanbeige/Nanbeige4.3-3B (3.000 millones de parametros) sobre hardware Tenstorrent Blackhole, en concreto un chip P150 con 32 GB de GDDR6. No es un modelo entrenado desde cero, sino una integracion de inferencia: los pesos se cargan desde el repositorio Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix en formato bfp8-packed (5,41 GB) y se sirven mediante un servidor HTTP compatible con la API de OpenAI.

El bundle incluye scripts de instalacion y servicio (`tt-model pull`, `tt-model serve`, `tt-model check`) construidos sobre tensix-runner y tensix-kernels, con ttnn 0.83.0 y TT-KMD >= 2.11. Su relevancia reside en que ofrece una via reproducible para ejecutar un modelo de lenguaje de 3B en aceleradores Tenstorrent, con cifras de rendimiento publicadas por perfil de chip (hasta 85,16 tokens/s de generacion en dos chips p300) y soporte de tool calling verificado.

La licencia es Apache-2.0 tanto para los scripts como para los pesos derivados, y el proyecto se declara independiente de Tenstorrent Inc. El contexto por defecto en servicio es de 4.224 tokens con un solo usuario concurrente (`max_num_seqs: 1`), lo que acota su uso a cargas de baja concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; el bundle no documenta la arquitectura interna) |
| Parametros totales | 3.000 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en servicio |
| Tipos de cuantizacion | bfp8-packed (pesos de 5,41 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`), revision `46dca4d0989b` |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base Nanbeige4.3-3B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO). Lo que si se detalla es la capa de ejecucion: el paquete utiliza tensix-runner y tensix-kernels con commits fijados en `install.sh`, sobre ttnn 0.83.0, y compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache` durante el primer arranque.

El formato de pesos es bfp8-packed, una representacion de 8 bits empaquetada orientada a las unidades Tensix de Blackhole. El servidor expone una API compatible con OpenAI y contempla un modo de razonamiento controlado por peticion: el pensamiento esta desactivado por defecto y se activa con `"chat_template_kwargs": {"enable_thinking": true}`. El changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de argumento y que los streams preservan listas y ocultan cadenas de parada.

## Capacidades

- Generacion de texto autoregresiva en modo chat y completado.
- Razonamiento opcional mediante etiquetas think, activable por peticion y desactivado por defecto.
- Tool calling y function calling, con verificacion incluida en el flujo de arranque (`tt-model check --tools`) y conservacion de tipos de argumento segun el changelog.
- Flujos de agente de un solo paso de servidor: el modelo puede encadenar llamadas a herramientas, aunque el servidor limita la concurrencia a un usuario.
- Soporte de streaming con preservacion de listas en las respuestas.
- Servidor HTTP compatible con OpenAI, lo que facilita la integracion con clientes existentes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en estacion de trabajo con acelerador Tenstorrent: el modelo se sirve en el puerto 20000 con `tt-model serve` y se consume desde cualquier cliente compatible con la API de OpenAI, sin depender de GPU NVIDIA.
- Automatizacion de agentes de codigo: la tarjeta incluye un prompt listo para que un agente de programacion ejecute el despliegue completo siguiendo la seccion de inicio rapido, lo que reduce la friccion en entornos de desarrollo.
- Prototipado de tool calling: el flujo `tt-model check --tools` valida el soporte de llamadas a funciones antes de integrar el modelo en un pipeline de agentes, con argumentos tipados.
- Evaluacion de hardware Tenstorrent: los perfiles p150, p300 y p300x2 publicados permiten comparar TTFT, tokens por segundo y consumo (76,9 W, 140,4 W y 233,0 W) para dimensionar despliegues.
- Generacion de texto de baja concurrencia: con `max_num_seqs: 1` y 4.224 tokens de contexto, encaja en tareas de resumen, redaccion asistida o clasificacion por lotes ejecutadas en serie.
- Experimentacion reproducible en investigacion: los kernels y commits estan fijados en `install.sh`, lo que permite replicar exactamente el entorno de ejecucion en maquinas con Linux x86_64 y Blackhole P150.

## Benchmarks y rendimiento

La tarjeta publica mediciones de inferencia (no benchmarks de calidad tipo MMLU o HumanEval) sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 182,0 | 2.812,6 | 54,18 | 76,9 | 1,380 | 1 chip bfp8-packed (d4096: 47,47) |
| p300 | 512 | 128 | 1 | 108,6 | 4.716,5 | 85,16 | 140,4 | 1,588 | 2 chips bfp8-packed (d4096: 73,12) |
| p300x2 | 512 | 128 | 1 | 114,4 | 4.476,8 | 87,76 | 233,0 | 2,344 | 4 chips bfp8-packed (d4096: 77,07) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole P150 con 32 GB de GDDR6 como minimo; los perfiles p300 y p300x2 escalan a 2 y 4 chips respectivamente.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11.
- Memoria de pesos: 5,41 GB en formato bfp8-packed.
- Stack de software: ttnn 0.83.0, tt-model-manager, SFPI 7.96.0 (aprovisionado por `install.sh` en el venv del bundle si es necesario).
- No cabe en GPU de consumo: el bundle esta orientado exclusivamente a hardware Tenstorrent, no a CUDA.
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`. El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.
- Latencia y throughput: TTFT de 108,6 a 182,0 ms con ISL 512 y OSL 128; generacion de 54,18 a 87,76 tokens/s; consumo de 1,380 a 2,344 J/tok segun perfil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-tt-model | 3B | 4.224 tokens en servicio | 54,18-87,76 tok/s segun chips | Apache-2.0 | Hugging Face, bundle tt-model |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix | 3B | no disponible | no disponible (solo pesos) | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de modelos comparables de otros fabricantes en el mismo rango de parametros y sobre el mismo hardware.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la tarjeta no documenta evaluaciones de sesgo del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se aplican las precauciones habituales de un modelo de 3B.
- Contexto limitado a 4.224 tokens por defecto y concurrencia restringida a un usuario (`max_num_seqs: 1`), lo que descarta cargas multiusuario sin cambios adicionales.
- Dependencia dura de hardware: solo funciona en Tenstorrent Blackhole con TT-KMD >= 2.11 y Linux x86_64; no hay soporte CUDA ni rutas alternativas documentadas.
- El primer arranque compila kernels TT-NN por longitud de prompt, lo que incrementa la latencia inicial y requiere planificar el calentamiento de `.tt-cache`.
- La licencia Apache-2.0 cubre los scripts y el servidor (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.); los pesos conservan la licencia upstream `apache-2.0`, por lo que el uso comercial esta permitido con las obligaciones de atribucion correspondientes.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin evaluacion previa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la madurez de la integracion en produccion no esta contrastada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-tt-model
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
