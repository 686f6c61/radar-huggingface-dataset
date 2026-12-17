# Theunixroot/Qwen4-9B-A3B

## Resumen

Qwen4-9B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de Qwen/Qwen4-35B-A3B mediante poda estructural de expertos y un ajuste fino posterior de "sanación" (healing). Lo publica el usuario Theunixroot como experimento de investigación sobre compresión agresiva de MoE: reduce de 256 a 48 expertos por capa, manteniendo 9.000 millones de parámetros totales y unos 3.000 millones activos por token, con 40 capas y enrutamiento top-8.

El modelo es solo texto (se eliminaron la torre de visión y las cabezas MTP) y se distribuye en BF16 safetensors (5 shards, 16,8 GiB) y GGUF Q4_K_M (5,2 GiB). Su relevancia actual es doble: por un lado, documenta de forma transparente los límites de la poda agresiva de expertos en MoE; por otro, ofrece un checkpoint pequeño y desplegable con vLLM y llama.cpp para estudiar el equilibrio entre tamaño, fluidez y razonamiento.

El propio autor lo marca como experimento cerrado y archivado, no recomendado para producción, QA factual ni razonamiento científico: en GPQA Diamond se queda cerca del azar de cuatro opciones (~27-29 % frente al 86,9 % del profesor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (clase oficial Qwen4MoeForConditionalGeneration, `language_model_only: true`), 40 capas, 48 expertos enrutados por capa, top-8 routing, componentes DeltaNet y hyper-connections |
| Parametros totales | 9.000 millones (9,0B) |
| Parametros activos | ~3.000 millones (~3B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | No disponible (datos de entrenamiento de sanación: inglés 35 %, español 20 %, código 20 %, etiquetas think 20 %, chat 5 %) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 5 shards, 16,8 GiB) y GGUF (Q4_K_M, 5,2 GiB, arquitectura `qwen4exp` en llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (profesor con 256 expertos por capa) y aplica una poda estructural 256 → 48 expertos por capa mediante el criterio REAP-total, junto con una tabla PLE n-gram compacta. La versión intermedia sin entrenamiento (v2) no es coherente por sí sola; la versión v3 aquí descrita añade una "sanación" de nivel 1: 200 pasos × 65.536 tokens = 13,1 millones de tokens, unos 84 minutos en una H100 (coste aproximado de 4,6 EUR). Se entrenaron 712 millones de parámetros (7,9 % del total): tabla PLE compacta, proyecciones PLE, routers, hyper-connections y normas, más LoRA r = 16 (α = 32) sobre atención, DeltaNet, expertos compartidos y los 48 expertos fusionados, todo fusionado en los pesos BF16. La pérdida fue entropía cruzada simple, sin destilación del profesor.

Los datos de entrenamiento fueron 23,9 millones de tokens de datos abiertos (fineweb-edu, fineweb-2, finemath, tulu-3-sft-mixture, codeparrot-clean, CodeFeedback-Filtered-Instruction, OpenR1-Math-220k, ultrachat_200k y Wikipedia), deduplicados frente a los fragmentos de evaluación. La revisión del 16 de diciembre de 2026 solo cambió el formato de pesos al layout oficial de Qwen4 (tensores bajo `model.language_model.*`), con tensores bit a bit idénticos a la revisión anterior.

## Capacidades

- Generación de texto conversacional en inglés y español, con fluidez recuperada tras la sanación.
- Razonamiento de nivel básico; el modo de pensamiento (etiquetas think) está presente en los datos de entrenamiento, pero el rendimiento en razonamiento científico avanzado es muy limitado.
- Generación de código (20 % del dataset de sanación), con resultados aceptables en pruebas de batería greedy.
- Soporte de tool calling / function calling: no documentado explícitamente en la model card; el ejemplo incluido pide salida JSON, lo que sugiere cierta capacidad de formato estructurado.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el autor desaconseja usos de razonamiento complejo.
- Multilingüe: inglés y español confirmados por la composición del dataset; otros idiomas no disponibles.
- Sin visión ni audio: la torre de visión y las cabezas MTP fueron eliminadas.
- Despliegue compatible con vLLM (layout oficial Qwen4) y llama.cpp (build con arquitectura `qwen4exp`, probado con ggml-org/llama.cpp `fda623a`).

## Casos de uso

- Investigación sobre compresión de MoE: el checkpoint sirve como referencia reproducible para estudiar el efecto de la poda 256 → 48 expertos y la recuperación mediante sanación ligera, con scripts y mediciones publicados en el repositorio AI-infra-study.
- Generación de texto en entornos con recursos muy limitados: con 5,2 GiB en Q4_K_M cabe en GPUs de consumo y permite experimentar con inferencia local de un MoE de 9B.
- Pruebas de despliegue con vLLM y llama.cpp: útil para validar pipelines de servicio con el layout oficial Qwen4 en hardware modesto.
- Evaluación de formatos estructurados: el ejemplo de la model card (devolver un JSON con ciudad y país) muestra un uso viable para extracción simple de campos.
- Docencia y demostraciones sobre arquitecturas MoE: el modelo ilustra enrutamiento top-8, expertos compartidos y componentes DeltaNet en un tamaño manejable.
- Línea base negativa en benchmarks: sirve para comparar curvas de perplejidad y tasas de repetición frente al profesor en estudios de poda.
- No se recomienda para atención al cliente en producción, QA factual ni razonamiento científico, según el propio autor.

## Benchmarks y rendimiento

| Metrica | Profesor Qwen4-35B-A3B | v2 (poda sin entrenamiento) | v3 (este modelo) |
|---|---:|---:|---:|
| Expertos por capa | 256 | 48 | 48 |
| PPL, 8 chunks base | 6,92 | 20,77 (3,0x) | 10,30 (1,49x) |
| PPL, 16 chunks totales | 7,45 | 34,15 | 16,13 (2,17x) |
| PPL EN / ES / codigo / think (2 chunks cada uno) | 12,7 / 11,6 / 3,36 / 4,64 | 74,8 / 32,7 / 14,1 / 5,38 | 37,3 / 18,4 / 7,52 / 2,18 |
| PPL EN extra (8 chunks) | 8,01 | 56,2 | 25,3 (3,15x) |
| Bateria Q4_K_M 12 prompts greedy: aciertos / bucles | n/a | 6/12 / 4 | 10/12 / 0 |
| GPQA Diamond (BF16, MC 0-shot) | 86,9 % | n/a | 29,29 % ± 3,24 % |
| GPQA Diamond CoT (`enable_thinking=True`, `reasoning_effort="high"`, 32K) | 86,9 % (oficial) | n/a | 21,21 % ± 2,91 % raw lm-eval / 26,77 % con rescate de formato |
| WikiText-2 PPL | n/a | n/a | 24,38 |
| ARC-Challenge 25-shot | n/a | n/a | 45,05 % ± 1,45 % |
| Tamano | n/a | n/a | BF16 16,8 GiB · Q4_K_M 5,2 GiB |
| Coste de entrenamiento | n/a | 0 | ~4,6 EUR (1x H100, 84 min, 13,1M tokens) |

Además, el autor reporta que el modelo entra en bucles de repetición en el 17,17 % de trazas CoT largas fuera de distribución.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,2 GiB en Q4_K_M (GGUF) y ~16,8 GiB en BF16 (safetensors), más overhead de contexto y KV cache.
- GPU recomendadas: H100 (usada para el entrenamiento), L40S (usada para la evaluación con vLLM), A100; en Q4_K_M cabe en GPUs de consumo como la GTX 1050 (colección del autor orientada a presupuesto bajo) y en RTX 4090 con margen amplio.
- Cabe en consumer GPU: sí, en Q4_K_M con 6-8 GiB de VRAM; en BF16 requiere ~17 GiB, viable en RTX 4090 (24 GiB) o superior.
- Opciones de despliegue: vLLM (layout oficial Qwen4), llama.cpp con build que soporte la arquitectura `qwen4exp` (probado con `fda623a`); Ollama y TGI no están documentados.
- Latencia y throughput: no disponibles; solo se indica que la evaluación CoT se hizo con vLLM en L40S con límite de 32K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-9B-A3B (este) | 9,0B totales / ~3B activos | No disponible | GPQA Diamond 29,29 %; PPL base 10,30 | Apache 2.0 | Hugging Face (BF16 + GGUF) |
| Qwen4-35B-A3B (profesor) | 35B totales / ~3B activos | No disponible | GPQA Diamond 86,9 %; PPL base 6,92 | Apache 2.0 | Hugging Face |
| Qwen4-9B-A3B v2 (poda cero entrenamiento) | 9,0B totales / ~3B activos | No disponible | PPL base 20,77; 6/12 aciertos y 4 bucles | Apache 2.0 | Tag `v2-zero-train` en el mismo repo |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado cerrado y archivado: el autor lo declara experimento de investigación, no recomendado para producción, QA factual ni razonamiento científico.
- Razonamiento científico muy degradado: GPQA Diamond ~27-29 % frente al 86,9 % del profesor, cerca del azar de cuatro opciones.
- Bucles de repetición en el 17,17 % de trazas CoT largas fuera de distribución.
- Perplejidad entre 1,49x y 3,15x la del profesor según el dominio, con peor rendimiento en inglés extra.
- Solo texto: sin visión, audio ni cabezas MTP.
- Idiomas no documentados oficialmente; el entrenamiento de sanación cubre inglés, español y código.
- Riesgo de alucinación elevado en tareas factuales por la pérdida de capacidad tras la poda.
- Requiere un build específico de llama.cpp (`qwen4exp`) para el GGUF; en vLLM funciona con el layout oficial Qwen4.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones comerciales adicionales conocidas, pero el uso comercial no está recomendado por el propio autor.
- Tamaño de repo de 59,6 GB, que incluye revisiones y formatos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen4-9B-A3B
- Modelo base (profesor): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tag v2 sin entrenamiento: https://huggingface.co/Theunixroot/Qwen4-9B-A3B/tree/v2-zero-train
- Tag v3 en formato CausalLM: https://huggingface.co/Theunixroot/Qwen4-9B-A3B/tree/v3-causallm-format
- Repositorio de código y mediciones: https://github.com/TheUnixRoot/AI-infra-study
- Colección Edge & MoE Compression Lab: https://huggingface.co/collections/Theunixroot/edge-and-moe-compression-lab-gtx-1050-and-low-budget-h100-6b17ede5715c776528152679
- Archivo de modificaciones: https://huggingface.co/Theunixroot/Qwen4-9B-A3B/blob/main/MODIFICATIONS.md
