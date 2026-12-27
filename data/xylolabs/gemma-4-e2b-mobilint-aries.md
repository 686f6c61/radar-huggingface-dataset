# Xylolabs/gemma-4-E2B-Mobilint-ARIES

## Resumen
Xylolabs/gemma-4-E2B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` derivado de `google/gemma-4-E2B`, empaquetado por Xylolabs Inc. (Jiyong Youn, hletrd) para su ejecución en la NPU Mobilint ARIES (MLA100). Se trata únicamente del decodificador de texto del modelo base preentrenado, no de la versión instruct, y está construido con el compilador `aries-open-compiler` (v0.1.1) para ejecutarse con `aries-open-runtime` (v0.1.5 o posterior) y `aries-open-driver` (v0.1.0).

El modelo resuelve un problema muy concreto: llevar inferencia de un LLM de 2B parámetros a hardware NPU de bajo consumo (MLA100 sobre PCIe 4.0 x8) con una pérdida de calidad mínima respecto a FP32. En la configuración W8A16 Global8 reportada por el autor, la divergencia KL sobre WikiText-2 y prompts EN+KO es de 0,0033 con un 97,3 % de coincidencia top-1, y el MMLU zero-shot alcanza 54,9 % frente al 54,4 % del modelo en BF16, con un rendimiento en vivo de 21,19 tok/s y un TTFT a 512 tokens de 862 ms.

Es relevante ahora porque ofrece un camino reproducible para desplegar modelos abiertos de última generación en aceleradores NPU fuera del ecosistema GPU habitual, manteniendo licencia Apache 2.0 y distribución abierta en Hugging Face. El repositorio ocupa 5,1 GB y contiene un único bundle cuantizado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (solo se indica que es el decodificador de texto del modelo base `google/gemma-4-E2B`; no se reporta si es transformer denso, MoE o híbrida) |
| Parametros totales | No disponible (el nombre del modelo sugiere escala ~2B, sin cifra oficial en la card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8), formato `.mxqpack` |
| Idiomas soportados | Inglés, coreano y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU MLA100; no incluye safetensors, GGUF ni otros formatos) |

## Arquitectura y entrenamiento
La card no detalla la arquitectura interna del modelo más allá de identificarlo como el decodificador de texto del modelo base preentrenado `google/gemma-4-E2B` (revisión `433813a669`). No se especifican número de capas, dimensión de atención, mecanismo de atención ni si incorpora técnicas híbridas. Tampoco se aportan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal del paquete no está en el modelo sino en el pipeline de compilación: `aries-open-compiler` convierte el modelo en un bundle `.mxqpack` optimizado para la NPU MLA100, con cuantización W8A16 y agrupación "Global8". El autor reporta una evaluación comparativa en vivo sobre 256 tokens de WikiText-2 y prompts en EN+KO, con decodificación codiciosa y prefill por lotes con `M=64` en una configuración de 8 núcleos Global8. Los resultados (KL 0,0033, 97,3 % de coincidencia top-1 en WikiText, 96,9 % en chat) indican que la cuantización preserva la fidelidad del modelo original en esa configuración de prueba.

## Capacidades
- Generación de texto autoregresiva en inglés, coreano y otros idiomas (etiqueta "multilingual" en la card).
- Modelo base preentrenado: no es una versión instruct ni chat, por lo que no está ajustado para seguir instrucciones ni para conversación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido.
- Ejecución en NPU Mobilint ARIES (MLA100) mediante `aries-open-runtime` y `aries-rt` (CLI), con soporte de prefill por lotes `M=64`.
- No se reportan capacidades de tool calling ni de atención a agentes; el ejemplo de uso es una generación simple con prompt "The capital of France is" y `--max-tokens 32`.

## Casos de uso
- Inferencia local en NPU de bajo consumo: desplegar generación de texto en un equipo con MLA100 sobre PCIe 4.0 x8 sin depender de GPU dedicada, usando el CLI `aries-rt pack-llm`. Adecuado por el bundle W8A16 ya compilado y el runtime de 21,19 tok/s.
- Autocompletado de frases y prompts cortos en inglés o coreano: el modelo base puede completar texto con prompts como el ejemplo de la card. Útil para demostraciones, pruebas de hardware y prototipos.
- Experimentación con cuantización NPU: usar el paquete como referencia para validar pipelines de cuantización W8A16/Global8 y comparar frente a FP32 en WikiText-2 o MMLU, replicando el harness del autor.
- Investigación en despliegue fuera de GPU: apropiado para estudios sobre inferencia en aceleradores especializados, midiendo TTFT y throughput con `aries-rt` y el repositorio `npu-benchmarks`.
- Integración en agentes de codificación para reproducción de entorno: la card propone un prompt para agentes que levantan el modelo en `aries-rt`, lo que lo hace útil como fixture de pruebas o ejemplo de integración de modelos GGUF/`.mxqpack` en flujos automatizados.
- Evaluación zero-shot de MMLU en hardware NPU: el paquete se ha medido sobre un subconjunto fijo de 1.000 preguntas, útil como caso de prueba reproducible para benchmarking de precisión de cuantización.

## Benchmarks y rendimiento
Resultados publicados por el autor del paquete en MLA100 en vivo:

| Metrica | Valor |
|---|---|
| Calidad vs FP32 (WikiText-2, 256 tokens) | KL 0,0033 / 97,3 % top-1 |
| Calidad vs FP32 (prompts EN+KO chat) | KL 0,0033 / 96,9 % top-1 |
| MMLU zero-shot (1.000 preguntas) | 54,9 % (BF16: 54,4 %) |
| Throughput en vivo | 21,19 tok/s |
| TTFT @ 512 tokens | 862 ms |
| Tamaño del bundle | 5,15 GB |
| DRAM NPU | 2,17 GiB |

No se reportan resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU completo, etc.) en la información disponible.

## Requisitos de hardware
- NPU Mobilint ARIES (MLA100) con interfaz PCIe 4.0 x8 y firmware `1.2.8`.
- Otros requisitos de la evaluación de referencia: CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- Diagnóstico de memoria del modelo en NPU: 2,17 GiB de DRAM.
- Tamaño del bundle en disco: 5,15 GB.
- Software: `aries-open-runtime` v0.1.5 o posterior, `aries-open-driver` v0.1.0, `aries-open-compiler` v0.1.1.
- No se especifican opciones de despliegue en GPU (vLLM, llama.cpp, Ollama, TGI) porque el formato `.mxqpack` es específico de la NPU MLA100; no se proporcionan requisitos de VRAM para GPUs convencionales.
- Throughput y latencia medidos en configuraciones mencionada: 21,19 tok/s y TTFT 862 ms a 512 tokens. No se reportan cifras de rendimiento para otros tamaños de prompt o batch.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Mobilint-ARIES | No disponible (~2B por nombre) | No disponible | MMLU 54,9 % (MLA100), 21,19 tok/s | Apache 2.0 | Hugging Face, formato `.mxqpack` para NPU MLA100 |
| google/gemma-4-E2B | No disponible | No disponible | MMLU 54,4 % (BF16 en la misma evaluación) | No disponible en la card de este paquete | Hugging Face, modelo base original |
| Otros modelos de ~2B de la familia Gemma o similares | No disponible | No disponible | No disponible | No disponible | No disponible |

La card no cita comparativas explícitas con modelos externos. La única referencia de rendimiento es el propio modelo base `google/gemma-4-E2B` en su revisión `433813a669`, frente al cual la versión `.mxqpack` mejora ligeramente en MMLU (54,9 % frente a 54,4 %) y demuestra fidelidad KL 0,0033. No se dispone de comparación con modelos alternativos como Llama, Qwen u otros de tamaño equivalente en esta información.

## Limitaciones y advertencias
- Es un modelo base preentrenado, no una versión instruct o chat: no está optimizado para seguir instrucciones ni mantener conversaciones de asistente.
- No dispone de soporte documentado de tool calling, agentes ni multi-step reasoning.
- No se detalla la arquitectura ni la longitud de contexto, por lo que su uso en tareas que requieran ventanas largas debe validarse.
- Los idiomas documentados son inglés y coreano con soporte multilingüe genérico; el comportamiento en castellano no está evaluado en la información disponible.
- El formato `.mxqpack` está acoplado a la NPU Mobilint ARIES (MLA100) y al stack `aries-open-*`; no es portable a GPUs convencionales ni a herramientas como llama.cpp, vLLM o TGI.
- Requiere firmware de dispositivo `1.2.8` y versiones concretas de runtime/driver; versiones distintas pueden requerir recompilación.
- Licencia Apache 2.0, derivada de `google/gemma-4-E2B`; la card indica que es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc.
- La evaluación de calidad se basa en conjuntos reducidos (WikiText-2 con 256 tokens, MMLU con 1.000 preguntas); el MMLU 54,9 % no equivale a MMLU completo.
- El autor proporciona checksum y manifiesto, pero no se ha verificado la reproducibilidad del pipeline de compilación en la información disponible.
- Riesgo de alucinación propio de un modelo base sin postentrenamiento; hay que aplicar prompting y controles adicionales en producción.

## Enlaces
- Repositorio del modelo: https://huggingface.co/Xylolabs/gemma-4-E2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compiler/quantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivos internos citados en la card: `BENCHMARKS.md`, `MANIFEST`, `NOTICE` (accesibles dentro del repositorio de Hugging Face)
