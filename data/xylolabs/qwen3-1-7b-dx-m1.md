# Xylolabs/Qwen3-1.7B-DX-M1

## Resumen

Qwen3-1.7B-DX-M1 es una conversión cuantizada del modelo Qwen/Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1. No se trata de un modelo nuevo con entrenamiento propio, sino de grafos DXNN de 6 bits (w6) generados con la librería dxrt y el runtime dx-open-runtime, pensados para inferencia en el borde en hardware NPU de bajo consumo. El repositorio ocupa 8,7 GB e incluye el pack de tokenizer, los grafos de decodificación y grafos de prefill en INT8.

La relevancia de esta publicación está en que permite ejecutar un modelo de 1.700 millones de parámetros sobre una NPU M.2 con PCIe 3.0 x4, con velocidades de decodificación de en torno a 24 tokens/s y un primer token de 0,64 s cuando se usan los grafos de prefill. El trabajo reparte la inferencia: la NPU ejecuta las proyecciones y la LM head, mientras que el host (CPU) se encarga de embeddings, normalizaciones, RoPE, la atención sobre la caché KV y el muestreo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado a grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens con grafos de prefill activados (según la model card); no disponible sin prefill |
| Tipos de cuantizacion | W6 (6 bits) en el build principal; builds alternativos de 5,5 y 5,0 bits; grafos de prefill en INT8 |
| Idiomas soportados | no disponibles en la ficha; el modelo base Qwen3-1.7B es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (librería dxrt), con pack de tokenizer y directorios de prefill; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 de tipo transformer decoder-only con 1.700 millones de parámetros, heredada del checkpoint Qwen/Qwen3-1.7B (commit 70d244cc86cc). Xylolabs no ha entrenado el modelo: ha realizado una cuantización post-entrenamiento (relación "quantized" respecto al modelo base) a 6 bits para generar grafos DXNN ejecutables en la NPU DEEPX DX-M1.

La innovación técnica es el particionado de la inferencia: la NPU asume las proyecciones lineales y la LM head, mientras que el host ejecuta embeddings, normalizaciones, RoPE, atención sobre la caché KV y muestreo. Se ofrecen tres builds (principal a 6 bits, t5.5 a 5,5 bits y t5 a 5,0 bits) con distintos compromisos de memoria y calidad; el build principal incluye además grafos de prefill en INT8 (prefill_s16) que reducen el tiempo al primer token de 4,5 s a 0,64 s. No hay información sobre datos de entrenamiento, RLHF/DPO ni innovaciones propias del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy, orientada a inferencia de baja latencia en NPU.
- Ejecución en hardware de borde DEEPX DX-M1, no en GPU convencional.
- Soporte de contexto hasta 1.024 tokens cuando se usan los grafos de prefill INT8.
- Tres niveles de compresión (6, 5,5 y 5,0 bits) para ajustar memoria y calidad.
- Capacidades del modelo base Qwen3-1.7B (razonamiento, código, matemáticas, multilingüe) heredadas, aunque la model card no las detalla ni las evalúa por tarea.
- No se documenta soporte de tool calling, function calling, agentes ni visión en esta versión cuantizada.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el modelo está empaquetado específicamente para esta NPU vía dx-open-runtime y M.2 PCIe 3.0 x4, con lo que se puede integrar en equipos embebidos sin GPU.
- Asistentes locales de texto en entornos con restricciones de memoria: los builds de 5,0 bits ocupan 1,01 GiB en grafos de decodificación y permiten ejecutar el modelo cuando la memoria de la tarjeta es limitada, a costa de un arranque de prompt más lento.
- Generación de respuestas en aplicaciones industriales o de automatización: con 23,9 tokens/s de decodificación y 0,64 s hasta el primer token, es adecuado para respuestas interactivas de longitud moderada (hasta 1.024 tokens de contexto).
- Prototipado de pipelines con Qwen3-1.7B en Linux: la ejecución mediante `dx_open_llm` y el tokenizer incluido permiten validar prompts y calidad de cuantización antes de desplegar en NPU.
- Evaluación de cuantización: los builds t5.5 y t5 permiten medir el impacto de la compresión en KL/top-1 frente a FP32 (0,044/90,8 % en WikiText-2 para el build principal).
- Despliegue en entornos sin GPU: al ejecutarse sobre NPU y CPU host, evita depender de CUDA y reduce el consumo del sistema.

