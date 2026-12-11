# WackyGameStudio/Raon-1-nano-NPU2

## Resumen

Raon-1-nano-NPU2 es una compilación y cuantización del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de 3,13B parámetros totales (1,53B activos) desarrollado originalmente por KRAFTON y adaptado por WackyGameStudio para su ejecución acelerada sobre las NPU AMD Ryzen AI XDNA 2 (npu2/aie2p). El artefacto publicado no es un modelo nuevo, sino un checkpoint Q8_0 PLE compilado con la librería propietaria FastFlowLM y kernels XDNA 2 personalizados, orientado a despliegue local en portátiles y mini-PC con Ryzen AI.

El modelo base resuelve el problema de ejecutar inferencia de un LLM de tamaño medio con contexto largo (hasta 262.144 tokens) en hardware de consumo sin GPU dedicada, aprovechando la NPU del SoC. La relevancia actual radica en que demuestra un caso práctico de inferencia híbrida CPU/NPU/iGPU con decodificación especulativa (MTP) y atención lineal, alcanzando velocidades de prefill superiores a 1.000 tok/s en la NPU frente a 124 tok/s en CPU pura.

La arquitectura del modelo base combina 18 capas de Raon Delta Attention (atención lineal con decaimiento vectorial) y 6 capas de Multi-Head Latent Attention (MLA) sin RoPE, con hiperconexiones Raon-mHC de 4 flujos y Per-Layer Embeddings. Está orientado a coreano e inglés y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Raon Delta Attention (RDA, atención lineal con decaimiento vectorial) + 6 capas NoPE Gated MLA; hiperconexiones Raon-mHC de 4 flujos; Per-Layer Embeddings (PLE) |
| Parametros totales | 3,13B (1,60B en Per-Layer Embeddings + 1,53B de pesos activos) |
| Parametros activos | 1,53B (1,13B núcleo + 0,40B lm_head Q4_K) + 54,8M de cabeza draft Raon1NanoMTP |
| Longitud de contexto | 262.144 tokens (256K) máximo en MLA |
| Tipos de cuantizacion | Q8_0 PLE (por defecto, 3.215,26 MB / ~2,99 GiB); Q4_0 PLE (variante hermana, 2,16 GiB); Q4_K para lm_head; Q4NX para la cabeza MTP |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX compilado para FastFlowLM / AMD XDNA 2 (npu2 / aie2p); GGUF Q4_K_M disponible para llama.cpp-raon |

## Arquitectura y entrenamiento

El backbone híbrido de 24 capas alterna 18 capas de Raon Delta Attention, una variante de atención lineal con decaimiento vectorial que reduce el coste computacional en contextos largos, con 6 capas de Gated Multi-Head Latent Attention sin RoPE (NoPE) que sostienen la ventana máxima de 256K tokens. Sobre esta columna se añaden hiperconexiones Raon-mHC de 4 flujos, que permiten un enrutamiento de representaciones más rico entre capas, y Per-Layer Embeddings (PLE), un mecanismo que incorpora embeddings específicos por capa y que en esta compilación se almacena en Q8_0 row-major (1.796,01 MB) con respaldo mmap.

