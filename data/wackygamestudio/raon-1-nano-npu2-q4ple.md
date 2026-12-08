# WackyGameStudio/Raon-1-nano-NPU2-Q4PLE

## Resumen

Raon-1-nano-NPU2-Q4PLE es un checkpoint cuantizado a 4 bits del modelo base KRAFTON/Raon-1-nano, publicado por WackyGameStudio y optimizado específicamente para ejecutarse en la NPU XDNA 2 (npu2 / aie2p) de los procesadores AMD Ryzen AI mediante el motor FastFlowLM. El modelo conserva la arquitectura híbrida del original (atención lineal RDA combinada con MLA) pero reduce el peso de las Per-Layer Embeddings a Q4_0, bajando el tamaño del repositorio a unos 2,16 GiB frente a los 2,99 GiB del checkpoint hermano Q8_0.

El modelo base Raon-1-nano es un transformer híbrido de 24 capas con 3,13B parámetros totales, de los cuales 1,60B corresponden a embeddings por capa y 1,53B son pesos activos en cómputo (1,13B del núcleo más 0,40B del lm_head en Q4_K). Incorpora una ventana de contexto máxima de 262.144 tokens (256K) mediante MLA, y está orientado a coreano e inglés.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de más de 3B parámetros con contexto largo en hardware de consumo con NPU integrada, logrando velocidades de decodificación de 45-64 tok/s y liberando casi por completo la CPU y la GPU del sistema, con una licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas Raon Delta Attention (RDA, atención lineal con decaimiento vectorial) + 6 capas NoPE Gated Multi-Head Latent Attention (MLA); Raon-mHC 4-stream hyper-connections; PLE (Per-Layer Embeddings) |
| Parametros totales | 3,13B (1,60B en PLE a 4 bits + 1,53B activos) |
| Parametros activos | 1,53B (1,13B núcleo + 0,40B lm_head Q4_K) + 54,8M en cabeza draft Raon1NanoMTP |
| Longitud de contexto | 262.144 tokens (256K) máximo |
| Tipos de cuantizacion | Q4_0 PLE (Group-32 split-half 4-bit simétrico con refinamiento MSE en 2 pasos); Q4_K para lm_head; Q4NX para la cabeza MTP |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX / FastFlowLM (checkpoint para motor FastFlowLM v0.4.0+); GGUF Q4_K_M disponible en llama.cpp-raon para CPU/iGPU |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano emplea una columna vertebral híbrida de 24 capas que combina 18 capas de Raon Delta Attention (una atención lineal con decaimiento vectorial que reduce el coste computacional en secuencias largas) con 6 capas de NoPE Gated Multi-Head Latent Attention, que aportan la ventana de contexto de 256K tokens sin positional encoding explícito. A esto se suma Raon-mHC, un mecanismo de hyper-conexiones de 4 flujos, y las Per-Layer Embeddings (PLE), que en este checkpoint se almacenan en formato Q4_0 row-major con descompresión de nibbles acelerada por AVX-512.

La cuantización Q4_0 PLE utiliza cuantización simétrica de 4 bits con partición Group-32 y refinamiento MSE en dos pasos, alcanzando una similitud coseno de tabla de 0,9953 y de logits de 0,9990 respecto al modelo de referencia. El checkpoint incluye una cabeza draft Raon1NanoMTP de 54,8M parámetros (36,61 MB en Q4NX) que habilita decodificación especulativa multi-token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en coreano e inglés con soporte nativo de razonamiento mediante etiquetas think.
- Razonamiento multi-paso y modo de pensamiento explícito integrado en la plantilla de chat qwen_xml.
- Tool calling y function calling con salida JSON compatible con OpenAI mediante etiquetas tool_call.
- Capacidades de agente y razonamiento multi-paso orientadas a flujos automatizados.
- Decodificación especulativa multi-token (MTP) con cabeza draft dedicada, que acelera la generación en decodificación.
- Prompt-lookup de coste cero (n=4, k=1) para acelerar la generación cuando el prompt contiene fragmentos reutilizables.
- Ejecución acelerada en NPU AMD XDNA 2 con kernels personalizados (aie2p-launchlib, xrt::runlist, raon_decode_gemv v2.1).
- Soporte de aceleración vectorial en CPU Zen 5 mediante AVX512_BF16 y VNNI.
- Modo RAON_GAME_MODE=1 que reduce la contención con la GPU a 0%.

