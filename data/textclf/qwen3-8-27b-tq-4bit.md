# textclf/Qwen3.8-27B-TQ-4bit

## Resumen

Qwen3.8-27B-TQ-4bit es una versión cuantizada a 4 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario textclf (vinculado a ThousandML) mediante la técnica CQ (CQ quantization) de ThousandML. El objetivo es reducir el peso del checkpoint de aproximadamente 56 GB en BF16 a 18 GB, manteniendo el comportamiento del modelo original con una degradación mínima en tareas de razonamiento, código y comprensión. La model card reporta paridad estadística con BF16 en nueve benchmarks evaluados con lm-evaluation-harness.

El modelo base pertenece a la familia Qwen3.8, con 27.000 millones de parámetros y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto). La cuantización CQ no requiere datos de calibración, a diferencia de NF4, y se sirve mediante un plugin de vLLM. El repo de Hugging Face muestra 2.589.119.216 parámetros porque cuenta los tensores empaquetados en 4 bits, no el número real de parámetros del modelo.

La relevancia práctica de esta ficha está en que permite ejecutar un modelo de 27B en hardware más modesto (single GPU de 24 GB para fine-tuning con adaptadores GCMP, 22 GiB de pico) y desplegarlo con vLLM mediante una API compatible con OpenAI, con soporte de adaptadores múltiples servidos en paralelo sobre la misma instancia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, pipeline image-text-to-text) |
| Parámetros totales | 27B (el Hub muestra 2.589.119.216 por el empaquetado 4-bit) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit CQ (CQ quantization de ThousandML); comparable con NF4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, plugin vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.8 con 27B parámetros y pipeline image-text-to-text, lo que sugiere una arquitectura multimodal con encoder visual y decoder de lenguaje. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esa información corresponde al modelo base Qwen/Qwen3.8-27B y no se reproduce aquí.

La innovación técnica de esta ficha es la cuantización CQ: un esquema de 4 bits sin calibración que, según el autor, mantiene la calidad del BF16 en las nueve evaluaciones realizadas. El checkpoint resultante ocupa 18 GB frente a los 22,4 GB de NF4 y los ~56 GB de BF16. La divergencia KL media respecto a BF16 es de 0,0282 (percentil 99: 0,976) y la coincidencia top-1 es del 92,42 %, frente a 0,0330 / 1,181 / 91,95 % de NF4. El autor también introduce GCMP como alternativa a LoRA para fine-tuning sobre la base cuantizada, con adaptadores de 2,9M parámetros (~5,8 MB) frente a los ~159M (~319 MB) de LoRA r=32.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre la base Qwen3.8-27B.
- Procesamiento de entradas image-text-to-text (pipeline declarado en el Hub).
- Razonamiento matemático (evaluado en GSM8K) y comprensión lectora (SQuAD).
- Instrucciones y formato (IFEval), con modo thinking desactivado en las evaluaciones reportadas.
- Conocimiento general y sentido común (MMLU, HellaSwag, WinoGrande, ARC-Challenge, BoolQ).
- Fine-tuning eficiente con adaptadores GCMP sobre la base 4-bit.
- Servicio multi-adaptador: una instancia vLLM puede servir cientos de adaptadores fine-tuned a la misma velocidad que uno.
- API compatible con OpenAI vía vLLM (`/v1/chat/completions`).
- Soporte de pipeline parallelism en vLLM para modelos CQ (no tensor parallelism).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-step: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un LLM de 27B en una sola GPU de 24 GB: la cuantización CQ reduce el checkpoint a 18 GB, lo que permite servir el modelo con vLLM en tarjetas consumer de gama alta (RTX 4090, RTX 3090) y en GPUs de datacenter de una sola unidad.
- Fine-tuning por dominio con GCMP: entrenar adaptadores de ~5,8 MB sobre la base 4-bit en una sola GPU de 24 GB (22 GiB de pico) para tareas como atención al cliente, clasificación o extracción de información, sin necesidad de reentrenar el modelo completo.
- Servicio multi-tenant con adaptadores: usar `CQ_GCMP_ADAPTERS` en vLLM para servir varios adaptadores (por ejemplo, `support` y `sql`) sobre la misma instancia, compartiendo batch entre peticiones de distintos adaptadores, lo que reduce coste de infraestructura.
- Sustitución de un endpoint OpenAI en producción: al exponer una API compatible con OpenAI, el modelo puede integrarse en aplicaciones existentes sin cambios de cliente, útil para prototipado y despliegues internos.
- Evaluación de calidad de cuantizaciones: el checkpoint sirve como referencia para comparar CQ frente a NF4 y BF16 con lm-evaluation-harness, útil para equipos que deciden qué esquema de cuantización adoptar.
- Razonamiento matemático y comprensión lectora en producción: con GSM8K 65,0 y SQuAD 74,6 en la versión CQ, es adecuado para asistentes de resolución de problemas y QA sobre documentos, siempre que se validen las respuestas.
- Investigación en eficiencia de adaptadores: GCMP con 2,9M parámetros entrenables permite experimentar con fine-tuning de bajo rango sobre bases cuantizadas sin grandes recursos de GPU.

