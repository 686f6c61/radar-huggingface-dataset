# Xylolabs/Qwen3.6-35B-A3B-tt-model

## Resumen

Qwen3.6-35B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo MoE Qwen3.6-35B-A3B (35 mil millones de parametros totales, 3 mil millones activos) sobre hardware Tenstorrent Blackhole, concretamente el chip P150, mediante un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero, sino de un artefacto de inferencia que empaqueta pesos cuantizados en formato bfp4-packed junto con scripts de instalacion, servidor y kernels Tensix.

El bundle ocupa 23,59 GB y carga los pesos desde el repositorio Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix (revision d4b3949c68e0). Su relevancia radica en que lleva un modelo MoE de Qwen3 a aceleradores Tenstorrent con pila tt-model-manager y ttnn 0.83.0, ofreciendo metricas publicadas de TTFT, throughput (pp y tg) y consumo energetico (J/tok) en configuraciones de 1, 2 y 4 chips.

El bundle esta orientado a un unico usuario (max_num_seqs: 1), con contexto por defecto de 4.224 tokens, soporte de tool calling y modo thinking desactivable mediante chat_template_kwargs. La licencia es Apache-2.0 tanto para scripts como para pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun modelo base Qwen3.6-35B-A3B) |
| Parametros totales | 35B (herencia del modelo base) |
| Parametros activos | 3B (herencia del modelo base) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp4-packed (formato BFP4 para Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (carpeta bfp4-packed/, 23,59 GB) |

## Arquitectura y entrenamiento

Este repositorio no contiene un entrenamiento propio: es un bundle de inferencia que adapta el modelo base Qwen/Qwen3.6-35B-A3B (arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos por token) al stack de Tenstorrent. La ejecucion se realiza con tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. Los pesos se sirven en formato bfp4-packed, una cuantizacion en bloque de punto flotante de 4 bits especifica del hardware Tensix.

El bundle requiere Linux x86_64, un chip Tenstorrent Blackhole con 32 GB de GDDR6 y el driver TT-KMD >= 2.11. El script install.sh aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario. No se proporcionan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset, ni procesos de RLHF o DPO; estos detalles corresponden al modelo base y no estan documentados en esta ficha.

## Capacidades

- Generacion de texto en modo autoregresivo.
- Soporte de tool calling (verificado mediante tt-model check --tools).
- Mantenimiento del formato propio del modelo en resultados de herramientas y preservacion de etiquetas de tool en las respuestas.
- Modo thinking opcional, activable con `"chat_template_kwargs": {"enable_thinking": true}`; desactivado por defecto.
- Capacidades heredadas del modelo base Qwen3.6-35B-A3B: razonamiento, codigo, matematicas y multilingue, si bien la model card no proporciona detalle especifico.
- No se enrutan entradas de imagen ni audio por el endpoint HTTP (servicio solo de texto en este bundle).

## Casos de uso

- Inferencia local en hardware Tenstorrent Blackhole: despliegue de un MoE de 35B en un unico chip P150 con 32 GB, util para entornos con aceleradores Tenstorrent y sin GPUs NVIDIA.
- Asistentes de programacion integrados en agentes: el bundle se puede lanzar con un prompt automatizado (`tt-model pull ... --with-weights` y `tt-model serve`) para exponer un endpoint OpenAI-compatible que consuma un agente de codigo.
- Automatizacion de tareas con tool calling: soporte de function calling y preservacion de etiquetas de herramientas en respuestas para pipelines de ejecucion de acciones.
- Prototipado de razonamiento controlado: activacion selectiva del modo thinking por peticion permite alternar entre respuestas rapidas y cadenas de razonamiento mas largas.
- Evaluacion comparativa de eficiencia energetica: las metricas publicadas (0,606 J/tok en P150, 0,952 J/tok en P300, 1,573 J/tok en P300x2) permiten analizar coste por token en entornos de laboratorio.
- Servicio de un unico usuario con contexto medio: con 4.224 tokens por defecto y max_num_seqs 1, encaja en escenarios de asistente personal o demostraciones interactivas.
- Verificacion rapida de integracion: los comandos `tt-model check` y `tt-model check --tools` permiten validar instalacion y soporte de herramientas antes de exponer el servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de rendimiento y consumo del bundle:

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 261,5 | 1.958,0 | 80,31 | 54,8 | 0,606 | 1 chip bfp4-packed (d4096: 81,43) |
| p300 | 512 | 128 | 1 | 203,1 | 2.521,3 | 97,85 | 103,1 | 0,952 | 2 chips bfp4-packed (d4096: 95,80) |
| p300x2 | 512 | 128 | 1 | 176,2 | 2.906,2 | 104,99 | 183,9 | 1,573 | 4 chips bfp4-packed (d4096: 101,87) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (32 GB de GDDR6). Registro exacto: P150 o p300c en TT-QuietBox 2.
- Linux x86_64 obligatorio, driver TT-KMD >= 2.11.
- Herramienta tt-model (tt-model-manager) y ttnn == 0.83.0; SFPI 7.96.0 aprovisionado por install.sh.
- No es compatible con GPU NVIDIA, ROCm ni CPU segun la informacion disponible: el bundle depende exclusivamente de kernels Tensix.
- Latencia y throughput publicados: TTFT entre 176,2 y 261,5 ms con ISL 512 y OSL 128; generacion entre 80,31 y 104,99 tok/s segun numero de chips; prompt processing entre 1.958 y 2.906 tok/s.
- Consumo: 54,8 W (1 chip), 103,1 W (2 chips) y 183,9 W (4 chips), con coste por token de 0,606/0,952/1,573 J/tok respectivamente.
- Primer arranque: empaqueta caches locales del MoE y compila kernels TT-NN por longitud de prompt; el arranque inicial es por tanto mas lento.
- Opciones de despliegue: servidor HTTP integrado compatible con OpenAI, expuesto via `tt-model serve --port 20000`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos de rendimiento bajo el mismo stack Tenstorrent, y el unico punto de comparacion interno son las propias configuraciones p150, p300 y p300x2 reflejadas en la seccion de benchmarks.

## Limitaciones y advertencias

- Servido solo de texto en este bundle: entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Servicio monousuario (max_num_seqs: 1) y contexto por defecto de 4.224 tokens, insuficiente para casos con ventanas largas sin reconfiguracion.
- El primer arranque empaqueta caches locales del MoE y compila kernels TT-NN por longitud de prompt, lo que introduce latencia inicial y uso de disco.
- Requiere Linux x86_64, chip Blackhole y TT-KMD >= 2.11; no existe version para otras plataformas en la informacion disponible.
- El modo thinking esta desactivado por defecto; si se necesita razonamiento extendido debe activarse explicitamente por peticion.
- No hay informacion en la model card sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base; se heredan del modelo Qwen3.6-35B-A3B, no documentado aqui.
- Licencia Apache-2.0 en scripts y pesos, sin restricciones comerciales adicionales indicadas; el uso comercial esta permitido con atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Descargas y likes registrados en Hugging Face: 0 en el momento de la consulta; modelo muy reciente (creado el 2026-12-20, actualizado el 2026-12-27).

## Enlaces

- Modelo: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta tt-model (tt-model-manager): https://github.com/tenstorrent/tt-model-manager
