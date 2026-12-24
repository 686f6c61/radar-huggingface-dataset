# Xylolabs/Cosmos3-Nano-tt-model

## Resumen

Cosmos3-Nano-tt-model es un empaquetado de despliegue de `nvidia/Cosmos3-Nano` para aceleradores Tenstorrent Blackhole, publicado por Xylolabs. No es un modelo entrenado desde cero: se trata de un bundle de inferencia (scripts, manifiesto y pesos cuantizados) que permite ejecutar el modelo base en una o varias chips Blackhole (P150, p300 y configuraciones multi-chip) mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con OpenAI.

La aportación principal es la cuantización a bfp8 en formato empaquetado (`text-bfp8-packed`, 9,88 GB) y la integración con el gestor `tt-model` para descargar, servir y validar el modelo con unos pocos comandos. El interés actual radica en la combinación de eficiencia energética y rendimiento en hardware no-GPU: en una sola chip P150 se miden 51,16 tokens/s con 512 tokens de entrada y 128 de salida, y en una configuración de 2 chips p300 se alcanzan 83,99 tokens/s con 104,1 ms de TTFT.

El modelo resultante es pragmático para entornos de laboratorio o borde con hardware Tenstorrent: servidor de una única petición simultánea (`max_num_seqs = 1`), longitud máxima de contexto de 4224 tokens, y licencia openmdw-1.1 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base `nvidia/Cosmos3-Nano`) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (formato empaquetado `text-bfp8-packed`, 9,88 GB) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | openmdw-1.1 (pesos); scripts y manifiesto del bundle con Apache-2.0 |
| Formato de pesos | Pesos empaquetados propios (`text-bfp8-packed`) en el repositorio complementario `Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix` (commit `71c04192441a`) |

## Arquitectura y entrenamiento

El empaquetado no documenta la arquitectura interna del modelo base (`nvidia/Cosmos3-Nano`); la información disponible solo describe el stack de inferencia: kernels Tensix (`tensix-kernels`), ejecutor `tensix-runner` y runtime `ttnn==0.83.0`, con servidor HTTP compatible con OpenAI. Los pesos se compilan de forma perezosa para cada longitud de prompt en el directorio `.tt-cache` la primera vez que se lanza el modelo, lo que implica una fase de calentamiento (compilación de kernels TT-NN) antes de que la latencia sea estable.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información proporcionada. Se recomienda consultar la model card de `nvidia/Cosmos3-Nano` para dichos detalles.

## Capacidades

- Generación de texto en un servidor HTTP compatible con OpenAI (`tt-model serve`, puerto configurable, por defecto 20000).
- Soporte de tool calling verificado mediante `tt-model check --tools` según el flujo de quickstart.
- Ejecución sobre hardware Tenstorrent Blackhole en configuraciones de 1, 2 y 4 chips (P150, p300, p300x2).
- Cuantización bfp8 empaquetada que reduce el espacio de pesos a 9,88 GB.
- Compatibilidad con el gestor `tt-model` (descarga de pesos con `--with-weights`, arranque, chequeo y parada).
- La model card no detalla capacidades específicas de razonamiento, matemáticas, código ni idiomas; consúltese el modelo base para dicha información.

## Casos de uso

- Inferencia en borde con bajo consumo energético: sirve como endpoint de generación de texto compatible con OpenAI dentro de una máquina QuietBox 2 o una Blackhole P150, con potencia medida de 80,1–249,6 W según configuración.
- Prototipado en laboratorio sobre hardware Tenstorrent: el flujo `tt-model pull --with-weights` + `tt-model serve` permite tener un endpoint listo en minutos sin tocar el stack de CUDA.
- Servicio de asistente conversacional en modo monousuario: dado `max_num_seqs = 1` y contexto de 4224 tokens, encaja en utilidades internas o demos donde la concurrencia es baja.
- Integración con agentes y tool calling: el soporte de herramientas y la API compatible con OpenAI permiten conectar el modelo a clientes tipo OpenAI SDK y frameworks de agentes en un entorno aislado.
- Despliegue en arquitecturas no-GPU (Blackhole) como alternativa a accelerator de NVIDIA para pruebas de portabilidad de modelos.
- Evaluación de cuantización bfp8 en producción: útil para medir deriva de exactitud (KL divergence, answer-check) entre el original y la versión empaquetada; esta comparativa se publica en el repositorio `Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix`.