## Benchmarks y rendimiento

Resultados reportados en la model card (lm-evaluation-harness, greedy decoding, thinking off; GSM8K 300 preguntas, IFEval 200, SQuAD/ARC-C/WinoGrande/BoolQ 500, HellaSwag 1.000, MMLU 1.140, TruthfulQA MC2 817):

| Benchmark | BF16 | CQ 4-bit (este modelo) | NF4 4-bit |
|---|---:|---:|---:|
| GSM8K | 68,3 | 65,0 | 56,3 |
| IFEval | 80,5 | 82,0 | 82,5 |
| SQuAD | 74,6 | 74,6 | 71,6 |
| ARC-Challenge | 58,8 | 59,8 | 58,2 |
| BoolQ | 87,4 | 88,0 | 85,2 |
| MMLU | 83,9 | 84,0 | 83,9 |
| HellaSwag | 73,7 | 73,5 | 73,6 |
| WinoGrande | 75,8 | 78,0 | 77,0 |
| TruthfulQA MC2 | 54,2 | 53,7 | 55,0 |

Pruebas de McNemar pareadas: CQ vs BF16 sin diferencias significativas en ningún benchmark; NF4 vs BF16 con 12,0 puntos menos en GSM8K (p = 3e-6) y 3,0 puntos menos en SQuAD (p = 0,049); CQ vs NF4 con 8,7 puntos más en GSM8K (p = 0,0005) y 2,8 puntos más en BoolQ (p = 0,02). El autor advierte que con estos tamaños muestrales se detectan diferencias de ~5 puntos, pero no de 1 punto.

Fidelidad respecto a BF16 en WikiText-2:

| Métrica | CQ 4-bit | NF4 |
|---|---:|---:|
| Tamaño del checkpoint | 18 GB | 22,4 GB |
| Divergencia KL media ↓ | 0,0282 | 0,0330 |
| Divergencia KL percentil 99 ↓ | 0,976 | 1,181 |
| Coincidencia top-1 ↑ | 92,42 % | 91,95 % |

Resultados de fine-tuning con GCMP (Alpaca, 500 pasos, batch 2 × grad accum 4, longitud 512, LR 2e-5, seed 42):

| Benchmark | CQ base | CQ + GCMP | NF4 + GCMP | BF16 + GCMP |
|---|---:|---:|---:|---:|
| GSM8K | 65,0 | 82,7 | 83,3 | 89,0 |
| IFEval | 82,0 | 79,0 | 84,0 | 81,5 |
| SQuAD | 74,6 | 75,6 | 75,6 | 76,0 |
| ARC-Challenge | 59,8 | 62,0 | 61,8 | 61,8 |
| HellaSwag | 73,5 | 73,1 | 73,3 | 73,8 |
| WinoGrande | 78,0 | 77,2 | 76,8 | 76,0 |
| BoolQ | 88,0 | 90,4 | 87,8 | 89,2 |
| MMLU | 84,0 | 84,0 | 83,7 | 84,6 |
| TruthfulQA MC2 | 53,7 | 52,7 | 52,2 | 51,4 |
| Held-out answer loss ↓ | 1,669 | 1,503 | 1,458 | 1,471 |

