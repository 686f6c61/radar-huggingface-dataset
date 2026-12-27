# Xylolabs/Qwen3-4B-SafeRL-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-SafeRL-MLX-3bit es una version cuantizada a 3 bits en formato MLX del modelo Qwen3-4B-SafeRL, una variante de Qwen3-4B alineada para seguridad mediante aprendizaje por refuerzo. El modelo base lo desarrolla Qwen (Alibaba) y esta cuantizacion la publica Xylolabs, orientada a ejecucion eficiente en hardware Apple Silicon a traves de la libreria mlx-lm.

El problema que resuelve es doble: por un lado, Qwen3-4B-SafeRL mejora la robustez frente a prompts daninos o adversariales usando una recompensa hibrida basada en Qwen3Guard-Gen, WorldPM-HelpSteer2 y una penalizacion moderada de rechazos innecesarios; por otro, esta version de 3 bits reduce el peso del repositorio a 1,7 GB, lo que permite ejecutar un modelo de 4.000 millones de parametros en equipos con memoria unificada limitada.

Es relevante ahora porque demuestra que la alineacion de seguridad puede combinarse con cuantizacion agresiva (menos de 4,5 bits por peso) manteniendo una tasa de acierto razonable en tareas de generacion (6/7 en la comprobacion de respuestas frente a 7/7 en BF16). La ventana de contexto y los idiomas soportados no se detallan en la informacion disponible, aunque hereda la arquitectura del Qwen3-4B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B), pesos cuantizados con MLX (OBS/GPTQ) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B, sin verificar en la cuantizacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (group_size=64 y 128), capas de embedding a 4-bit, RMSNorm en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, Qwen3-4B-SafeRL, es un transformer denso de 4.000 millones de parametros derivado de Qwen3-4B. Su alineacion se realiza mediante aprendizaje por refuerzo con una funcion de recompensa hibrida que optimiza tres objetivos simultaneamente: maximizacion de seguridad (detectada por Qwen3Guard-Gen-4B), maximizacion de utilidad (evaluada por WorldPM-HelpSteer2) y minimizacion de rechazos innecesarios (tambien medida con Qwen3Guard-Gen-4B). Este diseno busca evitar el comportamiento de rechazo sistematico que suelen mostrar los modelos sobre-alineados. Los detalles del proceso se recogen en el Qwen3Guard Technical Report.

La cuantizacion la realiza Xylolabs con un esquema OBS/GPTQ en MLX. El mapa de precision mantiene las proyecciones de atencion (q, k, v, o) a 3 bits con group_size=64, las proyecciones MLP (gate, up, down) a 3 bits con group_size=128 y los embeddings (con lm_head atado) a 4 bits con group_size=128. Los pesos de RMSNorm se conservan en BF16 para minimizar la degradacion. El repositorio ocupa 1,7 GB.

## Capacidades

- Generacion de texto conversacional en modo chat y razonamiento, aunque el card solo indica el pipeline text-generation.
- Razonamiento paso a paso: el modelo base admite modo de pensamiento con etiquetas think, con un rendimiento notablemente superior en matematicas y codigo (ver tablas al final del README original).
- Generacion de codigo: LCB-v6 Pass@1 de 47,5 sobre el modelo base.
- Resolucion de problemas matematicos: AIME25 Pass@1 de 63,5 sobre el modelo base.
- Respuesta a preguntas cientificas de alta dificultad: GPQA Pass@1 de 51,2 sobre el modelo base.
- Seguridad reforzada: tasa de seguridad de 83,4 (Qwen3-235B como juez) en modo think y 86,5 en modo no-think.
- Menor tasa de rechazo innecesario: 6,2 en WildGuard frente a 6,5 del modelo sin SafeRL.
- Soporte de tool calling y function calling: heredado de Qwen3, sin detalle especifico en la informacion disponible.
- Capacidades de agente: no documentadas en la informacion disponible.
- Multilingue: no disponible.

## Casos de uso

- Asistentes conversacionales con filtros de seguridad: el modelo rechaza contenido danino con tasas de seguridad que superan el 83% frente a menos del 50% del Qwen3-4B sin alinear, lo que lo hace apto para productos expuestos al usuario.
- Aplicaciones en portatil con Apple Silicon: el peso de 1,7 GB permite ejecutarlo con mlx-lm en equipos con 8 GB de memoria unificada, ideal para prototipado local sin GPU dedicada.
- Generacion de codigo asistida en maquina local: con un LCB-v6 Pass@1 de 27,7 en modo no-think y 47,5 en modo think sobre el modelo base, puede usarse en completado de codigo para repositorios privados.
- Tutoria educativa en matematicas: el modo think del modelo base obtiene 63,5 en AIME25, suficiente para resolver problemas de secundaria y competiciones escolares.
- Moderacion de contenidos en pipelines: al combinar la alineacion SafeRL con un tamano reducido, sirve como clasificador o generador de respuestas seguras en flujos de atencion al cliente.
- Evaluacion de seguridad de otros modelos: el modelo Qwen3Guard-Gen subyacente en la recompensa hace que este modelo alineado sea util como referencia en campanas de red-teaming y comparativas de robustez.
- Investigacion en cuantizacion: los KL de divergencia publicados (0,22 en WikiText-2, 0,21 en chat, 0,22 en prosa no vista) permiten estudiar el impacto de la cuantizacion a 3 bits frente a versiones de 4, 6 y 8 bits.

