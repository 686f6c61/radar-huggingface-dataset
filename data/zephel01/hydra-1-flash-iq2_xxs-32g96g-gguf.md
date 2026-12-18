# zephel01/Hydra-1-Flash-IQ2_XXS-32G96G-GGUF

## Resumen

Hydra-1-Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Perplexity AI, obtenido mediante ajuste fino con aprendizaje por refuerzo multiagente sobre GLM-5.3-Flash. El modelo base cuenta con 321B parámetros totales, 288 expertos y 8 expertos activos por token, y está diseñado específicamente para tareas de investigación web ejecutadas por un equipo de agentes (con sandbox de código, búsqueda web y tablero de mensajes como herramientas).

La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF de tipo IQ2_XXS publicada por el usuario zephel01 bajo el nombre `Hydra-1-Flash-IQ2_XXS-32G96G-GGUF`. Esta cuantización está pensada para ejecutarse en un PC con GPU de 32 GB de VRAM (RTX 5090) y 96 GB de RAM, descargando parte de los expertos a CPU (offload). El repositorio ocupa 96,5 GB repartidos en 3 shards, mantiene todos los expertos (no se poda ninguno) y conserva la licencia MIT del modelo original.

La relevancia de esta publicación es doble: por un lado, permite ejecutar localmente un modelo MoE de 321B parámetros en hardware de consumo; por otro, sirve como análisis empírico de qué cambió Perplexity en Hydra respecto a GLM-5.3-Flash (expertos enrutados alterados ~2,8%, proyecciones de atención ~0,2-0,5%, resto de componentes byte a byte idénticos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos, 8 activos) basada en GLM-5.3-Flash; incluye capa NextN (MTP) y componentes DSA indexer y mHC |
| Parametros totales | 320.759.404.382 (321B) |
| Parametros activos | 8 de 288 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (expertos gate/up), IQ2_S (expertos down), IQ3_XXS (capas 3-6 y 41-44), Q6_K (attention, dense FFN, shared experts, embeddings, output), Q2_K/Q3_K (capa NextN 45), Q8_0 (KDA small tensors, DSA indexer), F32 (router, mHC) |
| Idiomas soportados | en, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards, 96,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 321B parámetros con 288 expertos y 8 activos por token, construido sobre GLM-5.3-Flash. Perplexity aplicó un ajuste fino con aprendizaje por refuerzo multiagente orientado a investigación web colaborativa: el modelo aprende a operar dentro de un harness con sandbox de código, búsqueda web y tablero de mensajes. Según el análisis comparativo de pesos del cuantizador, los expertos enrutados cambiaron ~2,8% respecto a GLM-5.3-Flash (probablemente por el re-redondeo a FP8 tras fusionar la actualización), las proyecciones de atención cambiaron 0,2-0,5% (LoRA fusionada), y router, shared experts, embeddings, output, DSA indexer, mHC, norms, visión y la capa NextN (MTP) permanecen byte a byte idénticos.

La cuantización se generó a partir de la versión FP8 publicada por Perplexity mediante una pasada capa por capa sobre 128 secuencias de calibración de 2.048 tokens (20% chat, 12% multilingüe, 20% razonamiento, 25% web, 10% código, 13% tool calls, de datasets públicos), registrando estadísticas de entrada por experto y aplicando GPTQ con esas estadísticas empaquetado en tipos ggml. La capa MTP (NextN) no fue entrenada por el RL, por lo que un borrador MTP predice el modelo base; el pack de Abyss omite esa capa por ahora.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y revisión de pasos (evaluado en ProcessBench / BIG-Bench Mistake).
- Tareas legales (LegalBench) y de dominio jurídico en modo few-shot.
- Soporte de tool calling / function calling (presente en los datos de calibración y en el harness de entrenamiento).
- Operación como agente multi-paso dentro de un harness con sandbox de código, búsqueda web y tablero de mensajes.
- Capacidades de visión heredadas del modelo base (los pesos de visión son byte a byte idénticos a GLM-5.3-Flash).
- Modo thinking desactivable (los benchmarks se midieron con thinking off).
- Capacidad MTP (NextN) presente en los pesos, aunque el pack de Abyss la omite.

## Casos de uso

