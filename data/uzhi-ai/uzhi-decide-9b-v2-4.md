# Uzhi-AI/Uzhi-Decide-9B-v2.4

## Resumen

Uzhi-Decide-9B-v2.4 (优智决策 9B v2.4) es un modelo de decisión tipada y calibrada de 9.000 millones de parámetros desarrollado por Uzhi AI, construido como fine-tune de Qwen/Qwen3.5-9B mediante una media de pesos ("weight soup" lossless) de los checkpoints v2.2 y v2.3 en BF16. Su objetivo es actuar como "System-1": un clasificador y enrutador de una sola pasada que devuelve decisiones estructura­das con probabilidades calibradas, en lugar de generar texto libre.

El problema que resuelve es el de los componentes de decisión en pipelines de producción (enrutado, guardrails, jueces automáticos, reward models) que normalmente requieren GPT-4 класса o modelos mucho mayores con coste y latencia elevados. El modelo conserva las 333 tensores de visión nativos de Qwen3.5-9B sin modificar, por lo que mantiene capacidad multimodal imagen-texto además de la clasificación textual.

Es relevante ahora porque se publica bajo Apache-2.0 con pesos abiertos, incluye el motor de inferencia (`decision-index`) empaquetado en el propio repositorio y se sirve con vLLM estándar sin modificaciones, lo que facilita la reproducibilidad de sus evaluaciones públicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B), multimodal imagen-texto con tensores de visión preservados |
| Parámetros totales | ~9B (checkpoint BF16 de 19,3 GB en 4 shards) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | 32.768 tokens (`max_model_len = 32,768`) |
| Tipos de cuantización | BF16 nativo; KV-cache en FP8; no se declaran pesos GGUF/INT4/INT8 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 4 shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se obtiene como una "weight soup" BF16 sin pérdida: `0,75 * v2.2 + 0,25 * v2.3`, con el checkpoint resultante de 19,3 GB repartido en 4 shards y verificado como `all_finite = true`. Los 333 tensores de visión del modelo base se conservan bit a bit (verificación SHA-256, `visual_keys_modified = 0`), de modo que la rama multimodal permanece intacta.

El modelo se distribuye con etiquetas propias (`typed-decisions`, `system-1`, `calibrated-probabilities`, `latent-registers`) y con el motor `apolinario/decision-index` embebido en el repositorio (`engine/uzhi_v43_engine.py:UzhiV43Engine` y el motor de una sola pasada `engine/uzhi_engine.py:UzhiDecideEngine`). La inferencia de referencia se realiza en una sola pasada con `T = 1.0` y 0 tokens de decodificación para la variante mínima. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; el autor declara una limitación explícita de entre 2 y 256 opciones por pregunta y la emisión limpia de `Unsupported` cuando se superan los límites.

## Capacidades

- Clasificación y decisión tipada con probabilidades calibradas (hasta 256 opciones por pregunta).
- Enrutado de consultas y selección de herramientas o modelos dentro de un pipeline.
- Funciones de guardrail: detección de entradas fuera de política o fuera de dominio.
- Rol de juez automático (LLM-as-a-judge) y de modelo de recompensa.
- Capacidad multimodal imagen-texto heredada del modelo base (suite Dual-Box de 32K pasa 7/7).
- Razonamiento de una sola pasada ("System-1"), sin escalado adaptativo en el motor mínimo.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con `endpoints_compatible` y con el kit `decision-index`.

## Casos de uso

- Enrutado de peticiones en un gateway de modelos: el modelo devuelve en una sola pasada la clase destino entre las opciones declaradas (por ejemplo, "razonamiento complejo", "consulta factual", "generación de código"), con probabilidad calibrada que permite aplicar umbrales en el enrutador.
- Guardrails de entrada en producción: como clasificador de seguridad o de política, evita que peticiones prohibidas lleguen al modelo generador, con 0 tokens de decodificación y latencia p50 de ~145 ms en A800.
- Juez automático en evaluación: puntúa respuestas de otros modelos seleccionando entre opciones ordinales, aprovechando la calibración de probabilidades para agregar resultados con intervalos de confianza.
- Modelo de recompensa en RL de preferencias: se integra como señal escalar o como elección entre pares de respuestas, ya que la salida es una decisión tipada y reproducible.
- Moderación y triage de tickets con contexto largo: los 32.768 tokens de ventana permiten clasificar hilos completos de conversación junto con la consulta actual.
- Clasificación de documentos multimodales: con la rama de visión intacta, puede decidir sobre capturas de pantalla, formularios escaneados o imágenes acompañadas de texto en una única llamada.
- Reproducción de benchmarks de decisión: el paquete `engine/` incluido permite ejecutar el kit `apolinario/decision-index` contra vLLM stock sin reescribir prompts por benchmark.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor en suites públicas (no son rankings oficiales de la Decision Index 0.4, que se determinan sobre conjuntos privados).