El artefacto incorpora además una cabeza draft Raon1NanoMTP de 54,8M parámetros (36,61 MB en Q4NX) que habilita decodificación especulativa multi-token. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base; esa información corresponde a la ficha de KRAFTON/Raon-1-nano y no se reproduce aquí. La innovación técnica destacable de esta publicación es la compilación de kernels personalizados XDNA 2: conmutación de paquetes de control single-context con aie2p-launchlib (reducción del 39-44% en tiempo de carga), MLP de prefill fusionado con xrt::runlist (14-16% menos tiempo en la MLP), GEMV de decode v2.1 con MLA de 8 cabezas y M=2 (3,3x más rápido por kernel), doble buffering Split-KV (1,35x en 64K-256K), shortlist MTP de 3 bandas a 96K y prompt-lookup de coste cero (n=4, k=1).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo mediante etiquetas think, integrado en la plantilla qwen_xml de FastFlowLM.
- Tool calling y function calling con JSON compatible con OpenAI a través de etiquetas tool_call.
- Conversaciones multi-turno con contexto largo de hasta 262.144 tokens, útil para documentos extensos o historiales de sesión prolongados.
- Capacidades multilingües limitadas a coreano e inglés.
- Decodificación especulativa con cabeza MTP propia, activable o desactivable en tiempo de ejecución.
- Razonamiento multi-paso y flujos de agente, apoyados por la plantilla de chat nativa y el soporte de herramientas.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistencia conversacional local en coreano e inglés: el modelo puede gestionar diálogos multi-turno con contexto de hasta 256K tokens en un portátil con Ryzen AI, sin depender de la nube, gracias a la NPU XDNA 2 y al consumo reducido de núcleos de CPU (1,03 de 8 núcleos en las pruebas del autor).
- Generación de microcopy y textos de interfaz en aplicaciones: la model card documenta un modo de prompting específico (think=False, T=0.8, min_p=0.08, presence_penalty=1.1, max_tokens=80) con latencias de 0,36-0,50 s por respuesta, adecuado para textos cortos embebidos en producto.
- Reescritura estructurada de guiones o beats a tono narrativo: con la configuración U2 documentada se obtienen latencias de 0,9-1,0 s preservando la veracidad factual, lo que encaja en pipelines de preproducción de contenido.
- Procesamiento de documentos largos en local: la ventana de 256K tokens y el prefill de 1.073 tok/s a L=4096 en NPU permiten resumir o consultar contratos, informes o expedientes sin salir del dispositivo.
- Automatización de agentes con tool calling: la plantilla qwen_xml con tool_call en JSON compatible con OpenAI permite integrar el modelo en orquestadores de agentes que invoquen APIs o funciones locales.
- Despliegue en entornos con restricciones de privacidad o sin conectividad: al ejecutarse íntegramente en NPU/CPU/iGPU con pesos Apache 2.0, es apto para sanidad, legal o administración pública donde los datos no pueden salir del equipo.
- Inferencia de bajo consumo en mini-PC y portátiles Ryzen AI: el modo GameMode (RAON_GAME_MODE=1) mantiene el 0% de contención de GPU y libera los núcleos P, útil para ejecutar el modelo en segundo plano mientras se usa el equipo para otras tareas.

## Benchmarks y rendimiento

Datos verificados por el autor en AMD Ryzen AI 7 350 (Zen 5 8C/16T, Radeon 860M, XDNA 2, 64 GB DDR5, Windows 11, FastFlowLM v1.0.14, llama.cpp-raon b662635 Q4_K_M GGUF):

| Carga / métrica | CPU-only (llama.cpp -t 8) | iGPU Radeon 860M (Vulkan1) | NPU v0.4.0 Default (Q8/Q4 PLE) | NPU v0.4.0 GameMode (Q8/Q4 PLE) |
|---|---:|---:|---:|---:|
| Prefill offline L=512 / 2048 / 4096 | 124,4 / 82,7 / 55,6 tok/s | 884,1 / 799,3 / 677,5 tok/s | 1.157,7 / 1.117,1 / 1.073,3 tok/s (Q4: 1.108,8 / 1.033,4 / 1.007,9) | 928,3 / 925,4 / 937,7 tok/s |
| Prefill offline L=8192 / 16384 | no disponible | no disponible | 972,3 / 804,0 tok/s | 873,3 / 738,0 tok/s |
| Decode offline 64 tok (MTP off / on) | 30,7 / no disponible | 43,6 / no disponible | 38,2 / 45,5 tok/s (Q4: 37,5 / 44,8) | 34,6 / 42,8 tok/s (Q4: 33,8 / 42,2) |
| Decode offline @ctx=512 / @2048 | 28,3 / 23,4 tok/s (MTP off) | 42,9 / 38,8 tok/s (MTP off) | 52,2 / 53,1 tok/s (Q4: 48,8 / 51,2) | 46,2 / 49,1 tok/s (Q4: 47,3 / 47,8) |
| Servidor live short_ko TTFT / decode | 233 ms / 29,9 tok/s | 166 ms / 41,4 tok/s | 91 ms / 52,5-64,5 tok/s | 113 ms / 49,2-61,5 tok/s |
| Servidor live gen256_ko wall / decode | 9,74 s / 27,3 tok/s | 6,38 s / 41,0 tok/s | 5,63 s / 46,2-46,9 tok/s | 5,96 s / 43,9-45,2 tok/s |
| Servidor live ctx3k_ko (3.244 tok) TTFT frío / decode | 47,02 s / 21,8 tok/s | 4,28 s / 38,4 tok/s | 3,14 s / 43,6-50,9 tok/s (cache hit 0,65 s) | 3,46 s / 42,5-49,6 tok/s (cache hit 0,69 s) |
| Núcleos de CPU medios usados (de 8C) | 7,63 núcleos (471,1 s) | 6,07 núcleos (131,3 s) | 1,03 núcleos (20,7 s, GPU 0%) | 1,13 E-cores (23,9 s, P-core y GPU 0%) |
| CLIcK-100 (KO) / IFBench-300 (EN) | no disponible | no disponible | 62,00% / 63,00% (v0.3.0 GameMode) | CUDA CLIcK-100: Q8 51%, Q4_0 PLE 53% |