## Benchmarks y rendimiento

Datos publicados en la model card para DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, dxm1-open 3.2.2, prompt de 128 tokens, 128 tokens greedy, media de 3 ejecuciones a ≤70 °C, firmware 2.8.1. La precisión (firmware 2.7.6) se mide frente a FP32 sobre 4.088 filas de WikiText-2 y 317 filas de chat, token a token.

| Metrica | Build principal | t5.5 | t5 |
|---|---:|---:|---:|
| Decode | 23,9 tokens/s (41,8 ms) | 24,3 tokens/s (41,1 ms) | 24,5 tokens/s (40,8 ms) |
| Primer token | 0,64 s | 4,5 s | 4,5 s |
| WikiText-2 KL / top-1 | 0,044 / 90,8 % | 0,059 / 89,3 % | 0,081 / 88,0 % |
| Chat KL / top-1 | 0,033 / 95,0 % | 0,089 / 92,4 % | 0,107 / 87,7 % |
| Respuestas correctas (BF16: 29/33) | 29/33 | 26/33 | 25/33 |
| Grafos de decodificacion | 1,21 GiB, 6 bits | 1,11 GiB, 5,5 bits | 1,01 GiB, 5,0 bits |

El build principal iguala las 29/33 respuestas de BF16 y alcanza 30/33 si se añaden sus grafos de prefill (1,32 GiB adicionales). Los builds reducidos son aproximadamente un 2 % más rápidos en decodificación pero arrancan más tarde porque procesan el prompt token a token.

## Requisitos de hardware

- NPU DEEPX DX-M1 como acelerador principal (M.2 PCIe 3.0 x4 en el banco de pruebas documentado); no se detalla soporte de otras GPUs.
- Grafos de decodificación: 1,21 GiB (6 bits), 1,11 GiB (5,5 bits) y 1,01 GiB (5,0 bits); los grafos de prefill añaden 1,32 GiB.
- Host x86-64 Linux (Ryzen 5 9600X en las pruebas) con driver dxm1-open y firmware 2.8.1; la CPU ejecuta embeddings, normas, RoPE, atención y muestreo.
- Tamaño total del repositorio: 8,7 GB, incluyendo todos los builds y el tokenizer.
- No cabe en GPU de consumo: el paquete está pensado para NPU DX-M1, no para CUDA ni ROCm.
- Despliegue mediante `dx_open_llm` compilado en Rust desde dx-open-runtime v0.5.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 23,9 tokens/s en decodificación, 0,64 s hasta el primer token con prefill y 4,5 s sin prefill.
- Dependencia de Python `tokenizers<1` para generar los IDs del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-DX-M1 | 1,7 B | 1.024 tokens (con prefill) | NPU DEEPX DX-M1 | Apache 2.0 | Cuantizado a 6/5,5/5,0 bits; 23,9 tokens/s en DX-M1 |
| Qwen/Qwen3-1.7B | 1,7 B | no disponible en esta ficha | GPU/CPU genéricos | Apache 2.0 | Modelo base en BF16; referencia de precisión (29/33 respuestas) |
| Otros builds DXNN para DX-M1 | no disponible | no disponible | NPU DEEPX DX-M1 | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (NPU de borde) en la documentación suministrada.

## Limitaciones y advertencias

- El contexto está limitado a 1.024 tokens cuando se activan los grafos de prefill; sin prefill, la model card no especifica un límite distinto.
- La cuantización a 6 bits introduce deriva respecto a FP32: KL de 0,044 en WikiText-2 y 0,033 en chat en el build principal; los builds t5.5 y t5 degradan la precisión (hasta 25/33 respuestas frente a 29/33).
- Dependencia de hardware muy específica: requiere una NPU DEEPX DX-M1 y el stack dx-open-runtime/dxm1-open; no es portable a GPU o CPU convencionales.
- Sesgos y riesgos de alucinación: no documentados en la ficha; se heredan los del modelo base Qwen3-1.7B.
- Idiomas soportados no confirmados en esta versión cuantizada.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente de DEEPX Co., Ltd., que no lo respalda ni patrocina.
- El repo (8,7 GB) contiene múltiples builds y grafos; es necesario seleccionar los directorios correctos para no cargar memoria innecesaria.
- Actualización reciente (23 de diciembre de 2026) y solo 48 descargas: poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (recursos gráficos): https://github.com/XylolabsInc/tensix-bfp-gptq