| Benchmark | Métrica | Valor |
|---|---|---|
| Decision Index 0.3 pública (Balanced Skill) | Índice | 65,16 (v2.0: 63,08; v1.0: 57,28) |
| Decision Index 0.3 pública | Raw Index / Breadth Skill | 73,56 / 64,22 |
| Decision Index 0.3 pública | Tasa de finalización | 140.178 / 140.178 (100 %) |
| JevBench Public-231 | Exactitud | 81,39 % (188/231), Macro 82,82 % |
| Latencia `c=1` (n=200, 1× A800 BF16) | p50 / p80 / media | 145,13 ms / 534,59 ms / 679,25 ms |
| Desglose de áreas (Skill / Raw) | Knowledge | 49,06 / 59,49 |
| Desglose de áreas (Skill / Raw) | Language | 65,71 / 75,47 |
| Desglose de áreas (Skill / Raw) | Retrieval | 71,17 / 77,69 |
| Desglose de áreas (Skill / Raw) | Tools | 83,92 / 85,79 |
| Desglose de áreas (Skill / Raw) | Arts | 59,07 / 74,33 |
| Suite Dual-Box multimodal 32K | Veredicto | 7/7 PASS |

No constan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: ~19,3 GB de pesos, más ~2-3 GB de KV-cache en FP8 para ventanas largas (32K) y estado de activaciones, lo que sitúa el mínimo práctico en torno a 24 GB.
- GPU profesionales recomendadas: A100 40/80 GB, A800 (referencia de la medición de latencia), H100, L40S. Con estas configuraciones el modelo ocupa una tarjeta cómodamente.
- GPU de consumo: cabe en una RTX 4090 / RTX 3090 (24 GB) en BF16 con ventana reducida; para 32K completo conviene cuantizar el KV-cache a FP8 o usar cuantización de pesos en int4/int8, conversión no oficial.
- Despliegue: `vllm/vllm-openai:v0.17.1` con `--dtype bfloat16 --kv-cache-dtype fp8 --enable-prefix-caching --max-logprobs 256 --max-model-len 32768 --trust-remote-code`; existe compatibilidad declarada con endpoints estilo OpenAI. No hay GGUF declarado, por lo que llama.cpp u Ollama requerirían conversión propia; TGI no está documentado.
- Latencia y throughput: la medición oficial reporta p50 de 145,13 ms, p80 de 534,59 ms y media de 679,25 ms para peticiones `c=1` en una A800 con BF16 y KV-cache FP8. No se publica throughput agregado por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-Decide-9B-v2.4 | ~9B (BF16) | 32.768 | DI 0.3 pública 65,16; JevBench 81,39 % | Apache-2.0 | Hugging Face + vLLM stock |
| Uzhi-Decide-9B v2.0 | ~9B | No disponible | DI 0.3 pública 63,08 | Apache-2.0 | Hugging Face |
| Uzhi-Decide-4B (edge) | ~4B (BF16, 8,8 GB) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible en esta ficha | No aplica (generativo) | No disponible | Hugging Face |

Los demás modelos de decisión o jueces comparables en tamano equivalente no se detallan en la información disponible.

## Limitaciones y advertencias

- Las puntuaciones son autodeclaradas sobre divisiones públicas; el leaderboard oficial de Decision Index 0.4 se calcula de forma independiente sobre conjuntos privados (60 % mismo dominio, 40 % dominio nuevo), por lo que estos números no equivalen a un puesto real.
- Idiomas declarados solo inglés y chino; el rendimiento en castellano u otros idiomas no está evaluado.
- Límite duro de 32.768 tokens y de 2 a 256 opciones por pregunta; las entradas fuera de rango devuelven `Unsupported`, lo que exige gestión explícita de ese estado en producción.
- Punto débil documentado: el área de Knowledge obtiene 49,06 en Skill frente a 83,92 en Tools, por lo que no se recomienda usarlo como fuente de conocimiento factual.
- Requiere `--trust-remote-code` en vLLM y arrastra el motor `decision-index` embebido; conviene auditar el código antes de desplegarlo en un entorno cerrado.
- No se dispone de perfiles de sesgo ni de tasas de alucinación medidas de forma independiente para este checkpoint.
- El modelo está diseñado para decisiones de una sola pasada; usarlo como generador de texto libre no aprovecha su calibración y puede dar resultados peores que su base Qwen3.5-9B.
- El tamaño del repositorio reportado es de 0,0 GB y las descargas son 0, lo que sugiere un lanzamiento muy reciente y poca validación de terceros.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B-v2.4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión canónica anterior: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B
- Variante edge 4B: https://huggingface.co/Uzhi-AI/Uzhi-Decide-4B
- Registros de evaluación públicos: https://huggingface.co/datasets/Uzhi-AI/Uzhi-Decide-DI03-Runs
- Motor Decision Index: https://github.com/apolinario/decision-index
