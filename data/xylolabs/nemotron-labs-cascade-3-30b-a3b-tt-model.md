# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-tt-model es un bundle de inferencia autocontenido de `tt-model-manager` para ejecutar el modelo de texto NVIDIA Nemotron-Labs-Cascade-3-30B-A3B-A3B (30B totales, 3B activos, arquitectura Nemotron-H) sobre un único chip Tenstorrent Blackhole. Lo publica Xylolabs, que codifica los pesos en formato `bfp4-packed` (bfloat4 bloqueado) mediante cuantización GPTQ orientada a la pila Tensix/tt-metal/ttnn.

El bundle pesa 19,55 GB, está anclado al commit `f8bdc3e482` del repositorio de pesos `Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix` y expone una API HTTP compatible con OpenAI (`/health`, `/v1/models`, `/v1/chat/completions`). Está pensado para instalarse con `tt-model-manager` y servirse con `tensix-runner` y `tensix-kernels` sobre un chip Blackhole P150/p300c con `max_seq=4224` y decodificación trazada.

Su relevancia radica en que demuestra que un modelo MoE de 30B con 3B activos puede servirse en hardware Tenstorrent de un solo chip a 92,14 tok/s de decodificación (batch 1) y 890,19 tok/s de prefill 512, una alternativa no-GPU a las pilas CUDA para modelos abiertos de gran tamaño con cuantización de 4 bits bloqueada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer MoE, inferido del tag `nemotron_h`) |
| Parametros totales | 30B (según el identificador del modelo) |
| Parametros activos | 3B (según el identificador del modelo) |
| Longitud de contexto | 4224 tokens (`max_seq=4224` en la configuración del bundle) |
| Tipos de cuantizacion | bfloat4_b / `bfp4-packed` (cuantización GPTQ bloqueada a 4 bits para Tensix) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (pesos); scripts y manifiesto del bundle bajo Apache 2.0 |
| Formato de pesos | bundle `bfp4-packed/` de `tt-model-manager` (19,55 GB), anclado a commit `f8bdc3e482` |
| Modelo base | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` y `Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix` |
| Hardware objetivo | 1 chip Tenstorrent Blackhole (P150 / p300c), TDP 180 W |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El bundle reutiliza el modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (familia Nemotron-H) con una recodificación de pesos a `bfp4-packed` realizada por Xylolabs con cuantización GPTQ adaptada a Tenstorrent (repositorio `tensix-bfp-gptq`). El identificador 30B-A3B indica un transformer con mezcla de expertos de 30B parámetros totales y 3B activos por token; la model card no detalla el número de capas, expertos, ni composición del dataset de entrenamiento del modelo original.

La innovación relevante en este artefacto no está en el entrenamiento, sino en la pila de despliegue: los kernels `tensix-kernels` y el runtime `tensix-runner` ejecutan la decodificación trazada (traced decode) sobre un solo chip Blackhole, con paridad verificada entre ejecución eager y trazada (32/32 en la prueba de paridad), y soporte de thinking mode controlable por petición mediante `chat_template_kwargs.enable_thinking` (desactivado por defecto).

## Capacidades

- Generación de texto autoregresiva vía API HTTP compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional ("thinking") activable por petición con `chat_template_kwargs: {"enable_thinking": true}`; desactivado por defecto.
- Soporte de tool calling: el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Soporte de streaming con listas y ocultación de cadenas de parada en las respuestas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Servicio de chat compatible con OpenAI en hardware Tenstorrent: el bundle expone `/v1/chat/completions`, por lo que cualquier cliente OpenAI (SDK, LangChain, LiteLLM) puede apuntar a `http://host:8000/v1` sin adaptadores. Adecuado cuando se quiere evitar GPUs NVIDIA en el nodo de inferencia.
- Asistentes con razonamiento activable bajo demanda: con thinking desactivado por defecto se obtiene baja latencia para peticiones simples, y se activa solo para consultas que requieran cadena de razonamiento, reduciendo coste computacional en el chip único.
- Agentes con tool calling: el soporte de function calling con tipos de argumento preservados permite integrar el modelo en bucles de agente (búsqueda, cálculo, acceso a APIs) sobre Blackhole con 4224 tokens de contexto.
- Inferencia en entornos con restricciones de consumo energético: el chip p300c mide 92 tok/s de decodificación con un límite de TDP de 180 W, lo que lo hace apto para despliegues edge o en centros de datos con presupuesto térmico ajustado.
- Evaluación y prototipado de la pila Tenstorrent: el bundle es autocontenido (19,55 GB con pesos incluidos y commit fijado), útil para reproducir resultados y validar kernels `tt-metal`/`ttnn` sin depender de versiones externas.
- Sustitución de backends CUDA en pipelines existentes: al mantener el formato de API OpenAI, se puede conmutar un servicio vLLM/TGI por `tt-model serve` manteniendo clientes y contratos de petición.
- Docencia e investigación sobre cuantización de 4 bits bloqueada: el pipeline GPTQ `bfp4` sobre arquitecturas MoE Nemotron-H sirve como referencia reproducible para estudiar la pérdida de calidad de cuantización en chips no-GPU.