## Casos de uso

- Asistente conversacional en coreano en equipos con Ryzen AI: el modelo gestiona diálogos multi-turno con TTFT de 91 ms y decodificación de 52-64 tok/s en NPU, liberando la CPU (1,03 núcleos de 8) y la GPU (0%), lo que permite mantener otras aplicaciones abiertas.
- Procesamiento de documentos largos en coreano: con 256K tokens de contexto y un TTFT en frío de 3,14 s para 3.244 tokens (0,65 s con caché), es adecuado para resumir o extraer información de informes extensos.
- Automatización de agentes con tool calling: la plantilla qwen_xml genera llamadas a herramientas en JSON compatible con OpenAI, lo que permite integrarlo en pipelines de automatización que invocan APIs externas.
- Generación de código asistida en local: el soporte de razonamiento con etiquetas think y tool calling permite usarlo como copiloto en entornos sin conexión o con requisitos de privacidad, ejecutándose íntegramente en la NPU.
- Despliegue en portátiles con Ryzen AI para inferencia de bajas emisiones: el consumo de 1,03 núcleos de CPU y 0% de GPU reduce el consumo energético y el calor, adecuado para estaciones de trabajo móviles.
- Servidor de inferencia ligero para coreano: con prefill de 1.157 tok/s a longitud 512 y 1.073 tok/s a 4.096, puede atender peticiones concurrentes de baja latencia en un solo equipo de consumo.
- Prototipado de aplicaciones de razonamiento multi-paso: el modo de pensamiento explícito y la cabeza MTP permiten experimentar con cadenas de razonamiento y decodificación especulativa sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados medidos en AMD Ryzen AI 7 350 (Zen 5 8C/16T, Radeon 860M Vulkan 1.4, XDNA 2 npu2, 64 GB DDR5, Windows 11, FastFlowLM v1.0.14, llama.cpp-raon b662635 Q4_K_M GGUF):

