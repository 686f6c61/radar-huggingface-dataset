# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent. El modelo mantiene la arquitectura transformer densa original de 4.000 millones de parámetros, pero sus pesos de atención y MLP se almacenan en formato block-floating-point de 4 bits (bfloat4_b) empaquetado en tiles Tensix, lo que reduce el tamaño del repositorio a 3,607 GB frente a los aproximadamente 8 GB en bf16.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar modelos de lenguaje de tamaño medio en hardware no convencional (aceleradores Tensix de Tenstorrent, en concreto el chip Blackhole) con pérdida de calidad controlada: la divergencia KL media respecto a bf16 es de 0,04765 sobre 8.184 posiciones de texto en inglés y coreano. El modelo base Qwen3-4B-Base fue preentrenado sobre 36 billones de tokens en 119 idiomas y forma parte de la familia Qwen3, que incluye variantes densas y MoE.

Esta variante concreta está pensada para desarrolladores que despliegan inferencia en hardware Tenstorrent mediante la herramienta tensix-runner, no para uso directo con transformers sin un paso previo de desempaquetado a bf16. La licencia Apache 2.0 del modelo base se conserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con qk layernorm; pesos cuantizados a bfloat4_b en atención y MLP, resto en bf16 |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32k tokens en el preentrenamiento del modelo base (fase 3); el valor exacto de inferencia no se detalla en la información disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b), empaquetados como tiles Tensix |
| Idiomas soportados | 119 idiomas en el preentrenamiento del modelo base; la evaluación KL de esta versión usa inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); no safetensors estándar para inferencia directa, aunque el repo declara safetensors como tag |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer denso de 4.000 millones de parámetros con mejoras arquitectónicas introducidas en la generación Qwen3, como qk layernorm en todas las capas para mejorar la estabilidad del entrenamiento. El preentrenamiento se realizó en tres etapas sobre 36 billones de tokens y 119 idiomas: la primera centrada en modelado de lenguaje general, la segunda en razonamiento STEM, código y lógica, y la tercera en comprensión de contexto largo con secuencias de hasta 32k tokens. No se detalla en la información disponible si el modelo base incorpora RLHF o DPO, aunque al tratarse de una variante "Base" es probable que no incluya ajuste por preferencias.

La aportación de Xylolabs es puramente de cuantización y empaquetado: aplica block-floating-point de 4 bits (bfloat4_b) a las capas de atención y MLP, mantiene el resto en bf16 y almacena los tensores como tiles Tensix mediante la herramienta tensix-bfp-gptq. El resultado se carga con tensix-runner sobre TT-NN 0.83.0. La cuantización BFP8 equivalente alcanza una KL media de 0,00126, mientras que BFP4 sube a 0,04765, lo que cuantifica el compromiso entre tamaño y fidelidad. No se mencionan innovaciones como decodificación especulativa; de hecho, las mediciones se hicieron con decodificación simple sin MTP.

## Capacidades

- Generación de texto autoregresiva en el modelo base Qwen3-4B-Base.
- Razonamiento y conocimiento general derivados del preentrenamiento en 36 billones de tokens.
- Capacidades de código y matemáticas reforzadas en la segunda etapa de preentrenamiento.
- Comprensión multilingüe en 119 idiomas (modelo base).
- Manejo de contexto largo de hasta 32k tokens según la fase 3 del preentrenamiento.
- Ejecución en hardware Tenstorrent Tensix (Blackhole) mediante tensix-runner.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking para esta variante cuantizada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo en un chip Blackhole (TT-QuietBox 2) usando tensix-runner, aprovechando los 40,2 tok/s de decodificación y 7.299 tok/s de prefill medidos con BFP4.
- Prototipado en hardware no GPU: equipos que ya disponen de placas Tenstorrent pueden ejecutar un modelo de 4B sin depender de CUDA, con un consumo de 58,1 W en decodificación.
- Generación de texto en inglés y coreano: la evaluación KL se realizó sobre WikiText-2 y Wikipedia en coreano, lo que respalda su uso en esos idiomas con pérdida de calidad acotada.
- Investigación en cuantización: comparar BFP4 (KL 0,04765) frente a BFP8 (KL 0,00126) para estudiar el impacto del block-floating-point de 4 bits en tareas downstream.
- Evaluación de fidelidad numérica: el modelo permite verificar que 32 tokens greedy coinciden con transformers sobre los mismos pesos, útil para validar portes a hardware.
- Fine-tuning posterior: desempaquetar los tiles a un checkpoint bf16 con tensix_bfp.packed y continuar el entrenamiento en transformers con GPUs convencionales.
- Docencia y experimentación con hardware alternativo: servir como ejemplo reproducible de cuantización y empaquetado para arquitecturas Tensix.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole de una placa p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 7.299 | 7.197 |
| Primer token con prompt de 512 tokens (ms) | 70,2 | 71,1 |
| Decodificacion tg128 (tok/s) | 40,2 | 39,1 |
| Decodificacion a profundidad 4096 (tok/s) | 37,0 | 36,1 |
| Consumo en decodificacion (W) | 58,1 | 60,1 |
| KL media a BF16 (8.184 posiciones) | 0,04765 | 0,00126 |
| Tamano empaquetado (GB) | 3,607 | 5,424 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, en concreto un chip Blackhole de una placa p300c (TT-QuietBox 2).
- No está pensado para ejecución directa en GPU; requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Tamaño en disco: 3,607 GB para BFP4 y 5,424 GB para BFP8 (carpetas empaquetadas).
- Para usar con transformers es necesario desempaquetar a bf16 con tensix_bfp.packed; en ese caso el checkpoint resultante ocupa aproximadamente el tamaño del modelo base en bf16.
- VRAM estimada para inferencia en GPU: no disponible en la información proporcionada.
- Opciones de despliegue: tensix-runner sobre Tenstorrent; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Throughput medido: 40,2 tok/s en decodificación y 7.299 tok/s en prefill con BFP4 en Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Base Tensix BFP4 | 4B | hasta 32k (base) | BFP4 / BFP8 | Apache 2.0 | Tensix Blackhole |
| Qwen/Qwen3-4B-Base | 4B | hasta 32k | bf16 | Apache 2.0 | GPU / CPU |
| Otras cuantizaciones de Qwen3-4B (GPTQ, AWQ) | 4B | hasta 32k | 4-8 bits | Apache 2.0 | GPU |

La comparativa se limita a la familia Qwen3-4B porque no se dispone de datos de rendimiento de alternativas en hardware Tensix en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,04765 respecto a bf16, notablemente superior a la de BFP8 (0,00126); puede degradar tareas sensibles a la precisión numérica.
- El modelo es una variante "Base", sin ajuste por instrucciones ni por preferencias, por lo que no está optimizado para diálogo directo.
- Requiere hardware Tenstorrent y la herramienta tensix-runner; no es cargable directamente con transformers sin desempaquetar.
- La evaluación de fidelidad se limita a inglés y coreano y a 8.184 posiciones; no cubre otros idiomas ni tareas de razonamiento.
- Riesgo de alucinación inherente al modelo base, no mitigado en esta variante.
- Sesgos heredados del corpus de preentrenamiento de Qwen3, no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de LICENSE y NOTICE.
- Las carpetas desempaquetadas (bfp4/, bfp8/) se eliminaron el 2026-12-12; solo quedan las empaquetadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- README del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de tensix-runner usado: https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
