# Xylolabs/gemma-4-E2B-Mobilint-ARIES

## Resumen

`gemma-4-E2B-Mobilint-ARIES` es un paquete cuantizado (`.mxqpack`) del modelo de lenguaje `google/gemma-4-E2B`, empaquetado por Xylolabs Inc. para su ejecución en la NPU Mobilint ARIES (MLA100). Se trata de una derivación cuantizada en precisión W8A16 (esquema Global8) del decoder de texto del modelo base, sin modificaciones en la arquitectura ni en los pesos más allá de la cuantización, y orientada exclusivamente a la inferencia sobre el acelerador hardware de Mobilint mediante su cadena de herramientas `aries-open-compiler`, `aries-open-runtime` y `aries-open-driver`.

El modelo resuelve la necesidad de desplegar un LLM multilingüe (inglés, coreano y multilingüe) sobre hardware de bajo consumo —la MLA100 opera a unos 20,5 W con 21,21 tokens/s en su configuración de referencia— en lugar de sobre GPU. Es relevante porque el ecosistema de NPUs dedicadas para LLM sigue siendo fragmentado y este tipo de bundles cerrados permiten evaluación reproducible en un dispositivo concreto (PCIe 4.0 x8, firmware 1.2.8).

El paquete ocupa 5,15 GB en disco y 2,17 GiB de DRAM en la NPU. La licencia es Apache 2.0 y el proyecto es una iniciativa comunitaria independiente, no afiliada a Mobilint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-E2B`, decoder de texto) |
| Parámetros totales | No disponible (la nomenclatura E2B sugiere ~2B efectivos, no confirmado en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W8A16 (esquema Global8) |
| Idiomas soportados | Inglés, coreano, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `google/gemma-4-E2B` (tipo de atención, número de capas, dimensión del modelo, composición del dataset de entrenamiento ni si hubo RLHF o DPO). Lo que sí se especifica es que este bundle contiene únicamente el decoder de texto del modelo base preentrenado (commit `433813a669`), sin cabezales de visión ni otros módulos.

El proceso de producción del bundle consiste en la compilación con `aries-open-compiler` (commit `65fa45c`) para el runtime `aries-open-runtime` (versión `>= ffffacf`) y el driver `aries-open-driver` (commit `a1bfa28`). La cuantización es W8A16 con agrupación Global8, lo que reduce el peso a 5,15 GB y la huella en DRAM de la NPU a 2,17 GiB. La fidelidad respecto al modelo en FP32 se midió con divergencia KL: 0,0172 sobre WikiText-2 (256 tokens) con 94,5 % de coincidencia top-1, y 0,0151 en prompts de chat (EN+KO) con 94,5 % top-1. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Capacidades multilingües limitadas a inglés, coreano y etiqueta genérica "multilingual".
- Inferencia sobre NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt`.
- Prefill por lotes con `M=64` y decodificación greedy en la configuración medida.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Inferencia de bajo consumo en dispositivos edge: el bundle está diseñado para ejecutarse en la NPU MLA100 a 20,5 W y 0,97 J/token, lo que lo hace adecuado para entornos con restricciones térmicas o de alimentación donde una GPU no es viable.
- Evaluación de fidelidad de cuantización: los datos de divergencia KL (0,0172 en WikiText-2, 0,0151 en chat) permiten usar el bundle como referencia para comparar esquemas de cuantización W8A16 frente a FP32 en el mismo hardware.
- Procesamiento de texto en inglés y coreano en entornos locales: el modelo base soporta ambos idiomas y el bundle conserva el 94,5 % de coincidencia top-1 en prompts EN+KO, útil para aplicaciones bilingües embebidas.
- Prototipado de pipelines con `aries-open-runtime`: el comando `aries-rt pack-llm` permite lanzar inferencias con prompt y `max-tokens` directamente, adecuado para validar integraciones antes de pasar a producción.
- Benchmarking de hardware NPU: el repositorio `npu-benchmarks` asociado y las métricas publicadas (TTFT de 996 ms a 512 tokens, 21,21 tok/s) sirven para comparar la MLA100 con otras aceleradoras en cargas de LLM.
- Integración en aplicaciones de texto con latencia moderada: con 21,21 tokens/s en decodificación greedy, el modelo es apto para generación de respuestas cortas o completado de texto en local, no para cargas de alta concurrencia.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamaño del bundle | 5,15 GB |
| DRAM en NPU | 2,17 GiB |
| WikiText-2 KL (256 tokens) | 0,0172 (94,5 % top-1) |
| Chat KL (EN+KO) | 0,0151 (94,5 % top-1) |
| Throughput en MLA100 | 21,21 tok/s |
| TTFT a 512 tokens | 996 ms |
| Consumo | 20,5 W |
| Energía por token | 0,97 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (MLA100), interfaz PCIe 4.0 x8, firmware 1.2.8.
- DRAM requerida en la NPU: 2,17 GiB.
- Tamaño en disco del bundle: 5,15 GB.
- Entorno de referencia medido: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, 8 núcleos con Global8 y prefill por lotes `M=64`.
- No cabe en GPU consumer ni en GPU de datacenter: el formato `.mxqpack` es específico de la NPU Mobilint y no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: `aries-open-runtime` (`aries-rt pack-llm`) con `aries-open-driver` y `aries-open-compiler` como cadena de herramientas.
- Latencia y throughput medidos: 21,21 tok/s, TTFT de 996 ms a 512 tokens, 20,5 W, 0,97 J/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Mobilint-ARIES` | No disponible | No disponible | `.mxqpack` | Apache 2.0 | NPU Mobilint MLA100 |
| `google/gemma-4-E2B` | No disponible | No disponible | No disponible | No disponible en la información | GPU/CPU genéricos |
| Otras alternativas cuantizadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoría. La única comparación documentada es frente al modelo base en FP32 mediante divergencia KL.

## Limitaciones y advertencias

- El bundle es exclusivo para la NPU Mobilint ARIES (MLA100); no puede ejecutarse en GPU, CPU ni en otros aceleradores sin recompilación.
- Contiene solo el decoder de texto: no incluye capacidades de visión ni otros módulos del modelo base.
- Los datos de calidad se limitan a divergencia KL sobre WikiText-2 (256 tokens) y prompts EN+KO; no hay evaluación en benchmarks estándar ni en tareas de razonamiento o código.
- El soporte de idiomas se limita a inglés, coreano y la etiqueta genérica "multilingual"; no se detallan otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente, no afiliado ni respaldado por Mobilint; "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se documentan sesgos conocidos ni restricciones adicionales de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST (en el repositorio de Hugging Face)
- Aviso legal: NOTICE (en el repositorio de Hugging Face)
