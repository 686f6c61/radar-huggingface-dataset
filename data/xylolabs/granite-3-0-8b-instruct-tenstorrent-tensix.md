# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

Este repositorio contiene una versión cuantizada de `ibm-granite/granite-3.0-8b-instruct` preparada específicamente para las NPU Tenstorrent Tensix (Wormhole y Blackhole). El trabajo lo publica Xylolabs y no modifica la arquitectura del modelo base: se limita a reformatear y cuantizar los pesos en formatos nativos de Tensix (block-floating-point `bfloat8_b` y `bfloat4_b`, con plegado de escalas residuales) para que puedan ejecutarse con el stack `tt-metal`/`ttnn`/`tt-forge` mediante el runner `tensix-runner`.

El modelo subyacente es un transformer de 8.000 millones de parámetros con 128.000 tokens de contexto, licencia Apache 2.0 y capacidades de generación de texto, razonamiento, código y tool calling, heredadas íntegramente del modelo base de IBM. La aportación de este repo es doble: por un lado, ofrece tres carpetas con distintos niveles de compresión (BF16, BFP8 y BFP4) y sus métricas de divergencia KL respecto a BF16; por otro, publica cifras de rendimiento reales sobre una placa TT-QuietBox 2 con un chip Blackhole.

Es relevante ahora porque demuestra que un modelo de 8B puede ejecutarse en hardware de inferencia alternativo a GPU con un throughput de decodificación de 20-28,8 tok/s y un consumo de 65-67 W, con una degradación de calidad controlada (KL medio de 0,00120 para BFP8 y 0,06716 para BFP4 frente a BF16).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `ibm-granite/granite-3.0-8b-instruct`), pesos reformateados a tiles Tensix |
| Parámetros totales | ~8.000 millones (heredados del modelo base) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base declara 128.000 tokens) |
| Tipos de cuantización | BF16 con escala residual plegada; BFP8 (`bfloat8_b` en atención y MLP, resto BF16); BFP4 (`bfloat4_b` en atención y MLP, resto BF16) |
| Idiomas soportados | no disponibles (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) |
| Tamaño del repositorio | 30,1 GB |
| Tamaño por carpeta (empaquetada) | BF16: 16,34 GB; BFP8: 9,277 GB; BFP4: 5,292 GB |
| Pipeline | text-generation |
| Modelo base | `ibm-granite/granite-3.0-8b-instruct` (relación: quantized) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base de IBM Granite 3.0 de 8B, un transformer denso de tipo decoder-only con atención multi-cabeza estándar. Este repositorio no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card original de IBM.

La innovación técnica de esta publicación está en la capa de cuantización y empaquetado: los pesos de atención y MLP se convierten a formatos block-floating-point nativos de Tensix (`bfloat8_b` y `bfloat4_b`), con las escalas residuales plegadas en BF16 y el resto de capas (embeddings, normalizaciones, cabeza de salida) mantenidas en BF16. Los tensores se almacenan como tiles Tensix mediante archivos `tensix_pack.json` y `quant4.json`, y se cargan con `tensix-runner` (requiere `e4361257` o posterior) o se desempaquetan a BF16 con `tensix_bfp.packed` del proyecto `tensix-bfp-gptq`. La fidelidad numérica se mide con divergencia KL media sobre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M: 0,000832725213 para BF16, 0,00120 para BFP8 y 0,06716 para BFP4. Además, en dispositivo se verifica que 32 tokens greedy coinciden con `transformers` sobre los mismos pesos y que las capas 0, 20 y 39 alcanzan un PCC de al menos 0,99997.

## Capacidades

- Generación de texto en inglés y coreano (idiomas evaluados en la validación KL); el resto de idiomas del modelo base no está documentado en esta ficha.
- Razonamiento, código y matemáticas heredados de Granite 3.0 8B Instruct.
- Soporte de tool calling y function calling, propio del modelo base Instruct.
- Capacidades de agente y razonamiento multi-paso, también heredadas del modelo base.
- Ejecución en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` sobre `tt-metal`/`ttnn`/`tt-forge`.
- Tres perfiles de precisión seleccionables (BF16, BFP8, BFP4) con distinto tamaño y fidelidad numérica.
- Desempaquetado a BF16 para su uso en `transformers` sin hardware Tenstorrent.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar el modelo en placas Wormhole o Blackhole con `tensix-runner` para servir generación de texto en entornos donde no se quiere depender de GPU NVIDIA; el chip Blackhole alcanza 4.181 tok/s de prefill y 28,8 tok/s de decodificación con BFP8.
- Evaluación de cuantización en hardware: comparar empíricamente BF16, BFP8 y BFP4 sobre el mismo modelo midiendo KL y throughput, útil para decidir el compromiso calidad/tamaño antes de pasar a producción.
- Servicio de chat de bajo consumo: con 65-67 W de consumo por chip en decodificación, es adecuado para despliegues con restricciones energéticas o de refrigeración, manteniendo un throughput de 20-28,8 tok/s por usuario.
- Generación de código asistida: el modelo base soporta tool calling y generación de código; puede integrarse en asistentes de IDE o pipelines de revisión ejecutándose en infraestructura Tenstorrent.
- Atención al cliente multi-turno: el modelo base tiene ventana de contexto de 128.000 tokens (según IBM), lo que permite conversaciones largas con historial extenso; en esta ficha no se verifican cifras de contexto propias.
- Razonamiento y resolución de problemas en entornos aislados: el formato empaquetado y la licencia Apache 2.0 facilitan el despliegue on-premise en infraestructura controlada.
- Investigación en formatos block-floating-point: el repositorio sirve como referencia reproducible para estudiar el impacto de `bfloat8_b` y `bfloat4_b` con plegado de escalas residuales en modelos de 8B.
- Prototipado en `transformers`: desempaquetar la carpeta BFP4 o BFP8 a BF16 y ejecutar en GPU/CPU para validar comportamiento antes de portar a la NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados son métricas de fidelidad numérica (KL respecto a BF16) y de rendimiento en hardware Tenstorrent Blackhole:

| Carpeta | Tamaño (GB) | KL medio vs BF16 |
|---|---:|---:|
| BF16 (`bf16/`) | 16,34 | 0,000832725213 |
| BFP8 (`bfp8-packed/`) | 9,277 | 0,00120 |
| BFP4 (`bfp4-packed/`) | 5,292 | 0,06716 |

Rendimiento en un chip Blackhole de una placa p300c (TT-QuietBox 2, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones con `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BF16 | 4.092 | 125,1 | 20,0 | 19,1 | 65,4 |
| BFP8 | 4.181 | 122,5 | 28,8 | 26,9 | 67,0 |

