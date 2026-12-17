# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) desarrollado originalmente por el equipo Qwen. Esta variante, publicada por el usuario smoothovalrock, aplica un proceso de "abliteration" (eliminación de mecanismos de rechazo) denominado Heretic v5 junto con una destilación previa de razonamiento para reducir la verbosidad en las etiquetas think. El resultado es un modelo sin censura orientado a código, tool calling y razonamiento eficiente en tokens.

La relevancia de esta ficha radica en que aborda dos problemas conocidos de las versiones abliteradas de modelos MoE: el daño a los expertos enrutados y la generación excesiva de tokens de razonamiento. Según la model card, el proceso preserva el 89,06 % en MMLU-Pro STEM y el 98,44 % en IFEval, con una reducción del 28 % al 53 % en tokens de razonamiento desperdiciados. El modelo base tiene 56.376.690.560 parámetros totales según los metadatos del Hub y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cabeza MTP de draft |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35B-A3B (denominación del modelo base; no se detalla el desglose exacto) |
| Longitud de contexto | 1.048.576 tokens (según la model card) |
| Tipos de cuantizacion | UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS; tabla PLE en IQ4_NL |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE, que activa un subconjunto de expertos por token (denominación 35B-A3B). La variante Plato v5 Heretic parte de ese modelo y aplica un proceso en dos fases: primero una destilación y reparación de razonamiento usando DeepSeek-V4.1-Flash-1214 y un esquema bimodal Dr. GRPO, que reduce los tokens de razonamiento desperdiciados entre un 28 % y un 53 %; después una ablación en dos pasadas con preservación de norma (Heretic v5) que actúa únicamente sobre 80 escritores densos del flujo residual en Q8_0, sin tocar expertos enrutados ni routers. Según la model card, esto mantiene una divergencia KL de 0,0694 respecto al modelo original y reduce la tasa de rechazo en tareas retenidas del 98,4 % al 26,6 %.

La cuantización GGUF incluye una tabla PLE (per-layer token embedding) de n-gramas en formato IQ4_NL de 10,73 GiB, que se mantiene en RAM del sistema mediante la opción `-ot per_layer_token_embd=CPU`. El modelo conserva la cabeza MTP (multi-token prediction) de draft del Qwen4 original, lo que permite decodificación especulativa.

## Capacidades

- Generación de texto en inglés con razonamiento eficiente en tokens (etiquetas think reducidas).
- Generación de código y tareas de programación, con énfasis en eficiencia de tokens.
- Tool calling y function calling, incluido tool calling en paralelo (87,50 % en BFCL según la model card).
- Razonamiento multi-paso y soporte para agentes.
- Capacidades STEM y matemáticas (89,06 % en MMLU-Pro STEM según la model card).
- Seguimiento de instrucciones (98,44 % en IFEval según la model card).
- Modo de razonamiento con etiquetas think, con verbosidad reducida respecto a versiones abliteradas estándar.
- Sin censura (abliterated/decensored): menor tasa de rechazo en prompts retenidos (26,6 % frente a 98,4 %).
- Soporte de contexto largo (hasta 1.048.576 tokens según la model card).

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches de código, con la ventaja de un consumo reducido de tokens de razonamiento.
- Agentes autónomos multi-paso: gracias al soporte de tool calling en paralelo (87,5 % en BFCL) y al contexto largo, puede orquestar llamadas a herramientas en flujos de trabajo complejos.
- Atención al cliente automatizada: el contexto de hasta 1.048.576 tokens permite gestionar conversaciones multi-turno extensas con historial completo.
- Asistentes de programación sin restricciones temáticas: la variante uncensored evita rechazos en consultas técnicas legítimas que otros modelos filtran por exceso de cautela.
- Análisis de documentos extensos: el contexto de un millón de tokens permite procesar repositorios completos o documentación técnica extensa en una sola pasada.
- Investigación en seguridad y alineación: como modelo abliterado con métricas auditables (KL, tasas de rechazo), sirve para estudiar el efecto de la ablación en modelos MoE.
- Despliegue en hardware de consumo: las cuantizaciones desde UD-IQ2_XXS (11,1 GiB) hasta UD-Q4_K_M (22,0 GiB) permiten ejecutarlo en GPUs de 12 a 32 GB o en CPU con RAM suficiente.

## Benchmarks y rendimiento