## Benchmarks y rendimiento

Datos medidos en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL = 512 y OSL = 128:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 146,6 | 3.492,8 | 51,16 | 80,1 | 1,483 | 1-chip `text-bfp8-packed` (d4096: 44,94) |
| p300 | 512 | 128 | 1 | 104,1 | 4.918,8 | 83,99 | 154,5 | 1,727 | 2-chip `text-bfp8-packed` (d4096: 74,93) |
| p300x2 | 512 | 128 | 1 | 72,9 | 7.020,4 | 97,80 | 249,6 | 2,435 | 4-chip `text-bfp8-packed` (d4096: 87,86) |

Donde `pp` es el throughput de prefill, `tg` el de decodificación y `W`/`J/tok` el consumo energético por token. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el repositorio complementario menciona KL divergence y answer-check accuracy sin cifras en la model card.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole: P150 (1 chip), p300 (2 chips) o p300x2 (4 chips; QuietBox 2 con `p300c` a 180 W TDP).
- Sistema operativo Linux x86_64 y driver TT-KMD >= 2.11.
- Pesos: 9,88 GB en formato `text-bfp8-packed` (requiere ~10 GB de almacenamiento libre del repositorio `Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix`).
- Runtime: `ttnn==0.83.0` y SFPI 7.96.0 (instalado por `install.sh` en el entorno virtual del bundle si es necesario).
- No aplica CUDA ni GPUs convencionales: las configuraciones de A100, H100 o RTX 4090 no son compatibles con este paquete.
- Despliegue mediante `tt-model` (gestor oficial de Tenstorrent) con servidor HTTP compatible con OpenAI; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput orientativos (ISL 512, OSL 128, 1 usuario): de 146,6 ms TTFT / 51,16 tok/s en P150 a 72,9 ms TTFT / 97,80 tok/s en p300x2.
- Primer arranque más lento por compilación de kernels TT-NN en `.tt-cache` para cada longitud de prompt.

## Comparativa con modelos similares

| Aspecto | Cosmos3-Nano-tt-model | nvidia/Cosmos3-Nano (base) | Otros empaquetados Tenstorrent | Modelos de referencia en GPU |
|---|---|---|---|---|
| Parametros | No disponible | No disponible | No disponible | No disponible |
| Contexto | 4224 tokens (limite del servidor) | Limitado por el modelo base | Variable | Variable |
| Rendimiento | 51,16–97,80 tok/s segun chips | Depende del runtime NVIDIA | No disponible | No disponible |
| Licencia | openmdw-1.1 | openmdw-1.1 | Variable | Variable |
| Disponibilidad | Empaquetado para Tenstorrent Blackhole | Pesos originales para stack NVIDIA | Dependiente del autor | Amplia en GPU |

No se dispone de modelos comparables documentados en la información proporcionada con cifras equiparables fuera de las propias variantes de Xylolabs (p150, p300, p300x2).

## Limitaciones y advertencias

- Servidor de una única petición simultánea: `max_num_seqs = 1`; no apto para cargas con concurrencia real sin agregar una capa de colas o enrutado.
- Contexto máximo limitado a 4224 tokens (`max_model_len = 4224`).
- Primer arranque requiere compilación de kernels TT-NN por cada longitud de prompt y los artefactos resultantes se almacenan en `.tt-cache`; puede tardar y ocupar disco.
- Requiere hardware Tenstorrent Blackhole y Linux x86_64 con TT-KMD >= 2.11; no es portable a GPUs convencionales ni a otros backends.
- El bundle y los pesos no son un modelo entrenado por el autor; las capacidades reales son las del modelo base `nvidia/Cosmos3-Nano`, cuyos sesgos y tasas de alucinación no están documentados en la información disponible.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, etc.) en la model card, por lo que el rendimiento frente a otros modelos no puede compararse de forma directa.
- Idiomas soportados no disponibles explícitamente: no se garantizan capacidades multilingües fuera de las del modelo base.
- Restricciones de licencia: los pesos siguen `openmdw-1.1`; revisar los términos específicos del modelo base antes de uso comercial. Los scripts y el manifiesto del bundle son Apache-2.0.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema incipiente, sin madurez de producción demostrada fuera de su propio benchmark.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Cosmos3-Nano-tt-model
- Repositorio de pesos cuantizados: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de cuantización bfp-gptq (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
