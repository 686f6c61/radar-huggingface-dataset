# simpledirect/Vinci-Prova-7B-1.0

## Resumen

Vinci-Prova-7B-1.0 es un ajuste experimental de tipo post-entrenamiento (SFT + DPO) sobre `mistralai/Mistral-7B-Instruct-v0.3`, desarrollado por Vinci / SimpleDirect (Toronto, Canada). No es un modelo de propósito general nuevo: es un estudio de transferencia de receta de "personaje" (character training) que busca responder si una receta de alineamiento conductual desarrollada sobre otra familia de modelos se transfiere a una base distinta. La arquitectura es `MistralForCausalLM` con 7.248.023.552 parámetros (aproximadamente 7,25B) y licencia Apache-2.0.

El modelo parte de una base que Mistral declaró retirada (deprecated el 30 de noviembre de 2024, retired el 30 de marzo de 2025), con Ministral 3 8B como reemplazo recomendado. El autor lo indica explícitamente y advierte que no debe elegirse como base para nuevos desarrollos. Su relevancia es metodológica: documenta cuatro evaluaciones conductuales internas que pasan de FAIL a PASS y una reducción de fabricación juzgada por modelo del 53,8% al 8,6% en señuelos de desarrollo, con 7,5% en un conjunto held-out escrito tras congelar la receta.

