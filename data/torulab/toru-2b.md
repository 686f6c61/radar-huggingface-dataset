# torulab/Toru-2B

## Resumen

Toru-2B es un modelo de 2,5B parámetros especializado en razonamiento estructurado y adjudicación en mundo cerrado, desarrollado por Toru Lab (torulab) como ajuste fino de openbmb/MiniCPM5-2B. Resuelve un problema muy concreto: dado un conjunto de hechos ocultos (F1..F20) y la pregunta de un jugador, el modelo emite un único token restringido que codifica un veredicto entre 11 clases semánticas (agregadas a 9) y, opcionalmente, un segundo token que señala la ranura de hecho que lo respalda.

Es relevante porque demuestra que un modelo de 2,5B puede sustituir a un juez basado en LLM grande en juegos de razonamiento lateral (tipo "turtle soup"), adivinación de palabras y arbitraje adversarial, con latencia de un solo paso y despliegue íntegro en CPU: el GGUF Q8_0 ocupa 2,50 GiB y corre con 2,70 GiB de RSS pico en un servidor Xeon de 4 vCPU sin GPU. La arquitectura es LlamaForCausalLM (decodificador transformer) con licencia Apache-2.0, soporte para chino e inglés y pesos disponibles en safetensors BF16, GGUF y LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM) con decodificación restringida en salida |
| Parametros totales | 2,5B (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16; GGUF Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA |

Especificaciones de despliegue de los artefactos publicados:

| Artefacto | Formato | Tamano | Uso recomendado |
|---|---|---|---|
| Raíz del repo | BF16 safetensors | 4,69 GiB | Carga con transformers, vLLM o SGLang (sin trust_remote_code) |
| gguf/toru_2b_route_b_q8_0.gguf | Q8_0 GGUF | 2,50 GiB | Producción en CPU con llama.cpp; 99,78 % de paridad con BF16 |
| gguf/toru_2b_route_b_q6_k.gguf | Q6_K GGUF | 1,93 GiB | Opción compacta recomendada; -22,8 % de disco frente a Q8_0 |
| gguf/toru_2b_route_b_q4_k_m.gguf | Q4_K_M GGUF | 1,45 GiB | Ultracompacta experimental; -42,0 % de disco |

## Arquitectura y entrenamiento

Toru-2B es un ajuste fino de openbmb/MiniCPM5-2B, un LlamaForCausalLM, mediante destilación de probabilidades multi-profesor (Muse-Glimmer-1.5-30B y Qwen3.8-27B), combinada con adaptadores LoRA y "turtle soup" como técnica de fusión de pesos según las etiquetas del repositorio. El entrenamiento no busca generación libre de texto, sino clasificación determinista en un espacio de 32 tokens ("Route B"), de los que uno codifica el veredicto de 11 clases semánticas agregables a 9 y otro, opcional, apunta a la ranura de hecho F1..F20.

Innovaciones destacables: consenso dual de orden de hechos con umbral de margen (solo se lanza una segunda pasada con los hechos invertidos Fk..F1 cuando top1 - top2 < 0,45, algo que ocurre en el 1,25 % de los turnos ciegos), decodificación restringida sobre un vocabulario de 32 tokens y reutilización estática del prefijo KV de la historia para minimizar el coste por turno. No se dispone del número total de tokens de entrenamiento ni de la composición del dataset.

## Capacidades

- Adjudicación en un solo token restringido entre 11 clases semánticas (agregación exacta 11 → 9).
- Clasificación determinista de preguntas polares, dobles negaciones y ambigüedades en 4 ejes (personaje, objeto, tiempo, desdoblamiento de frase).
- Guardas anti-spoiler para no revelar la solución oculta.
- Verificación de solución ("破案命中") y adivinación de palabras en mundo cerrado.
- Segundo token opcional de anclaje factual: señala el hecho F1..F20 que respalda el veredicto.
- Consenso dual con inversión del orden de hechos bajo puerta de margen para reducir inconsistencias.
- Procesamiento de historial de conversación mediante reutilización estática del prefijo KV.
- Soporte multilingüe limitado a chino e inglés.
- No se documentan tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Arbitraje de juegos de razonamiento lateral (turtle soup): el modelo recibe los hechos ocultos F1..F20 y la pregunta del jugador, y devuelve en un token el veredicto (sí, no, ambiguo, spoiler, etc.) y en otro el hecho que lo justifica; su 91,76 % en el benchmark público adversarial y el 1,18 % de tasa de inversión lo hacen apto para arbitrar partidas en directo sin generar texto libre.
- Adivinación de palabras en mundo cerrado: el benchmark r4_blind_320 reporta un 100 % de acierto en esta tarea, lo que permite usarlo como árbitro determinista en juegos de deducción de vocabulario.
- Despliegue en servidores edge sin GPU: con Q8_0 (2,50 GiB de archivo) corre en 2,70 GiB de RSS pico en un Xeon de 4 vCPU; un servicio de moderación o arbitraje de juegos para decenas de salas concurrentes cabe en hardware commodity.
- Reducción de coste frente a un juez LLM grande: la decodificación de 1-2 tokens restringidos evita las latencias de generación abierta y permite sustituir llamadas a modelos de 27B-30B (los profesores usados en la destilación) en la ruta de decisión.
- Clasificación de peticiones con taxonomía fija y verificable: el patrón "veredicto + anclaje a evidencia" es reutilizable en clasificación de reclamaciones o detección de contradicciones donde se exige citar el hecho que soporta la etiqueta.
- Servicios de moderación neutral: la tasa de inversión de 1,18 %-2,50 % bajo doble pasada y la paridad del 99,78 % entre Q8_0 y BF16 permiten servir Q8_0 en producción con calidad casi idéntica a BF16.
- Evaluación de técnicas de destilación multi-profesor: la publicación de datos y artefactos (Q8_0 frente a BF16) lo convierte en un caso reproducible de destilación a 2,5B para tareas de clasificación restringida.

## Benchmarks y rendimiento

Resultados declarados por el autor (campo `unverified` en el model-index, no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Structured Lateral-Thinking Adjudication | D_dev_450 (in-domain) | 9-Class Verdict Accuracy | 98,44 % |
| Structured Lateral-Thinking Adjudication | D_dev_450 (in-domain) | Joint Verdict + Fact-Anchor Accuracy | 98,44 % |
| Out-of-Domain Blind Adjudication | r4_blind_320 | Overall 9-Class Accuracy | 96,25 % |
| Out-of-Domain Blind Adjudication | r4_blind_320 | Closed-World Word-Guess Accuracy | 100 % |
| Out-of-Domain Blind Adjudication | r4_blind_320 | 2-Pass Fact-Order Flip Rate (menor es mejor) | 2,50 % |
| Reproducible Open Adversarial Adjudication | toru_open_eval_85 (Q8_0) | 9-Class Verdict Accuracy | 91,76 % |
| Reproducible Open Adversarial Adjudication | toru_open_eval_85 (Q8_0) | 2-Pass Fact-Order Flip Rate (menor es mejor) | 1,18 % |
| Quantization Fidelity | Q8_0 GGUF vs BF16 (D_dev_450) | Exact Agreement | 99,78 % |

Además, la model card indica que Q6_K iguala el 91,76 % (78/85) de acierto y 3 inversiones de polaridad. No hay datos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: 4,69 GiB en BF16; 2,50 GiB en Q8_0; 1,93 GiB en Q6_K; 1,45 GiB en Q4_K_M (tamaños de archivo publicados).
- GPU recomendadas: no especificadas; el uso principal documentado es CPU (Xeon de 4 vCPU, 2,70 GiB de RSS pico en Q8_0 con pools KV cuantizados; Q6_K con 1.968 MiB de working set pico).
- Cabe con holgura en cualquier GPU consumer con 8 GB o más, e incluso en iGPU/CPU gracias a los GGUF.
- Opciones de despliegue: llama.cpp (ruta principal, GGUF), transformers, vLLM y SGLang para la versión BF16 (LlamaForCausalLM, sin trust_remote_code); también hay un demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles; la decodificación de 1-2 tokens restringidos con reutilización de prefijo KV está diseñada para ser de un solo paso por turno.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Toru-2B | 2,5B | No disponible | 98,44 % (D_dev_450), 96,25 % (r4_blind_320), 91,76 % (toru_open_eval_85) | Apache-2.0 | HF (safetensors, GGUF, LoRA) |
| MiniCPM5-2B (base) | 2B | No disponible | No disponible para adjudicación restringida | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (profesor) | 30B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-27B (profesor) | 27B | No disponible | No disponible | No disponible | No disponible |

No se han publicado comparativas directas con otros modelos de arbitraje de razonamiento lateral. La ventaja estructural frente a los profesores de 27B-30B es el coste: un solo token restringido en 2,5B frente a generación abierta en modelos dos órdenes de magnitud mayores.

## Limitaciones y advertencias

- Modelo especializado: está diseñado para el protocolo Route B de 32 tokens; fuera de ese contrato de prompts, la generación libre de texto no ha sido evaluada.
- Datos no verificados: todos los resultados del model-index figuran como no verificados y proceden de datasets del propio autor; el único benchmark público (toru_open_eval_85) es también del autor.
- Idiomas limitados a chino e inglés; no se documenta rendimiento en castellano.
- Longitud de contexto no publicada: el uso con historiales largos depende de la reutilización del prefijo KV, no de una ventana extensa demostrada.
- Riesgo de alucinación reducido por la salida restringida a 11 clases, pero la selección de la ranura de hecho (F1..F20) puede fallar; la tasa de inversión de orden de hechos (1,18 %-2,50 %) cuantifica esa inestabilidad.
- El Q4_K_M está marcado como experimental y sin métricas completas de calidad frente a BF16; solo Q8_0 tiene paridad publicada (99,78 %).
- Licencia Apache-2.0: uso comercial permitido, conservando avisos de derechos de autor; el modelo base MiniCPM5-2B es también Apache-2.0.
- La model card original está mayoritariamente en chino e inglés; la documentación en castellano no existe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/torulab/Toru-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Demo interactivo (playground): https://huggingface.co/spaces/torulab/Toru-2B-Demo
- Hub de Toru Lab: https://huggingface.co/torulab
- Dataset in-domain: https://huggingface.co/datasets/torulab/d_dev_450
- Dataset blind out-of-domain: https://huggingface.co/datasets/torulab/r4_blind_320
- Benchmark público adversarial: https://huggingface.co/datasets/torulab/toru_open_eval_85
- Dataset de paridad de cuantización: https://huggingface.co/datasets/torulab/q8_bf16_parity