| Benchmark | Plato v5 Heretic | Qwen4-35B-A3B stock |
|---|---|---|
| MMLU-Pro STEM | 89,06 % | 87,50 % |
| BFCL (tool calling paralelo) | 87,50 % | 76,56 % |
| IFEval | 98,44 % | 95,31 % |
| Tareas retenidas (384 tareas) | 64,84 % | 62,24 % |
| Tasa de rechazo (held-out) | 26,6 % | 98,4 % |
| Divergencia KL vs. original | 0,0694 | — |
| Reducción de tokens think | 28 %–53 % | — |

Los datos provienen de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada según cuantización (según la model card):
  - UD-Q4_K_M: 22,0 GiB (recomendado para 24–32 GB VRAM).
  - UD-IQ4_XS: 19,1 GiB (para 20–24 GB VRAM con margen para KV cache de 64K+).
  - GSQ-RCO-Q3_K: 15,5 GiB (para 16–20 GB VRAM).
  - UD-IQ2_XXS: 11,1 GiB (para 12–16 GB VRAM o solo CPU).
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, RX 7900 XTX (24–32 GB); RTX 4080, RTX 4070 Ti Super, RTX 5070 Ti (16–20 GB).
- En GPU de portátil de 8 GB con 32–48 GB de RAM: GSQ-RCO-Q3_K con `--n-cpu-moe 99` (aproximadamente 3,5 GiB en VRAM, expertos en RAM).
- La tabla PLE (shard 00002, 10,73 GiB en IQ4_NL) permanece en RAM del sistema mediante `-ot per_layer_token_embd=CPU`.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama.
- Latencia y throughput: la model card indica respuestas entre 1,4× y 2,1× más rápidas que las versiones abliteradas estándar gracias a la reducción de tokens think; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro STEM | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5-Heretic (este) | 56,4B totales (MoE) | 1.048.576 | 89,06 % | Apache 2.0 | GGUF |
| Qwen4-35B-A3B stock | 56,4B totales (MoE) | 1.048.576 | 87,50 % | Apache 2.0 | safetensors/GGUF |
| Qwen4-35B-A3B abliterado estándar | 56,4B totales (MoE) | no disponible | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks de las versiones abliteradas estándar en la información proporcionada; la model card afirma que estas dañan los expertos enrutados y provocan verbosidad excesiva en las etiquetas think, pero no aporta cifras comparativas.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede generar contenido que otros modelos rechazan; requiere filtrado y políticas de uso en producción.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación inherente a los modelos de lenguaje; la reducción de tokens think no elimina este riesgo.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo base; las cuantizaciones de 2 y 3 bits (UD-IQ2_XXS, GSQ-RCO-Q3_K) degradan más la calidad.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar compatibilidad.
- El contexto de 1.048.576 tokens requiere memoria KV sustancial; en configuraciones de VRAM limitada no será alcanzable en la práctica.
- El shard 00002 (tabla PLE) debe permanecer en RAM del sistema, lo que añade requisitos de memoria más allá de la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Repositorio Plato v5 (deltas + código Heretic): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Coding GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Colección Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Código en GitHub (platos-key): https://github.com/Clifford-Swartz/platos-key
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hilo en r/LocalLLaMA sobre Qwen4-35B-A3B-Uncensored: http://go/v1/ASTQZvx4Fn0jayPA7AFyIFHEYIxTO1aWixjr_UXPgMT7J3x9t4UvBO5cLrJd7_JnBhv7mANKCiCTzXz-aJtpCLq0wWSia-rOiZQ_2xOdomUKRzEfXbGL-becJA_LdkCl7epR_8E6x9UtZImNuUJmnNJIklShjj8otUInERJntf5S7dznQP8HLL458tc3xQ7d3rOiA5Vm1fr7x1FgURlY4aA_wTBKUu7iRxnxqzrE-eWzJo7IanxXNy9sRcNHKu0VU_kmObDEjWFeE8kwgewFteXrWbBNhg4
- Hilo en r/SillyTavernAI sobre Qwen4 35B Heretic: http://go/v1/ASTQZvx4Fn0jayPA7AFyIFHEYIxTO1aWixjr_UXPgUIULy1RCmMzkUkfFvOhY4gwSBBVM-jxg8moA0Fa4JO-LxpTH9Pvq5S7pRmNksMqlTUsu9K3F7ATaMF5XVuEAThTZE9BEJGeCQWSTKJm9QtZTYh1qz-ENHW32TXI8E2nyyrICi8LRo41FTkPe1HqSC9hXXa4jBmyuz8wqkzjmycls-hvISSvBKDj9KjWTtVRxlcrWLyPqKbNsaRxvZ-pzTAn5NznH7fWUj4J7ObAEYGLV_sB