No se publican cifras de rendimiento para BFP4 en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; el benchmark se ha realizado sobre un chip Blackhole de una placa p300c (TT-QuietBox 2).
- Memoria requerida en dispositivo: el repositorio ocupa 30,1 GB en total; por carpeta, 16,34 GB (BF16), 9,277 GB (BFP8) y 5,292 GB (BFP4) empaquetados.
- No cabe en GPU de consumo en formato Tensix empaquetado; para ejecutarlo en GPU o CPU hay que desempaquetar a BF16 (16,34 GB de pesos, más overhead de inferencia), lo que requiere una GPU con al menos ~20 GB de VRAM en BF16 o cuantización adicional fuera de este repo.
- Software de despliegue: `tensix-runner` (`e4361257` o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; `tensix-bfp-gptq` para desempaquetar a BF16; `transformers` tras el desempaquetado.
- Throughput medido en Blackhole (batch 1): 4.181 tok/s de prefill y 28,8 tok/s de decode con BFP8; 4.092 tok/s y 20,0 tok/s con BF16.
- Latencia de primer token con prompt de 512 tokens: 122,5 ms (BFP8) y 125,1 ms (BF16).
- Consumo: 65,4 W (BF16) y 67,0 W (BFP8) durante decodificación.
- No se dispone de datos de rendimiento en Wormhole ni de latencia/throughput para BFP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` (este repo) | ~8B | no disponible en esta ficha (128k en el base) | Apache 2.0 | Hugging Face, 120 descargas | Cuantizado para NPU Tensix; BF16/BFP8/BFP4 |
| `ibm-granite/granite-3.0-8b-instruct` | ~8B | 128.000 tokens (según IBM) | Apache 2.0 | Hugging Face | Modelo base original en BF16 para GPU/CPU |
| `meta-llama/Llama-3.1-8B-Instruct` | ~8B | 128.000 tokens | Llama 3.1 Community License | Hugging Face | Alternativa generalista de 8B; licencia no Apache |
| `Qwen/Qwen2.5-7B-Instruct` | ~7B | 128.000 tokens | Apache 2.0 | Hugging Face | Alternativa Apache 2.0 de tamaño similar para GPU |

La comparativa de rendimiento de tareas no está disponible: este repositorio no publica benchmarks de MMLU, HumanEval ni GSM8K, por lo que no es posible contrastar calidad frente a las alternativas con datos de la información proporcionada.

## Limitaciones y advertencias

- Los pesos están empaquetados en formato Tensix y no son cargables directamente por `transformers`, `vLLM` ni `llama.cpp`; requieren `tensix-runner` o desempaquetado previo con `tensix-bfp-gptq`.
- La cuantización BFP4 introduce una divergencia KL media de 0,06716 frente a BF16, unas 80 veces mayor que BFP8 (0,00120); debe validarse en la tarea concreta antes de usarla en producción.
- La evaluación de fidelidad KL solo cubre inglés y coreano; no hay datos de calidad en castellano ni en otros idiomas.
- No se publican benchmarks de tareas (razonamiento, código, matemáticas), por lo que el rendimiento cualitativo debe inferirse del modelo base de IBM.
- El repositorio tiene 120 descargas y 0 likes; el ecosistema de herramientas (`tensix-runner`, `tensix-bfp-gptq`) es joven y requiere versiones concretas (`e4361257` o posterior, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0).
- Los benchmarks de rendimiento se han medido en un único chip Blackhole con batch 1 y relojes de fábrica; no hay datos para Wormhole ni para batch mayor.
- Los pesos empaquetados cargan `-0.0` como `+0.0`; la diferencia es numéricamente irrelevante pero debe tenerse en cuenta en comparaciones bit a bit.
- No se documentan sesgos específicos del modelo base en esta ficha; deben consultarse en la model card de IBM.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y aviso de cambios (el repo incluye `NOTICE`).
- Riesgo de alucinación inherente al modelo base de 8B; no hay evaluación de fiabilidad publicada en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Ejecución de referencia del runner: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
