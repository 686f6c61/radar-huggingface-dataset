# Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model es un paquete de despliegue (bundle) que permite ejecutar el modelo Qwen2.5-7B-Instruct-1M sobre aceleradores Tenstorrent Blackhole, concretamente en una tarjeta P150 (un chip Blackhole) o en configuraciones multi-chip como p300 (dos chips). No es un modelo entrenado desde cero: es un artefacto de inferencia optimizado que combina scripts, manifiesto y pesos cuantizados en formato bfp4-packed (6,27 GB) cargados desde el repositorio Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix.

El objetivo es ofrecer un servidor HTTP compatible con la API de OpenAI sobre hardware Tenstorrent, usando el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, gestionado mediante tt-model-manager. El modelo base, Qwen2.5-7B-Instruct-1M, es un transformer decoder-only de 7.000 millones de parámetros con ventana de contexto nominal de 1 millón de tokens, aunque en este despliegue concreto el servidor limita max_model_len a 4224 tokens.

Su relevancia radica en que demuestra inferencia de un LLM de 7B en un acelerador no NVIDIA con cuantización de 4 bits (bfp4), alcanzando 59,07 tokens/s de generación en un solo chip P150 y 77,72 tokens/s en dos chips p300, con un TTFT de 118,8 ms y 72,2 ms respectivamente para ISL 512 y OSL 128.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado a bfp4-packed para Tenstorrent Blackhole |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens en el modelo base; limitada a 4224 tokens (max_model_len) en este servidor |
| Tipos de cuantizacion | bfp4-packed (4 bits, formato block floating point de Tenstorrent) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0, copyright 2026 Jiyong Youn y Xylolabs Inc.; pesos: Apache-2.0 segun Qwen) |
| Formato de pesos | bfp4-packed (directorio bfp4-packed/, 6,27 GB); pesos originales del modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct-1M, un transformer decoder-only denso de 7B parámetros desarrollado por Alibaba Qwen, afinado para instrucciones y con soporte de contexto extendido hasta 1 millón de tokens. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La contribución específica de este repositorio es la adaptación para hardware Tenstorrent: los pesos se cuantizan a bfp4-packed y se ejecutan mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con OpenAI. La cuantización bfp4 (block floating point de 4 bits) reduce el peso a 6,27 GB, lo que permite cargar el modelo completo en un único chip Blackhole P150. La primera ejecución compila kernels TT-NN por longitud de prompt en el directorio .tt-cache, lo que introduce una latencia inicial de compilación.

## Capacidades

- Generación de texto conversacional e instruccional (pipeline text-generation).
- Razonamiento y respuesta a instrucciones, heredados del ajuste instruct de Qwen2.5.
- Soporte de tool calling / function calling, verificable mediante el comando tt-model check --tools.
- Capacidades multilingües del modelo base Qwen2.5 (no detalladas en la información disponible).
- Servidor HTTP compatible con la API de OpenAI, lo que facilita la integración con clientes y frameworks existentes.
- Ejecución en aceleradores Tenstorrent Blackhole (P150 de un chip, p300 de dos chips) con cuantización bfp4.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un LLM de 7B en una tarjeta Blackhole P150 mediante tt-model pull y tt-model serve, útil para equipos que quieren evaluar alternativas a GPU NVIDIA en entornos de borde o laboratorio.
- Servicio compatible con OpenAI para prototipos: al exponer un endpoint HTTP con la API de OpenAI en el puerto 20000, se puede conectar directamente a clientes y SDKs existentes sin adaptar el código.
- Pruebas de tool calling en pipelines de agentes: el comando tt-model check --tools permite validar llamadas a funciones, adecuado para integrar el modelo en flujos de automatización con herramientas externas.
- Evaluación de cuantización bfp4: investigadores que comparan la calidad de la cuantización de 4 bits frente a los pesos originales pueden usar este bundle junto con las métricas de divergencia KL y precisión publicadas en el repositorio de pesos.
- Benchmarking de aceleradores: las métricas de TTFT, tokens/s y J/tok permiten comparar el rendimiento de Blackhole P150 y p300 frente a GPU en cargas de ISL 512 / OSL 128.
- Demostraciones de inferencia de bajo consumo: con 75,9 W medidos en el perfil p150, el bundle es adecuado para escenarios donde el consumo energético es un criterio de selección.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 118,8 | 4.309,2 | 59,07 | 75,9 | 1,273 | 1 chip, bfp4-packed (d4096: 54,72) |
| p300 | 512 | 128 | 1 | 72,2 | 7.088,0 | 77,72 | - | - | 2 chips, bfp4-packed (d4096: 70,91) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite al repositorio Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix para datos de divergencia KL y precisión de verificación de respuestas.

## Requisitos de hardware

- VRAM/espacio de pesos: 6,27 GB en formato bfp4-packed (directorio bfp4-packed/).
- Acelerador: Tenstorrent Blackhole P150 (un chip) o configuración p300 (dos chips); el rendimiento se midió en QuietBox 2 con 4x Blackhole p300c a 180 W TDP.
- No es compatible con GPU NVIDIA/AMD ni con CPU: requiere hardware Tenstorrent y el stack ttnn 0.83.0.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisto por install.sh en el venv del bundle).
- Despliegue: tt-model-manager (tt-model pull / serve / check / stop); servidor HTTP compatible con OpenAI en el puerto configurable (ejemplo: 20000).
- Latencia y throughput: TTFT 118,8 ms y 59,07 tokens/s en p150; TTFT 72,2 ms y 77,72 tokens/s en p300, con ISL 512 y OSL 128.
- Consumo: 75,9 W en el perfil p150; 1,273 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model | 7B | 4224 tokens en servidor (1M en base) | bfp4-packed | Tenstorrent Blackhole P150/p300 | Apache-2.0 |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M tokens | safetensors (bf16/fp16) | GPU NVIDIA/AMD, CPU | Apache-2.0 |
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix | 7B | No disponible | bfp4-packed | Tenstorrent Blackhole | Apache-2.0 |

No se dispone en la información proporcionada de comparativas de rendimiento frente a despliegues en GPU (por ejemplo, vLLM sobre A100 o RTX 4090) para el mismo modelo base.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea: max_num_seqs = 1, por lo que no soporta batching concurrente de usuarios.
- Contexto efectivo limitado a 4224 tokens (max_model_len), muy por debajo del millón de tokens del modelo base.
- Primera ejecución lenta: compila kernels TT-NN por longitud de prompt en .tt-cache, lo que añade latencia inicial.
- Dependencia estricta de hardware Tenstorrent Blackhole y del stack ttnn 0.83.0; no es portable a GPU o CPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente y con poca validación comunitaria.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct-1M; no se han publicado métricas de calidad en este bundle.
- La licencia Apache-2.0 permite uso comercial, pero los pesos dependen de la licencia del modelo base Qwen/Qwen2.5-7B-Instruct-1M (también Apache-2.0).
- No se especifican los idiomas soportados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/ec82aea4c15adb1bafce0ca986583ecf6501dc75
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/b77bc8545e3ad25f0e968d4dc9c00fe55fbcf2ff
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
