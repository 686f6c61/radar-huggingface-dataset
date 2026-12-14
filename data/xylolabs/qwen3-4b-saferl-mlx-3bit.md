# Xylolabs/Qwen3-4B-SafeRL-MLX-3bit

## Resumen

Qwen3-4B-SafeRL-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen3-4B-SafeRL, publicada por Xylolabs. El modelo base es una version alineada en seguridad de Qwen3-4B, desarrollada por el equipo de Qwen mediante aprendizaje por refuerzo con una senal de recompensa hibrida procedente de Qwen3Guard-Gen, que penaliza la generacion de contenido danino, premia respuestas utiles y aplica una penalizacion moderada a las negativas innecesarias. Esta orientado a despliegue en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha concreta reside en la cuantizacion: reduce el peso del repositorio a 1,7 GB, lo que permite ejecutar un modelo de 4.000 millones de parametros en equipos con memoria unificada limitada, a costa de una perdida de fidelidad medible frente a la referencia BF16. El autor publica metricas de divergencia KL y acuerdo top-1 sobre tres conjuntos de evaluacion, lo que permite cuantificar el compromiso entre tamano y calidad.

La arquitectura subyacente es la de Qwen3-4B (transformer denso con modos de pensamiento hibridos, es decir, modo think y modo non-think), aunque la model card de esta cuantizacion no detalla la longitud de contexto ni la composicion del dataset de entrenamiento original. La licencia es Apache 2.0 y la libreria de despliegue es exclusivamente MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en MLX |
| Parametros totales | 4B (segun nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits afines con group_size variable; embedding y lm_head en 4 bits (group_size=128); RMSNorm en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 1,7 GB |
| Modelo base | Qwen/Qwen3-4B-SafeRL |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL parte de Qwen3-4B y se somete a un proceso de alineacion mediante aprendizaje por refuerzo con una funcion de recompensa hibrida de tres objetivos: maximizacion de seguridad (deteccion de contenido danino por Qwen3Guard-Gen-4B), maximizacion de utilidad (evaluada por WorldPM-Helpsteer2) y minimizacion de negativas (penalizacion moderada de rechazos innecesarios, tambien detectados por Qwen3Guard-Gen-4B). El objetivo declarado es mantener garantias de seguridad sin caer en comportamientos de rechazo excesivamente conservadores. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion aplicada por Xylolabs usa OBS/GPTQ sobre MLX con un mapa de precision mixto: las proyecciones de atencion (q, k, v, o) se cuantizan a 3 bits con group_size=64, las proyecciones MLP (gate, up, down) a 3 bits con group_size=128, el embedding y el lm_head atado a 4 bits con group_size=128, y los pesos de RMSNorm (layernorm, q_norm, k_norm, norm) se mantienen en BF16. El resultado es una media inferior a 4,5 bits por peso. El modelo conserva los modos de pensamiento hibridos de Qwen3 (think y non-think) y se ejecuta con `mlx_lm.generate`.

## Capacidades

- Generacion de texto conversacional y continuacion de texto.
- Razonamiento en modo think y respuestas directas en modo non-think, con conmutacion entre ambos modos como en Qwen3.
- Razonamiento matematico y resolucion de problemas (evaluado en AIME25 en el modelo base).
- Generacion de codigo (evaluado en LiveCodeBench-v6 en el modelo base).
- Razonamiento cientifico de nivel graduado (evaluado en GPQA en el modelo base).
- Alineacion de seguridad reforzada frente a prompts daninos o adversariales, con menor tasa de rechazos innecesarios que Qwen3-4B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada (el modo think sugiere razonamiento encadenado, pero no se documenta soporte de agentes).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue local en Apple Silicon para asistentes conversacionales: con 1,7 GB de pesos, el modelo cabe holgadamente en la memoria unificada de un Mac con 8 GB o 16 GB, lo que permite ejecutar un asistente de chat completo sin GPU dedicada mediante `mlx_lm.generate`.
- Moderacion y generacion segura en aplicaciones orientadas al usuario: la alineacion con Qwen3Guard-Gen reduce la tasa de respuestas daninas (98,1 en WildGuard en modo non-think frente a 64,7 del Qwen3-4B base) manteniendo la utilidad, lo que lo hace adecuado para chatbots de atencion al cliente donde el riesgo reputacional importa.
- Prototipado rapido de pipelines de IA en portatiles Mac: el tamano reducido y la integracion con mlx-lm permiten iterar sobre prompts y flujos sin aprovisionar infraestructura cloud.
- Generacion de codigo en entornos con recursos limitados: el modelo base obtiene 27,7 en LCB-v6 (non-think) y 47,5 (think), suficiente para autocompletado y generacion de fragmentos en herramientas de desarrollo locales.
- Experimentacion academica con cuantizacion extrema: el repositorio publica metricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio util para investigar el impacto de la cuantizacion a 3 bits en modelos alineados.
- Evaluacion de seguridad en entornos aislados: investigadores que necesiten probar tecnicas de red teaming contra un modelo alineado pueden ejecutarlo localmente sin depender de APIs externas.
- Educacion y demos offline: talleres o charlas donde no hay conectividad ni GPU, con un modelo que conserva razonamiento en modo think a pesar de la cuantizacion agresiva.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia PyTorch BF16 (evaluacion en fp16), sobre WikiText-2 (80x512), chat de texto plano (39x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 1,713 | 0,244273 | 80,23% | 0,210908 | 82,47% | 0,220540 | 79,49% | 6/7 |
| MLX 4-bit | 2,318 | 0,064354 | 88,68% | 0,061976 | 90,41% | 0,066913 | 88,16% | 6/7 |
| MLX 6-bit | 3,366 | 0,004809 | 96,97% | 0,004280 | 97,65% | 0,004101 | 97,15% | 7/7 |
| MLX 8-bit | 4,274 | 0,002046 | 97,74% | 0,001606 | 98,28% | 0,002007 | 97,58% | no disponible |

Rendimiento del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (datos de la model card del modelo base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,7 GB para los pesos; con overhead de ejecucion de mlx-lm, un Mac con 8 GB de memoria unificada es suficiente para inferencia basica.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3, M4 y superiores) mediante el framework MLX. No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no en GPU NVIDIA/AMD sin conversion previa a otro formato.
- Opciones de despliegue: `mlx_lm` (libreria nativa del repositorio). No se proporcionan pesos GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-3bit | 4B | no disponible | 3-bit MLX | 1,71 GB | apache-2.0 | Foco en memoria minima; top-1 ~80% |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4B | no disponible | 4-bit MLX | 2,32 GB | apache-2.0 | Mejor fidelidad (top-1 ~89%) |
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | 4B | no disponible | 6-bit MLX | 3,37 GB | apache-2.0 | Fidelidad alta (top-1 ~97%) |
| Qwen/Qwen3-4B-SafeRL (BF16) | 4B | no disponible | BF16 | no disponible | apache-2.0 | Referencia sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida de fidelidad notable: la divergencia KL media ronda 0,22-0,24 y el acuerdo top-1 cae al 79-82%, frente al 97-98% de las versiones de 6 y 8 bits. No es recomendable para tareas que exijan alta precision.
- El answer check de esta cuantizacion es 6/7, es decir, falla una de las siete comprobaciones de respuesta que la version de 6 bits supera al completo.
- El modelo base esta alineado en seguridad, pero la cuantizacion puede degradar matices de la alineacion; no debe asumirse que conserva exactamente las tasas de seguridad del modelo BF16.
- Riesgo de alucinacion inherente a modelos de 4B, no cuantificado en la informacion disponible.
- La model card no documenta sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- Restriccion de plataforma: los pesos son MLX y solo se ejecutan de forma nativa en Apple Silicon; no hay versiones GGUF ni safetensors estandar para transformers en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- El recuento de parametros (4B) procede del nombre del modelo base y no esta verificado en la model card; el tamano de pesos no debe inferirse de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
