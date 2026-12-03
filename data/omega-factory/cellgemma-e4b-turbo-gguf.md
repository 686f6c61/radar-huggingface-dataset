# Omega-Factory/CellGemma-E4B-Turbo-GGUF

## Resumen

CellGemma-E4B-Turbo-GGUF es una compresión del modelo google/cellgemma-e4b, un modelo denso de la familia Gemma 4 especializado en transcriptómica de célula única (single-cell). Lo publica la organización Omega-Factory como pesos GGUF cuantizados, no como un modelo nuevo. El objetivo es reducir el espacio en disco de 15,48 GB a 6,80 GB (un 56,1% menos) manteniendo un comportamiento aceptable en las tareas de dominio para las que fue entrenado el modelo base.

La derivación no es una cuantización pura: se podaron estructuralmente las capas feed-forward del modelo denso base y después se cuantizó el resultado. El autor lo declara explícitamente porque el campo `base_model_relation` del Hub no admite el valor "pruned" y se ha usado "quantized" como aproximación. El artefacto principal es `CellGemma-E4B-Turbo-Q4_K_M.gguf`, de 6.795.101.184 bytes exactos, con SHA-256 `6a23293fe8773ff2fdf1d4e1182c762b88e9c8957e186867f3e06e54e81b4905`.