CQ + GCMP vs CQ base: GSM8K +17,7 puntos (p = 6e-10). CQ + GCMP vs NF4 + GCMP: empate en GSM8K (82,7 vs 83,3, p = 0,89), CQ 2,6 puntos más en BoolQ (p = 0,015) y 5,0 puntos menos en IFEval (p = 0,053, borderline). Ambas bases 4-bit quedan ~6 puntos por debajo de BF16 + GCMP en GSM8K (p ≈ 0,01).

## Requisitos de hardware

- VRAM para inferencia: el checkpoint CQ 4-bit ocupa 18 GB, por lo que se necesita al menos una GPU con ~20-24 GB de VRAM libre para servir el modelo con vLLM y margen para KV cache.
- Fine-tuning con GCMP: 22 GiB de pico, cabe en una única GPU de 24 GB.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100 80 GB. En consumer, una RTX 4090 o 3090 es suficiente para inferencia y para fine-tuning GCMP.
- Despliegue: vLLM con el plugin CQ (`--quantization cq`), imagen Docker `docker.io/thousandml/cq:4bit-main`, o Training Factory instalado. En Windows con WSL2, añadir `-e VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Paralelismo: vLLM soporta pipeline parallelism para modelos CQ, pero no tensor parallelism.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TQ-4bit (este) | 27B | no disponible | CQ 4-bit, 18 GB | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | BF16, ~56 GB | no disponible | Hugging Face |
| Qwen3.8-27B NF4 (prequantized, Unsloth) | 27B | no disponible | NF4 4-bit, 22,4 GB | no disponible | Hugging Face |

Comparativa de rendimiento (benchmarks reportados): CQ supera a NF4 en GSM8K (+8,7 puntos) y BoolQ (+2,8), y empata con BF16 en los nueve benchmarks. En tamaño, CQ (18 GB) es un 20 % más pequeño que NF4 (22,4 GB). No se dispone de datos de contexto ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo base; deben evaluarse con datos propios antes de uso en producción.
- Riesgo de alucinación inherente a modelos de lenguaje de 27B; TruthfulQA MC2 en 53,7 indica margen de mejora en veracidad.
- El recuento de parámetros del Hub (2.589.119.216) es engañoso: cuenta tensores empaquetados en 4-bit, no los 27B reales. No usar ese dato para estimar VRAM.
- vLLM con CQ no soporta tensor parallelism, solo pipeline parallelism; esto limita el escalado horizontal en algunos despliegues.
- Tras fine-tuning, la ventaja de CQ sobre NF4 no se mantiene en GSM8K (empate estadístico) y ambas bases 4-bit quedan ~6 puntos por debajo de BF16 + GCMP.
- IFEval baja de 82,0 a 79,0 tras GCMP en la base CQ, con diferencia borderline frente a NF4 + GCMP (p = 0,053).
- El autor advierte que con los tamaños muestrales usados solo se detectan diferencias de ~5 puntos; diferencias de 1 punto no son concluyentes.
- La licencia apache-2.0 se declara en el repo, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B para uso comercial.
- Idiomas soportados no disponibles; no asumir cobertura multilingüe sin validación.
- Longitud de contexto no disponible; no planificar casos de uso con contexto largo sin verificarla.
- El modelo se distribuye con dependencia de un plugin propietario de ThousandML (CQ) y de Training Factory para fine-tuning; esto añade dependencia de un proveedor concreto.

## Enlaces

- Hugging Face: https://huggingface.co/textclf/Qwen3.8-27B-TQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Training Factory (repositorio): https://github.com/thousandml/training-factory
- Resultados de Training Factory: https://github.com/thousandml/training-factory#results
- Imagen Docker CQ: docker.io/thousandml/cq:4bit-main