| Carga / Métrica | CPU-only (llama.cpp -t 8) | iGPU Radeon 860M (Vulkan1) | NPU v0.4.0 Default (Q8 / Q4 PLE) | NPU v0.4.0 GameMode (Q8 / Q4 PLE) |
|---|---:|---:|---:|---:|
| Prefill offline L=512 / 2048 / 4096 | 124,4 / 82,7 / 55,6 tok/s | 884,1 / 799,3 / 677,5 tok/s | 1.157,7 / 1.117,1 / 1.073,3 (Q4: 1.108,8 / 1.033,4 / 1.007,9) | 928,3 / 925,4 / 937,7 tok/s |
| Prefill offline L=8192 / 16384 | — | — | 972,3 / 804,0 tok/s | 873,3 / 738,0 tok/s |
| Decode offline 64 tok (MTP OFF / ON) | 30,7 / — | 43,6 / — | 38,2 / 45,5 tok/s (Q4: 37,5 / 44,8) | 34,6 / 42,8 tok/s (Q4: 33,8 / 42,2) |
| Decode offline @ctx=512 / @2048 | 28,3 / 23,4 (OFF) | 42,9 / 38,8 (OFF) | 52,2 / 53,1 tok/s (Q4: 48,8 / 51,2) | 46,2 / 49,1 tok/s (Q4: 47,3 / 47,8) |
| Servidor live short_ko TTFT / Decode | 233 ms / 29,9 tok/s | 166 ms / 41,4 tok/s | 91 ms / 52,5-64,5 tok/s | 113 ms / 49,2-61,5 tok/s |
| Servidor live gen256_ko Wall / Decode | 9,74 s / 27,3 tok/s | 6,38 s / 41,0 tok/s | 5,63 s / 46,2-46,9 tok/s | 5,96 s / 43,9-45,2 tok/s |
| Servidor live ctx3k_ko (3.244 tok) TTFT frío / Decode | 47,02 s / 21,8 tok/s | 4,28 s / 38,4 tok/s | 3,14 s / 43,6-50,9 tok/s (caché 0,65 s) | 3,46 s / 42,5-49,6 tok/s (caché 0,69 s) |
| Núcleos CPU medios usados (de 8C) | 7,63 (471,1 s) | 6,07 (131,3 s) | 1,03 (20,7 s, GPU 0%) | 1,13 E-cores (23,9 s) |
| CLIcK-100 (KO) / IFBench-300 (EN) | — | — | v0.3.0 GameMode: 62,00% / 63,00% | CUDA CLIcK-100: Q8 51%, Q4_0 PLE 53% |

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_0 PLE ocupa 2.317,25 MB (~2,16 GiB) en disco y se carga mediante mmap; el checkpoint Q8_0 PLE hermano ocupa 2,99 GiB. El modelo se ejecuta en la NPU XDNA 2, no en VRAM de GPU dedicada.
- GPU recomendadas: no requiere GPU dedicada; el motor FastFlowLM está optimizado para la NPU integrada XDNA 2 (npu2 / aie2p) de los Ryzen AI. Como alternativas, funciona en iGPU Radeon 860M vía Vulkan y en CPU con llama.cpp-raon.
- Compatibilidad con hardware de consumo: sí, en procesadores AMD Ryzen AI con NPU XDNA 2 (por ejemplo, Ryzen AI 7 350) y 64 GB de DDR5 en la configuración medida.
- Opciones de despliegue: FastFlowLM v0.4.0 o superior (requisito obligatorio para este checkpoint), llama.cpp-raon (b662635) con GGUF Q4_K_M para CPU/iGPU, y el repositorio GitHub del autor con kernels XDNA 2 personalizados.
- Latencia y throughput: TTFT de 91 ms en short_ko y 3,14 s en frío para 3.244 tokens; decodificación de 45-64 tok/s con MTP activado; prefill de hasta 1.157 tok/s a longitud 512. El uso de CPU se reduce a 1,03 núcleos y la GPU permanece al 0% en modo NPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-NPU2-Q4PLE (este) | 3,13B totales / 1,53B activos | 256K | Apache 2.0 | Hugging Face, FastFlowLM v0.4.0+ | Optimizado para NPU XDNA 2; coreano e inglés |
| Raon-1-nano-NPU2 (Q8_0 PLE) | 3,13B totales / 1,53B activos | 256K | Apache 2.0 | Hugging Face | Checkpoint hermano Q8, 2,99 GiB; mayor precisión, mayor tamaño |
| KRAFTON/Raon-1-nano (base) | 3,13B totales / 1,53B activos | 256K | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; requiere motor compatible con la arquitectura híbrida RDA/MLA |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e inglés de forma nativa; el rendimiento en otros idiomas no está documentado.
- Con 1,53B parámetros activos, el estilo de prompting influye mucho más que en modelos de 7B a 70B; el autor recomienda consultar los estudios de prompting de su repositorio.
- La cuantización Q4_0 PLE introduce una pérdida de precisión respecto al modelo base (similitud coseno de logits de 0,9990), que puede afectar a tareas sensibles a la precisión numérica.
- Requiere obligatoriamente FastFlowLM v0.4.0 o superior; versiones anteriores no cargarán este checkpoint.
- El checkpoint está diseñado para la NPU XDNA 2 de AMD Ryzen AI; en otras plataformas debe usarse la variante GGUF con llama.cpp-raon.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, no cuantificado en la información disponible.
- No se han publicado datos sobre sesgos del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben cumplir también las condiciones de KRAFTON/Raon-1-nano.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/WackyGameStudio/Raon-1-nano-NPU2-Q4PLE
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Checkpoint hermano Q8_0 PLE: https://huggingface.co/WackyGameStudio/Raon-1-nano-NPU2
- Repositorio GitHub: https://github.com/WackyGameStudio/Raon-1-nano-npu
- Release v0.4.0: https://github.com/WackyGameStudio/Raon-1-nano-npu/releases/tag/v0.4.0
- Licencia: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/LICENSE
- Documentación de optimización NPU v0.4.0: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/14-v4-npu-optimization-roadmap.md
- Benchmarks CPU/iGPU/NPU v0.4.0: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/15-v0.4.0-cpu-igpu-npu-benchmark.md
- Estudio de prompting y decodificación: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/09-prompt-decoding-study.md
- Estudio de prompting por persona y rol: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/13-persona-role-prompting-study.md