## Benchmarks y rendimiento

Datos del modelo base Qwen3-4B-SafeRL frente al Qwen3-4B sin alinear:

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 | AIME25 | LCB-v6 | GPQA |
|---|---|---|---|---|---|---|---|---|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

Impacto de la cuantizacion (comparado con la referencia BF16 en PyTorch, evaluado en fp16):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Comprobacion de respuestas |
|---|---|---|---|---|---|---|---|---|
| MLX 3-bit | 1,713 | 0,244273 | 80,23% | 0,210908 | 82,47% | 0,220540 | 79,49% | 6/7 |
| MLX 4-bit | 2,318 | 0,064354 | 88,68% | 0,061976 | 90,41% | 0,066913 | 88,16% | 6/7 |
| MLX 6-bit | 3,366 | 0,004809 | 96,97% | 0,004280 | 97,65% | 0,004101 | 97,15% | 7/7 |
| MLX 8-bit | 4,274 | 0,002046 | 97,74% | 0,001606 | 98,28% | 0,002007 | 97,58% | no indicado |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 1,7 GB de pesos en 3 bits; para inferencia real con contexto y cache KV se recomienda al menos 4 a 6 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: equipos Apple con Apple Silicon (M1 en adelante) son el objetivo principal; no hay soporte nativo de esta cuantizacion MLX en CUDA, y para GPU NVIDIA o AMD habria que usar las variantes GGUF del modelo base o del SafeRL.
- Caben en consumer GPU: si, en portatiles Apple con 8 GB o mas de memoria unificada. En GPU discreta con menos de 4 GB no hay version MLX compatible.
- Opciones de despliegue: mlx-lm (indicado en el quickstart), Xylolabs Model Zoo. El formato MLX no es compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Comando rapido: `mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-3bit --prompt "Hello"`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Plataforma | Observaciones |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-3bit | 4.000 M | 3-bit | 1,713 GB | Apache 2.0 | MLX (Apple) | Top-1 aproximado 80% en KL frente a BF16 |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4.000 M | 4-bit | 2,318 GB | Apache 2.0 | MLX (Apple) | Top-1 88,68% en WikiText-2, 6/7 en comprobacion |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4.000 M | 8-bit | 4,274 GB | Apache 2.0 | MLX (Apple) | Top-1 97,74% en WikiText-2, casi identico a BF16 |
| Qwen/Qwen3-4B-SafeRL (BF16) | 4.000 M | BF16 | no disponible | Apache 2.0 | multiplataforma | Referencia original de la familia SafeRL |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: la divergencia KL media ronda 0,21-0,24 frente a 0,002-0,004 en 8-bit, y el acierto top-1 baja al 79-82%, lo que puede generar respuestas peores que la version BF16 en tareas delicadas.
- La comprobacion de respuestas pasa 6 de 7 frente a 7/7 en 6-bit y BF16, lo que indica que no todas las respuestas son fiables.
- Riesgo de alucinacion: aunque el modelo esta alineado para contenido seguro, la alineacion no reduce alucinaciones factuales; conviene usar RAG o verificacion en dominios sensibles.
- Idiomas soportados no documentados: aunque se espera soporte de ingles y chino por la familia Qwen3, no hay informacion explicita en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el card del modelo base Qwen3-4B-SafeRL por condiciones adicionales de identificacion o atribucion.
- Dependencia de Apple Silicon: la cuantizacion MLX no se puede cargar con llama.cpp, vLLM ni Ollama, lo que limita el despliegue en servidores Linux con GPU NVIDIA.
- Modo de pensamiento: algunas capacidades destacadas (AIME25 Pass@1 63,5, LCB-v6 47,5) solo se alcanzan con el modo think activado, lo que aumenta latencia y consumo.
- El card no proporciona ventana de contexto ni detalles de entrenamiento del modelo cuantizado; hay que consultar el card de Qwen/Qwen3-4B-SafeRL para planificar aplicaciones que dependan de esas cifras.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Modelo Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Run guide del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Qwen3Guard Technical Report: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Paper referenciado en los tags: https://arxiv.org/abs/2510.14276
