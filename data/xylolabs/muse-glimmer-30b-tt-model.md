# Xylolabs/Muse-Glimmer-30B-tt-model

## Resumen

Muse-Glimmer-30B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base meta-models/Muse-Glimmer-30B sobre un único chip Tenstorrent Blackhole P150 (o cuatro chips p300c en la configuración QuietBox 2). No es un modelo nuevo: se trata de un bundle de scripts, manifiesto y pesos precompilados en formato bfp4-packed (23,41 GB) pensado para el runtime tensix-runner sobre `ttnn==0.83.0`, con un servidor HTTP compatible con la API de OpenAI.

Su relevancia reside en que demuestra la ejecución de un transformer de 30.000 millones de parámetros cuantizado a 4 bits en hardware de aceleración no-GPU (Tenstorrent Blackhole), con medidas de rendimiento publicadas (TTFT de 237,1 ms y 51,01 tokens/s en el perfil de 4 chips). El paquete está orientado a desarrolladores que quieran probar inferencia en silicio Tensix sin reescribir el stack de servicio.

La licencia del bundle es Apache-2.0 y los pesos heredan la licencia Apache-2.0 del modelo base. El bundle es un proyecto comunitario independiente y no está afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: meta-models/Muse-Glimmer-30B; el bundle no detalla la arquitectura interna) |
| Parametros totales | 30B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor HTTP) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos del modelo base) |
| Formato de pesos | bfp4-packed (23,41 GB), cargados desde Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix (commit `f81d12ccea8a`) |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna del modelo base meta-models/Muse-Glimmer-30B ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí detalla es la capa de ejecución: los pesos se almacenan en formato bfp4-packed, una cuantización de bloque de 4 bits que reduce el modelo a 23,41 GB, y se ejecutan mediante tensix-runner y tensix-kernels sobre `ttnn==0.83.0`.

La innovación técnica destacable es la compilación de kernels TT-NN por longitud de prompt en `.tt-cache` durante el primer arranque, lo que permite servir peticiones con baja latencia tras el calentamiento. El servidor expone una API compatible con OpenAI y soporta tool calling (`tt-model check --tools`).

## Capacidades

- Generación de texto en modo chat mediante servidor HTTP compatible con OpenAI.
- Soporte de tool calling / function calling (verificable con `tt-model check --tools`).
- Ejecución de un modelo de 30B en hardware Tenstorrent Blackhole P150 o en configuración QuietBox 2 de 4 chips p300c.
- Gestión del ciclo de vida del modelo con `tt-model pull`, `serve`, `check` y `stop`.
- Capacidades multimodales del modelo base (imagen y audio) no están enrutadas a través del endpoint HTTP en este bundle: el servicio es solo texto.
- Capacidades de razonamiento, código o matemáticas del modelo base: no disponibles en la documentación del bundle.

## Casos de uso

- Evaluación de hardware Tenstorrent en laboratorio: un equipo que quiera medir el rendimiento real de Blackhole P150 con un modelo de 30B puede desplegar el bundle con `tt-model pull --with-weights` y `tt-model serve`, obteniendo métricas de TTFT y tokens/s sin integrar manualmente kernels.
- Prototipado de asistentes conversacionales en entornos sin GPU: el servidor compatible con OpenAI permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) apuntando al puerto 20000.
- Pruebas de tool calling en pipelines de agentes: el soporte de function calling permite validar flujos de llamadas a herramientas en un entorno de inferencia alternativo a CUDA.
- Benchmarking de cuantización bfp4: investigadores que comparan calidad de cuantización de 4 bits en silicio Tensix frente a GPU pueden usar los pesos bfp4-packed y consultar las métricas de divergencia KL y precisión de respuesta publicadas en el repositorio de pesos.
- Demostraciones en ferias o entornos de bajo consumo: el perfil QuietBox 2 (4 chips p300c, 180 W TDP) ofrece una alternativa de consumo energético contenido frente a GPU de datacenter.
- Validación de stacks de servicio OpenAI-compatible: desarrolladores de infraestructura pueden probar su capa de enrutamiento o monitorización contra un backend no-GPU con la misma interfaz.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card, medidos en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 237,1 | 2.159,5 | 51,01 | 274,2 | 4,985 | 4 chips bfp4-packed (d4096: 49,92) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite al repositorio de pesos para métricas de divergencia KL y precisión de respuesta.

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64, chip Tenstorrent Blackhole P150 (1 chip) o configuración QuietBox 2 con 4 chips p300c (180 W TDP).
- Requisitos de software: TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager`, SFPI 7.96.0 (instalado automáticamente por `install.sh` en el venv del bundle).
- Pesos: 23,41 GB en formato bfp4-packed, descargados desde Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix.
- No cabe en GPU de consumo: el bundle está diseñado exclusivamente para aceleradores Tenstorrent, no para CUDA ni ROCm.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`. El servidor es compatible con OpenAI.
- Latencia y throughput medidos: TTFT de 237,1 ms con ISL 512 y OSL 128, y 51,01 tokens/s de generación en el perfil de 4 chips (ver tabla de benchmarks).
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade tiempo de calentamiento inicial.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel de despliegue, el bundle se diferencia de stacks GPU (vLLM sobre CUDA, llama.cpp) en que apunta a hardware Tenstorrent Blackhole y no a NVIDIA/AMD.

| Aspecto | Muse-Glimmer-30B-tt-model | Alternativas GPU (vLLM/llama.cpp) |
|---|---|---|
| Hardware | Tenstorrent Blackhole P150 / QuietBox 2 | NVIDIA, AMD |
| Contexto servido | 4224 tokens | no disponible |
| Cuantización | bfp4-packed | GGUF, AWQ, GPTQ, etc. |
| Concurrencia | 1 petición (`max_num_seqs = 1`) | no disponible |
| Licencia | Apache-2.0 | variable |

## Limitaciones y advertencias

- Servidor HTTP de una sola petición simultánea (`max_num_seqs = 1`), no apto para cargas concurrentes de producción.
- Ventana de contexto limitada a 4224 tokens en el endpoint HTTP.
- Solo texto: las entradas de imagen y audio del modelo base no se enrutan por el endpoint HTTP en este bundle.
- El primer arranque compila kernels TT-NN por longitud de prompt, lo que introduce latencia de calentamiento y uso de disco en `.tt-cache`.
- Requiere hardware Tenstorrent Blackhole específico; no es portable a GPU convencional.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del modelo base en la información disponible.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache-2.0 del bundle y de los pesos permite uso comercial, pero conviene verificar los términos del modelo base meta-models/Muse-Glimmer-30B antes de desplegar en producción.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Muse-Glimmer-30B-tt-model
- Pesos: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