- Investigación web automatizada con agentes: el modelo está entrenado específicamente para operar como equipo de agentes dentro del harness de Perplexity (sandbox, búsqueda web, tablero), por lo que es adecuado para pipelines de research multi-paso.
- Revisión de cadenas de razonamiento: en ProcessBench / BIG-Bench Mistake obtiene 79% de acierto en veredicto, por encima del 77% de GLM-5.3-Flash, lo que lo hace útil para detectar errores en trazas de razonamiento generadas por otros modelos.
- Asistencia legal en modo few-shot: en LegalBench (10 tareas × 20, 3-shot) alcanza 166/200 frente a 165/200 del base, adecuado para clasificación y extracción jurídica con ejemplos.
- Despliegue local en estación de trabajo con RTX 5090 32 GB + 96 GB RAM: con offload de expertos a CPU logra 51,9 tok/s de decodificación y 1.104 tok/s de prompt con 8K de contexto, viable para uso interactivo individual.
- Chat conversacional en inglés y japonés: el modelo mantiene calidad cercana al base en japonés (8-9 de 10 respuestas con hechos correctos), útil para asistentes bilingües.
- Evaluación de cuantizaciones: el repo documenta KL 0.381 y 83,9% de coincidencia en top token frente al FP8 original, sirviendo como referencia para estudiar el impacto de IQ2_XXS en modelos MoE grandes.
- Generación de código y tool calls: los datos de calibración incluyen 10% código y 13% tool calls, por lo que el modelo conserva capacidad para function calling en pipelines de automatización.

## Benchmarks y rendimiento

| Test | Hydra-1-Flash (este repo) | GLM-5.3-Flash 32G96G |
|---|---:|---:|
| ProcessBench / BIG-Bench Mistake (100 items), veredicto | 79% | 77% |
| — errores no detectados / falsas alarmas / paso exacto (de 50) | 17 / 4 / 18 | 20 / 3 / 15 |
| LegalBench (10 tareas × 20, 3-shot) | 166 / 200 | 165 / 200 |
| Japonés, 10 preguntas cortas (evaluación visual) | algo más limpio | errores en nombres |

Métricas de fidelidad frente al FP8 de Perplexity (8 secuencias × 1.024 tokens): KL 0.381, mismo top token 83,9%.

Rendimiento medido en RTX 5090 32 GB con RAM tier 60 GB (límite 84 GB), prompt de 8K + 512 tokens, greedy, motor Abyss: prompt 1.104 tok/s, decode 51,9 tok/s (segunda ejecución; primera en frío: 653 / 48,3).

## Requisitos de hardware

- VRAM estimada: 32 GB de VRAM para la GPU más 60 GB de RAM en CPU (límite de memoria total 84 GB) según la configuración medida; el repo completo ocupa 96,5 GB en disco.
- GPU recomendada: RTX 5090 32 GB (única configuración medida). No hay datos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, en RTX 5090 32 GB con offload de expertos a CPU; no cabe íntegro en VRAM de 24 GB.
- Opciones de despliegue: motor Abyss (medido); llama.cpp no verificado todavía; vLLM, Ollama y TGI no disponibles para este formato según la información proporcionada.
- Latencia y throughput: prompt 1.104 tok/s, decode 51,9 tok/s en la configuración indicada; primera ejecución en frío 653 / 48,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hydra-1-Flash IQ2_XXS (este repo) | 321B MoE (8/288 activos) | no disponible | MIT | GGUF, 96,5 GB | Cuantización IQ2_XXS con todos los expertos |
| GLM-5.3-Flash 32G96G (zephel01) | 321B MoE | no disponible | no disponible | GGUF | Modelo base sin el RL de Perplexity; comparado en la tabla de benchmarks |
| perplexity-ai/hydra-1-flash (FP8) | 321B MoE | no disponible | MIT | FP8 original | Referencia de calidad; KL 0.381 frente a esta cuantización |

## Limitaciones y advertencias

- Estado BETA: medido en un único PC (RTX 5090 32 GB, RAM tier 60 GB); el rendimiento en otras configuraciones no está verificado.
- Sin el harness de Perplexity (sandbox, búsqueda web, tablero), el modelo se comporta como un chat plano aproximadamente igual a GLM-5.3-Flash; los resultados de legal y finanzas del blog de Perplexity se midieron con herramientas y no se reprodujeron.
- En japonés añade detalles plausibles pero incorrectos (por ejemplo, un origen erróneo de un refranero) aunque los hechos principales son correctos en 8-9 de 10 respuestas.
- Riesgo de alucinación inherente a modelos de 321B cuantizados a IQ2_XXS; la cuantización agresiva de expertos puede degradar tareas sensibles a precisión.
- La capa NextN (MTP) no fue entrenada por el RL y el pack de Abyss la omite, por lo que no hay decodificación especulativa MTP disponible en esa configuración.
- llama.cpp no está verificado; el único motor probado es Abyss.
- Licencia MIT del modelo original: permite uso comercial, pero conviene revisar los términos del modelo base GLM-5.3-Flash y de los datasets de calibración.
- El chat template es el de GLM-5.3-Flash (idéntico al de Hydra salvo indexación `.0` vs `[0]` en 4 puntos), lo que puede requerir ajustes en integraciones existentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zephel01/Hydra-1-Flash-IQ2_XXS-32G96G-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Blog de Perplexity: https://www.perplexity.ai/hub/blog/hydra-multi-agent-rl-for-research
- Motor Abyss: https://github.com/zephel01/Abyss
- Cuantización GLM-5.3-Flash 32G96G: https://huggingface.co/zephel01/GLM-5.3-Flash-IQ2_XS-32G96G-GGUF