El modelo base tiene 7.235.079.466 parámetros y una longitud de contexto de 131.072 tokens según la model card. La relevancia de esta ficha está en que documenta con transparencia el coste de calidad de la compresión: el autor publica una matriz de precisión con intervalos de confianza y un análisis de flips McNemar, algo poco habitual en publicaciones de GGUF cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E4B Dense (PLE), 42 capas con proporción 5:1 sliding-512 / global |
| Parametros totales | 7.235.079.466 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K; base en GGUF BF16 |
| Idiomas soportados | no disponible (el campo `language` está vacío en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo ocupa 20,6 GB en total |
| Ancho FFN | 10.240 → 8.704 tras poda (alineado a QK_K=256) |
| Vocabulario | 282.240 tokens (extendido con genes) |
| Muestreo recomendado | temperatura 0, seed 42 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4 con variante E4B y atención con PLE (per-layer embeddings). Consta de 42 capas con un patrón de atención mixto 5:1 entre ventanas deslizantes de 512 tokens y atención global, lo que reduce el coste de atención en secuencias largas manteniendo capacidad de contexto global. El vocabulario está extendido a 282.240 tokens para cubrir identificadores de genes, una decisión coherente con su dominio de aplicación en transcriptómica.

Esta build concreta no se ha reentrenado: se han podado las capas feed-forward del modelo denso (ancho FFN de 10.240 a 8.704, alineado a QK_K=256 para compatibilidad con la cuantización K-quant) y después se ha cuantizado a GGUF. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. El autor advierte que la compresión no añade capacidades y que no se reclama que la capacidad perdida pueda recuperarse.

## Capacidades

- Generación de texto y razonamiento de dominio general, heredados del modelo base Gemma 4.
- Procesamiento de datos de transcriptómica de célula única, con vocabulario extendido de genes (282.240 tokens).
- Tareas de dominio evaluadas por el autor: fidelidad del decodificador (`domain_cellgemma_decoder_fidelity`) y validez de expresión diferencial (`domain_cellgemma_deg_validity`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Modo thinking, visión o audio: no disponible en la información proporcionada.
- Inferencia local vía llama.cpp, llama-server y Ollama.

## Casos de uso

- Análisis exploratorio de expresión génica: el modelo puede generar interpretaciones de matrices de célula única gracias a su vocabulario de genes extendido y a su contexto de 131.072 tokens, que permite introducir lotes amplios de datos en una sola pasada.
- Validación de expresiones diferenciales en pipelines de bioinformática: el autor mide explícitamente la validez DEG (89,50% en Q4_K_M), por lo que puede usarse como filtro previo o generador de hipótesis antes de confirmar con herramientas estadísticas dedicadas.
- Asistente de investigación en laboratorio: con temperatura 0 y seed fija, el modelo ofrece respuestas reproducibles, adecuadas para documentar decisiones en cuadernos de laboratorio.
- Despliegue en entornos con VRAM limitada: al ocupar 6,80 GB en disco, cabe en GPUs de consumo medio (aunque el autor no ha cualificado el hardware), lo que permite prototipado local sin infraestructura dedicada.
- Generación de anotaciones y descripciones de clusters celulares: el modelo puede redactar descripciones de poblaciones celulares a partir de listas de genes marcadores introducidas en el prompt.
- Integración en servidores de inferencia ligeros: mediante `llama-server` u Ollama, puede exponerse como endpoint compatible con la API de OpenAI para prototipos de aplicaciones biomédicas.
- Educación y formación: útil para explicar conceptos de transcriptómica con un modelo afinado en el dominio, aunque con las reservas sobre alucinación que se indican más abajo.

## Benchmarks y rendimiento

El autor publica una matriz de precisión propia, no benchmarks estándar (ARC-MC, GSM8K y MATH-500 aparecen como columnas vacías). Los datos de dominio son los únicos medidos:

| Variante | Tamano disco | Compresion | decoder_fidelity | deg_validity | Estado |
|---|---:|---|---:|---:|---|
| Base-BF16 | 15,48 GB | 1,00x | 100,00% | 100,00% | Baseline |
| Q8_0 | 7,73 GB | 2,00x | 90,00% (-10,00 pp) | 90,00% (-10,00 pp) | Near-lossless |
| Q4_K_M | 6,80 GB | 2,28x | 89,50% (-10,50 pp) | 89,50% (-10,50 pp) | Recomendada |
| Q2_K | 6,12 GB | 2,53x | 90,00% (-10,00 pp) | 90,00% (-10,00 pp) | Edge |

Análisis McNemar de Q4_K_M: 179 aciertos de 200 frente a 200 del base, 21 casos rotos y 0 arreglados, con un delta neto de -10,50 pp e intervalo de confianza al 95% de [-14,76, -6,24]. Q8_0 y Q2_K muestran 20 rotos y 0 arreglados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida por el autor; el tamaño en disco de Q4_K_M es de 6,80 GB, pero la VRAM real depende del backend, del batch y de la longitud de contexto (el KV cache con 131.072 tokens es significativo).
- GPU recomendadas: el autor no cualifica ninguna GPU ("Not qualified"). La model card menciona que se evaluó en un host con NVIDIA H100 80GB HBM3, pero sin medición de memoria.
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño de pesos, Q4_K_M podría cargarse en GPUs con 8-12 GB de VRAM, pero el KV cache a contexto completo puede exceder esa cifra.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) y Ollama (`ollama run hf.co/Omega-Factory/CellGemma-E4B-Turbo-GGUF`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano disco | Licencia | Notas |
|---|---|---:|---|---|---|
| CellGemma-E4B-Turbo-GGUF (Q4_K_M) | 7,24 B (podado) | 131.072 | 6,80 GB | Apache 2.0 | Poda FFN + cuantización; -10,50 pp en dominio |
| google/cellgemma-e4b (base BF16) | 7,24 B | 131.072 | 15,48 GB | Apache 2.0 | Referencia de calidad, sin pérdida |
| CellGemma-E4B-Turbo-GGUF (Q8_0) | 7,24 B (podado) | 131.072 | 7,73 GB | Apache 2.0 | -10,00 pp en dominio |
| CellGemma-E4B-Turbo-GGUF (Q2_K) | 7,24 B (podado) | 131.072 | 6,12 GB | Apache 2.0 | -10,00 pp en dominio, orientado a edge |

No se dispone de información sobre otros modelos comparables de transcriptómica de célula única en la información proporcionada.

## Limitaciones y advertencias

- La compresión no añade capacidades: es una pérdida controlada, no una mejora. El autor lo declara explícitamente.
- Pérdida de calidad medida de -10,50 pp en `decoder_fidelity` y `deg_validity` con Q4_K_M, con IC 95% de [-14,76, -6,24]; todos los errores son regresiones (21 rotos, 0 arreglados).
- La poda de capas FFN no es una cuantización estándar; el campo `base_model_relation` del Hub no la representa correctamente.
- No hay benchmarks estándar publicados (MMLU, GSM8K, MATH-500 vacíos); no se puede comparar con otros modelos de propósito general.
- Idiomas soportados no declarados; no se recomienda su uso en producción multilingüe sin validación previa.
- VRAM real y comportamiento del KV cache a 131.072 tokens no medidos; el tamaño en disco no equivale a requisito de memoria.
- Riesgo de alucinación en un dominio científico sensible: las salidas deben validarse con herramientas estadísticas dedicadas antes de cualquier conclusión biológica.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la build derivada no incluyen garantías; el autor no reclama recuperación de la capacidad perdida.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/CellGemma-E4B-Turbo-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Página de release de Omega Factory: https://omega-factory.ai/models/cellgemma-e4b-turbo-gguf-v1
- Organización Omega Factory en Hugging Face: https://huggingface.co/Omega-Factory
- Sitio de Omega Factory: https://omega-factory.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
