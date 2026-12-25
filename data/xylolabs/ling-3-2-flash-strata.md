# Xylolabs/Ling-3.2-flash-Strata

## Resumen

Ling-3.2-flash-Strata es un checkpoint cuantizado y empaquetado del modelo inclusionAI/Ling-3.2-flash, publicado por Xylolabs para ejecutarse en hardware Tenstorrent Blackhole P300x2 (4 chips, 128 GB de GDDR6). No es un modelo entrenado desde cero: es un reempaquetado específico para la plataforma Strata de Xylolabs, con pesos reorganizados y cuantizados para funcionar sobre el stack ttnn/Tenstorrent.

El modelo base es un MoE híbrido de 560B parámetros totales con 25B activos por token, compuesto por 72 capas (63 KDA y 9 Gated Absorbed MLA) y 512 expertos enrutados con top-8 más 1 experto compartido. El checkpoint ocupa 139,20 GB en total, con los expertos enrutados (34.816 en 68 capas MoE) empaquetados en formatos de baja precisión: FWHT S2_K (2 bits) en proyecciones tempranas/tardías y S15_5TRIT (1,75 bpw) en el resto, mientras que MLA, capas densas y cabezas se almacenan como Q8_G32.

Su relevancia es de nicho pero clara: permite ejecutar un modelo MoE de 560B en un QuietBox 2 (4 chips Blackhole) con 151,5 W medidos y una latencia de 13,22 s hasta primer token para ISL 512, demostrando que modelos de esta escala pueden desplegarse fuera de GPUs convencionales mediante un formato propietario de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (63 capas KDA + 9 Gated Absorbed MLA), 72 capas en total |
| Parametros totales | 560B (modelo base) |
| Parametros activos | 25B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: FWHT S2_K (2 bits) y S15_5TRIT (1,75 bpw); KDA en BFP4; MLA/densas/cabezas en Q8_G32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos upstream); código de empaquetado y runner Apache-2.0 |
| Formato de pesos | Checkpoint Strata empaquetado para Tenstorrent Blackhole (no safetensors/GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura Mixture-of-Experts híbrida: 72 capas donde 63 son KDA (Kernel-based Decoupled Attention) y 9 son Gated Absorbed MLA (Multi-head Latent Attention absorbido con compuerta). El componente MoE contiene 512 expertos enrutados con top-8 más un experto compartido, distribuidos en 68 capas MoE (34.816 expertos enrutados en total). Esta combinación de atención lineal/KDA con MLA busca reducir el coste de atención en contextos largos manteniendo calidad de razonamiento.

El checkpoint Strata no incluye información sobre el entrenamiento del modelo base (datos, número de tokens, RLHF/DPO) en la información disponible. Lo que sí detalla es el esquema de cuantización del empaquetado: cada chip almacena 28,24 GiB de expertos y 31,73 GiB de DRAM para MLA, densas y cabezas; los embeddings están shardeados por columna en TP4, la carga de KDA usa BFP4 y el paralelismo es TP4-EP4 sobre la malla de 4 chips. No se menciona decodificación especulativa activa: el benchmark indica "MTP off".

## Capacidades

- Generación de texto conversacional y text-generation (pipeline declarado).
- Modelo MoE con 25B parámetros activos, adecuado para razonamiento multi-paso por la capacidad del modelo base, aunque la model card no detalla capacidades específicas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: la model card menciona un flujo de quickstart para agentes de código, pero no detalla capacidades de agente del modelo en sí.
- Capacidades multilingües: no disponible.
- Thinking mode, visión o audio: no disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent: el caso de uso principal es ejecutar Ling-3.2-flash en un QuietBox 2 (4 chips Blackhole, 128 GB GDDR6) mediante `tt-model serve` o `tt-strata`, útil para entornos que evitan GPUs NVIDIA/AMD y buscan 151,5 W de consumo total.
- Evaluación de arquitecturas MoE híbridas: investigadores pueden estudiar el comportamiento de KDA + MLA en producción con un checkpoint cuantizado reproducible.
- Servicio de generación de texto de baja concurrencia: con batch 1 y TTFT de 13,22 s para ISL 512, es apto para cargas interactivas de un solo usuario o prototipos.
- Integración en pipelines de agentes de código: la model card propone usarlo como endpoint para agentes (quickstart con prompt para agentes), aunque sin detalles de tool calling verificados.
- Investigación sobre cuantización extrema en MoE: los formatos FWHT S2_K (2 bits) y S15_5TRIT (1,75 bpw) son un caso de estudio de cuantización por debajo de 2 bpw en modelos de 560B.
- Benchmarking de hardware alternativo: punto de referencia para comparar throughput (3,53 tok/s en tg128) y eficiencia energética (42,96 J/tok) frente a despliegues en GPU.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (QuietBox 2, 4x Blackhole p300c, batch 1, decode plano sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT | pp512 | tg128 (d=0) | tg128 (d=4096) | Potencia | J/token | Checks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 13,22 s | 38,7 tok/s | 3,53 tok/s | 3,48 tok/s | 151,5 W | 42,96 | 7/7 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este checkpoint en la información disponible. Los datos anteriores son de rendimiento de inferencia, no de calidad del modelo.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole P300x2, concretamente un QuietBox 2 con 4 chips p300c en malla 1x4 FABRIC_1D, 128 GB de GDDR6 y 180 W por chip.
- VRAM/DRAM requerida: 139,20 GB de almacenamiento total; aproximadamente 28,24 GiB por chip en expertos y 31,73 GiB por chip en MLA/densas/cabezas.
- No cabe en GPU consumer (RTX 4090, etc.) ni en GPUs de datacenter convencionales sin adaptación: el formato de pesos es específico para Tenstorrent y no hay versión GGUF o safetensors estándar publicada en esta ficha.
- Opciones de despliegue: `tt-model-manager` (repositorio tt-model con el checkpoint Xylolabs/Ling-3.2-flash-Strata-tt-model) o el runner `tt_strata.runners.ling32_flash_runner` de tt-strata.
- Latencia/throughput medidos: TTFT 13,22 s (ISL 512), prefill 38,7 tok/s, decode 3,53 tok/s con d=0 y 3,48 tok/s con d=4096, 151,5 W de consumo total, 42,96 J/token.
- No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Strata (Xylolabs) | 560B totales / 25B activos | no disponible | 3,53 tok/s en QuietBox 2 (batch 1) | MIT (pesos) / Apache-2.0 (código) | Solo Tenstorrent Blackhole P300x2 |
| inclusionAI/Ling-3.2-flash (base) | 560B totales / 25B activos | no disponible | no disponible | MIT | Pesos originales para GPU/otros backends |
| Otros MoE de gran escala (p. ej. DeepSeek, Qwen MoE) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La única comparación directa verificable es con el modelo base inclusionAI/Ling-3.2-flash: mismas capacidades arquitectónicas, pero el checkpoint Strata está cuantizado y empaquetado para un backend específico, por lo que no es directamente comparable en calidad hasta que existan evaluaciones del checkpoint cuantizado.

## Limitaciones y advertencias

- Este checkpoint es específico de hardware Tenstorrent Blackhole P300x2: no funciona con vLLM, llama.cpp, Ollama, TGI ni GPUs NVIDIA/AMD sin conversión.
- La cuantización agresiva (2 bits en FWHT S2_K y 1,75 bpw en S15_5TRIT para los expertos) puede degradar la calidad frente al modelo base; no se publican benchmarks de calidad del checkpoint.
- No hay información sobre idiomas soportados, sesgos ni tasas de alucinación.
- La longitud de contexto efectiva no está declarada en la model card.
- El rendimiento es de batch 1: no hay datos de concurrencia multi-usuario ni de escalado.
- Licencia MIT para pesos upstream y Apache-2.0 para el código de empaquetado y runner; el proyecto es independiente y no está afiliado a Tenstorrent Inc. (advertencia explícita de marcas registradas).
- El checkpoint ocupa 139,20 GB, por lo que requiere el hardware específico y no cabe en discos o memoria de estaciones convencionales sin expansión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Checkpoint tt-model: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata-tt-model
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tt-strata: https://github.com/XylolabsInc/tt-strata/tree/346db6f12aab733b9db7a188467b9e42d904e3e0
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/main
- BENCHMARKS.md (referenciado en la model card): no disponible como enlace directo en la información proporcionada
