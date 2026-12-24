# Xylolabs/Qwen3-4B-Instruct-2507-tt-model

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-tt-model es un paquete de despliegue para ejecutar el modelo Qwen3-4B-Instruct-2507 en hardware Tenstorrent Blackhole (un chip P150). Incluye los scripts, kernels y servidor HTTP compatible con la API de OpenAI (ttnn 0.83.0) necesarios para cargar los pesos ya empaquetados en formato bfp8-packed y servir inferencias de generacion de texto sobre un chip Blackhole de 32 GB de GDDR6.

El modelo base es Qwen3-4B-Instruct-2507, un transformer de 4 000 millones de parametros desarrollado por el equipo Qwen (Alibaba), con licencia Apache 2.0. El paquete de Xylolabs resuelve el problema de la portabilidad de modelos LLM a acceleradores no-GPU (Tenstorrent) usando la herramienta tt-model-manager y el entorno tensix-runner/tensix-kernels.

Es relevante dentro del ecosistema de IA open source porque demuestra una via de inferencia en hardware asiático alternativo (Tenstorrent Blackhole) con un servidor compatible con la API de OpenAI, permitiendo sustituir GPUs NVIDIA por acceleradores Tensix manteniendo el mismo contrato de API para aplicaciones que ya usan vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507, modelo base de Qwen) |
| Parametros totales | 4 000 millones (4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4 224 tokens por defecto (segun las limitaciones indicadas) |
| Tipos de cuantizacion | bfp8-packed (formato nativo de Tenstorrent); no se indica GGUF ni otros |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Apache-2.0, Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos: licencia upstream apache-2.0) |
| Formato de pesos | bfp8-packed (5,43 GB) en repo Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix (commit 6f9fea42478d) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de aproximadamente 4 000 millones de parametros, ajustado para instrucciones (Instruct). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineamiento en esta variante concreta.

Esta variante de Xylolabs no modifica el modelo sino su empaquetado y despliegue: los pesos se almacenan en formato bfp8-packed (bloque de coma flotante de 8 bits, formato de Tenstorrent) con un tamano de 5,43 GB, y se sirven mediante tensix-runner y tensix-kernels sobre ttnn==0.83.0. El servidor expone un endpoint HTTP compatible con la API de OpenAI. La inferencia se realiza en modo decode plano sin MTP (multi-token prediction), con telemetria hwmon a 4 Hz para medir consumo (W) y energia (J/token).

## Capacidades

- Generacion de texto en instrucciones (modelo Instruct).
- Razonamiento y respuesta conversacional: pensado para instrucciones directas; no se menciona modo thinking con etiquetas think en la informacion disponible.
- Soporte de tool calling: la model card incluye `tt-model check --tools`, lo que indica soporte de function calling en el flujo de comprobacion.
- Ejecucion como servidor HTTP compatible con la API de OpenAI (endpoint de chat completions generico).
- Despliegue en hardware Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) y P300x2 (4 chips), con perfiles de rendimiento documentados.
- Capacidades multilingues: no disponibles en la informacion proporcionada (no se enumeran idiomas).
- No se mencionan capacidades de vision, audio o multimodal.

## Casos de uso

- Sustitucion de capas de inferencia compatibles con la API de OpenAI en aplicaciones existentes: al exponer un endpoint OpenAI-compatible en `--port 20000`, permite redirigir clientes que hoy usan vLLM o OpenAI Chat Completions hacia un chip Tenstorrent sin modificar el codigo de aplicacion.
- Desarrollo local con hardware alternativo a GPU NVIDIA: laboratorios y desarrolladores que dispongan de un chip Blackhole P150 pueden ejecutar un modelo Instruct de 4B con 4 224 tokens de contexto sin depender de CUDA ni de GPUs de consumo.
- Evaluacion de modelos en entornos de bajo consumo energetico: los datos de telemetria (78,6 W en P150, 138,6 W en P300) permiten estudiar el coste energetico por token (0,903 J/token en P150) en comparacion con GPUs.
- Prototipos de agentes con tool calling: el soporte de `--tools` facilita probar flujos de function calling y agentes multi-paso en un servidor local de un solo usuario (`max_num_seqs: 1`).
- Generacion de codigo asistida en un solo usuario: para un desarrollador que ejecute un asistente personal de codigo en un servidor con chip Blackhole donde el trafico es de un usuario a la vez.
- Pruebas de integracion continua con hardware no-GPU: pipelines que validen servidores OpenAI-compatible sobre Tenstorrent en entornos Linux x86_64 con TT-KMD >= 2.11.
- Demostraciones tecnicas de despliegue en accelerator Tensix: util para articulos y benchmarking de hardware emergente en IA open source con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de servidor:

| Profile | ISL | OSL | Users | TTFT | pp | tg | W | J/tok | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 119,0 | 4 302,3 | 84,06 | 78,6 | 0,903 | 1 chip, bfp8-packed (d4096: 72,02) |
| p300 | 512 | 128 | 1 | 77,5 | 6 604,3 | 124,29 | 138,6 | 1,024 | 2 chips, bfp8-packed (d4096: 106,53) |
| p300x2 | 512 | 128 | 1 | 65,0 | 7 877,7 | 132,95 | 218,8 | 1,517 | 4 chips, bfp8-packed (d4096: 114,50) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

## Requisitos de hardware

- Hardware: un chip Tenstorrent Blackhole (32 GB GDDR6); se recomienda Linux x86_64 y TT-KMD >= 2.11.
- Perfiles documentados: P150 (1 chip), P300 (2 chips), P300x2 (4 chips), medidos en TT-QuietBox 2 con TDP de 180 W.
- VRAM/consumo: no se indica un requisito de VRAM por cuantizacion (el hardware no tiene VRAM convencional; los pesos bfp8-packed son de 5,43 GB y caben en 32 GB de GDDR6 del chip).
- GPU NVIDIA: no aplica; este paquete no se ejecuta en CUDA. No cabe en GPU de consumo con este formato y toolchain.
- Despliegue: `tt-model pull Xylolabs/Qwen3-4B-Instruct-2507-tt-model --with-weights`, `tt-model serve ... --port 20000`, comprobacion con `tt-model check` y `tt-model check --tools`, y parada con `tt-model stop`. Requiere `tt-model-manager`.
- Latencia y throughput: TTFT de 119,0 ms (P150), 77,5 ms (P300), 65,0 ms (P300x2); throughput de generacion (tg) de 84,06 tok/s (P150), 124,29 tok/s (P300) y 132,95 tok/s (P300x2) con batch 1, ISL 512, OSL 128.
- Primera ejecucion: los kernels TT-NN se compilan por longitud de prompt en `.tt-cache`, lo que anade una latencia inicial.

## Comparativa con modelos similares

No se han encontrado comparaciones publicadas con otros paquetes equivalentes (deployment de Qwen3-4B en hardware Tenstorrent) en la informacion disponible. Como referencia del base model:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base model) | 4B (denso) | no disponible en esta informacion | Apache-2.0 | Hugging Face (Qwen) |
| Xylolabs/Qwen3-4B-Instruct-2507-tt-model | 4B | 4 224 tokens por defecto | Apache-2.0 | Hugging Face (Xylolabs) |
| Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix (pesos) | 4B | no disponible | Apache-2.0 (upstream) | Hugging Face (Xylolabs) |

No se dispone de datos de rendimiento de modelos comparables en esta informacion.

## Limitaciones y advertencias

- Servidor de un solo usuario (`max_num_seqs: 1`); no apto para carga concurrente.
- Contexto por defecto de 4 224 tokens; no se indica soporte para ventanas superiores en este paquete.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que aumenta la latencia inicial.
- Requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; fuera de ese entorno no se ejecuta.
- No se enumeran idiomas soportados en la informacion disponible; el multilingue no esta garantizado.
- Riesgo de alucinacion propio de un modelo de 4B, agravado en tareas de conocimiento extenso; no hay benchmarks publicados en esta informacion para cuantificarlo.
- Sesgos conocidos no documentados en la model card disponible.
- Licencia Apache-2.0 permite uso comercial, pero los pesos upstream mantienen su licencia Apache-2.0 y los scripts/servidor son Apache-2.0 (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.); verificar la compatibilidad de atribucion al redistribuir.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No usa MTP (multi-token prediction); el decode es plano, lo que limita el throughput frente a variantes con decodificacion especulativa.
- Sin datos de cuantizaciones alternativas (GGUF, etc.), lo que limita su portabilidad fuera de Tenstorrent.

## Enlaces

- Hugging Face (ficha del paquete): https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-tt-model
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (activos de marca): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
