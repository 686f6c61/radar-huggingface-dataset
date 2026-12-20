# Xylolabs/Nanbeige4.3-3B-tt-model

## Resumen

Nanbeige4.3-3B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo base Nanbeige/Nanbeige4.3-3B sobre hardware Tenstorrent Blackhole, concretamente en una sola chip P150. No es un modelo entrenado desde cero, sino una adaptación de inferencia: los pesos se cargan desde el repositorio Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix en formato bfp8-packed (5,41 GB) y se sirven mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo una API HTTP compatible con OpenAI.

El interés de esta ficha radica en que documenta una alternativa de inferencia sobre aceleradores Tenstorrent (no GPU convencional) para un modelo de 3.000 millones de parámetros con licencia Apache-2.0. El bundle incluye scripts de instalación, gestión de caché de kernels (`.tt-cache`) y un servidor de inferencia con soporte de tool calling. La información pública disponible es escasa: no hay datos de arquitectura del modelo base, idiomas, benchmarks de calidad ni número de parámetros activos.

Advertencia importante: la model card describe únicamente el entorno de ejecución y el rendimiento medido en Blackhole; las características del modelo subyacente (entrenamiento, capacidades, evaluación) no están documentadas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Nanbeige/Nanbeige4.3-3B; la model card no describe la arquitectura) |
| Parametros totales | 3B (según el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor del bundle |
| Tipos de cuantizacion | bfp8-packed (formato propietario de Tenstorrent, 5,41 GB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream Apache-2.0) |
| Formato de pesos | bfp8-packed (repositorio Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix, revisión 46dca4d0989b) |
| Hardware objetivo | 1 chip Tenstorrent Blackhole P150 (32 GB GDDR6) |
| Stack de ejecución | tensix-runner + tensix-kernels sobre ttnn 0.83.0, servidor HTTP compatible con OpenAI |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, tt-model-manager, SFPI 7.96.0 |
| Concurrencia | Single-user (`max_num_seqs: 1`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo Nanbeige/Nanbeige4.3-3B ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo único que se especifica es el pipeline de inferencia: los pesos se almacenan en formato bfp8-packed y se ejecutan mediante kernels Tensix compilados con ttnn 0.83.0 sobre una chip Blackhole P150. El primer arranque compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, lo que implica un coste inicial de compilación que después se reutiliza.

El bundle se distribuye a través de tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`) y expone un endpoint HTTP compatible con la API de OpenAI. No se menciona decodificación especulativa, attention lineal ni otras innovaciones de arquitectura; de hecho, las mediciones indican "plain decode without MTP" (sin multi-token prediction).

## Capacidades

- Generación de texto mediante un servidor HTTP compatible con OpenAI, invocable con `tt-model check "..."`.
- Soporte de tool calling / function calling, verificado con el comando `tt-model check --tools`.
- Ejecución en una única chip Blackhole P150 (32 GB GDDR6) o escalado a 2 y 4 chips (perfiles p300 y p300x2).
- Contexto por defecto de 4.224 tokens en el servidor del bundle.
- Sin datos disponibles sobre capacidades multilingües, razonamiento, código, matemáticas, visión, audio ni modo de pensamiento (la model card no las documenta).

## Casos de uso

- Despliegue en entornos Tenstorrent Blackhole: el bundle permite servir Nanbeige4.3-3B en una chip P150 sin GPU NVIDIA, usando `tt-model serve` y un endpoint compatible con OpenAI, lo que facilita integrarlo en aplicaciones existentes que ya hablan la API de OpenAI.
- Prototipado de asistentes conversacionales en hardware de bajo consumo: con 76,9 W medidos en p150 y 54,18 tokens/s de generación, es adecuado para demos y entornos de desarrollo donde la eficiencia energética importa más que el throughput agregado.
- Integración con agentes y herramientas: el soporte de tool calling (`tt-model check --tools`) permite conectar el modelo a funciones externas en flujos de automatización de un solo usuario.
- Evaluación de la pila de software Tenstorrent: el bundle sirve como referencia reproducible para medir TTFT, tokens/s y consumo con perfiles p150, p300 y p300x2 en configuraciones ISL 512 / OSL 128.
- Generación de texto en entornos air-gapped o de laboratorio: al requerir Linux x86_64 y TT-KMD >= 2.11 pero no servicios en la nube, encaja en instalaciones locales con hardware Tenstorrent.
- Banco de pruebas para cuantización bfp8: permite comparar el comportamiento de los pesos bfp8-packed frente a otras precisiones del mismo modelo base en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 182,0 | 2.812,6 | 54,18 | 76,9 | 1,380 | 1 chip bfp8-packed (d4096: 47,47) |
| p300 | 512 | 128 | 1 | 108,6 | 4.716,5 | 85,16 | 140,4 | 1,588 | 2 chips bfp8-packed (d4096: 73,12) |
| p300x2 | 512 | 128 | 1 | 114,4 | 4.476,8 | 87,76 | 233,0 | 2,344 | 4 chips bfp8-packed (d4096: 77,07) |

## Requisitos de hardware

- VRAM/memoria: 1 chip Tenstorrent Blackhole P150 con 32 GB GDDR6; los pesos bfp8-packed ocupan 5,41 GB.
- GPU recomendadas: no aplica GPU convencional; el bundle está diseñado para Blackhole P150 (perfil p150), p300 (2 chips) y p300x2 (4 chips).
- ¿Cabe en GPU de consumo? No se contempla: el bundle depende de TT-KMD y de kernels Tensix, no de CUDA.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI; el tag `vllm` aparece en los metadatos del repositorio, pero la model card no detalla un flujo vLLM.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por `install.sh` si es necesario).
- Latencia y throughput: TTFT de 182,0 ms (p150), 108,6 ms (p300) y 114,4 ms (p300x2) para ISL 512 / OSL 128; generación de 54,18, 85,16 y 87,76 tok/s respectivamente; consumo de 76,9, 140,4 y 233,0 W; 1,380, 1,588 y 2,344 J/tok.
- Concurrencia: limitada a un solo usuario (`max_num_seqs: 1`).
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base Nanbeige4.3-3B en la información proporcionada, por lo que no es posible comparar métricas de evaluación con alternativas. A continuación se compara únicamente el aspecto de despliegue frente a otras formas de servir un modelo de 3B:

| Aspecto | Nanbeige4.3-3B-tt-model | Servido en GPU (p. ej. vLLM + 3B en FP16/BF16) | Servido en CPU (llama.cpp + GGUF Q4) |
|---|---|---|---|
| Hardware | 1 chip Blackhole P150 (32 GB GDDR6) | GPU NVIDIA con >= 8-16 GB VRAM | CPU x86_64 con 4-8 GB RAM |
| Formato de pesos | bfp8-packed (5,41 GB) | safetensors BF16/FP16 | GGUF cuantizado |
| Contexto por defecto | 4.224 tokens | Depende del modelo base | Depende del modelo base |
| Concurrencia | 1 usuario | Múltiples usuarios | 1 usuario típicamente |
| Licencia | Apache-2.0 | Apache-2.0 (upstream) | Apache-2.0 (upstream) |
| Throughput medido | 54,18 tok/s (p150) | No disponible | No disponible |

Los datos de las columnas de GPU y CPU son orientativos y no provienen de la model card; no hay mediciones comparables publicadas en la información disponible.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`): no apto para cargas concurrentes sin escalar a más chips o a otra pila.
- Contexto por defecto limitado a 4.224 tokens; no se documenta si puede ampliarse.
- Primer arranque lento por compilación de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia estricta de Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 y una chip Blackhole (32 GB GDDR6); no funciona en GPU NVIDIA/AMD ni en macOS.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni evaluación de calidad del modelo base.
- Las métricas de rendimiento se midieron en Blackhole p300c (TT-QuietBox 2) con batch 1 y decodificación simple sin MTP; el rendimiento real puede variar según la carga y la versión de ttnn.
- La licencia Apache-2.0 permite uso comercial, pero los pesos provienen del repositorio upstream y conservan su licencia; conviene verificar los términos del modelo base Nanbeige/Nanbeige4.3-3B antes de producción.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-tt-model
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
