# zephel01/Hydra-1-Flash-IQ2_XXS-32G96G-GGUF

## Resumen

Hydra-1-Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Perplexity AI, obtenido mediante ajuste fino con aprendizaje por refuerzo multiagente sobre GLM-5.3-Flash. El modelo base cuenta con 321B parámetros totales, 288 expertos y 8 expertos activos por token, y está orientado a tareas de investigación web ejecutadas por un equipo de agentes (entorno con sandbox de código, búsqueda web y tablón de mensajes).

Esta ficha corresponde a la cuantización GGUF IQ2_XXS publicada por el usuario zephel01 bajo el proyecto Abyss, pensada para ejecutarse en un PC con GPU de 32 GB de VRAM (RTX 5090) y 96 GB de RAM mediante offload de capas a CPU. La cuantización se realizó desde la publicación FP8 de Perplexity con calibración propia y GPTQ por capas, conservando todos los expertos. El repositorio ocupa 96,5 GB repartidos en tres shards.

El interés práctico de esta versión es que permite ejecutar localmente un MoE de 321B parámetros con calidad cercana al modelo FP8 original (KL 0,381 y 83,9% de coincidencia en el token top-1 según la evaluación del cuantizador), algo inviable en hardware de consumo con pesos en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos, 8 activos) |
| Parametros totales | 320.759.404.382 (321B) |
| Parametros activos | no disponible (8 de 288 expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_S, IQ3_XXS, Q2_K, Q3_K, Q6_K, Q8_0, F32 (mezcla por tipo de tensor) |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards, 96,5 GB) |

Detalle de la mezcla de cuantización por tensor:

| Parte del modelo | Tipo |
|---|---|
| Expertos enrutados gate / up | IQ2_XXS |
| Expertos enrutados down | IQ2_S (capas 3-6 y 41-44: IQ3_XXS) |
| Attention, FFN denso, expertos compartidos, embeddings, output | Q6_K |
| Router, mHC | F32 |
| Tensores pequeños KDA, indexer DSA | Q8_0 |
| Capa NextN (MTP) 45 | Q2_K / Q3_K |

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash, un transformer MoE de 321B parámetros con 288 expertos y 8 expertos activos por token. Hydra-1-Flash es un ajuste fino de Perplexity AI mediante RL multiagente orientado a investigación web, entrenado dentro de un harness con sandbox de código, búsqueda web y tablón de mensajes.

La cuantización de este repositorio se generó desde la publicación FP8 de Perplexity. El procedimiento consistió en una pasada capa por capa del modelo FP8 sobre 128 secuencias de calibración de 2.048 tokens (20% chat, 12% multilingüe, 20% razonamiento, 25% web, 10% código, 13% tool calls, de datasets públicos), registrando estadísticas de entrada por experto, y después GPTQ con esas estadísticas empaquetado en los tipos de cuantización de ggml.

Según la comparación de pesos del cuantizador frente a GLM-5.3-Flash: los expertos enrutados cambiaron aproximadamente un 2,8% (atribuido al re-redondeo FP8 tras fusionar la actualización), las proyecciones de attention cambiaron entre 0,2% y 0,5% (concentrado en pocas direcciones, correspondiente al LoRA fusionado), y son idénticos byte a byte el router, los expertos compartidos, los embeddings, la salida, el indexer DSA, mHC, las normas, la parte de visión y la capa NextN (MTP), que el RL no entrenó.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y revisión de pasos en cadenas de razonamiento (evaluado con ProcessBench / BIG-Bench Mistake).
- Soporte de tool calling / function calling (el dataset de calibración incluye un 13% de tool calls; el entrenamiento RL de Hydra usa harness con herramientas).
- Ejecución de tareas de investigación web como equipo de agentes (búsqueda web, sandbox de código, tablón de mensajes) cuando se ejecuta dentro del harness de Perplexity.
- Razonamiento multi-paso en entornos de agentes.
- Capacidades multilingües limitadas a inglés y japonés.
- Capacidad de visión heredada del modelo base (los pesos de la parte de visión son idénticos a GLM-5.3-Flash según la comparación del cuantizador).
- Capa NextN (MTP) presente en los pesos, aunque el pack de Abyss la omite por ahora (sin decodificación especulativa MTP).
- Modo de razonamiento desactivable (las evaluaciones del cuantizador se hicieron con thinking off).

## Casos de uso

- Investigación web automatizada con agentes: desplegar el modelo dentro de un harness con búsqueda web y sandbox de código para que un equipo de agentes planifique consultas, sintetice fuentes y redacte informes. Es el escenario para el que fue entrenado con RL.
- Revisión de cadenas de razonamiento: auditar trazas de razonamiento de otros modelos para detectar pasos erróneos (en la evaluación del cuantizador obtuvo 79% de acierto en veredicto sobre 100 ítems de ProcessBench / BIG-Bench Mistake).
- Asistente legal de apoyo: responder consultas sobre tareas de LegalBench (166/200 en la evaluación del cuantizador con 10 tareas x 20, 3-shot), útil como borrador previo a revisión humana.
- Ejecución local en estación de trabajo con GPU de consumo: servir el modelo en una RTX 5090 de 32 GB con 96 GB de RAM mediante offload de capas, para desarrolladores que necesitan un MoE grande sin depender de la nube.
- Atención al cliente y chat multi-turno en inglés o japonés: conversaciones con tool calling para consultar sistemas internos, aprovechando el soporte de function calling.
- Generación y revisión de código en pipelines: usar el soporte de tool calls y el sandbox de código del harness para tareas de análisis estático o revisión automatizada.
- Evaluación comparativa de cuantizaciones: este repositorio sirve como referencia para medir el impacto de IQ2_XXS en un MoE de 321B frente al FP8 original (KL 0,381, 83,9% de coincidencia top-1).