## Requisitos de hardware

- VRAM/NPU: el checkpoint Q8_0 PLE ocupa 3.215,26 MB (~2,99 GiB) y la variante Q4_0 PLE 2,16 GiB; los pesos se ejecutan en la NPU XDNA 2 (npu2/aie2p) con respaldo mmap.
- Hardware objetivo: SoC AMD Ryzen AI con NPU XDNA 2, como el Ryzen AI 7 350 (Zen 5 8C/16T, Radeon 860M, 64 GB DDR5) empleado en las pruebas del autor. No se documenta compatibilidad con GPU NVIDIA o AMD discretas para este checkpoint concreto.
- No cabe en GPU de consumo convencionales por tratarse de un artefacto compilado para NPU; para GPU o CPU genéricas debe usarse el GGUF Q4_K_M del modelo base con llama.cpp-raon.
- Opciones de despliegue: FastFlowLM v1.0.14 o superior (requerido), llama.cpp-raon (build b662635) con GGUF Q4_K_M, y la variante Q4_0 PLE que exige v0.4.0+.
- Latencia y throughput: prefill de 1.073 tok/s a L=4096 y decode de 45,5 tok/s con MTP activo en NPU por defecto; TTFT de 91 ms en peticiones cortas en coreano; el modo GameMode reduce el rendimiento entre un 10 y un 20% aproximadamente a cambio de liberar núcleos P y GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-NPU2 (este) | 3,13B totales / 1,53B activos | 262.144 | Apache 2.0 | Hugging Face (Q4NX para NPU XDNA 2) | Compilado para NPU AMD; coreano e inglés; MTP |
| KRAFTON/Raon-1-nano (base) | 3,13B totales / 1,53B activos | 262.144 | Apache 2.0 | Hugging Face | Pesos originales sin compilación NPU; sirve de base a este artefacto |
| WackyGameStudio/Raon-1-nano-NPU2-Q4PLE | 3,13B totales / 1,53B activos | 262.144 | Apache 2.0 | Hugging Face | Variante ligera Q4_0 PLE (2,16 GiB, -27,9%) del mismo autor; requiere v0.4.0+ |
| Modelos de ~3B de propósito general (p. ej. familia Qwen o Llama) | ~3B | variable | variable | Hugging Face | No se dispone de comparación de rendimiento publicada en la información disponible |

## Limitaciones y advertencias

- El modelo base tiene solo 1,53B de pesos activos; la model card advierte explícitamente que el estilo de prompting importa mucho más que en modelos de 7B a 70B+, y que las configuraciones óptimas están acotadas a tareas concretas (microcopy, reescritura de tono).
- Idiomas limitados a coreano e inglés; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a un modelo de este tamaño, especialmente en tareas factuales o de razonamiento complejo; no se han publicado evaluaciones de factualidad.
- El artefacto está compilado específicamente para la NPU AMD XDNA 2 mediante FastFlowLM; no es portable a otras plataformas sin recurrir al modelo base o al GGUF.
- La decodificación especulativa MTP y las optimizaciones de la versión v0.4.0 dependen de la versión del motor (v0.4.0+); versiones anteriores no soportan la variante Q4_0 PLE.
- Los benchmarks publicados proceden del propio autor del artefacto, en un único equipo y con una metodología documentada pero no replicada de forma independiente; deben tomarse como orientativos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base KRAFTON/Raon-1-nano y de la librería FastFlowLM antes de un uso comercial en producción.
- El modo GameMode reduce el rendimiento de inferencia a cambio de liberar recursos del sistema; no es adecuado cuando se prioriza la velocidad máxima.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WackyGameStudio/Raon-1-nano-NPU2
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Variante Q4_0 PLE: https://huggingface.co/WackyGameStudio/Raon-1-nano-NPU2-Q4PLE
- Repositorio GitHub: https://github.com/WackyGameStudio/Raon-1-nano-npu
- Release v0.4.0: https://github.com/WackyGameStudio/Raon-1-nano-npu/releases/tag/v0.4.0
- Licencia en el repositorio: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/LICENSE
- Metodología y hoja de ruta de optimización NPU v4: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/14-v4-npu-optimization-roadmap.md
- Benchmark CPU/iGPU/NPU v0.4.0: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/15-v0.4.0-cpu-igpu-npu-benchmark.md
- Estudio de prompting y decodificación: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/09-prompt-decoding-study.md
- Estudio de prompting por persona y rol: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/13-persona-role-prompting-study.md