## Benchmarks y rendimiento

Datos medidos en un chip Blackhole p300c (límite TDP 180 W, batch 1, decodificación trazada sencilla, MTP desactivado, con `--kernels`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Paridad |
|---|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 890,19 | 92,14 | 90,06 | eager==traced 32/32 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware: un chip Tenstorrent Blackhole (`P150` o `p300c`, configuración de 1 chip); en la model card se menciona TT-QuietBox 2 como sistema de referencia.
- VRAM/peso en memoria: el bundle `bfp4-packed/` ocupa 19,55 GB en disco; la memoria efectiva depende de la colocación en el chip, no se detalla en la información disponible.
- Consumo: 180 W de límite TDP en el chip p300c durante las mediciones.
- Contexto máximo configurado: `max_seq=4224`.
- Despliegue: `tt-model-manager` (`tt-model pull` / `tt-model serve`), con runtime `tensix-runner` y kernels `tensix-kernels`; instalación con `uv tool install git+https://github.com/tenstorrent/tt-model-manager.git`.
- No apto para GPU de consumo (RTX 4090, etc.): el formato `bfp4-packed` está diseñado para Tensix y la pila es específica de Tenstorrent; vLLM, llama.cpp, Ollama y TGI no están soportados en la información disponible.
- Rendimiento medido: prefill 512 a 890,19 tok/s; decodificación a 92,14 tok/s con contexto 0 y 90,06 tok/s con contexto 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-tt-model | 30B totales, 3B activos | 4224 | `bfp4-packed`, 1 chip Blackhole | openmdw-1.1 + Apache 2.0 (scripts) | HF, bundle `tt-model-manager` |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | 30B totales, 3B activos | no disponible | pesos originales NVIDIA (no disponible el formato en la información) | no disponible | HF |
| `Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix` | 30B totales, 3B activos | no disponible | pesos Tenstorrent Tensix (`bfp4-packed/`), commit `f8bdc3e482` | no disponible | HF |

No se dispone de datos de rendimiento comparables para los modelos anteriores en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4224 tokens, menor que la de modelos actuales de 30B (típicamente 32K-128K), lo que restringe casos de uso con documentos largos.
- El artefacto es específico de Tenstorrent Blackhole: no es portable a GPU NVIDIA/AMD ni ejecutable con vLLM, llama.cpp u Ollama.
- La cuantización bfloat4 bloqueada introduce pérdida de precisión frente a bfloat16; no se han publicado evaluaciones de calidad del modelo cuantizado frente al original.
- La model card no documenta idiomas soportados, sesgos, ni tasas de alucinación.
- Los pesos heredan la licencia OpenMDW-1.1 del modelo base NVIDIA; es necesario revisar sus condiciones antes de uso comercial. Los scripts y el manifiesto del bundle son Apache 2.0.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte y mantenimiento comunitarios, con cambios recientes en el comportamiento de tool calling y streaming (changelog del 2026-12-30) que requieren volver a descargar el bundle.
- `max_seq=4224` y decodificación trazada implican que configuraciones de mayor contexto o decodificación no trazada no están cubiertas por los datos medidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-tt-model/
- Repositorio `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