## Benchmarks y rendimiento

Evaluación de cercanía al FP8 de Perplexity (8 secuencias x 1.024 tokens del conjunto de evaluación del cuantizador):

| Metrica | Valor |
|---|---|
| KL divergencia | 0,381 |
| Coincidencia en token top-1 | 83,9% |

Tareas independientes frente a GLM-5.3-Flash (build 32G96G del mismo cuantizador, mismo PC y ajustes, thinking off, greedy):

| Test | Hydra (este repo) | GLM-5.3-Flash 32G96G |
|---|---:|---:|
| Revisión de errores de paso (ProcessBench / BIG-Bench Mistake, 100 ítems): veredicto | 79% | 77% |
| Errores no detectados / falsas alarmas / paso exacto | 17 / 4 / 18 de 50 | 20 / 3 / 15 de 50 |
| LegalBench (10 tareas x 20, 3-shot) | 166 / 200 | 165 / 200 |
| Japonés, 10 preguntas cortas (evaluación a ojo) | algo más limpio | confunde nombres |

Rendimiento medido en Abyss con RTX 5090 32 GB, RAM tier 60 GB (límite de memoria 84 GB), prompt de 8K tokens + 512 tokens generados, greedy:

| Metrica | Valor |
|---|---|
| Velocidad de prompt | 1.104 tok/s (primera ejecución en frío: 653 tok/s) |
| Velocidad de decodificación | 51,9 tok/s (primera ejecución en frío: 48,3 tok/s) |

## Requisitos de hardware

- VRAM estimada: 32 GB de GPU (RTX 5090) más 96 GB de RAM en el PC; el cuantizador usó un tier de RAM de 60 GB con límite de memoria de 84 GB. El repo completo pesa 96,5 GB.
- GPU recomendadas: RTX 5090 de 32 GB (configuración medida). No hay datos publicados para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en una RTX 5090 de 32 GB con offload de capas a CPU; no cabe en GPUs de 24 GB o menos con esta configuración.
- Opciones de despliegue: Abyss (v1.3.273 o posterior), con un comando que configura motor, modelo, pack y configuración (`./setup-deepseek.sh --model hydra --download-model` en Linux, `setup-deepseek.bat` en Windows 11). llama.cpp no está verificado todavía según el autor.
- Latencia y throughput: 1.104 tok/s de prompt y 51,9 tok/s de decodificación en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1-Flash IQ2_XXS (este repo) | 321B MoE (8 activos de 288) | no disponible | 79% ProcessBench, 166/200 LegalBench, KL 0,381 frente a FP8 | MIT | GGUF, 96,5 GB, 3 shards |
| GLM-5.3-Flash 32G96G (zephel01) | 321B MoE (8 activos de 288) | no disponible | 77% ProcessBench, 165/200 LegalBench | MIT (modelo base) | GGUF, build del mismo cuantizador |
| perplexity-ai/hydra-1-flash (FP8) | 321B MoE (8 activos de 288) | no disponible | referencia de calidad para la cuantización | MIT | pesos FP8 en Hugging Face |

## Limitaciones y advertencias

- Versión BETA: el cuantizador solo la ha medido en un PC (RTX 5090 32 GB, RAM tier 60 GB). No hay validación en otras configuraciones.
- La cuantización IQ2_XXS introduce pérdida: KL 0,381 y 83,9% de coincidencia en el token top-1 frente al FP8. No es equivalente al modelo original.
- El entrenamiento RL de Hydra apunta a investigación web como equipo de agentes; sin el harness de Perplexity, como chat plano, rinde aproximadamente igual que GLM-5.3-Flash según el cuantizador.
- Los resultados legales y financieros del blog de Perplexity se midieron con herramientas y no fueron reproducidos por el cuantizador.
- En japonés, aunque los hechos principales son correctos en 8-9 de 10 respuestas sin caracteres rotos, el modelo añade detalles plausibles pero falsos (por ejemplo, un origen incorrecto de un proverbio). Riesgo de alucinación relevante.
- Idiomas soportados limitados a inglés y japonés.
- La capa NextN (MTP) está presente en los pesos pero el pack de Abyss la omite, por lo que no hay decodificación especulativa MTP disponible.
- Plantilla de chat: la de GLM-5.3-Flash (idéntica a la de Hydra salvo indexación `.0` frente a `[0]` en 4 lugares).
- llama.cpp no está verificado con estos pesos.
- Licencia MIT del modelo original; permite uso comercial, pero conviene verificar los términos del modelo base y de los datasets de calibración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zephel01/Hydra-1-Flash-IQ2_XXS-32G96G-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Motor Abyss: https://github.com/zephel01/Abyss
- Blog de Perplexity sobre Hydra: https://www.perplexity.ai/hub/blog/hydra-multi-agent-rl-for-research
- Build GLM-5.3-Flash 32G96G: https://huggingface.co/zephel01/GLM-5.3-Flash-IQ2_XS-32G96G-GGUF