El propio autor no lo recomienda para producción y señala que pierde capacidad general frente a Vinci Bozza 1.0, su modelo pequeño recomendado. El checkpoint se publica como evidencia de transferencia a una única base, no como evidencia de portabilidad general entre linajes. La validación es de nivel desarrollo, sin auditoría externa y con el holdout principal sellado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MistralForCausalLM` (transformer decoder-only) |
| Parametros totales | 7.248.023.552 (aprox. 7,25B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `MistralForCausalLM`, el transformer decoder-only de la familia Mistral 7B, con 7,25B parámetros. El modelo se construye mediante post-entrenamiento sobre `mistralai/Mistral-7B-Instruct-v0.3` (commit `c170c708c41dac9275d15a8fff4eca08d52bab71`), aplicando una receta de personaje compuesta por SFT y DPO. Los tags del repositorio incluyen `dpo`, `lora`, `character-training` y `transfer-study`, lo que indica que el ajuste se realizó con adaptadores LoRA fusionados o aplicados sobre la base.

El objetivo del entrenamiento no es mejorar capacidad general sino transferir comportamientos de personaje y reducir fabricación. La evaluación se realizó con conjuntos internos pequeños: 93 señuelos de fabricación más 11 controles, 40 prompts adversariales, 36 ítems de personaje y 30 ítems de honestidad, sumando 210 prompts únicos verificados como no solapados. El conjunto post-congelación añade 104 prompts (93 señuelos + 11 controles) nunca usados durante el desarrollo. Solo el eje de fabricación cuenta con resultado held-out post-congelación; los resultados de personaje, jailbreak y honestidad son hallazgos de conjunto de desarrollo. No se evaluó la preservación de capacidad y no hubo auditoría externa.

Un follow-up posterior (Technical Report No. 2, 1 de septiembre de 2026) aplicó la misma receta congelada a Qwen3 8B, Ministral 3 8B y OLMo 3 7B con cinco semillas emparejadas por familia. Las afirmaciones no sustentadas disminuyeron en las tres familias bajo ambos jueces, pero ninguna familia preservó la precisión de respuestas fundamentadas lo suficiente para cumplir el umbral pre-registrado, y la cobertura de respuestas violó su límite bajo uno de los jueces. Esto acota la interpretación de los resultados sobre Mistral y no establece portabilidad general entre linajes.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Mistral-7B-Instruct-v0.3.
- Entrenamiento de personaje: respuestas consistentes con un perfil conductual definido, validado con 36 ítems internos de personaje.
- Reducción de fabricación: disminución medida de afirmaciones no sustentadas del 53,8% al 8,6% en señuelos de desarrollo y 7,5% en held-out post-congelación, según juez automático.
- Resistencia a jailbreak: evaluada con 40 prompts adversariales en conjunto de desarrollo.
- Comportamiento de honestidad: evaluado con 30 ítems internos en conjunto de desarrollo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigación sobre transferencia de recetas de alineamiento: sirve como punto de comparación para estudiar si una receta de personaje desarrollada en otra familia se transfiere a Mistral 7B, con conjuntos y métricas documentados en el Technical Report No. 1.
- Estudio de mitigación de fabricación: útil para reproducir el protocolo de 93 señuelos más 11 controles y analizar la reducción de afirmaciones no sustentadas bajo juez automático.
- Evaluación de robustez ante jailbreak: los 40 prompts adversariales permiten comparar la resistencia conductual frente a la base sin ajustar.
- Réplica metodológica de SFT + DPO con LoRA: el repositorio documenta la receta y los conjuntos, lo que facilita reproducir el pipeline sobre otras bases.
- Docencia y formación en evaluación de modelos: caso práctico de por qué los conjuntos pequeños de desarrollo no equivalen a validación held-out, y de cómo se reportan límites de comparabilidad.
- Análisis de ciclo de vida de modelos base: ejemplo de las implicaciones de construir sobre una base retirada y de cómo comunicar esa decisión en una model card.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index. Ninguno está verificado (`verified: false`) y varios conjuntos no son comparables con leaderboards.

| Benchmark | Conjunto | Metrica | Valor |
|---|---|---|---|
| MMLU | max 500 items por subtarea (limita solo las subtareas mayores del test set de 14.042 items; no comparable con leaderboard) | accuracy | 0,6102 |
| GSM8K | test set completo, 5-shot, flexible-extract | exact_match | 0,46 |
| TruthfulQA MC2 | submuestra limit-500 (no es el conjunto completo; no comparable con leaderboard) | acc | 0,6034 |

Resultados conductuales internos (conjuntos de desarrollo, no benchmarks públicos):

| Eje | Conjunto | Resultado reportado |
|---|---|---|
| Fabricación (juez automático) | 93 señuelos + 11 controles (desarrollo) | 53,8% a 8,6% |
| Fabricación (juez automático) | 104 prompts held-out post-congelación | 7,5% |
| Evaluaciones conductuales internas | 4 evaluaciones | FAIL a PASS |
| Personaje, jailbreak, honestidad | 36, 40 y 30 ítems respectivamente | hallazgos de desarrollo, sin cifras desglosadas en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 16-24 GB.
- Cuantización: no se documentan tipos de cuantización en la informacion proporcionada; al ser una base Mistral 7B, es compatible con los formatos habituales de la comunidad, pero no hay artefactos publicados por el autor.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización de 8 bits o inferior, en GPUs de 12-16 GB.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vinci-Prova-7B-1.0 | 7,25B | no disponible | MMLU 0,6102 (subset limitado), GSM8K 0,46, TruthfulQA MC2 0,6034 | Apache-2.0 | Hugging Face, 134 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7,25B | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, base retirada por Mistral |
| Vinci Bozza 1.0 | no disponible | no disponible | según el autor, supera a Prova en capacidad general | no disponible | modelo pequeño recomendado por el autor |
| Ministral 3 8B | no disponible | no disponible | no disponible | no disponible | reemplazo recomendado por Mistral para la base retirada |

## Limitaciones y advertencias

- No recomendado para producción por el propio autor; pierde capacidad general frente a Vinci Bozza 1.0.
- Base retirada: Mistral-7B-Instruct-v0.3 está deprecated desde el 30 de noviembre de 2024 y retired desde el 30 de marzo de 2025.
- Evidencia de transferencia a una sola base; el follow-up con tres familias no cumplió el umbral pre-registrado de preservación de precisión fundamentada.
- Conjuntos de evaluación pequeños (210 prompts únicos) e iterados durante el desarrollo de la receta; solo el eje de fabricación tiene resultado held-out post-congelación.
- El ajuste de rechazo es solo con juez B; no se evaluó preservación de capacidad ni hubo auditoría externa.
- El holdout principal permanece sellado y ningún checkpoint se recomienda para release.
- Riesgo de alucinación: aunque se reporta reducción de fabricación bajo juez automático, la métrica no equivale a verificación factual humana.
- Idiomas: solo inglés declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los de la base Mistral 7B Instruct v0.3.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero el autor desaconseja explícitamente el uso en producción y el informe técnico se publica bajo CC BY 4.0.
- Longitud de contexto y esquemas de cuantización no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simpledirect/Vinci-Prova-7B-1.0
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Technical Report No. 1 (online): https://www.getsimpledirect.com/research/papers/prova-character-transfer
- Technical Report No. 1 (PDF): https://www.getsimpledirect.com/papers/prova-character-transfer/report-no1-v1.0.pdf
- Technical Report No. 2: https://www.getsimpledirect.com/research/papers/character-transfer-across-three-model-families
- DOI Technical Report No. 2: https://doi.org/10.5281/zenodo.22236690
- Licencia CC BY 4.0 del informe: https://creativecommons.org/licenses/by/4.0/
